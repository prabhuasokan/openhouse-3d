#!/bin/bash
# The v2 film on this Mac (v1 sample settings): freeze the golden-hour and dusk scenes, bake the ten shots, render
# them one after another (resumable per shot), link the frames + titles into one film folder, assemble the mp4.
#   python3 scripts/detach.py houses/bryce/output/runs/v2_local.log bash houses/bryce/cloud/render_local.sh
set -euo pipefail
cd "$(dirname "$0")/../../.."
export ARCHVIZ_PYTHON="$PWD/.venv/bin/python"
OUT=houses/bryce/output/v2_local
mkdir -p "$OUT/shots" "$OUT/film/frames"
Q=(--samples 28 --min-samples 12 --threshold 0.05 --light-floor 0.08 --device METAL)
[ -f "$OUT/golden.blend" ] || BRYCE_GOLDEN=1 HOUSE_BLEND="$PWD/$OUT/golden.blend" blender -b --python-exit-code 1 --python run.py -- --house bryce --norender --save "${Q[@]}"
[ -f "$OUT/dusk.blend" ] || BRYCE_DUSK=1 HOUSE_BLEND="$PWD/$OUT/dusk.blend" blender -b --python-exit-code 1 --python run.py -- --house bryce --norender --save "${Q[@]}"
SHOTS="aerial paseo kitchen living lane guest bed3 primary pbath dusk"
for s in $SHOTS; do
  src="$OUT/golden.blend"; [ "$s" = dusk ] && src="$OUT/dusk.blend"
  [ -f "$OUT/shots/$s.blend" ] || blender -b "$src" --python-exit-code 1 --python tools/render_scene.py -- prepare --house bryce --shot "$s" --out "$OUT/shots/$s.blend"
done
for s in $SHOTS; do
  echo "=== $s $(date +%H:%M)"
  .venv/bin/python -m archviz.production --scene "$OUT/shots/$s.blend" --out "$OUT/runs/$s" --shot "$s" --device METAL --chunk 48 --timeout 3600
  ln -sfn "$PWD/$OUT/runs/$s/frames/$s" "$OUT/film/frames/$s"
done
HOUSE_FILM_DIR="$PWD/$OUT/film" .venv/bin/python tools/film_tools.py --house bryce titles
HOUSE_FILM_DIR="$PWD/$OUT/film" blender -b --python-exit-code 1 --python run.py -- --house bryce --film all --film-encode \
  --film-out "$PWD/houses/bryce/output/bryce_walkthrough_v2.mp4"
echo "=== done $(date +%H:%M)"
