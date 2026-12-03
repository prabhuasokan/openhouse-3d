#!/bin/sh
# Live progress of the film render: frames done, percent, speed and ETA (refreshes every 30 s; Ctrl-C to stop).
#   sh houses/bryce/progress.sh [run_dir]
RUN="${1:-$(dirname "$0")/output/runs/take_v1}"
TOTAL=1741
while true; do
  FR="$RUN/frames/take"
  N=$(ls "$FR" 2>/dev/null | grep -c '^f_.*\.png$')
  FIRST=$(ls -tr "$FR"/f_*.png 2>/dev/null | head -1)
  LAST=$(ls -t "$FR"/f_*.png 2>/dev/null | head -1)
  if [ "$N" -gt 1 ]; then
    T0=$(stat -f %m "$FIRST"); T1=$(stat -f %m "$LAST")
    SPF=$(echo "scale=1; ($T1 - $T0) / ($N - 1)" | bc)
    LEFT=$(echo "($TOTAL - $N) * ($T1 - $T0) / ($N - 1)" | bc)
    ETA=$(date -r $(( $(date +%s) + LEFT )) '+%H:%M')
    printf '\r%s  %4d / %d frames  %5.1f%%  %s s/frame  ~%dh%02dm left (done ~%s)   ' \
      "$(date '+%H:%M:%S')" "$N" "$TOTAL" "$(echo "100 * $N / $TOTAL" | bc -l)" "$SPF" $((LEFT / 3600)) $((LEFT % 3600 / 60)) "$ETA"
  else
    printf '\r%s  %d frames so far   ' "$(date '+%H:%M:%S')" "$N"
  fi
  if grep -q frames_complete "$RUN/progress.json" 2>/dev/null; then echo; echo "all frames rendered"; break; fi
  sleep 30
done
