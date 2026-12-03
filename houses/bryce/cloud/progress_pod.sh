#!/bin/bash
# Frames done / total and an ETA for the v2 render on the pod.
TOTAL=$(awk '{n += $3 - $2 + 1} END {print n}' /workspace/v2/chunks.txt)
T0=$(stat -c %Y /workspace/v2/chunks.txt)
while true; do
  N=$(find /workspace/v2/frames -name 'f_*.png' | wc -l)
  NOW=$(date +%s); EL=$((NOW - T0))
  if [ "$N" -gt 0 ]; then ETA=$(( EL * (TOTAL - N) / N )); else ETA=0; fi
  printf '\r%s  %d / %d frames  %d%%  elapsed %dm  ~%dm left   ' "$(date +%H:%M:%S)" "$N" "$TOTAL" $((100 * N / TOTAL)) $((EL / 60)) $((ETA / 60))
  [ "$N" -ge "$TOTAL" ] && { echo; break; }
  sleep 20
done
