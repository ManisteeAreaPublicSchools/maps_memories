#!/bin/zsh
# MAPS - local Google Drive for Desktop diagnostic. No planner changes.
SCRIPT_DIR="${0:A:h}"
SCRIPT="$SCRIPT_DIR/local_drive_probe.py"
PYTHON=""
for CANDIDATE in "$HOME/GitHub/SCIENCE_Tools/.runtime/bin/python3" "$HOME/GitHub/CPM_Tools/.runtime/bin/python3" /usr/local/bin/python3 /opt/homebrew/bin/python3 /usr/bin/python3; do
  if [[ -x "$CANDIDATE" ]]; then
    PYTHON="$CANDIDATE"
    break
  fi
done
if [[ -z "$PYTHON" ]]; then
  PYTHON="$(command -v python3)"
fi
print "MAPS Google Drive Local Test"
print "This only checks folder access and link metadata; it will not change Drive files."
print ""
if [[ $# -eq 1 && -d "$1" ]]; then
  set -- --root "$1"
fi
REPORT="$HOME/Downloads/MAPS_Google_Drive_Local_Test_$(date +%Y%m%d-%H%M%S).txt"
if [[ -z "$PYTHON" ]]; then
  print "Python 3 was not found. Open Science Tools first, then run this diagnostic again."
else
  "$PYTHON" "$SCRIPT" --output "$REPORT" "$@"
  RESULT=$?
fi
print ""
if [[ -f "$REPORT" ]]; then
  print "REPORT AVAILABLE: $REPORT"
  print "Please upload this report in ChatGPT."
else
  print "NO REPORT WAS SAVED. Please copy the Terminal error and send it in ChatGPT."
fi
print "Press Return to close this Terminal window."
read -r
