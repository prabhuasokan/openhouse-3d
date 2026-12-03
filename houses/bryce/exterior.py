"""Exterior of the four-unit row: stucco walls with openings, floor slabs, vinyl windows, the garage doors, the entry
doors, the balconies with their metal rails, foam trim (garage head bands, balcony ledges with corbels, sills), the
concrete S-tile roofs (main hip roof over units 1-3, the pent roof over L2 on the lane, unit 4's gable), coach lamps
and address plaques.

This unit (unit 2) is built from plan.WALLS / OPENINGS with interior window returns; its neighbours reuse the same
opening layout (mirrored for units 1 and 3, photo 01) with closed interiors: a dim room card behind each window.
Positions: plan.py; evidence: REFERENCES.md (photos 01, 29, 30, 37, 38, 39)."""
import math
from .plan import *
from archviz.mesh import MB
from archviz.lights import add_light
from archviz.cladding import Face, holed_wall
from archviz import fenestration as fen
from archviz import roofing as rf

PITCH = 4 / 12                # main roof (typical concrete-tile pitch; photo 01's low eaves)
PITCH_G = 6 / 12              # unit 4's lane-facing gable (photo 01: steeper than the main roof)
OVH = 0.45                    # eave overhang
Z_HEEL = Z_PLATE + 0.12       # roof surface above the wall line
X_LEFT = -W - 0.10            # the row's left end wall face (unit 1)
U4 = UNITS[3][0]              # unit 4's left party-wall line
U4_Y0 = UNITS[3][2]           # its lane face (projects 0.6 m)
X_RIGHT = U4 + U4_W          # the row's right end wall face
Y_RIDGE = (Y_L3 + D) / 2      # units 1-2 (L3 set back)
Z_RIDGE = Z_HEEL + (Y_RIDGE - Y_L3) * PITCH
Y_RIDGE3 = D / 2              # unit 3 (L3 flush with the lane face)
Z_RIDGE3 = Z_HEEL + Y_RIDGE3 * PITCH
X_G = (U4 + X_RIGHT) / 2      # unit 4 gable ridge line
Z_GRIDGE = Z_HEEL + (X_G - U4) * PITCH_G

WIN_MATS = ('win_frame', 'glass', 'win_frame', 'drywall', 'win_frame')


def _mx(x0, mirror):
    """Unit-local x -> world x (mirrored units reflect about their own centre line)."""
    return (lambda a: x0 + W - a) if mirror else (lambda a: x0 + a)


def _span(f, a0, a1):
    b0, b1 = f(a0), f(a1)
    return (min(b0, b1), max(b0, b1))


# ================================================================ this unit: walls, slabs
def shell(M):
    st = MB()                 # stucco walls (slot 0) + interior partitions / party walls in drywall (slot 1)
    for w in WALLS:
        holes = holes_for(w)
        holed_wall(st, w['along'], w['a0'], w['a1'], w['b0'], w['b1'], w['z0'], w['z1'], holes=holes,
                   mi=0 if w['kind'] == 'stucco' else 1)
    # party walls (both sides of this unit, full height; the neighbours' halves are part of their blocks)
    for xc in (0.0, W):
        st.box(xc - PWT / 2, xc + PWT / 2, EWT + 0.002, D - EWT - 0.002, Z_GAR - 0.3, Z_PLATE - 0.002, 1)
    st.build("Shell", [M['stucco'], M['drywall']])
    # floor / roof structure: L2 and L3 slabs (with the stair wells), the L3 ceiling / attic floor
    sl = MB()
    well2 = [(SX0, SX1, LF_TOP, UF_LAND[2])]
    sl.plate(XI0, XI1, YI0, YI1, Z_C1, Z2 - 0.02, holes=well2, mi=0)
    sl.plate(XI0, XI1, EWT + 0.002, Y_L3, Z_C2, Z3 - 0.02, mi=0)                          # over the balcony
    sl.plate(XI0, XI1, Y_L3, YI1, Z_C2, Z3 - 0.02, holes=[(SX0, SX1, UF_TOP, UF_LAND[2])], mi=0)
    sl.plate(XI0, XI1, Y_L3 + EWT, YI1, Z_C3, Z_C3 + 0.25, mi=0)
    sl.build("Slabs", [M['structure']])


# ================================================================ openings: windows, doors (this unit)
def openings(M):
    win = MB()
    gd = MB()
    for o in OPENINGS:
        if o['kind'] == 'window':
            wall = next(w for w in WALLS if w['kind'] == 'stucco' and w['along'] == o['along']
                        and w['b0'] - 1e-4 <= o['b'] <= w['b1'] + 1e-4 and w['z0'] <= o['z0'] and w['z1'] >= o['z1']
                        and w['a0'] <= o['a0'] and w['a1'] >= o['a1'])
            out = wall['out']
            f = Face('X', wall['b0'] if out < 0 else wall['b1'], out)
            depth = wall['b1'] - wall['b0']
            recess = 0.22 if wall['name'] == 'paseo_l1' else 0.05        # the paseo L1 niches (photo 30)
            fen.single_hung(f, win, o['a0'], o['a1'], o['z0'], o['z1'], depth, grid=o.get('grid', (2, 2)),
                            lower_grid=o.get('lower_grid', False), units=o.get('units', 1), recess=recess,
                            casing_w=0.0, stool=True, frame=0.05, sash=0.045)
        elif o['kind'] == 'garage_door':
            f = Face('X', 0.0, -1)
            fen.garage_door(f, gd, o['a0'], o['a1'], o['z0'], o['z1'], d=-0.08, sections=4, cols=4, style='bevel',
                            margin=0.08, panel_gap=0.09, rail=0.09)
    win.build("Windows", [M[k] for k in WIN_MATS])
    gd.build("Garage_Door", [M['garage_door']])
    # the balcony door: a full-lite door in the balcony's back wall (photos 08, 10, 29)
    bd = MB()
    o = next(o for o in OPENINGS if o['name'] == 'bal_door')
    f = Face('X', BAL[3], -1)
    fen.single_hung(f, bd, o['a0'], o['a1'], o['z0'], o['z1'], EWT, grid=None, fixed=True, recess=0.05, casing_w=0.066,
                    stool=False, frame=0.06, sash=0.08)
    fen.lever(f, bd, o['a1'] - 0.08, o['z0'] + 0.95, -0.02, side=1, mi=5)
    bd.build("Balcony_Door", [M['win_frame'], M['glass'], M['win_frame'], M['drywall'], M['win_frame'], M['satin_nickel']])
    # the entry door: a plank-style painted leaf in the niche (photo 30), its own object for the film
    ed = MB()
    o = next(o for o in OPENINGS if o['name'] == 'entry')
    y0 = D - 0.25
    ed.box(o['a0'] + 0.03, o['a1'] - 0.03, y0, y0 + 0.045, o['z0'], o['z1'] - 0.03, 0)
    n = 6
    for i in range(1, n):                                     # V-grooves between the vertical planks
        x = o['a0'] + 0.03 + (o['a1'] - o['a0'] - 0.06) * i / n
        ed.box(x - 0.004, x + 0.004, y0 + 0.043, y0 + 0.047, o['z0'] + 0.02, o['z1'] - 0.05, 1)
    ed.box(o['a0'] + 0.07, o['a1'] - 0.07, y0 + 0.045, y0 + 0.06, o['z1'] - 0.34, o['z1'] - 0.30, 0)   # top rail
    # the lever + deadbolt belong to the leaf (the film swings Entry_Door open; they must move with it)
    fen.lever(Face('X', y0 + 0.045, 1), ed, o['a1'] - 0.10, o['z0'] + 0.95, 0.0, side=1, mi=2)     # latch at +X (photo 30)
    ed.box(o['a1'] - 0.115, o['a1'] - 0.085, y0 + 0.045, y0 + 0.075, o['z0'] + 1.12, o['z0'] + 1.18, 2)   # deadbolt
    fen.lever(Face('X', y0, -1), ed, o['a1'] - 0.10, o['z0'] + 0.95, 0.0, side=1, mi=2)            # inside lever
    ed.build("Entry_Door", [M['entry_door'], M['entry_groove'], M['black_metal']])
    hw = MB()
    # door jamb + threshold in the niche
    hw.box(o['a0'], o['a0'] + 0.03, y0 - 0.1, y0 + 0.05, o['z0'], o['z1'], 1)
    hw.box(o['a1'] - 0.03, o['a1'], y0 - 0.1, y0 + 0.05, o['z0'], o['z1'], 1)
    hw.box(o['a0'], o['a1'], y0 - 0.1, y0 + 0.05, o['z1'] - 0.03, o['z1'], 1)
    hw.box(o['a0'], o['a1'], y0 - 0.12, D + 0.02, o['z0'] - 0.02, o['z0'] + 0.01, 2)
    hw.build("Entry_Hardware", [M['black_metal'], M['win_frame'], M['concrete']])


# ================================================================ balcony: deck, soffit, rail, ledge (photos 29, 39)
def balcony(M, x0=0.0, mirror=False, name='U2'):
    f = _mx(x0, mirror)
    xa, xb = _span(f, BAL[0], BAL[1])
    b = MB()
    b.box(xa, xb, BAL[2], BAL[3], Z_BAL - 0.25, Z_BAL, 0)                       # deck (over the garage)
    b.box(xa, xb, BAL[2], BAL[3], Z_C2 - 0.01, Z_C2 + 0.20, 1)                   # soffit (L3 floor edge)
    b.box(xa - 0.12, xb + 0.12, -0.14, 0.0, Z_BAL - 0.22, Z_BAL - 0.02, 1)       # stucco ledge at the deck edge
    for xc in (xa + 0.18, xb - 0.18):                                            # corbels under the ledge
        b.box(xc - 0.09, xc + 0.09, -0.12, 0.0, Z_BAL - 0.42, Z_BAL - 0.22, 1)
    b.build(f"Balcony_{name}", [M['concrete_deck'], M['stucco']])
    r = MB()                                                                      # black metal rail: posts, rails, pickets
    ya, yb, h = 0.03, 0.06, 1.07
    r.box(xa + 0.02, xb - 0.02, ya, yb, Z_BAL + h - 0.04, Z_BAL + h, 0)
    r.box(xa + 0.02, xb - 0.02, ya + 0.005, yb - 0.005, Z_BAL + 0.08, Z_BAL + 0.11, 0)
    for xp in (xa + 0.02, xb - 0.06):
        r.box(xp, xp + 0.04, ya - 0.005, yb + 0.005, Z_BAL, Z_BAL + h, 0)
    n = int((xb - xa - 0.12) / 0.11)
    for i in range(1, n):
        xp = xa + 0.06 + (xb - xa - 0.12) * i / n
        r.box(xp - 0.008, xp + 0.008, ya + 0.007, yb - 0.007, Z_BAL + 0.11, Z_BAL + h - 0.04, 0)
    r.build(f"Balcony_Rail_{name}", [M['rail']])
    add_light(f"L_Bal_{name}", 'POINT', ((xa + xb) / 2, 0.6, Z_C2 - 0.12), 3.0, size=0.08)


# ================================================================ trim bands and fixtures on a unit's faces
def trim(M, x0=0.0, mirror=False, name='U2', ylane=0.0, yl3=Y_L3):
    f = _mx(x0, mirror)
    t = MB()
    ga, gb = _span(f, 0.95, 5.83)
    t.box(ga - 0.18, gb + 0.18, ylane - 0.07, ylane, 2.62, 2.80, 0)              # garage head band (photos 01, 39)
    for o in OPENINGS:                                                           # foam sills under every exterior window
        if o['kind'] != 'window':
            continue
        a, b_ = _span(f, o['a0'], o['a1'])
        if o['b'] < D / 2:
            y = (yl3 if o['z0'] > Z3 else 0.0) + (ylane if o['z0'] < Z3 else 0.0)
            t.box(a - 0.05, b_ + 0.05, y - 0.06, y, o['z0'] - 0.08, o['z0'] - 0.01, 0)
        else:
            t.box(a - 0.05, b_ + 0.05, D, D + 0.06, o['z0'] - 0.08, o['z0'] - 0.01, 0)
    ua, ub = _span(f, 0.0, W)
    t.box(ua, ub, D, D + 0.08, Z2 - 0.28, Z2 - 0.10, 0)                          # paseo belly band over L1
    t.build(f"Trim_{name}", [M['stucco_trim']])
    # coach lamps + address plaques (photos 01, 30, 39)
    fx = MB()
    for (a, y, out, z) in ((0.55, ylane, -1, 1.95), (5.30, D, 1, Z1 + 1.95)):
        xl = f(a)
        yl = y + out * 0.10
        fx.box(xl - 0.06, xl + 0.06, min(y, yl), max(y, yl), z - 0.20, z + 0.12, 0)            # backplate / arm
        fx.box(xl - 0.09, xl + 0.09, yl - 0.09, yl + 0.09, z - 0.30, z + 0.05, 1)              # lantern glass
        fx.box(xl - 0.11, xl + 0.11, yl - 0.11, yl + 0.11, z + 0.05, z + 0.10, 0)              # cap
        add_light(f"L_Coach_{name}_{'lane' if out < 0 else 'paseo'}", 'POINT', (xl, yl + out * 0.02, z - 0.12), 6.0,
                  color=(1.0, 0.78, 0.52), size=0.05)
    for (a, y, out, z) in ((0.80, ylane, -1, 1.55), (5.30, D, 1, Z1 + 1.45)):
        xl = f(a)
        fx.box(xl - 0.20, xl + 0.20, y, y + out * 0.02, z - 0.06, z + 0.06, 0)
    fx.build(f"Fixtures_{name}", [M['black_metal'], M['lamp_glass']])


# ================================================================ neighbours: stucco blocks with windows onto a dim room
def neighbour(M, x0, mirror, name, yl3=Y_L3):
    f = _mx(x0, mirror)
    st = MB()
    xa, xb = x0, x0 + W
    if abs(x0 - UNITS[0][0]) < 1e-6:
        xa = X_LEFT + EWT                          # the row's left end wall owns the corner

    def hole_list(y_tag):
        hs = []
        for o in OPENINGS:
            if o['kind'] not in ('window', 'garage_door', 'entry') or (o['b'] < D / 2) != (y_tag == 'lane'):
                continue
            a, b_ = _span(f, o['a0'], o['a1'])
            hs.append((a, b_, o['z0'], o['z1']))
        return hs
    lane = hole_list('lane')
    l12 = [h for h in lane if h[2] < Z3]
    l3 = [h for h in lane if h[2] >= Z3]
    ba, bb = _span(f, BAL[0], BAL[1])
    holed_wall(st, 'X', xa, xb, 0.0, EWT, Z_GAR - 0.3, Z2, holes=[h for h in l12 if h[2] < Z2], mi=0)
    holed_wall(st, 'X', xa, xb, 0.0, EWT, Z2, PENT_Z, holes=[h for h in l12 if h[2] >= Z2] + [(ba, bb, Z2, PENT_Z)], mi=0)
    st.box(ba, bb, BAL[3], BAL[3] + EWT, Z2 - 0.05, Z_C2 + 0.3, 0)
    holed_wall(st, 'X', xa, xb, yl3, yl3 + EWT, Z3 - 0.3 if yl3 > 0 else PENT_Z, Z_PLATE, holes=l3, mi=0)
    if yl3 < Y_L3 - 1e-3:                          # flush L3 (unit 3): its return above unit 2's pent roof
        st.box(xa + 0.001, xa + 0.12, 0.0, Y_L3, PENT_Z, Z_PLATE, 0)
    holed_wall(st, 'X', xa, xb, D - 0.35, D, Z_WALK - 0.3, Z2, holes=[h for h in hole_list('paseo') if h[2] < Z2], mi=0)
    holed_wall(st, 'X', xa, xb, D - EWT, D, Z2, Z_PLATE, holes=[h for h in hole_list('paseo') if h[2] >= Z2], mi=0)
    st.box(xa + 0.1, xb - 0.1, EWT, D - 0.35, Z_GAR, Z3, 1)                       # the closed interior block
    st.box(xa + 0.1, xb - 0.1, yl3 + EWT, D - EWT, Z3, Z_PLATE, 1)
    st.build(f"Shell_{name}", [M['stucco'], M['structure']])
    w = MB()
    card = MB()
    for o in OPENINGS:
        if o['kind'] != 'window':
            continue
        a, b_ = _span(f, o['a0'], o['a1'])
        lane_side = o['b'] < D / 2
        yb_ = (yl3 if o['z0'] >= Z3 else 0.0) if lane_side else D
        fc = Face('X', yb_, -1 if lane_side else 1)
        recess = 0.22 if (not lane_side and o['z1'] < Z2) else 0.05
        fen.single_hung(fc, w, a, b_, o['z0'], o['z1'], 0.2, grid=o.get('grid', (2, 2)), lower_grid=o.get('lower_grid', False),
                        units=o.get('units', 1), recess=recess, interior=False, frame=0.05, sash=0.045)
        fc.box(card, a, b_, -recess - 0.40, -recess - 0.38, o['z0'], o['z1'], 0)
    w.build(f"Windows_{name}", [M[k] for k in WIN_MATS])
    card.build(f"RoomCards_{name}", [M['room_card']])
    g = MB()
    ga, gb = _span(f, 0.95, 5.83)
    fen.garage_door(Face('X', 0.0, -1), g, ga, gb, Z_GAR, Z_GAR + 2.44, d=-0.08, sections=4, cols=4, style='bevel',
                    margin=0.08, panel_gap=0.09, rail=0.09)
    ea, eb = _span(f, 4.05, 4.96)
    g.box(ea + 0.03, eb - 0.03, D - 0.25, D - 0.205, Z1, Z1 + 2.41, 1)
    g.build(f"Doors_{name}", [M['garage_door'], M['entry_door']])
    balcony(M, x0, mirror, name)
    trim(M, x0, mirror, name, yl3=yl3)


def end_unit(M):
    """Unit 4: a lane-facing gable end unit (photo 01), projecting 0.6 m, with the row's right end wall."""
    xa, xb = U4, X_RIGHT
    y0 = U4_Y0
    lane_w = [(xa + 1.51, xa + 6.39, Z_GAR, Z_GAR + 2.44),               # garage (p01 solve: g4 1.51)
              (xa + 1.20, xa + 3.26, 4.44, 6.15), (xa + 5.14, xa + 6.19, 4.44, 6.15),    # p01: t40, t4w, s40, s4w
              (xa + 1.20, xa + 3.26, 7.65, 9.47), (xa + 5.14, xa + 6.19, 7.65, 9.47)]
    end_w = [(1.6, 2.4, Z2 + 0.85, Z2 + 2.18), (6.8, 7.6, Z2 + 0.85, Z2 + 2.18),
             (1.6, 2.4, Z3 + 0.75, Z3 + 2.13), (6.8, 7.6, Z3 + 0.75, Z3 + 2.13), (4.2, 5.0, Z1 + 0.8, Z1 + 2.13)]
    paseo_w = [(xa + 1.3, xa + 3.3, Z1 + 0.80, Z1 + 2.20), (xa + 4.4, xa + 5.3, Z1, Z1 + 2.44),
               (xa + 1.3, xa + 3.7, Z2 + 0.90, 6.15), (xa + 1.3, xa + 3.1, Z3 + 0.75, 9.47),
               (xa + 5.6, xa + 7.4, Z2 + 0.90, 6.15), (xa + 5.6, xa + 7.4, Z3 + 0.75, 9.47)]
    st = MB()
    holed_wall(st, 'X', xa, xb - EWT, y0, y0 + EWT, Z_GAR - 0.3, Z_PLATE, holes=lane_w, mi=0)
    holed_wall(st, 'Y', y0, D, xb - EWT, xb, Z_GAR - 0.3, Z_PLATE, holes=[(y0 + a, y0 + b, c, d) for (a, b, c, d) in end_w], mi=0)
    holed_wall(st, 'X', xa, xb - EWT, D - EWT, D, Z_WALK - 0.3, Z_PLATE, holes=paseo_w, mi=0)
    st.box(xa + 0.001, xa + 0.2, y0 + EWT + 0.002, 0.0, Z_GAR - 0.3, Z_PLATE, 0)   # the step-out return at the lane
    st.box(xa + 0.1, xb - EWT - 0.1, y0 + EWT, D - EWT, Z_GAR, Z_PLATE, 1)
    # gable triangles (lane and paseo) up to the ridge
    for (yy, t) in ((y0, EWT), (D - EWT, EWT)):
        pts = [(xa - 0.02, Z_HEEL - 0.1), (xb + 0.02, Z_HEEL - 0.1), (X_G, Z_GRIDGE - 0.05)]
        v = [(x, yy, z) for (x, z) in pts] + [(x, yy + t, z) for (x, z) in pts]
        st._add(v, [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], 0)
    st.build("Shell_U4", [M['stucco'], M['structure']])
    w = MB()
    card = MB()
    for (a0, a1, z0, z1) in lane_w[1:]:
        fc = Face('X', y0, -1)
        fen.single_hung(fc, w, a0, a1, z0, z1, 0.2, grid=(2, 2), units=2 if a1 - a0 > 1.2 else 1, recess=0.05,
                        interior=False, frame=0.05, sash=0.045)
        fc.box(card, a0, a1, -0.45, -0.43, z0, z1, 0)
    for (a0, a1, z0, z1) in end_w:
        fc = Face('Y', xb, 1)
        fen.single_hung(fc, w, y0 + a0, y0 + a1, z0, z1, 0.2, grid=(2, 2), recess=0.05, interior=False, frame=0.05, sash=0.045)
        fc.box(card, y0 + a0, y0 + a1, -0.45, -0.43, z0, z1, 0)
    for (a0, a1, z0, z1) in paseo_w:
        if z1 - z0 > 2.3:
            continue
        fc = Face('X', D, 1)
        fen.single_hung(fc, w, a0, a1, z0, z1, 0.2, grid=(2, 2), units=2 if a1 - a0 > 1.2 else 1, recess=0.05,
                        interior=False, frame=0.05, sash=0.045)
        fc.box(card, a0, a1, -0.45, -0.43, z0, z1, 0)
    w.build("Windows_U4", [M[k] for k in WIN_MATS])
    card.build("RoomCards_U4", [M['room_card']])
    g = MB()
    fen.garage_door(Face('X', y0, -1), g, xa + 1.51, xa + 6.39, Z_GAR, Z_GAR + 2.44, d=-0.08, sections=4, cols=4,
                    style='bevel', margin=0.08, panel_gap=0.09, rail=0.09)
    g.box(xa + 4.43, xa + 5.27, D - 0.25, D - 0.205, Z1, Z1 + 2.41, 1)
    g.build("Doors_U4", [M['garage_door'], M['entry_door']])
    t = MB()
    t.box(xa + 1.33, xa + 6.57, y0 - 0.07, y0, 2.62, 2.80, 0)
    for (a0, a1, z0, z1) in lane_w[1:]:
        t.box(a0 - 0.05, a1 + 0.05, y0 - 0.06, y0, z0 - 0.08, z0 - 0.01, 0)
    t.box(X_G - 0.20, X_G + 0.20, y0 - 0.05, y0, Z_GRIDGE - 0.95, Z_GRIDGE - 0.55, 1)             # gable vent (photo 01)
    t.build("Trim_U4", [M['stucco_trim'], M['vent']])


def left_end(M):
    """Unit 1's end wall at the row's left end (windows as photo 38 shows on an end elevation)."""
    x = X_LEFT
    ws = [(1.6, 2.4, Z2 + 0.85, Z2 + 2.18), (6.6, 7.4, Z2 + 0.85, Z2 + 2.18), (1.6, 2.4, Z3 + 0.75, Z3 + 2.13),
          (6.6, 7.4, Z3 + 0.75, Z3 + 2.13), (4.4, 5.2, Z1 + 0.8, Z1 + 2.13)]
    st = MB()
    holed_wall(st, 'Y', 0.0, D, x, x + EWT, Z_GAR - 0.3, Z_PLATE, holes=ws, mi=0)
    st.build("Shell_LeftEnd", [M['stucco']])
    w = MB()
    card = MB()
    for (a0, a1, z0, z1) in ws:
        fc = Face('Y', x, -1)
        fen.single_hung(fc, w, a0, a1, z0, z1, 0.2, grid=(2, 2), recess=0.05, interior=False, frame=0.05, sash=0.045)
        fc.box(card, a0, a1, -0.45, -0.43, z0, z1, 0)
    w.build("Windows_LeftEnd", [M[k] for k in WIN_MATS])
    card.build("RoomCards_LeftEnd", [M['room_card']])


# ================================================================ roofs
def roofs(M):
    mats = [M['roof_tile'], M['structure']]
    ye, zp = Y_L3 - OVH, Z_HEEL - OVH * PITCH           # lane eave line / height
    yp = D + OVH
    xl = X_LEFT - OVH
    xr = X_G                                            # the main roof runs in under unit 4's gable roof
    # main roof: units 1-2 (L3 set back to Y_L3) and unit 3 (L3 flush) are two hip-and-run sections sharing the paseo
    # plane; unit 3's section is a little higher (photo 01: its eave sits above unit 2's)
    ye3 = -OVH
    x2 = W                                              # the unit 2 | unit 3 line
    rf.tile_slope("Roof_Main_Lane", mats, (xl, ye, zp), (1, 0), (0, 1), PITCH,
                  [(xl, ye), (x2, ye), (x2, Y_RIDGE), (xl + (Y_RIDGE - ye), Y_RIDGE)])
    rf.tile_slope("Roof_Main_Paseo", mats, (xl, yp, zp), (1, 0), (0, -1), PITCH,
                  [(xl, yp), (x2, yp), (x2, Y_RIDGE), (xl + (yp - Y_RIDGE), Y_RIDGE)])
    rf.tile_slope("Roof_Main_Hip", mats, (xl, ye, zp), (0, 1), (1, 0), PITCH,
                  [(xl, ye), (xl, yp), (xl + (yp - Y_RIDGE), Y_RIDGE)])
    rf.tile_slope("Roof_U3_Lane", mats, (x2, ye3, zp), (1, 0), (0, 1), PITCH,
                  [(x2, ye3), (xr, ye3), (xr, Y_RIDGE3), (x2, Y_RIDGE3)])
    rf.tile_slope("Roof_U3_Paseo", mats, (x2, yp, zp), (1, 0), (0, -1), PITCH,
                  [(x2, yp), (xr, yp), (xr, Y_RIDGE3), (x2, Y_RIDGE3)])
    st = MB()                                           # the small gable where unit 3's roof steps above unit 2's
    zr_ = Z_RIDGE3
    v = [(x2, ye3, zp), (x2, Y_RIDGE3, zr_), (x2, yp, zp)]
    st._add(v + [(x2 - 0.02, q[1], q[2]) for q in v], [(0, 1, 2), (5, 4, 3)], 0)
    st.build("Roof_Step", [M['stucco_trim']])
    # unit 4 gable: two slopes, ridge along Y
    yg0, yg1 = U4_Y0 - 0.25, D + 0.25
    zg = Z_HEEL - OVH * PITCH_G
    rf.tile_slope("Roof_U4_L", mats, (U4 - OVH, yg0, zg), (0, 1), (1, 0), PITCH_G,
                  [(U4 - OVH, yg0), (U4 - OVH, yg1), (X_G, yg1), (X_G, yg0)])
    rf.tile_slope("Roof_U4_R", mats, (X_RIGHT + OVH, yg0, zg), (0, 1), (-1, 0), PITCH_G,
                  [(X_RIGHT + OVH, yg0), (X_RIGHT + OVH, yg1), (X_G, yg1), (X_G, yg0)])
    # pent roof over L2 on the lane face of units 1-3 (photo 01), from under the L3 wall to its eave
    zpe = PENT_Z + 0.02
    rf.tile_slope("Roof_Pent", mats, (X_LEFT - 0.05, -PENT_OUT, zpe), (1, 0), (0, 1), PITCH,
                  [(X_LEFT - 0.05, -PENT_OUT), (W, -PENT_OUT), (W, Y_L3 + 0.05), (X_LEFT - 0.05, Y_L3 + 0.05)])
    # ridge + hip caps, fascia / soffit boards, gutters
    caps = MB()
    rf.barrel_cap(caps, (xl + (Y_RIDGE - ye), Y_RIDGE, Z_RIDGE), (x2, Y_RIDGE, Z_RIDGE), r=0.12)
    rf.barrel_cap(caps, (x2, Y_RIDGE3, Z_RIDGE3), (X_G, Y_RIDGE3, Z_RIDGE3), r=0.12)
    rf.barrel_cap(caps, (x2, ye3, zp), (x2, Y_RIDGE3, Z_RIDGE3), r=0.10)
    rf.barrel_cap(caps, (x2, yp, zp), (x2, Y_RIDGE3, Z_RIDGE3), r=0.10)
    rf.barrel_cap(caps, (xl, ye, zp), (xl + (Y_RIDGE - ye), Y_RIDGE, Z_RIDGE), r=0.12)
    rf.barrel_cap(caps, (xl, yp, zp), (xl + (yp - Y_RIDGE), Y_RIDGE, Z_RIDGE), r=0.12)
    rf.barrel_cap(caps, (X_G, yg0, Z_GRIDGE), (X_G, yg1, Z_GRIDGE), r=0.12)
    caps.build("Roof_Caps", [M['roof_tile']])
    tr = MB()
    for (xa_, xb_, y, y_in) in ((xl, x2, ye, Y_L3), (x2, xr, ye3, 0.0), (xl, xr, yp, D)):   # eaves: fascia + soffit
        tr.box(xa_, xb_, y - 0.01, y + 0.01, zp - 0.24, zp, 0)
        tr.box(xa_, xb_, min(y, y_in), max(y, y_in), zp - 0.26, zp - 0.22, 0)
    tr.box(xl, xl + 0.02, ye, yp, zp - 0.24, zp, 0)
    tr.box(xl, X_LEFT, ye, yp, zp - 0.26, zp - 0.22, 0)
    tr.box(X_LEFT - 0.05, W, -PENT_OUT - 0.02, -PENT_OUT, zpe - 0.22, zpe, 0)    # pent fascia + soffit
    tr.box(X_LEFT - 0.05, W, -PENT_OUT, 0.0, zpe - 0.24, zpe - 0.20, 0)
    tr.box(X_RIGHT + OVH - 0.02, X_RIGHT + OVH, yg0, yg1, zg - 0.24, zg, 0)     # unit 4 right eave
    tr.box(X_RIGHT, X_RIGHT + OVH, yg0, yg1, zg - 0.26, zg - 0.22, 0)
    tr.build("Roof_Trim", [M['stucco_trim']])
    gu = MB()
    for (xa_, xb_, y, out) in ((xl, x2, ye, -1), (x2, U4, ye3, -1), (xl, U4, yp, 1)):
        rf.gutter(gu, (xa_, y), (xb_, y), zp - 0.02, (0, out), mi=0)
    rf.gutter(gu, (X_LEFT - 0.05, -PENT_OUT), (W, -PENT_OUT), zpe - 0.02, (0, -1), mi=0)
    rf.gutter(gu, (X_RIGHT + OVH, yg0), (X_RIGHT + OVH, yg1), zg - 0.02, (1, 0), mi=0)
    for x in (-0.20, W - 0.20, 2 * W - 0.20):                             # downspouts at the unit lines (photo 01)
        rf.downspout(gu, x, -0.06, Z_GAR, zpe - 0.12, out=(0, -1), mi=0)
    gu.build("Gutters", [M['gutter']])


def build(M):
    shell(M)
    openings(M)
    balcony(M)
    trim(M)
    for i, (x0, mirror, ly, kind) in enumerate(UNITS):
        if kind == 'mid':
            neighbour(M, x0, mirror, f"U{i + 1}", yl3=L3_SETBACK[i])
    end_unit(M)
    left_end(M)
    roofs(M)
