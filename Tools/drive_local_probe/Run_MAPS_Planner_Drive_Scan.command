#!/bin/bash
# Run the verified local scanner with Terminal's existing Google Drive access.
# This command reads PDF names and Google Drive metadata only.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
echo "MAPS Planner - Local Google Drive Scan"
echo "Checking Algebra 1, AP Calculus, and Physics (read-only)..."
echo
/usr/bin/python3 "$REPO/shared_ui/agenda/local_drive_sources.py" --terminal-run
RC=$?
echo
if [ "$RC" -ne 0 ]; then
  echo "Scan encountered an error. Return to your Planner to see the status."
fi
echo "You can close this Terminal window."
exit "$RC"
