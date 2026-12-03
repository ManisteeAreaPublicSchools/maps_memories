(() => {
  'use strict';
  const CUSTOM = '__custom__';
  const OPTIONAL_CUSTOM = '__optional_custom__';
  const CLOSED = new Set(['Break','P.D.','No School','Snow Day','Holiday']);
  const DAY_TYPES=['Regular Day','Break','P.D.','Half Day','1/2 Day','No School','Snow Day','Holiday',
    'Assembly Schedule','Testing','Sub Assignment','Early Release'];
  const OTHER = '__other_day__';
  const dayTypeLabel = control => control==='1/2 Day'?'Half Day':control;
  const STUDENT_URL = 'https://tnezki.github.io/physics/agenda/index.html';
  const GITHUB_SYNC_URL = 'http://127.0.0.1:8771/';
  // Scan local Google Drive metadata only. Do not reload unsaved calendar edits.
  const permissionDenied = message => /operation not permitted|errno 1|permission denied/i.test(String(message||''));
  const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
  async function checkViaTerminal(previousRoot, previousCourse, previousEpoch, beforeURLs){
    const path = "/api/planner/"+encodeURIComponent(previousCourse);
    const begin = await fetch(path+"/terminal-scan",{
      method:'POST', headers:{'Content-Type':'application/json'}, body:'{}', cache:'no-store'
    });
    const started = await begin.json();
    if(!begin.ok || !started.ok || !started.token)
      throw new Error(started.error||'Could not open Terminal. Run the installed MAPS Planner Drive Scan command in Finder.');
    if(root===previousRoot && activeSlug===previousCourse && epoch===previousEpoch)
      status('macOS blocked the background scanner. Terminal is checking Google Drive using your existing access. Return here when it finishes.','info');
    for(let attempt=0; attempt<75; attempt++){
      await delay(1000);
      if(root!==previousRoot||activeSlug!==previousCourse||epoch!==previousEpoch||!data)return;
      const answer=await fetch(path+'/terminal-scan-status?token='+encodeURIComponent(started.token),{cache:'no-store'});
      const info=await answer.json();
      if(!answer.ok||!info.ok)throw new Error(info.error||'Terminal scan status unavailable');
      if(!info.complete)continue;
      if(!Array.isArray(info.lessons))throw new Error('Scanner finished, but lesson list could not be loaded');
      lessons=info.lessons;
      lookup=new Map(lessons.map(x=>[x.id,x]));
      data.source_supports=Array.isArray(info.source_supports)?info.source_supports:[];
      const added=lessons.filter(x=>!beforeURLs.has(x.student_url)).length;
      render(true);
      const result=info.scan||{};
      if(!result.ok){
        status('Terminal scan did not finish: '+(result.error||info.error||'Unknown problem')+'. Existing lessons are preserved.','bad');
      }else{
        status('Terminal checked '+(result.pdfs_checked||0)+' PDFs. '+added+' new Planner lesson'+(added===1?'':'s')+'; '+lessons.length+' available. Calendar unchanged.','good');
      }
      return;
    }
    status('Terminal scan has not finished. Check the Terminal window, then click Check for New Lessons again.','bad');
  }
  async function refreshLessonList(silent=false){
    if(!root || !data || !activeSlug)return;
    const button=root.querySelector('#scp-refresh-sources');
    if(button){button.disabled=true;button.textContent='Checking…'}
    const previousRoot=root, previousCourse=activeSlug, previousEpoch=epoch;
    const beforeURLs=new Set(lessons.map(x=>x.student_url));
    try{
      const resp=await fetch("/api/planner/"+encodeURIComponent(activeSlug)+"/scan-sources",{cache:'no-store'});
      const contentType=(resp.headers?.get('Content-Type')||'').toLowerCase();
      if(!contentType.includes('application/json'))throw new Error('The Planner server needs a restart.');
      const payload=await resp.json();
      if(!resp.ok||!payload.ok||!Array.isArray(payload.lessons))
        throw new Error(payload.error||'Local lesson scanner is unavailable');
      if(root!==previousRoot || activeSlug!==previousCourse || epoch!==previousEpoch || !data)return;
      lessons=payload.lessons;
      lookup=new Map(lessons.map(x=>[x.id,x]));
      data.source_supports=Array.isArray(payload.source_supports)?payload.source_supports:[];
      const scan=payload.scan||{};
      if(!silent || scan.new_in_planner>0)render(true);
      if(!scan.ok){
        if(permissionDenied(scan.error)){
          if(silent){
            // Opening the Planner must never launch Terminal without a click.
            status('Local Drive needs Terminal access. Click Check for New Lessons to scan.','info');
          }else{
            await checkViaTerminal(previousRoot,previousCourse,previousEpoch,beforeURLs);
          }
          return;
        }
        if(!silent)status('Local Drive check unavailable: '+(scan.error||'Folder not readable')+'. Earlier lessons are preserved.','bad');
      }else if(scan.new_in_planner>0){
        status(scan.new_in_planner+' new lesson'+(scan.new_in_planner===1?'':'s')+' found in local Google Drive. Select from the lesson menu; save when ready.','good');
      }else if(!silent){
        status('Local Drive checked ('+(scan.pdfs_checked||0)+' PDFs). '+lessons.length+' lessons ready. No calendar changes.','good');
      }
    }catch(e){
      if(root!==previousRoot || activeSlug!==previousCourse || epoch!==previousEpoch || !data)return;
      if(!silent)status('Local Drive check failed: '+e.message+'. Existing lessons are preserved.','bad');
    }finally{
      if(root===previousRoot && activeSlug===previousCourse && epoch===previousEpoch){
        const latest=root?.querySelector('#scp-refresh-sources');
        if(latest){latest.disabled=false;latest.textContent='Check for New Lessons'}
      }
    }
  }
  let root=null, data=null, lessons=[], lookup=new Map(), activeSlug='', epoch=0;
  const escapeHTML = s => String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const goodURL = v => {
    const s=String(v||'').trim();
    if(!s)return '';
    if(/^\/(?!\/)/.test(s))return s;
    if(/^https?:\/\/[^\s/?#@]+/i.test(s))return s;
    return '';
  };

  // Chapter selection is a local display preference, never calendar state.
  let selectedChapter='all';
  const chapterDefault={algebra1:'3',apcalc:'4',physics:'5'};
  function chapterOf(item){
    const explicit=item?.chapter;
    if((typeof explicit==='number'||typeof explicit==='string') && /^\d{1,2}$/.test(String(explicit)) && Number(explicit)>0)
      return String(Number(explicit));
    // Legacy verified entries predate chapter metadata. Try their lesson names.
    const values=[item?.student_filename,item?.label,item?.id,item?.agenda_label];
    for(const value of values){
      const src=String(value||'');
      let match=src.match(/(?:^|[^A-Za-z0-9])ch(?:apter)?[ ._-]*0?(\d{1,2})(?=$|[^0-9])/i);
      if(!match)match=src.match(/(?:^|[^A-Za-z0-9])(\d{1,2})\.\d{1,2}(?=\.|\b|_)/);
      if(match && Number(match[1])>0)return String(Number(match[1]));
    }
    return 'other';
  }
  function availableChapters(){
    return [...new Set(lessons.map(chapterOf).filter(x=>x!=='other'))].sort((a,b)=>Number(a)-Number(b));
  }
  function chooseInitialChapter(course){
    let saved='';
    try{saved=window.localStorage.getItem('maps-planner-chapter-'+course)||''}catch(_e){}
    const available=availableChapters();
    const preferred=saved||chapterDefault[course]||'all';
    selectedChapter=['all','other',...available].includes(preferred) ? preferred :
      (available.includes(chapterDefault[course])?chapterDefault[course]:available[0]||'all');
  }
  function visibleLessons(){
    return selectedChapter==='all'?lessons:lessons.filter(item=>chapterOf(item)===selectedChapter);
  }
  function chapterFilterHTML(){
    const chapters=availableChapters();
    const options=[{value:'all',label:'All Chapters'},...chapters.map(c=>({value:c,label:'Chapter '+c}))];
    if(lessons.some(l=>chapterOf(l)==='other'))options.push({value:'other',label:'Other / Unsorted'});
    if(!options.some(x=>x.value===selectedChapter))selectedChapter='all';
    const menu=options.map(x=>`<option value="${escapeHTML(x.value)}"${x.value===selectedChapter?' selected':''}>${escapeHTML(x.label)}</option>`).join('');
    const count=visibleLessons().length;
    return `<div class="scp-week-select scp-chapter-select" aria-label="Filter lessons by chapter">
      <label for="scp-chapter-picker">Show lessons from</label>
      <select id="scp-chapter-picker" class="scp-select-week" aria-label="Chapter for lesson choices">${menu}</select>
      <span class="scp-catalog-meta">${count} of ${lessons.length} lessons shown in dropdowns</span>
      </div>`;
  }
  function changeChapter(ev){
    selectedChapter=String(ev.currentTarget.value);
    try{window.localStorage.setItem('maps-planner-chapter-'+activeSlug,selectedChapter)}catch(_e){}
    render(true);
    status('Lesson choices filtered to '+(selectedChapter==='all'?'all chapters':selectedChapter==='other'?'other PDFs':'Chapter '+selectedChapter)+'. Existing selections are unchanged.','info');
  }
  // Rows 4-7 offer the same registered student PDFs as row 3, plus support PDFs.
  // Saved optional rows remain plain {label,url} objects (no calendar migration).
  function optionalSourceChoices(){
    const all=[], seen=new Set();
    const add=(value,label,url,chapter)=>{
      const safe=goodURL(url);
      if(!safe||!label)return;
      const key=lessonLinkKey(safe);
      if(seen.has(key))return;
      seen.add(key);
      all.push({value,label:String(label),url:safe,chapter});
    };
    for(const lesson of lessons){
      add('lesson:'+lesson.id,lesson.agenda_label||lesson.label,lesson.student_url,chapterOf(lesson));
    }
    for(const support of (Array.isArray(data?.source_supports)?data.source_supports:[])){
      add('support:'+support.id,support.label,support.url,chapterOf(support));
    }
    return all;
  }
  function optionalRowHTML(item,index,row,date,available,byURL){
    const current=item||{label:'',url:''};
    const savedURL=goodURL(current.url||'');
    const matched=savedURL ? byURL.get(lessonLinkKey(savedURL)) : null;
    const custom=!!(current.label||current.url) && !matched;
    const currentValue=matched?.value || (custom?OPTIONAL_CUSTOM:'');
    const options=[`<option value=""${!currentValue?' selected':''}>— Blank —</option>`,
      `<option value="${OPTIONAL_CUSTOM}"${custom?' selected':''}>${escapeHTML(custom?'Custom: '+current.label:'Custom…')}</option>`];
    for(const source of available){
      options.push(`<option value="${escapeHTML(source.value)}"${currentValue===source.value?' selected':''}>${escapeHTML(source.label)}</option>`);
    }
    // Switching chapters must never hide, clear, or silently change a saved row.
    if(matched&&!available.some(x=>x.value===matched.value))
      options.push(`<option value="${escapeHTML(matched.value)}" selected>${escapeHTML(matched.label+' (already scheduled)')}</option>`);
    const open=savedURL?`<a class="scp-cell-open" href="${escapeHTML(savedURL)}" target="_blank" rel="noopener" title="Open student PDF">↗</a>`:
      '<span class="scp-cell-open" aria-hidden="true"></span>';
    const edit=custom?`<button class="scp-custom-edit scp-optional-custom-edit" type="button" data-index="${index}" data-row="${row}" title="Edit custom row ${row+4}">Edit</button>`:'';
    return `<td><div class="scp-edit-cell${custom?' scp-extra-with-edit':''}"><select class="scp-choice scp-optional-choice" data-index="${index}" data-row="${row}" aria-label="Student resource row ${row+4} on ${escapeHTML(date)}" title="${escapeHTML(current.label||'Choose student PDF or custom link')}">${options.join('')}</select>${open}${edit}</div></td>`;
  }
  function chooseOptional(ev){
    const index=Number(ev.currentTarget.dataset.index),row=Number(ev.currentTarget.dataset.row);
    const day=data?.state?.days?.[index];
    if(!day||!Number.isInteger(row)||row<0||row>3)return;
    const choice=ev.currentTarget.value;
    if(!Array.isArray(day.extra_rows))day.extra_rows=Array.from({length:4},()=>({label:'',url:''}));
    if(choice===OPTIONAL_CUSTOM){
      if(!editOptional(index,row)){render();return;}
    }else if(choice===''){
      day.extra_rows[row]={label:'',url:''};
    }else{
      const selected=optionalSourceChoices().find(x=>x.value===choice);
      if(!selected){render();status('That PDF is no longer registered. Refresh the lesson list.','bad');return;}
      day.extra_rows[row]={label:selected.label.slice(0,160),url:selected.url};
    }
    render();status('Student resource row '+(row+4)+' updated. Save to update the student agenda.','info');
  }
  function lessonLinkKey(url){
    const value=String(url||'').trim();
    const file=value.match(/^https?:\/\/drive\.google\.com\/file\/d\/([A-Za-z0-9_-]+)/i);
    return file?'google-drive-file:'+file[1]:value.replace(/\?.*$/,'').replace(/#.*$/,'');
  }
  const dayParts = day => {
    const choice=day.lesson_choice||'';
    const lesson=lookup.get(choice);
    const custom=choice===CUSTOM?(day.lesson_custom||{}):null;
    if(CLOSED.has(day.control))return {title:dayTypeLabel(day.control),choice,
      row3:{label:'',url:''},teacher:'',closed:true,
      extras:Array.from({length:4},()=>({label:'',url:''}))};
    const lessonTitle=custom ? (custom.short_name||custom.label||'') : lesson ? lesson.short_name : (day.section||'');
    const special=day.control&&day.control!=='Regular Day'?dayTypeLabel(day.control):'';
    const title=special?(special+(lessonTitle?' · '+lessonTitle:'')):lessonTitle;
    const row3=custom?{label:custom.label||'',url:custom.url||''}:lesson?{label:lesson.agenda_label||lesson.label,url:lesson.student_url}:{label:'',url:''};
    return {title,choice,row3,teacher:custom?.teacher_url||lesson?.teacher_url||'',extras:day.extra_rows||Array.from({length:4},()=>({label:'',url:''}))};
  };
  function status(message,level='info'){
    if(!root)return;
    const e=root.querySelector('#scp-status');if(!e)return;
    e.textContent=message;e.dataset.level=level;e.hidden=!message;
  }
  function weeks(){
    const map=new Map();
    for(let i=0;i<data.state.days.length;i++){
      const day=data.state.days[i],wk=Number(day.week_index);
      if(!map.has(wk))map.set(wk,[]);
      map.get(wk).push({day,index:i});
    }
    return map;
  }
  function anchor(item){
    const label=String(item?.label||'').trim(),url=goodURL(item?.url||'');
    if(!label)return '<span class="scp-empty-cell">&nbsp;</span>';
    return url?`<a class="scp-cell-link" href="${escapeHTML(url)}" target="_blank" rel="noopener" title="${escapeHTML(label)}">${escapeHTML(label)}</a>`:`<span class="scp-cell-text" title="${escapeHTML(label)}">${escapeHTML(label)}</span>`;
  }
  function weekTable(which,edit,showTeacher=edit){
    const days=weeks().get(which)||[];
    if(!days.length)return '<div class="scp-shell-empty">No dates are available for this week.</div>';
    const style=which===data.state.current_week_index?'scp-current-week':'scp-other-week';
    let h='<div class="scp-table-scroller '+style+'"><table aria-label="'+(edit?'Teacher Planner':'Student weekly preview')+'"><tbody><tr>';
    for(const {day,index} of days){
      const label=dayTypeLabel(day.control||'Regular Day');
      const marker=day.control&&day.control!=='Regular Day'?`<span class="scp-day-marker">${escapeHTML(label)}</span>`:'';
      const others=day.control?.startsWith('Other: ');
      const choice=others?OTHER:day.control||'Regular Day';
      const selection=DAY_TYPES.map(item=>`<option value="${escapeHTML(item)}"${choice===item?' selected':''}>${escapeHTML(dayTypeLabel(item))}</option>`).join('');
      const selector=edit?`<select class="scp-control" data-index="${index}" aria-label="Day type for ${escapeHTML(day.date)}">${selection}<option value="${OTHER}"${others?' selected':''}>Other…</option></select>`:'';
      h+=`<th class="${marker?'scp-special-day':''}">${escapeHTML(day.dow)}<small>${escapeHTML(day.display_date)}</small>${marker}${selector}</th>`;
    }
    h+='</tr>';
    const views=days.map(({day})=>dayParts(day));
    const allOptional=edit?optionalSourceChoices():[];
    const shownOptional=selectedChapter==='all'?allOptional:allOptional.filter(x=>x.chapter===selectedChapter);
    const optionalByURL=new Map(allOptional.map(x=>[lessonLinkKey(x.url),x]));
    h+='<tr class="scp-row-title">';
    for(const view of views)h+=`<td>${anchor({label:view.title,url:''})}</td>`;
    h+='</tr><tr class="scp-row-lesson">';
    for(let j=0;j<days.length;j++){
      const {day,index}=days[j],v=views[j];
      if(!edit)h+=`<td class="scp-lesson-cell">${anchor(v.row3)}</td>`;
      else{
        if(v.closed){h+=`<td class="scp-lesson-cell"><span class="scp-closed-placeholder">No lessons scheduled</span></td>`;continue}
        const opts=[`<option value="${CUSTOM}"${v.choice===CUSTOM?' selected':''}>Custom…</option>`];
        const subset=visibleLessons();
        for(const l of subset)opts.push(`<option value="${escapeHTML(l.id)}"${v.choice===l.id?' selected':''}>${escapeHTML(l.agenda_label||l.label)}</option>`);
        // A previously scheduled lesson is never removed from its own menu.
        // It remains visible/selected even when the chosen chapter differs.
        const scheduled=lookup.get(v.choice);
        if(scheduled && !subset.some(l=>l.id===scheduled.id))
          opts.push(`<option value="${escapeHTML(scheduled.id)}" selected>${escapeHTML((scheduled.agenda_label||scheduled.label)+' (already scheduled)')}</option>`);
        opts.push(`<option value=""${!v.choice?' selected':''}>— Blank —</option>`);
        const open=v.row3.url?`<a class="scp-cell-open" href="${escapeHTML(v.row3.url)}" target="_blank" rel="noopener" title="Open student PDF">↗</a>`:'<span class="scp-cell-open" aria-hidden="true"></span>';
        h+=`<td class="scp-lesson-cell"><div class="scp-edit-cell"><select class="scp-choice" data-index="${index}" aria-label="Lesson on ${escapeHTML(day.date)}">${opts.join('')}</select>${open}${v.choice===CUSTOM?`<button class="scp-custom-edit" data-index="${index}" type="button" title="Edit custom lesson">Edit</button>`:''}</div></td>`;
      }
    }
    h+='</tr>';
    for(let row=0;row<4;row++){
      h+='<tr>';
      for(let j=0;j<days.length;j++){
        const {day,index}=days[j],item=views[j].extras[row]||{label:'',url:''};
        if(!edit)h+=`<td>${anchor(item)}</td>`;
        else h+=optionalRowHTML(item,index,row,day.date,shownOptional,optionalByURL);
      }
      h+='</tr>';
    }
    if(showTeacher){
      h+='<tr>';
      for(const v of views)h+=`<td class="scp-teacher-cell">${anchor({label:v.teacher?'Teacher Guide':'',url:v.teacher})}</td>`;
      h+='</tr>';
    }
    return h+'</tbody></table></div>';
  }
  function render(preserveScroll=true){
    if(!root||!data)return;
    const priorScroll=preserveScroll&&typeof window.scrollY==='number'?window.scrollY:null;
    const state=data.state, weekList=[...weeks().entries()].sort((a,b)=>a[0]-b[0]);
    const weekHTML=weekList.map(([weekId,days])=>{
      const selected=weekId===state.current_week_index;
      const heading=escapeHTML(days[0].day.display_date);
      // Restore the older Algebra/AP Calculus Planner's red current-week rail.
      // This is the week-selector and a persistent visual reminder, not a new
      // top-toolbar action. Its checked state is also exposed to screen readers.
      const rail=`<div class="scp-current-rail"><button class="scp-current-picker" type="button"
          data-week="${weekId}" aria-pressed="${selected?'true':'false'}"
          aria-label="${selected?'Current week: ':'Set current week to '}${heading}"
          title="${selected?'This is the current week':'Make this the current week'}">
          <span class="scp-check-box" aria-hidden="true"><span class="scp-check-mark">✓</span></span>
          <span>${selected?'Current':'Set Current'}</span></button></div>`;
      return `<section class="scp-week-group${selected?' scp-week-group-current':''}" id="scp-week-${weekId}" aria-label="Week of ${heading}">
        <div class="scp-week-layout">${rail}<div class="scp-week-main">
          <div class="scp-week-heading"><h3>Week of ${heading}${selected?' · CURRENT WEEK':''}</h3></div>
          ${weekTable(weekId,true)}
        </div></div></section>`;
    }).join('');
    root.innerHTML=`<div class="scp-toolbar" aria-label="Planner controls">
      <button type="button" class="scp-action scp-save" id="scp-save">Save + Update Student Agenda</button>
      <button type="button" class="scp-action" id="scp-refresh-sources" title="Check your local Google Drive course folder for new PDFs">Check for New Lessons</button>
      <button type="button" class="scp-action" id="scp-jump">Current Week</button>
      <a class="scp-action" href="${escapeHTML(data.public_url||STUDENT_URL)}" target="_blank" rel="noopener">Student Page ↗</a>
      <a class="scp-action scp-sync-action" href="${GITHUB_SYNC_URL}" target="_blank" rel="noopener">GitHub Sync ↗</a>
      <div class="scp-toolbar-chapter">${chapterFilterHTML()}</div>
      </div>
      <p class="scp-url">Student page after GitHub Desktop publishes: <code>${escapeHTML(data.public_url||STUDENT_URL)}</code></p>
      <div class="scp-status" id="scp-status" role="status" hidden></div>
      <h2 id="scp-overview">Current Week · Teacher Overview</h2>
      <p class="scp-helper">Quick view of this week's lessons and linked teacher guides. The editable version appears again in the full-year calendar.</p>
      <div class="scp-teacher-overview">${weekTable(state.current_week_index,false,true)}</div>
      <h2 id="scp-editor-title">Planner Editor · Entire School Year</h2>
      <p class="scp-helper">Every week stays open for planning. The current week is mustard; all other weeks are gray. Day-type menus label Breaks, P.D., Half Days, and other schedules. Rows 3–7 have student PDF dropdowns (or Custom); the last row shows the teacher guide.</p>
      <div class="scp-week-list">${weekHTML}</div>
      <button class="scp-return-top" id="scp-return-top" type="button" title="Back to top of Planner">↑ Top</button>
      <p class="scp-catalog-meta">${lessons.length} verified Drive lesson PDFs · ${state.days.length} calendar dates · Local-only teacher editing · No automatic GitHub activity</p>
      <div class="scp-sync-overlay" id="scp-sync-overlay" hidden>
        <div class="scp-sync-dialog" role="alertdialog" aria-modal="true"
             aria-labelledby="scp-sync-title" aria-describedby="scp-sync-description">
          <div class="scp-sync-title" id="scp-sync-title">Saved locally — GitHub Sync needed</div>
          <p id="scp-sync-description">The student agenda was updated on this computer, but students will not see it until you sync and publish the changes.</p>
          <p>Use the separate <strong>GitHub Sync</strong> button when you are ready. Save never opens GitHub Sync automatically.</p>
          <button type="button" id="scp-sync-dismiss" class="scp-sync-dismiss">OK — I’ll sync manually</button>
        </div>
      </div>`;
    root.querySelector('#scp-save').addEventListener('click',save);
    root.querySelector('#scp-chapter-picker').addEventListener('change',changeChapter);
    root.querySelector('#scp-refresh-sources').addEventListener('click',()=>refreshLessonList(false));
    root.querySelector('#scp-sync-dismiss').addEventListener('click',hideSyncReminder);
    root.querySelector('#scp-sync-overlay').addEventListener('keydown',ev=>{if(ev.key==='Escape'){ev.preventDefault();hideSyncReminder()}});
    root.querySelector('#scp-return-top').addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));
    root.querySelector('#scp-jump').addEventListener('click',()=>{
      root?.querySelector('#scp-week-'+state.current_week_index)?.scrollIntoView({behavior:'instant',block:'start'});
    });
    root.querySelectorAll('button.scp-current-picker').forEach(el=>el.addEventListener('click',ev=>{
      state.current_week_index=Number(ev.currentTarget.dataset.week);
      render(true);
      status('Current week selected. Save to update the student page.','info');
    }));
    root.querySelectorAll('select.scp-control').forEach(el=>el.addEventListener('change',changeDayType));
    root.querySelectorAll('select.scp-choice:not(.scp-optional-choice)').forEach(el=>el.addEventListener('change',choose));
    root.querySelectorAll('select.scp-optional-choice').forEach(el=>el.addEventListener('change',chooseOptional));
    root.querySelectorAll('button.scp-custom-edit:not(.scp-optional-custom-edit)').forEach(el=>el.addEventListener('click',ev=>editCustom(Number(ev.currentTarget.dataset.index),true)));
    root.querySelectorAll('button.scp-optional-custom-edit').forEach(el=>el.addEventListener('click',ev=>{
      const index=Number(ev.currentTarget.dataset.index),row=Number(ev.currentTarget.dataset.row);
      if(editOptional(index,row)){render();status('Custom row updated. Save when ready.','info');}
    }));
    if(priorScroll!==null&&typeof window.scrollTo==='function')window.scrollTo(0,priorScroll);
  }
  function changeDayType(ev){
    const idx=Number(ev.target.dataset.index),day=data.state.days[idx],next=ev.target.value;
    if(next===OTHER){
      const old=day.control?.startsWith('Other: ')?day.control.slice(7):'';
      const supplied=window.prompt('Special day label (for example, Field Trip):',old);
      if(supplied===null){render();return}
      const label=supplied.trim();
      if(!label||label.length>65){render();status('Please enter a day label of 1–65 characters.','bad');return}
      day.control='Other: '+label;
    }else day.control=next;
    render();status('School-day type updated. Save to publish the updated student page.','info');
  }
  function choose(ev){
    const idx=Number(ev.target.dataset.index),day=data.state.days[idx],choice=ev.target.value;
    if(choice===CUSTOM){
      if(!editCustom(idx,false)){render();return}
    }else{day.lesson_choice=choice;day.lesson_custom={}}
    render();status('Lesson selected. Save to publish the updated student page.','info');
  }
  function editCustom(idx,editing){
    const day=data.state.days[idx],old=day.lesson_custom||{};
    let label=window.prompt('Custom lesson label:',old.label||'');if(label===null)return false;
    label=label.trim();if(!label){status('A custom lesson needs a label.','bad');return false}
    let url=window.prompt('Student link (blank for no link):',old.url||'');if(url===null)return false;
    if(url.trim()&&!goodURL(url)){status('Please enter an http(s) URL or local link.','bad');return false}
    // One label serves both the short title and the student link. Never prompt
    // for a teacher guide for a custom link; preserve an existing guide on edit.
    day.lesson_choice=CUSTOM;day.lesson_custom={label,short_name:label,url:goodURL(url),teacher_url:goodURL(old.teacher_url||'')};
    if(editing){render();status('Custom lesson updated. Save when ready.','info')}
    return true;
  }
  function editOptional(index,row){
    const day=data.state.days[index],old=day.extra_rows?.[row]||{label:'',url:''};
    let label=window.prompt(`Row ${row+4}: text (blank to clear):`,old.label||'');
    if(label===null)return false;
    label=label.trim();
    if(label.length>160){status('Use a label of 160 characters or fewer.','bad');return false;}
    let url='';
    if(label){
      const raw=window.prompt('Link (optional):',old.url||'');
      if(raw===null)return false;
      url=goodURL(raw);
      if(raw.trim()&&!url){status('Invalid link: use http(s) or a local application path.','bad');return false;}
    }
    if(!Array.isArray(day.extra_rows))day.extra_rows=Array.from({length:4},()=>({label:'',url:''}));
    day.extra_rows[row]={label,url};
    return true;
  }

  // Keep the manual GitHub Sync reminder independent of save/publish logic.
  // This must remain in this module: render() binds the dismiss handler and
  // save() shows the overlay after the local write has succeeded.
  function showSyncReminder(){
    const overlay=root?.querySelector('#scp-sync-overlay');
    if(!overlay)return;
    overlay.hidden=false;
    overlay.querySelector('#scp-sync-dismiss')?.focus();
  }
  function hideSyncReminder(){
    const overlay=root?.querySelector('#scp-sync-overlay');
    if(!overlay)return;
    overlay.hidden=true;
    root?.querySelector('#scp-save')?.focus();
  }

  async function save(){
    if(!data||!root)return;
    const button=root.querySelector('#scp-save');button.disabled=true;
    status('Saving the Planner and refreshing the student agenda…','info');
    const changes=data.state.days.map(d=>({date:d.date,control:d.control||'Regular Day',lesson_choice:d.lesson_choice||'',lesson_custom:d.lesson_custom||{},extra_rows:d.extra_rows}));
    try{
      const resp=await fetch('/api/planner/'+encodeURIComponent(activeSlug)+'/publish',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({revision:data.state.revision,current_week_index:data.state.current_week_index,days:changes})});
      const payload=await resp.json();if(!resp.ok||!payload.ok)throw new Error(payload.error||`HTTP ${resp.status}`);
      data.state=payload.state;render();
      status('Saved locally. GitHub Sync is needed to publish the updated student agenda.','good');
      showSyncReminder();
    }catch(e){button.disabled=false;status(`Save failed: ${e.message}`,'bad')}
  }
  async function mount(el,course){
    epoch++;const localEpoch=epoch;
    root=el;data=null;activeSlug=course.id;
    root.innerHTML='<div class="scp-shell-empty" role="status">Loading '+escapeHTML(course.title)+' Planner…</div>';
    try{
      const resp=await fetch('/api/planner/'+encodeURIComponent(course.id),{cache:'no-store'});
      const payload=await resp.json();if(!resp.ok||!payload.ok)throw new Error(payload.error||`HTTP ${resp.status}`);
      if(localEpoch!==epoch||root!==el)return;
      if(!payload.available){el.innerHTML='<div class="scp-shell-empty">'+escapeHTML(payload.message||'No course calendar is loaded yet.')+'</div>';return}
      data=payload;lessons=payload.lessons||[];lookup=new Map(lessons.map(x=>[x.id,x]));
      chooseInitialChapter(activeSlug);
      render(false);status('Planner connected. Preloaded future unit placeholders were cleared once; school-day markers and existing lesson selections are preserved. Save to update the student agenda.','good');
      void refreshLessonList(true);
    }catch(e){if(localEpoch===epoch&&root===el)el.innerHTML='<div class="scp-shell-empty" role="alert">Planner could not load: '+escapeHTML(e.message)+'. Restart Science Tools if it was just updated.</div>'}
  }
  function deactivate(){epoch++;root=null;data=null;lessons=[];lookup=new Map();activeSlug='';selectedChapter='all'}
  window.SciencePlanner={mount,deactivate};
})();
