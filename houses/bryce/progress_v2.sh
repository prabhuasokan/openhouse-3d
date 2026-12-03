#!/bin/sh
# Live progress of the local v2 render: frames done / 2040, speed, ETA (Ctrl-C to stop watching).
D="$(dirname "$0")/output/v2_local/runs"; TOTAL=2040
while true; do
  N=$(find "$D" -name 'f_*.png' 2>/dev/null | wc -l | tr -d ' ')
  F=$(find "$D" -name 'f_*.png' -print0 2>/dev/null | xargs -0 stat -f %m 2>/dev/null | sort -n | head -1)
  if [ "$N" -gt 1 ]; then EL=$(( $(date +%s) - F )); LEFT=$(( EL * (TOTAL - N) / N ))
    printf '\r%s  %4d / %d frames  %3d%%  ~%dh%02dm left   ' "$(date +%H:%M)" "$N" $TOTAL $((100*N/TOTAL)) $((LEFT/3600)) $((LEFT%3600/60))
  else printf '\r%s  preparing / %d frames   ' "$(date +%H:%M)" "$N"; fi
  [ -f "$(dirname "$0")/output/bryce_walkthrough_v2.mp4" ] && { echo; echo "video ready: houses/bryce/output/bryce_walkthrough_v2.mp4"; break; }
  sleep 30
done
