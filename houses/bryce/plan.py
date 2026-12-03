"""11052 Bryce Way, San Diego CA 92129 — THE PLAN (bpy-free): levels, footprint, walls, openings, rooms, stair.

A 2021 three-storey townhome (listing: 3 bed / 3 full + 1 half bath, 1,755 sq ft, 2-car garage), the second unit from
the left of a four-unit row in Pacific Village, Rancho Penasquitos.  No floor plan or measurements are available:
every number below is read from the 39 listing photographs against standard-size objects (16 ft garage door, 36 in
entry leaf, 6'8" interior doors, 36 in refrigerator, 30 in range) and checked against the listed area.  Numbers carry
their evidence in the comment; REFERENCES.md lists the open questions.

Coordinates (metres): X = left(-)/right(+) as seen from the garage lane, Y = lane(-)/paseo(+), Z up.
  X = 0      centre line of this unit's left (-X) party wall     X = W  centre line of the right party wall
  Y = 0      the lane face (garage door wall, kitchen wall)       Y = D  the paseo face (entry door wall)
  Z = 0      garage slab at the door = lane apron

MASSING (photos 01, 29, 30, 37, 39)
  one unit      W 6.7 x D 10.8, three storeys.  Width from photo 01: the 16 ft garage door is 0.73 of the unit bay;
                depth from the listed 1,755 sq ft over three floors less the 2-car garage (see REFERENCES.md)
  lane face     L1 garage (door off-centre toward +X), L2 kitchen window + a recessed covered balcony at the +X end,
                a tile pent roof across the top of L2 (units 1 and 2 in photo 01), L3 set back behind it
  paseo face    L1 bedroom twin window, entry door in a deep niche, a tall narrow foyer window; walled patio + gate;
                L2 living-room triple window; L3 primary-bedroom window pair

LEVELS (cams/p01.json: a joint solve of photo 01 on the 16 ft garage doors puts the L2 window heads at 6.15 +/- 0.15,
the kitchen sill at 4.62, the L3 heads at 9.47 +/- 0.23 and sills at 7.65; interior photos 02 / 08 give an L2 ceiling
2.8-2.9 m over the floor with the window heads ~0.25 below it)
  Z1  0.15  L1 finished floor (one step over the garage slab)     Z_C1 3.10
  Z2  3.50  L2 (kitchen / dining / living)                        Z_C2 6.40
  Z3  6.80  L3 (bedrooms)                                         Z_C3 9.55, wall plate 9.60

STAIR (photos 03, 05, 06): a stacked "scissor" stair in the +X strip.  The L1 -> L2 flight rises toward the lane and
arrives at L2 beside the laundry hall; the L2 -> L3 flight starts at the living room's paseo corner with three steps
along +X, turns on a corner landing and rises toward the lane over the lower flight (its sloped soffit shows in 03).
"""
import math

# ---------------------------------------------------------------- unit bay
W, D = 6.70, 10.80
PWT = 0.25                    # party wall (double stud + gypsum), centred on X = 0 and X = W
EWT = 0.20                    # exterior wall (2x6 + 7/8" stucco)
IWT = 0.12                    # interior partition
XI0, XI1 = PWT / 2, W - PWT / 2          # 0.125 .. 6.575 interior faces of the party walls
YI0, YI1 = EWT, D - EWT                  # 0.20 .. 10.60 interior faces of the lane / paseo walls

# ---------------------------------------------------------------- levels
Z_LANE = -0.03                # asphalt lane at the apron edge (the apron drains to it)
Z_GAR = 0.0                   # garage slab at the door
Z1, Z_C1 = 0.15, 3.10
Z2, Z_C2 = 3.50, 6.40
Z3, Z_C3 = 6.80, 9.55
Z_PLATE = 9.60                # top of the L3 walls; the roof bears here
Z_WALK = 0.0                  # paseo walk
Z_PATIO = 0.08                # entry patio (a step below Z1)

# ---------------------------------------------------------------- lane face details (photos 01, 29, 39)
Y_L3 = 1.00                   # L3 lane wall face, set back behind the pent roof over L2 (p01 solve 1.07 +/- 0.16)
BAL = (3.80, 6.45, 0.0, 1.25) # balcony x0, x1 (between stucco piers), y0 (rail line), y1 (door wall face)
Z_BAL = Z2 - 0.05             # balcony deck (a step down from the kitchen)
PENT_Z = 6.80                 # pent roof: eave line over L2 on the lane face (photo 01: ~0.7 over the window heads)
PENT_OUT = 0.45               # its projection in front of the lane face

# ---------------------------------------------------------------- stair (+X strip)
SX0, SX1 = 5.40, XI1          # flight width 1.175 between the well wall and the party wall
RISE1 = (Z2 - Z1) / 18        # 0.186: 18 risers L1 -> L2
RISE2 = (Z3 - Z2) / 17        # 0.194: 17 risers L2 -> L3
TREAD = 0.254
LF_TOP = 4.60                 # lower flight: arrives at L2 at y 4.60 (its top nosing), rises toward -Y
LF_BOT = LF_TOP + 17 * TREAD  # 8.918: first riser at L1, in the foyer
UF_X0 = 4.40                  # upper flight: first riser (x) at the living room's paseo corner, 3 steps along +X
UF_LAND = (UF_X0 + 3 * TREAD, SX1, 9.35, YI1)   # corner landing x0, x1, y0, y1
Z_LAND = Z2 + 4 * RISE2       # 4.276
UF_TOP = UF_LAND[2] - 12 * TREAD                # 6.302: last riser of the run toward -Y, arrives at L3

# ---------------------------------------------------------------- rooms: (x0, x1, y0, y1, z_floor, z_ceiling)
GAR_Y1 = 6.30                 # garage rear wall face (interior depth 6.1 m = 20 ft)
X_GRM = SX0 - IWT             # 5.28: great room's +X wall face (TV wall / hall wall)
ROOMS = {
    # L1
    'garage':   (XI0, XI1, YI0, GAR_Y1, Z_GAR, Z_C1),
    'bath1':    (2.20, 3.80, GAR_Y1 + IWT, 7.95, Z1, Z_C1),
    'closet1':  (XI0, 2.08, GAR_Y1 + IWT, 7.30, Z1, Z_C1),
    'bed1':     (XI0, 3.80, 8.07, YI1, Z1, Z_C1),
    'hall1':    (3.92, SX0 - IWT, GAR_Y1 + IWT, LF_BOT, Z1, Z_C1),
    'foyer':    (3.92, XI1, LF_BOT, YI1, Z1, Z_C1),
    # L2
    'kitchen':  (XI0, X_GRM, YI0, 4.40, Z2, Z_C2),
    'dining':   (XI0, X_GRM, 4.40, 6.90, Z2, Z_C2),
    'living':   (XI0, X_GRM, 6.90, YI1, Z2, Z_C2),
    'powder':   (SX0, XI1, BAL[3] + EWT, 2.55, Z2, Z_C2),
    'laundry':  (SX0, XI1, 2.67, 3.75, Z2, Z_C2),
    # L3
    'bed3':     (2.80, XI1, Y_L3 + EWT, 4.30, Z3, Z_C3),
    'bath3':    (XI0, 2.68, Y_L3 + EWT, 2.90, Z3, Z_C3),
    'closet3':  (XI0, 2.68, 3.02, 4.30, Z3, Z_C3),
    'bath_p':   (XI0, 3.40, 4.42, 6.30, Z3, Z_C3),
    'bed_p':    (XI0, 4.30, 6.42, YI1, Z3, Z_C3),
    'wic_a':    (4.42, SX1, 9.35, YI1, Z3, Z_C3),
    'wic_b':    (4.42, SX0 - IWT, 6.70, 9.23, Z3, Z_C3),
    'hall3':    (3.52, XI1, 4.42, UF_TOP, Z3, Z_C3),
}

# ---------------------------------------------------------------- walls
def W_(along, a0, a1, b0, b1, z0, z1, kind, out=0, name=''):
    """out = which side is the exterior face (-1: toward -Y/-X, +1: toward +Y/+X, 0: interior partition)."""
    return dict(along=along, a0=a0, a1=a1, b0=b0, b1=b1, z0=z0, z1=z1, kind=kind, out=out, name=name)


WALLS = [
    # ---- lane face (Y = 0): L1 garage wall + L2 kitchen wall; the balcony opens between piers
    W_('X', XI0 - PWT / 2, W, 0.0, EWT, Z_GAR - 0.30, Z2, 'stucco', -1, 'lane_l1'),
    W_('X', XI0 - PWT / 2, BAL[0], 0.0, EWT, Z2, PENT_Z, 'stucco', -1, 'lane_l2'),
    W_('X', BAL[1], W, 0.0, EWT, Z2, PENT_Z, 'stucco', -1, 'lane_l2_pier'),
    W_('X', BAL[0], W, BAL[3], BAL[3] + EWT, Z2 - 0.05, Z_C2 + 0.30, 'stucco', -1, 'bal_back'),
    W_('Y', EWT, BAL[3] + EWT, BAL[0] - IWT, BAL[0], Z2, Z_C2, 'stucco', 1, 'bal_return'),
    W_('X', XI0 - PWT / 2, W, Y_L3, Y_L3 + EWT, Z3 - 0.30, Z_PLATE, 'stucco', -1, 'lane_l3'),
    # ---- paseo face (Y = D); L1 is thick for the deep niches of photo 30
    W_('X', XI0 - PWT / 2, W, D - 0.35, D, Z_WALK - 0.30, Z2, 'stucco', 1, 'paseo_l1'),
    W_('X', XI0 - PWT / 2, W, D - EWT, D, Z2, Z_PLATE, 'stucco', 1, 'paseo_up'),
    # ---- interior partitions (L1)
    W_('X', XI0, SX0 - IWT, GAR_Y1, GAR_Y1 + IWT, Z_GAR, Z_C1, 'int', 0, 'garage_rear'),
    W_('X', SX0, XI1, 5.00, 5.12, Z_GAR, Z_C1, 'int', 0, 'stair_notch'),           # closes the garage under the flight
    W_('Y', GAR_Y1 + IWT, YI1 - 0.15, 3.80, 3.92, Z1, Z_C1, 'int', 0, 'bed1_foyer'),
    W_('X', XI0, 3.80, 7.95, 8.07, Z1, Z_C1, 'int', 0, 'bed1_back'),
    W_('Y', GAR_Y1 + IWT, 7.95, 2.08, 2.20, Z1, Z_C1, 'int', 0, 'bath1_closet'),
    W_('Y', 5.00, GAR_Y1 + IWT, SX0 - IWT, SX0, Z_GAR, Z_C1, 'int', 0, 'garage_stair'),   # the garage's stair notch
    # ---- interior partitions (L2)
    W_('Y', BAL[3] + EWT, 3.87, SX0 - IWT, SX0, Z2, Z_C2, 'int', 0, 'hall_wall'),
    W_('X', SX0, XI1, 3.75, 3.87, Z2, Z_C2, 'int', 0, 'laundry_back'),
    W_('X', SX0, XI1, 2.55, 2.67, Z2, Z_C2, 'int', 0, 'powder_laundry'),
    W_('Y', 5.10, UF_LAND[2], SX0 - IWT, SX0, Z2, Z_C2, 'int', 0, 'tv_wall'),
    W_('X', SX0 - IWT - 0.30, SX0, 4.60, 5.10, Z2, Z_C2, 'int', 0, 'tv_pier'),
    # ---- interior partitions (L3)
    W_('X', XI0, XI1, 4.30, 4.42, Z3, Z_C3, 'int', 0, 'bed3_back'),
    W_('Y', Y_L3 + EWT, 4.30, 2.68, 2.80, Z3, Z_C3, 'int', 0, 'bath3_side'),
    W_('X', XI0, 2.68, 2.90, 3.02, Z3, Z_C3, 'int', 0, 'bath3_back'),
    W_('X', XI0, 4.42, 6.30, 6.42, Z3, Z_C3, 'int', 0, 'bath_p_back'),
    W_('Y', 4.42, 6.30, 3.40, 3.52, Z3, Z_C3, 'int', 0, 'bath_p_side'),
    W_('Y', 6.42, YI1, 4.30, 4.42, Z3, Z_C3, 'int', 0, 'bed_p_side'),
    W_('Y', UF_TOP, UF_LAND[2], SX0 - IWT, SX0, Z3, Z_C3, 'int', 0, 'well3'),
    W_('X', 4.42, XI1, 9.23, 9.35, Z3, Z_C3, 'int', 0, 'wic_split'),
]

# ---------------------------------------------------------------- openings
def O(name, along, a0, a1, b, z0, z1, kind, **kw):
    d = dict(name=name, along=along, a0=a0, a1=a1, b=b, z0=z0, z1=z1, kind=kind)
    d.update(kw)
    return d


DH = 2.03                     # 6'8" interior doors
OPENINGS = [
    # lane, L1 / L2 / L3: positions and heights from the photo 01 solve (cams/p01.json: g0, w20, t20, s20, z2h, z3h ...)
    O('garage_door', 'X', 0.87, 5.75, 0.1, Z_GAR, Z_GAR + 2.44, 'garage_door'),
    O('kitchen_win', 'X', 1.06, 2.21, 0.1, 4.62, 6.15, 'window', grid=(2, 3)),
    O('bal_door', 'X', 4.10, 5.01, BAL[3] + 0.1, Z2, Z2 + DH, 'glass_door'),
    O('bath3_win', 'X', 1.31, 2.01, Y_L3 + 0.1, 8.01, 9.47, 'window', grid=(2, 3)),
    O('bed3_win', 'X', 3.81, 5.62, Y_L3 + 0.1, 7.65, 9.47, 'window', units=2, grid=(2, 3)),
    # paseo, L1 (photo 30: a tall narrow foyer window, the 8 ft entry door in a niche, the bedroom twin window)
    O('foyer_win', 'X', 5.72, 6.30, D - 0.1, Z1 + 0.30, Z1 + 2.44, 'window', grid=(2, 4), lower_grid=True),
    O('entry', 'X', 4.05, 4.96, D - 0.1, Z1, Z1 + 2.44, 'entry'),
    O('bed1_win', 'X', 1.05, 3.20, D - 0.1, Z1 + 0.80, Z1 + 2.20, 'window', units=2, grid=(2, 2), lower_grid=False),
    # paseo, L2 / L3 (photos 03, 05, 07: the living room's triple window; 13, 15: the primary bedroom's pair)
    O('living_win', 'X', 1.45, 3.85, D - 0.1, Z2 + 0.90, 6.15, 'window', units=3, grid=(2, 2), lower_grid=False),
    O('bed_p_win', 'X', 1.30, 3.05, D - 0.1, Z3 + 0.75, 9.47, 'window', units=2, grid=(2, 2), lower_grid=False),
    # interior doors (holes only; the interior modules build the frames and leaves)
    O('garage_entry', 'X', 4.15, 5.00, GAR_Y1 + IWT / 2, Z1, Z1 + DH, 'door_int'),
    O('bed1_door', 'Y', 8.50, 9.32, 3.86, Z1, Z1 + DH, 'door_int'),
    O('bath1_door', 'X', 2.95, 3.70, 8.01, Z1, Z1 + DH, 'door_int'),
    O('closet1_door', 'X', 0.95, 1.75, 8.01, Z1, Z1 + DH, 'door_int'),
    O('powder_door', 'Y', 1.66, 2.36, SX0 - IWT / 2, Z2, Z2 + DH, 'door_int'),     # photo 10: two doors side by side
    O('laundry_door', 'Y', 2.86, 3.62, SX0 - IWT / 2, Z2, Z2 + DH, 'door_int'),    # in the kitchen's +X wall
    O('bed3_door', 'X', 3.70, 4.48, 4.36, Z3, Z3 + DH, 'door_int'),
    O('closet3_door', 'Y', 3.15, 4.15, 2.74, Z3, Z3 + DH, 'door_int'),          # sliding pair (photo 17)
    O('bath3_door', 'Y', 1.60, 2.35, 2.74, Z3, Z3 + DH, 'door_int'),
    O('bath_p_open', 'X', 2.40, 3.20, 6.36, Z3, Z3 + DH, 'door_int'),
    O('bed_p_door', 'X', 3.53, 4.28, 6.36, Z3, Z3 + DH, 'door_int'),
    O('wic_a_door', 'Y', 9.55, 10.30, 4.36, Z3, Z3 + DH, 'door_int'),
    O('wic_b_open', 'Y', 7.40, 8.20, 4.36, Z3, Z3 + DH, 'door_int'),
]


def holes_for(wall, tol=1e-4):
    from archviz.plan import holes_for as holes
    return holes(wall, OPENINGS, tol)


def check():
    from archviz.plan import validate
    validate(WALLS, OPENINGS)
    return True


# ---------------------------------------------------------------- the building row (photo 01) and the site
# Units left to right from the lane: 1 (mirror of this plan), 2 = this unit, 3 (mirror), 4 (the end unit: a front
# gable toward the lane, projecting 0.6 m).  Each entry: (x0, mirrored, lane_y0, kind).
UNITS = [
    (-W, True, 0.0, 'mid'),
    (0.0, False, 0.0, 'this'),
    (W, True, 0.0, 'mid'),
    (2 * W, False, -0.65, 'end'),            # p01 solve: projects 0.65 +/- 0.19
]
U4_W = 8.30                                   # the end unit is wider (p01: gable apex at 2W + 4.16 +/- 0.16)
L3_SETBACK = {0: Y_L3, 1: Y_L3, 2: 0.0}       # unit index -> L3 lane face (photo 01: unit 3's L3 is flush, no pent roof)
ROW_X0, ROW_X1 = UNITS[0][0], UNITS[-1][0] + U4_W
LANE = (-7.6, -0.9)            # asphalt lane y range (7.3 m motor court between the rows; photo 29 looks across it)
APRON = (-0.9, 0.0)            # concrete apron strip in front of the garages (photo 01)
PATIO = (D, D + 2.0)           # walled entry patio y range (photo 30)
PATIO_WALL_H = 1.05
WALK = (D + 2.3, D + 3.8)      # the paseo walk (photo 37)
HEDGE_Y = D + 5.2              # hedge / planting on the far side of the walk (photo 37)
ROW_ACROSS_LANE_Y = LANE[0] - 0.9   # the facing row's garage faces (photo 29)


if __name__ == "__main__":
    check()
    area = lambda r: (r[1] - r[0]) * (r[3] - r[2])
    l1 = sum(area(ROOMS[k]) for k in ('bath1', 'closet1', 'bed1', 'foyer', 'hall1'))
    l2 = sum(area(ROOMS[k]) for k in ('kitchen', 'dining', 'living', 'powder', 'laundry'))
    l3 = sum(area(ROOMS[k]) for k in ('bed3', 'bath3', 'closet3', 'bath_p', 'bed_p', 'wic_a', 'wic_b', 'hall3'))
    print(f"plan ok: {len(WALLS)} walls, {len(OPENINGS)} openings")
    print(f"net room areas  L1 {l1:.1f}  L2 {l2:.1f}  L3 {l3:.1f}  total {l1 + l2 + l3:.1f} m2 = {(l1 + l2 + l3) * 10.764:.0f} sq ft")
    gross = W * (D - GAR_Y1) + W * D - (BAL[1] - BAL[0]) * BAL[3] + W * (D - Y_L3)
    print(f"gross (party-wall centres, exterior faces) {gross:.1f} m2 = {gross * 10.764:.0f} sq ft (listing 1,755)")
