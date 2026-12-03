# 11052 Bryce Way, San Diego CA

A reconstruction of a 2021 three-storey townhome (3 bed / 3.5 bath, 1,755 sq ft, 2-car garage) in Pacific Village,
Rancho Penasquitos, from its 39 listing photographs and listing facts only: no floor plan and no measurements.  The
unit is the second of a four-unit row; its neighbours are modelled as mirrored shells with closed interiors.  See
[REFERENCES.md](REFERENCES.md) for what is solved from the photos and what is inferred.

| File | Contents |
| --- | --- |
| `plan.py` | levels, unit bay, walls + openings (validated), rooms, the scissor stair, the row and site; `python -m houses.bryce.plan` |
| `draw_plan.py` | the three floor plans to `output/plan.png` (adjacency check) |
| `house.py` | palette, daylight / golden-hour sky, cameras |
| `exterior.py` | stucco walls, windows, garage and entry doors, balconies, trim, the four units, S-tile roofs |
| `site.py`, `landscape.py` | lane, apron, patios and gates, paseo walk, facing rows; planting, hedge, trees |
| `kit.py` | interior kit: wall skins, floors, ceilings, baseboards from the wall list, doors, shaker fronts, cans |
| `interior_l1.py`, `interior_l2.py`, `interior_l3.py`, `stairs.py` | the three floors and the stair |
| `shots.py` | the 72.5 s golden-hour take |
| `cams/p01.json` | the photo 01 joint camera / facade solve (`python tools/solve_scene.py houses/bryce/cams/p01.json`) |

```sh
python -m houses.bryce.plan
blender -b --python-exit-code 1 --python run.py -- --house bryce --cam p01,p04,p14 --samples 48 --scale 50
BRYCE_GOLDEN=1 blender -b --python-exit-code 1 --python run.py -- --house bryce --norender --save \
  --samples 28 --min-samples 12 --threshold 0.05 --light-floor 0.08
blender -b houses/bryce/output/bryce.blend --python-exit-code 1 --python tools/render_scene.py -- \
  prepare --house bryce --shot take --out houses/bryce/output/take.blend
python -m archviz.production --scene houses/bryce/output/take.blend --out houses/bryce/output/runs/take_v1 \
  --shot take --device METAL --chunk 48 --timeout 2400
HOUSE_FILM_DIR="$PWD/houses/bryce/output/runs/take_v1" blender -b --python-exit-code 1 --python run.py -- \
  --house bryce --film take --film-encode --film-out "$PWD/houses/bryce/output/bryce_walkthrough.mp4"
```

## Deliverables and housekeeping

The accepted films (`bryce_walkthrough.mp4`, `bryce_walkthrough_v2.mp4`), the web moodboard model (`room.glb`,
`room.json`), the moodboard snapshots and `plan.png` live in `output/final/` with `SHA256SUMS.txt`, and are published
as the `bryce-v2` release of github.com/prabhuasokan/openhouse-3d (private). Render frames, shot `.blend` files and the
cloud bundle were cleared on 2026-12-03; regenerate them with the build and `cloud/render_local.sh` (about 6.5 h on an
M2 Max for v2), and the moodboard model with `export_web.py` (see its docstring).
