# Reference evidence for 11052 Bryce Way, San Diego CA 92129

Source listing: <https://www.redfin.com/CA/San-Diego/11052-Bryce-Way-92129/home/172050775>
(SDMLS #260018269; listed by Memon Realty, sold 2026-09-10). The 39 listing photographs are numbered here in
Redfin's gallery order. They were studied in a browser only: no photo files are stored in this repository, so
`photos/` is empty and the photo/render gallery is not built. Pixel readings in `cams/` were taken at the photos'
published size (photo 01: 1280 x 853; the others 1080 x 771). The listing's "unbranded virtual tour" is a Property
Panorama slideshow, not a 3D scan or a floor plan. No measurement or floor plan exists for this model.

## Listing facts used as constraints

| Fact | Value | Used for |
| --- | --- | --- |
| Type | Townhome, 3 stories, entry level 1, community Pacific Village (Rancho Peñasquitos) | three-level stack inside a row building |
| Beds / baths | 3 bed, 3 full + 1 half; every bedroom has its own full bath | room program |
| Area | 1,755 sq ft (163 m²) living, plus attached 2-car garage | plausibility check of the footprint (~54 m² per level if split evenly) |
| Year | 2021 | builder-grade details |
| Program (listing remarks) | ground-floor ensuite; 2nd level kitchen / dining / living opening to a private balcony; top-floor primary suite with dual walk-in closets | level assignment of rooms |
| Finishes (listing remarks) | quartz counters, stainless appliances, luxury vinyl plank, epoxy garage floor, tankless water heater, solar | materials |
| Construction | stucco walls, concrete tile roof | exterior materials |
| Same plan? | 11039 and 11047 Bryce Way are also 3 bd / 4 ba / 1,754 sq ft (public record) | a builder plan brochure for this floor plan would supply dimensions |

## Which unit

The address plaque "11052" and the coach lamp in photo 39 sit at the left of a garage whose balcony is at its right;
photo 01 shows the same plaque / lamp / garage / balcony as the **second unit from the left** of a four-unit row.
Units 1 and 3 mirror this plan (balconies meet at the unit 2 | 3 line, photo 39); unit 4 is a wider end unit with a
lane-facing gable.

## Coordinate and scale anchors

- Coordinates: metres; X left/right seen from the garage lane, Y lane -> paseo, Z up; X = 0 the unit's left
  party-wall centre, Y = 0 the lane face, Z = 0 the garage slab.
- Measured dimensions: none.
- Scale: the 16 ft (4.88 m) garage doors of photo 01.  `cams/p01.json` solves photo 01's camera jointly with 24 plan
  unknowns from 57 hand-read points (rms 5.8 px; most of the residual is my reading of sloped window edges as level):
  unit width 6.70 +/- 0.12, garage door x 0.87, door height 2.44 (prior), L2 window heads 6.15 +/- 0.15, kitchen
  sill 4.62, L3 heads 9.47 +/- 0.23, L3 sills 7.65, unit 2's L3 set back 1.07 +/- 0.16 behind its pent roof, unit 4
  projects 0.65 and is 8.3 wide.  `cams/p01_garages.json` shows why the garage corners alone are not enough (coplanar
  points: distance / lens / lens shift trade off); `tools/solve_scene.py` gained `fix_cam` for this.
- Depth 10.8 m: from the listed 1,755 sq ft over three floors less the garage (plan.py prints 1,775 sq ft gross).
- Interior heights: the 6'8" doors in photos 02 / 08 give an L2 ceiling 2.8-2.9 m; the window heads sit ~0.25 below.

## Photo inventory

Room and level assignments follow the listing remarks; "inferred" means the photo itself does not show the level.

| ID | Room/view | Level | Use | Notes |
| --- | --- | --- | --- | --- |
| 01 | Building exterior at twilight, garage lane | site | hero / massing | three-storey row of units, four garage doors, balconies, tile roofs |
| 02 | Dining toward kitchen | 2 | interior | round table, pendant; entry to balcony door at left |
| 03 | Dining + living toward front windows | 2 | interior | long great room, TV wall, stair at right |
| 04 | Living toward kitchen / dining | 2 | interior | full length of the great room |
| 05 | Living, front windows | 2 | interior | triple window, stair opening at right |
| 06 | TV wall toward dining / kitchen | 2 | interior | |
| 07 | Living, window wall | 2 | interior | |
| 08 | Kitchen island, balcony door | 2 | interior | glazed door to the balcony (29) |
| 09 | Kitchen island toward living | 2 | interior | fridge, pendants, length of the room |
| 10 | Kitchen, sink window | 2 | interior | |
| 11 | Kitchen, range wall and pantry door | 2 | interior | |
| 12 | Kitchen toward living | 2 | interior | |
| 13 | Primary bedroom, accent wall | 3 (inferred) | interior | ceiling fan, window pair |
| 14 | Primary bedroom toward bath / closet doors | 3 (inferred) | interior | |
| 15 | Primary bedroom, TV wall + closet | 3 (inferred) | interior | |
| 16 | Primary bath | 3 (inferred) | interior | double vanity, glass shower |
| 17 | Bedroom 3, door wall | 3 (inferred) | interior | bath door (the curtain of 21), sliding closet |
| 18 | Bedroom 3, yellow accent wall | 3 (inferred) | interior | wainscot, window pair |
| 19 | Bedroom 3, empty view | 3 (inferred) | interior | |
| 20 | Powder room | 2 | interior | pedestal sink, the half bath; its door is beside the laundry's (photo 10) |
| 21 | Bedroom 3 bath | 3 (inferred) | interior | tub/shower |
| 22 | Ground-floor ensuite bedroom | 1 | interior | LVP floor, bath door at left |
| 23 | Ground-floor ensuite, window | 1 | interior | |
| 24 | Ground-floor ensuite bath | 1 (inferred) | interior | |
| 25 | Laundry closet beside the powder room | 2 | interior | washer visible from the kitchen in photo 10 |
| 26 | Laundry | 2 | interior | a small window in it is not modelled (see below) |
| 27 | Community pool | off site | context only | not the unit |
| 28 | Community playground | off site | context only | not the unit |
| 29 | Balcony looking across the lane | 2 | exterior | metal rail, opposite building |
| 30 | Front entry and gated patio | 1 | exterior | address plaque, stucco patio wall |
| 31–36 | Drone aerials (34, 36 pin the unit) | site | site plan | SR-56 corridor, surrounding rows, hills |
| 37 | Entry paseo | site | exterior | pedestrian walk between rows |
| 38 | End of building, stone accent | site | exterior | end elevation, possibly not this unit's end |
| 39 | Garage and balcony | 1–2 | exterior | address number by the garage |

## Interpretations (inferred, with the evidence)

- **Stair**: a stacked "scissor" stair in the +X strip.  Photo 06 shows the lower flight's skirt board falling toward
  the living room (it rises toward the lane); photo 05 shows the upper flight starting at the living room's paseo
  corner with a rail on the paseo wall; photo 03 shows the upper run's sloped soffit above the down opening.  The
  L1 foyer end of the lower flight, the corner landing and the riser counts (18 / 17) are inferred.
- **Kitchen**: L-shaped, sink under the lane window, range / microwave / side-by-side refrigerator on the -X party
  wall, a pantry closet beside the refrigerator, an island seating three on its +X side (photos 02, 08-12).
- **L1**: the garage takes the lane half; the ensuite (22-24) is on the paseo side at -X with its twin window
  (photo 30); foyer + hall at +X.  The bath / closet arrangement behind the bedroom is inferred from photo 22.
- **L3**: primary suite on the paseo side (13-16: bed against the -X party wall, windows on the paseo wall, closets
  on the +X side); bedroom 3 on the lane side (18: window toward the facing row; yellow wall on the +X wall) with its
  bath at the lane -X corner (photo 01's small L3 window).  Room sizes are inferred.
- **Orientation**: the lane face looks south-east (photo 01's afterglow is to the left, south-west); the paseo face is
  sunlit in the afternoon (photo 30).  Not checked against a map.

## Unresolved architecture

- Exact room sizes on L1 and L3 (no photo shows a whole room wall to wall); the L1 hall and the stair foot.
- The laundry's small window (photo 26): it implies an exterior wall the plan does not give the laundry.
- Unit 1's L3 lane face (photo 01 shows a small front gable) is simplified to unit 2's setback.
- The facing rows, the paseo trees and the hedge are placed by eye, not solved.

## Staging choices

The listing photos are virtually staged; the model reproduces that staging approximately: the L sectional, glass
coffee table, round dining table with six cognac chairs, island stools, glass-globe pendants, round mirror and brass
console, fluted blue media console and TV, tripod floor lamps, sheers with string lights, roman shades, the fiddle-leaf
fig, the primary bed / nightstands / fan, bedroom 3's bed and the L1 daybed.  Wall art, rugs, the patio furniture and
most accessories are omitted.  The film is lit at golden hour (a staging choice, not a photograph).
