#!/bin/bash
# Assemble the v2 cut (dissolves, captions, titles, fades) on the pod from /workspace/v2/frames and the title overlays
# made on the Mac (/workspace/v2/titles; ARCHVIZ_PYTHON=/bin/true keeps them: the Mac's fonts, not a Linux fallback).
set -euo pipefail
cd /workspace/openhouse-3d
HOUSE_FILM_DIR=/workspace/v2 ARCHVIZ_PYTHON=/bin/true /workspace/blender/blender -b --python-exit-code 1 --python run.py -- \
  --house bryce --film all --film-encode --film-out /workspace/v2/bryce_walkthrough_v2.mp4
ls -la /workspace/v2/bryce_walkthrough_v2.mp4
