const $ = id => document.getElementById(id);
const escapeHTML = value => String(value ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// Working grades are numeric rolling percentages; older runs remain read-only.
let view = null;
let busy = false;
let currentGoal = 0;
let currentStudent = 1;
function message(text) { $('message').textContent = text || ''; }
async function request(path, body) {
  const response = await fetch(path, {method:'POST',headers:{'Content-Type':'application/json','X-Pilot-Action':'synthetic-only'},body:JSON.stringify(body)});
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || 'Could not complete action');
  return result;
}
async function refresh() {
  const uri = `/api/semester/state?goal=${currentGoal}&student=${currentStudent}&all=${$('all').checked?'1':'0'}`;
  const response = await fetch(uri,{cache:'no-store'});
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || 'Could not load semester');
  view = data;
  const newTrial = data.trial_is_current;
  const banner=$('trial-banner');
  banner.hidden = newTrial;
  banner.textContent = newTrial ? '' : 'This is a previous semester under earlier grading rules. Choose New semester to archive it and test the rolling 25/20/15 question model.';
  $('goal').innerHTML = data.goals.map(g=>`<option value="${g.id}" ${g.id===currentGoal?'selected':''}>${escapeHTML(g.code)} · ${escapeHTML(g.title)}</option>`).join('');
  $('student').innerHTML = data.students.map(s=>`<option value="${s.id}" ${s.id===currentStudent?'selected':''}>${escapeHTML(s.name)}</option>`).join('');
  $('goal-title').textContent = `${data.goals[currentGoal].code} — ${data.goals[currentGoal].title} · ${data.selected_window} recent questions`;
  $('progress').textContent = `${data.completed} / ${data.maximum}`;
  $('attendance-summary').textContent = `${data.held_class_occasions} held · ${data.cancelled_class_occasions} canceled · ${data.missed_student_occasions} student absences`;
  $('skip').disabled = busy || data.completed>=data.maximum || !newTrial;
  $('simulate').disabled = busy || data.completed >= data.maximum || !newTrial;
  $('run-all').disabled = busy || data.completed >= data.maximum || !newTrial;
  const upcomingLabel=data.next_kind==='checkpoint'?'Checkpoint':data.next_kind==='midterm'?'Midterm':data.next_kind==='final'?'Final':'Quick Check';
  $('simulate').textContent = !newTrial ? 'Start new rotation semester first' : data.completed>=data.maximum?'Semester complete':`Simulate ${upcomingLabel} ${data.completed+1}`;
  $('upcoming').innerHTML = data.completed>=data.maximum ? `<strong>Semester complete</strong><small>18 weeks · all ${data.maximum} scheduled assessments recorded</small>` :
    `<strong>Week ${data.next_week} · ${escapeHTML(data.next_day)} · ${escapeHTML(upcomingLabel)} ${data.completed+1}</strong><small>${data.next_kind==='checkpoint'?'Personalized evidence-needs Checkpoint':'Mapped goal rotation'} · Focus ${escapeHTML(data.goals[data.next_focus].code)}</small>`;
  $('semester-head').innerHTML = `<tr><th>Student</th><th>${data.reporting_ready?'Final rolling %':'Current rolling %'}</th>${data.checks.map(q=>`<th class="check-column">${q.kind==='final'?'Final':q.kind==='midterm'?'Midterm':q.kind==='checkpoint'?'Checkpoint':'QC'} ${q.no}<small>Week ${q.week} · ${escapeHTML(q.day)}</small></th>`).join('')}</tr>`;
  $('semester-body').innerHTML = data.students.map(s=>{
    const lastWeek=data.checks.length?data.checks[0].week:0;
    const value = s.grade || (data.completed ? (data.goals[currentGoal].intro_week > lastWeek?'Not taught':'Too Soon') : 'No grade');
    const evidence=(data.trial_is_current && data.completed && data.goals[currentGoal].intro_week <= lastWeek) ? s.rolling : null;
    const detail = evidence ? (evidence.ready
      ? `${evidence.in_window}/${evidence.window} questions · ${evidence.assessments} assessments · Weeks ${evidence.first_week}–${evidence.last_week} · ${evidence.replaced} replaced`
      : `${evidence.reached}/${evidence.window} reached · ${evidence.assessments}/3 assessments`) : '';
    const grade = `<span class="grade-now ${['No grade','Too Soon','Not taught'].includes(value)?'muted':''}">${escapeHTML(s.reported_grade || value)}</span>${detail ? `<small title="Rolling 25/20/15 question grade, with G=100 Y=60 R=0">${escapeHTML(detail)}</small>` : ''}`;
    const checks = s.checks.map(q=>{
      const letters=q.q.map(([gid,color],i)=>`<span class="letter ${escapeHTML(color)} ${gid===currentGoal?'focus':''}" title="Q${i+1} · ${escapeHTML(data.goals[gid].code)}">${escapeHTML(color)}</span>`).join('');
      const accuracy = q.accuracy?.attempted ? `${q.accuracy.correct}/${q.accuracy.attempted}` : '';
      const scoreDetail = accuracy ? `${q.accuracy.percentage}% LG evidence · ${accuracy} fully correct${q.accuracy.partial?` + ${q.accuracy.partial} partial`:''}` : '';
      const line = q.cancelled?'Canceled — no evidence':q.missed?'Absent — no evidence':q.color?`${escapeHTML(q.color)} · ${escapeHTML(scoreDetail)} · ${escapeHTML(q.grade || 'Too Soon')}`:(q.grade?`— · ${escapeHTML(q.grade)}`:'—');
      return `<td><div class="answers">${letters}</div><span class="grade-line" title="${escapeHTML((scoreDetail?scoreDetail+'. ':'') + (q.grade_reason || 'No new grading evidence on this check'))}">${line}</span></td>`;
    }).join('');
    return `<tr class="${s.id===currentStudent?'is-selected':''}"><td>${escapeHTML(s.name)}</td><td>${grade}</td>${checks}</tr>`;
  }).join('');
  $('save-override').disabled = true;
  $('override-note').textContent = 'Rolling grades are calculated directly from the latest reached questions.';
  const lastRecord = sel?.checks?.[0];
  $('question-strip').innerHTML = lastRecord?.cancelled ? '<p class="hint">The most recent scheduled assessment was canceled. No evidence recorded.</p>' : lastRecord?.missed ? '<p class="hint">The selected student missed the most recent assessment. No evidence recorded.</p>' : data.selected_questions.length ? data.selected_questions.map(q=>`<div class="question-cell"><strong>Q${q.pos}</strong><small>${escapeHTML(data.goals[q.gid].code)}</small><span class="result ${escapeHTML(q.result)}">${escapeHTML(q.result)}</span></div>`).join('') : '<p class="hint">All 30 fictional students start with no grade. Simulate the first check to begin.</p>';
}
async function execute(path,payload,success) {
  if(busy)return;
  busy = true;
  $('simulate').disabled=true;$('run-all').disabled=true;$('reset').disabled=true;$('save-override').disabled=true;$('skip').disabled=true;
  try {await request(path,payload);await refresh();message(success);}
  catch(error){message(error.message);}
  finally{busy=false;$('reset').disabled=false; if(view){$('skip').disabled=view.completed>=view.maximum || !view.trial_is_current;$('simulate').disabled=view.completed>=view.maximum || !view.trial_is_current;$('run-all').disabled=view.completed>=view.maximum || !view.trial_is_current;$('save-override').disabled=true;}}
}
$('goal').addEventListener('change',async ev=>{currentGoal=Number(ev.target.value);try{await refresh()}catch(err){message(err.message)}});
$('student').addEventListener('change',async ev=>{currentStudent=Number(ev.target.value);try{await refresh()}catch(err){message(err.message)}});
$('all').addEventListener('change',async()=>{try{await refresh()}catch(err){message(err.message)}});
function attendanceOptions(single=true){
  const missed = single && $('miss-selected').checked ? [currentStudent] : [];
  return {missed_students:missed,random_absences:$('random-absences').checked,
          random_cancellations:$('random-cancellations').checked};
}
$('simulate').addEventListener('click',async()=>{
  const options=attendanceOptions();
  await execute('/api/semester/advance',options,'Scheduled event recorded; absences do not create grading evidence.');
  $('miss-selected').checked=false;
});
$('skip').addEventListener('click',()=>{
  if(window.confirm('Skip the next scheduled Quick Check or Checkpoint? This will record a canceled event with NO student grading evidence.')){
    execute('/api/semester/advance',{cancel:true},'Scheduled event canceled. All student grades unchanged.');
    $('miss-selected').checked=false;
  }
});
$('run-all').addEventListener('click',async()=>{
  if(busy || !view || !view.trial_is_current || view.completed>=view.maximum)return;
  busy=true;
  $('simulate').disabled=true;$('run-all').disabled=true;$('reset').disabled=true;$('save-override').disabled=true;$('skip').disabled=true;
  let done=view.completed;
  try{
    while(done<view.maximum){
      const result=await request('/api/semester/advance',attendanceOptions(false));
      done=result.check;
      if(done%5===0 || done===view.maximum)message(`Recorded ${done} of ${view.maximum} assessments`);
    }
    await refresh();message('Full synthetic semester recorded. Review goal histories before starting a new run.');
  }catch(err){message(`Stopped after ${done} assessments: ${err.message}`);try{await refresh()}catch(_e){}}
  finally{
    busy=false;$('reset').disabled=false;
    if(view){$('skip').disabled=view.completed>=view.maximum || !view.trial_is_current;$('simulate').disabled=view.completed>=view.maximum || !view.trial_is_current;$('run-all').disabled=view.completed>=view.maximum || !view.trial_is_current;
      $('save-override').disabled=true;}
  }
});
$('reset').addEventListener('click',()=>{if(window.confirm('Start a new random semester? Your current 30-student simulation will be saved to semester_archives before resetting.'))execute('/api/semester/reset',{confirm:'RESET_SYNTHETIC_SEMESTER'},'New synthetic semester ready. Previous run was archived.');});
// No manual overrides: otherwise the displayed score could contradict the evidence.
// Existing HTML remains compatible with previous archived runs, but its old
// nine-state adjustment controls and explanatory copy are obsolete here.
const adjustmentPanel = document.querySelector('.grade-actions');
if(adjustmentPanel) adjustmentPanel.hidden = true;
const explanation=document.querySelector('.footer-note');
if(explanation) explanation.textContent = 'Synthetic simulator only. Learning-goal grade = weighted mean of the most recent 25 questions (introduced Weeks 1–6), 20 questions (Weeks 7–11), or 15 questions (Weeks 12–18). G = 100%, Y = 60%, R = 0%; unreached N excluded. First grade after a full window across at least three independent assessments. New questions replace the oldest one-for-one. Assessment rotation, checkpoints, absences and skipped days remain unchanged. Old simulations are archived before a new grading model is used. No real student records or separate pilot are changed.';
refresh().catch(err=>message(err.message));
