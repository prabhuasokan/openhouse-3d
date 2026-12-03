#!/bin/bash
# Render every v2 shot on all GPUs of the pod: frames are split into 24-frame chunks dealt round-robin to one Blender
# process per GPU (OptiX).  Existing frames are skipped, so re-running resumes.  Detach with nohup (see README).
#   cd /workspace/openhouse-3d && nohup bash houses/bryce/cloud/render_pod.sh > /workspace/v2/render.log 2>&1 &
set -uo pipefail
cd /workspace/openhouse-3d
BL=/workspace/blender/blender
SHOTS=/workspace/v2/shots
OUT=/workspace/v2/frames
LOG=/workspace/v2/logs
mkdir -p "$OUT" "$LOG"
NG=$(nvidia-smi -L | wc -l)
python3 - > /workspace/v2/chunks.txt <<'PY'
import json, glob, os
for f in sorted(glob.glob('/workspace/v2/shots/*_audit.json')):
    shot = os.path.basename(f)[:-len('_audit.json')]
    n = json.load(open(f))['frames']
    for a in range(1, n + 1, 24):
        print(shot, a, min(n, a + 23))
PY
echo "$(wc -l < /workspace/v2/chunks.txt) chunks over $NG GPUs"
for g in $(seq 0 $((NG - 1))); do
  (
    awk -v g=$g -v n=$NG '(NR - 1) % n == g' /workspace/v2/chunks.txt | while read s a b; do
      CUDA_VISIBLE_DEVICES=$g "$BL" -b "$SHOTS/$s.blend" --python-exit-code 1 --python tools/render_scene.py -- \
        frames --out "$OUT/$s" --start $a --end $b --device OPTIX >> "$LOG/gpu$g.log" 2>&1 || echo "FAILED $s $a-$b" >> "$LOG/failed.txt"
    done
    touch "$LOG/gpu$g.done"
  ) &
done
wait
echo "all GPUs finished; failures: $(cat $LOG/failed.txt 2>/dev/null | wc -l)"
