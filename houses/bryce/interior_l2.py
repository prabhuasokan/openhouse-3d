"""L2 — the great room (photos 02-12): an L-shaped white shaker kitchen (sink run under the lane window, range /
refrigerator run on the -X party wall, a pantry closet beside the refrigerator), a quartz island with three stools
and two glass-globe pendants, the round dining table with six cognac chairs, the living room with an L sectional,
glass coffee table, TV over a fluted blue console, tripod floor lamps, sheers with string lights and woven roman
shades; the powder room and the laundry closet behind the kitchen's +X wall.

Furniture and cabinetry are modelled with the floor at z = 0 and lifted to Z2 (`_up`); lights use absolute heights.
Staging (all furniture, art, plants, curtains) follows the listing photos and is virtual staging, not the house."""
import math
from .plan import *
from archviz.mesh import MB
from archviz.cladding import Face
from archviz.lights import add_light
from archviz import parts
from archviz import furnish as fu
from archviz import plants
from . import kit

ZT = 0.915                    # counter top
BD = 0.61                     # base cabinet depth
TK = 0.10                     # toe kick
UZ0, UZ1, UD = 1.40, 2.47, 0.33   # upper cabinets (photos 08, 10, 11)
LANE_F = Face('X', YI0, +1)   # lane wall, d into the room
PARTY_F = Face('Y', XI0, +1)  # -X party wall, d into the room
SINK_RUN = (XI0, 3.68)        # along the lane wall to the balcony return
RANGE = (1.42, 2.18)          # y on the party wall (30")
FRIDGE = (2.64, 3.56)         # y (36"), 0.76 deep
PANTRY = (XI0, 0.885, 3.58, 4.48)
ISLAND = (1.98, 2.96, 1.35, 3.75)   # x0 (cabinet face toward the range), x1 (seating overhang), y0, y1
SINK = (1.23, 2.04)
DW = (2.04, 2.65)


def _up(ob, z=Z2):
    ob.location.z += z
    return ob


def mats(M):
    """Materials used by the interiors (built once, shared by l1 / l2 / l3)."""
    if 'lvp' in M:
        return M
    from archviz import materials as _m
    from archviz import finishes as fin
    M['lvp'] = fin.laminate_floor("LVP", light=(0.60, 0.53, 0.44, 1), dark=(0.47, 0.40, 0.32, 1), plank=(1.52, 0.19),
                                  along='Y', tint=0.22, rough=0.35, coat=0.2)              # greige oak-look plank
    M['carpet_l3'] = fin.carpet("CarpetL3", (0.50, 0.46, 0.40, 1))                         # light greige cut pile
    M['carpet_stair'] = fin.carpet("CarpetStair", (0.46, 0.41, 0.34, 1))
    M['ceiling_white'] = _m.new_mat("CeilingWhite", (0.80, 0.80, 0.78, 1), rough=0.9)
    M['trim_white'] = _m.new_mat("TrimWhite", (0.82, 0.82, 0.80, 1), rough=0.35)
    M['door_white'] = _m.new_mat("DoorWhite", (0.80, 0.80, 0.78, 1), rough=0.4)
    M['cab_white'] = _m.new_mat("CabinetWhite", (0.80, 0.80, 0.78, 1), rough=0.3, spec=0.5)
    M['quartz'] = _m.marble("Quartz", base=(0.86, 0.86, 0.85, 1), vein=(0.72, 0.72, 0.72, 1), vein2=(0.80, 0.79, 0.78, 1))
    M['backsplash'] = fin.stone_tile("Backsplash", [(0.42, 0.44, 0.40, 1), (0.55, 0.55, 0.50, 1), (0.30, 0.33, 0.31, 1),
                                                   (0.62, 0.58, 0.50, 1), (0.36, 0.40, 0.38, 1)],
                                     grout=(0.62, 0.61, 0.58, 1), size=(0.10, 0.025), gap=0.002, plane='XZ', rough=0.15)
    M['backsplash_y'] = fin.stone_tile("BacksplashY", [(0.42, 0.44, 0.40, 1), (0.55, 0.55, 0.50, 1), (0.30, 0.33, 0.31, 1),
                                                     (0.62, 0.58, 0.50, 1), (0.36, 0.40, 0.38, 1)],
                                       grout=(0.62, 0.61, 0.58, 1), size=(0.10, 0.025), gap=0.002, plane='YZ', rough=0.15)
    M['stainless'] = fin.brushed_metal("Stainless", base=(0.60, 0.60, 0.59, 1), axis='Z')
    M['app_black'] = _m.new_mat("ApplianceBlack", (0.015, 0.015, 0.016, 1), rough=0.3)
    M['app_glass'] = _m.new_mat("ApplianceGlass", (0.01, 0.01, 0.012, 1), rough=0.05, spec=0.8)
    M['brass'] = _m.new_mat("BrassSatin", (0.62, 0.45, 0.22, 1), rough=0.3, metal=1.0)
    M['globe_glass'] = _m.new_mat("GlobeGlass", (0.97, 0.97, 0.97, 1), rough=0.02, transmission=1.0, ior=1.45)
    M['bulb'] = _m.new_mat("Bulb", (1.0, 0.8, 0.55, 1), rough=0.3)
    M['bulb'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1.0, 0.72, 0.42, 1)
    M['bulb'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 12.0
    M['stool_fabric'] = _m.fabric("StoolFabric", (0.34, 0.38, 0.42, 1), sheen=0.15)      # blue-grey (photos 11, 12)
    M['leather_cognac'] = _m.leather("LeatherCognac", base=(0.34, 0.14, 0.05, 1), rough=0.5)
    M['black_leg'] = _m.new_mat("BlackLeg", (0.02, 0.02, 0.02, 1), rough=0.4, metal=0.5)
    M['table_wood'] = _m.wood("TableWood", light=(0.45, 0.25, 0.11, 1), dark=(0.30, 0.15, 0.06, 1), grain_axis='X')
    M['sofa_cream'] = _m.fabric("SofaCream", (0.72, 0.68, 0.60, 1), sheen=0.15, weave=90.0)
    M['pillow_rust'] = _m.fabric("PillowRust", (0.42, 0.12, 0.04, 1), sheen=0.15)
    M['pillow_grey'] = _m.fabric("PillowGrey", (0.36, 0.35, 0.33, 1), sheen=0.15)
    M['fluted_blue'] = _m.new_mat("FlutedBlue", (0.10, 0.16, 0.26, 1), rough=0.5)
    M['oak_light'] = _m.wood("OakLight", light=(0.60, 0.44, 0.26, 1), dark=(0.44, 0.30, 0.16, 1), grain_axis='Y')
    M['sheer'] = fin.voile("Sheer", color=(0.90, 0.90, 0.88, 1), alpha=0.5)
    M['shade_weave'] = fin.rush("ShadeWeave", base=(0.42, 0.40, 0.36, 1), alt=(0.30, 0.29, 0.27, 1), pitch=0.008, axis='X')
    M['shade_weave_y'] = fin.rush("ShadeWeaveY", base=(0.42, 0.40, 0.36, 1), alt=(0.30, 0.29, 0.27, 1), pitch=0.008, axis='Y')
    M['mirror_glass'] = M['mirror']
    M['string_light'] = _m.new_mat("StringLight", (1.0, 0.85, 0.6, 1), rough=0.3)
    M['string_light'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1.0, 0.75, 0.45, 1)
    M['string_light'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6.0
    M['lamp_shade_white'] = _m.new_mat("LampShadeWhite", (0.85, 0.83, 0.78, 1), rough=0.8, transmission=0.3)
    M['porcelain'] = _m.new_mat("Porcelain", (0.85, 0.85, 0.84, 1), rough=0.12, spec=0.6)
    M['chrome'] = M.get('chrome', _m.new_mat("Chrome", (0.8, 0.8, 0.8, 1), rough=0.05, metal=1.0))
    M['washer_white'] = _m.new_mat("WasherWhite", (0.82, 0.82, 0.81, 1), rough=0.25, spec=0.6)
    M['tile_white'] = fin.stone_tile("ShowerTile", [(0.80, 0.80, 0.78, 1), (0.78, 0.78, 0.76, 1)], grout=(0.70, 0.69, 0.66, 1),
                                     size=(0.30, 0.60), gap=0.002, plane='XZ', rough=0.2, vein=0.05, pits=0.0)
    M['tile_white_y'] = fin.stone_tile("ShowerTileY", [(0.80, 0.80, 0.78, 1), (0.78, 0.78, 0.76, 1)], grout=(0.70, 0.69, 0.66, 1),
                                       size=(0.30, 0.60), gap=0.002, plane='YZ', rough=0.2, vein=0.05, pits=0.0)
    M['curtain_pattern'] = _m.art_abstract("CurtainPattern", bg=(0.80, 0.62, 0.58, 1), fg=(0.18, 0.30, 0.45, 1), scale=6.0)
    M['drape_pattern'] = _m.art_abstract("DrapePattern", bg=(0.62, 0.60, 0.55, 1), fg=(0.40, 0.38, 0.34, 1), scale=4.0)
    M['drape_pink'] = fin.voile("DrapePink", color=(0.80, 0.42, 0.45, 1), alpha=0.85)
    M['rug_geo'] = _m.rug("RugGeo", (0.62, 0.58, 0.52, 1), (0.48, 0.44, 0.38, 1), pattern=True)
    M['basket'] = fin.rush("Basket", base=(0.52, 0.42, 0.28, 1), alt=(0.40, 0.31, 0.19, 1), pitch=0.012, axis='Z')
    M['towel'] = _m.fabric("Towel", (0.62, 0.64, 0.62, 1), sheen=0.1, weave=200.0, bump=0.5)
    M['pillow_stripe'] = _m.art_stripes("PillowStripe")
    M['vanity_grey'] = _m.new_mat("VanityGrey", (0.30, 0.32, 0.31, 1), rough=0.35)
    M['emit_down'] = _m.new_mat("EmitDownNeutral", (1, 0.95, 0.88, 1), emit=(1.0, 0.92, 0.82, 1), emit_str=60.0)
    M['epoxy'] = fin.speckle("GarageEpoxy", (0.30, 0.30, 0.29, 1), [((0.06, 0.06, 0.06, 1), 160.0, 0.35, 0.3),
                                                                     ((0.72, 0.72, 0.70, 1), 140.0, 0.3, 0.3)],
                             rough=0.25, coat=0.4)
    return M


# ================================================================ kitchen
def _base_run(M, cab, top, hw, f, a0, a1, mods, z_top=ZT):
    """Base cabinets on face f (d into the room) from a0 to a1: carcass, toe kick, shaker fronts per module kind."""
    zc = z_top - 0.03
    for (b0, b1, kind) in mods:
        f.box(cab, b0, b1, 0.0, BD - 0.02, TK, zc, 0)
        f.box(cab, b0 + 0.002, b1 - 0.002, 0.0, BD - 0.075, 0.0, TK, 1)             # recessed toe kick (dark)
        fd = Face(f.along, f.b + f.out * (BD - 0.02), f.out)
        g = 0.003
        if kind == 'drawers':
            hh = (zc - TK) / 3
            for i in range(3):
                z0 = TK + i * hh
                kit.shaker(fd, cab, b0 + g, b1 - g, z0 + g, z0 + hh - g)
                kit.pull(fd, hw, (b0 + b1) / 2, z0 + hh * 0.62)
        elif kind in ('door1', 'door2', 'sink'):
            zd = zc - 0.17
            n = 1 if kind == 'door1' else 2
            w = (b1 - b0) / n
            for i in range(n):
                c0, c1 = b0 + i * w, b0 + (i + 1) * w
                if kind != 'sink':
                    kit.shaker(fd, cab, c0 + g, c1 - g, zd + g, zc - g)
                    kit.pull(fd, hw, (c0 + c1) / 2, (zd + zc) / 2)
                else:
                    fd.box(cab, c0 + g, c1 - g, 0.0, 0.019, zd + g, zc - g, 0)          # false front
                kit.shaker(fd, cab, c0 + g, c1 - g, TK + g, zd - g)
                kit.pull(fd, hw, c1 - 0.05 if i == 0 else c0 + 0.05, zd - 0.12, vertical=True)
    f.box(top, a0, a1, 0.0, BD + 0.02, z_top - 0.03, z_top, 0)                          # quartz top, 20 mm overhang


def _uppers(cab, hw, f, a0, a1, z0=UZ0, z1=UZ1, n=None, depth=UD):
    f.box(cab, a0, a1, 0.0, depth - 0.02, z0, z1, 0)
    fd = Face(f.along, f.b + f.out * (depth - 0.02), f.out)
    n = n or max(1, round((a1 - a0) / 0.42))
    w = (a1 - a0) / n
    for i in range(n):
        c0, c1 = a0 + i * w + 0.003, a0 + (i + 1) * w - 0.003
        kit.shaker(fd, cab, c0, c1, z0 + 0.003, z1 - 0.003)
        kit.pull(fd, hw, c1 - 0.05 if i % 2 == 0 else c0 + 0.05, z0 + 0.12, vertical=True)
    f.box(cab, a0 - 0.02, a1 + 0.02, 0.0, depth + 0.02, z1, z1 + 0.06, 0)              # crown (simple)


def kitchen(M):
    cab, top, hw, steel, black, glass = MB(), MB(), MB(), MB(), MB(), MB()
    splash = MB()
    splash_y = MB()
    # ---- sink run on the lane wall (x): corner, drawers, sink base, dishwasher, doors / drawers to the return
    mods = [(SINK_RUN[0] + BD, SINK[0], 'door1'), (SINK[0], SINK[1], 'sink'), (DW[1], 3.20, 'drawers'),
            (3.20, SINK_RUN[1], 'door1')]
    _base_run(M, cab, top, hw, LANE_F, SINK_RUN[0], SINK_RUN[1], mods)
    LANE_F.box(cab, SINK_RUN[0], SINK_RUN[0] + BD, 0.0, BD - 0.02, TK, ZT - 0.03, 0)   # blind corner carcass
    fu.dishwasher(steel, black, LANE_F, DW[0], DW[1], top=ZT - 0.035, depth=BD, mi=0, mi_black=0)
    # the sink: undermount stainless bowl cut into the top, faucet (pull-down, stainless)
    cx = (SINK[0] + SINK[1]) / 2
    top.box(SINK[0] + 0.06, SINK[1] - 0.06, YI0 + 0.10, YI0 + 0.52, ZT - 0.031, ZT - 0.029, 0)
    steel.box(SINK[0] + 0.07, SINK[1] - 0.07, YI0 + 0.11, YI0 + 0.51, ZT - 0.23, ZT - 0.215, 0)
    for (x0, x1, y0, y1) in ((SINK[0] + 0.07, SINK[1] - 0.07, YI0 + 0.11, YI0 + 0.12), (SINK[0] + 0.07, SINK[1] - 0.07, YI0 + 0.50, YI0 + 0.51),
                             (SINK[0] + 0.07, SINK[0] + 0.08, YI0 + 0.11, YI0 + 0.51), (SINK[1] - 0.08, SINK[1] - 0.07, YI0 + 0.11, YI0 + 0.51)):
        steel.box(x0, x1, y0, y1, ZT - 0.23, ZT - 0.03, 0)
    parts.faucet(steel, cx, YI0 + 0.06, ZT, h=0.40, mi=0, reach=0.22, dir=(0, 1))
    # uppers on the lane wall either side of the window (photos 08, 10)
    _uppers(cab, hw, LANE_F, SINK_RUN[0], 0.98, n=2)
    _uppers(cab, hw, LANE_F, 2.29, 2.95, n=1)
    # backsplash: counter to uppers, around the window (linear glass-stone mosaic, photos 08-11)
    win = kit.opening_named('kitchen_win')
    zw0, zw1 = win['z0'] - Z2, win['z1'] - Z2
    for (a0, a1, z0, z1) in ((SINK_RUN[0], win['a0'], ZT, UZ0), (win['a1'], SINK_RUN[1], ZT, UZ0),
                             (win['a0'], win['a1'], ZT, zw0)):
        LANE_F.box(splash, a0, a1, 0.0, 0.008, z0, z1, 0)
    # ---- range run on the -X party wall (y): corner, drawers, range, filler, then the refrigerator
    _base_run(M, cab, top, hw, PARTY_F, YI0, RANGE[0], [(YI0 + BD, RANGE[0], 'drawers')])
    _base_run(M, cab, top, hw, PARTY_F, RANGE[1], FRIDGE[0] - 0.02, [(RANGE[1], FRIDGE[0] - 0.02, 'door1')])
    PARTY_F.box(cab, YI0, YI0 + BD, 0.0, BD - 0.02, TK, ZT - 0.03, 0)
    fu.gas_range(steel, black, glass, black, PARTY_F, RANGE[0], RANGE[1], z0=0.0, depth=0.66, top=ZT, mi=0, mi_black=0,
                 mi_glass=0, mi_knob=0)
    fu.microwave(steel, black, glass, PARTY_F, RANGE[0], RANGE[1], 1.66, h=0.42, depth=0.40)
    _uppers(cab, hw, PARTY_F, YI0 + 0.02, RANGE[0], n=2)
    _uppers(cab, hw, PARTY_F, RANGE[0], RANGE[1], z0=2.10, n=2)
    _uppers(cab, hw, PARTY_F, RANGE[1], FRIDGE[0] - 0.02, n=1)
    _uppers(cab, hw, PARTY_F, FRIDGE[0], FRIDGE[1], z0=1.86, n=2, depth=0.62)           # over the refrigerator
    for (a0, a1) in ((YI0 + 0.02, RANGE[0]), (RANGE[0], RANGE[1]), (RANGE[1], FRIDGE[0] - 0.02)):
        PARTY_F.box(splash_y, a0, a1, 0.0, 0.008, ZT, UZ0 if a0 != RANGE[0] else 1.66, 0)
    # side-by-side refrigerator (photos 09, 12: freezer left with the dispenser)
    fr = MB()
    f = PARTY_F
    a0, a1 = FRIDGE
    dep = 0.76
    f.box(fr, a0 + 0.005, a1 - 0.005, 0.03, dep - 0.05, 0.0, 1.78, 0)
    am = a0 + (a1 - a0) * 0.45
    for (b0, b1) in ((a0 + 0.005, am - 0.004), (am + 0.004, a1 - 0.005)):
        f.box(fr, b0, b1, dep - 0.05, dep, 0.06, 1.78, 0)
    f.box(fr, a0 + 0.01, a1 - 0.01, dep - 0.06, dep - 0.03, 0.0, 0.06, 1)
    for hx in (am - 0.045, am + 0.045):
        f.box(fr, hx - 0.012, hx + 0.012, dep + 0.005, dep + 0.04, 0.55, 1.55, 0)
        for zz in (0.55, 1.53):
            f.box(fr, hx - 0.01, hx + 0.01, dep, dep + 0.04, zz, zz + 0.02, 0)
    f.box(fr, a0 + 0.07, am - 0.10, dep, dep + 0.004, 1.02, 1.36, 1)                    # dispenser recess (dark)
    fr_ob = fr.build("Refrigerator", [M['stainless'], M['app_black']])
    _up(fr_ob)
    # pantry closet beside the refrigerator: a box with its door on the +X face (photos 02, 11, 12)
    pb = MB()
    px0, px1, py0, py1 = PANTRY
    pb.box(px0, px1, py0, py1, 0.0, Z_C2 - Z2, 0)
    pb.build("PantryBox", [M['drywall']]).location.z = Z2
    pantry_door = dict(name='pantry_door', along='Y', a0=py0 + 0.08, a1=py1 - 0.08, b=px1 - 0.06, z0=Z2, z1=Z2 + 2.03, kind='door_int')
    kit.interior_door(M, pantry_door, hinge='a0', swing=1, open_deg=0.0, casing=True)
    # ---- island: base cabinets facing the range (-X), the seating overhang toward +X (photos 09, 11, 12)
    x0, x1, y0, y1 = ISLAND
    isl = MB()
    isl.box(x0 + 0.02, x0 + 0.62, y0 + 0.02, y1 - 0.02, TK, ZT - 0.03, 0)
    isl.box(x0 + 0.08, x0 + 0.60, y0 + 0.07, y1 - 0.07, 0.0, TK, 1)
    fd = Face('Y', x0 + 0.02, -1)
    n = 4
    w = (y1 - y0 - 0.04) / n
    for i in range(n):
        c0, c1 = y0 + 0.02 + i * w + 0.003, y0 + 0.02 + (i + 1) * w - 0.003
        zc_ = ZT - 0.03
        kit.shaker(fd, isl, c0, c1, zc_ - 0.17, zc_ - 0.003)
        kit.pull(fd, hw, (c0 + c1) / 2, zc_ - 0.085)
        kit.shaker(fd, isl, c0, c1, TK + 0.003, zc_ - 0.173)
        kit.pull(fd, hw, c1 - 0.05, zc_ - 0.30, vertical=True)
    isl.box(x0 + 0.62, x1 - 0.30, y0 + 0.02, y1 - 0.02, TK, ZT - 0.03, 0)                # seating side back panel
    for yy in (y0 + 0.02, y1 - 0.04):                                                       # end panels (photo 12)
        isl.box(x0 + 0.02, x1 - 0.30, yy, yy + 0.02, 0.0, ZT - 0.03, 0)
    top.box(x0, x1, y0, y1, ZT - 0.03, ZT, 0)
    isl.build("Island", [M['cab_white'], M['app_black']])
    # stools (photos 11, 12: grey-blue upholstered shell seats on black legs)
    st = MB()
    for yy in (y0 + 0.45, (y0 + y1) / 2, y1 - 0.45):
        sx = x1 + 0.28
        for (dx, dy) in ((-0.17, -0.17), (0.17, -0.17), (-0.17, 0.17), (0.17, 0.17)):
            st.tube((sx + dx * 1.1, yy + dy * 1.1, 0.0), (sx + dx * 0.55, yy + dy * 0.55, 0.64), 0.011, 0.011, mi=1)
        st.cylinder(sx, yy, 0.25, 0.265, 0.19, seg=20, mi=1)                                # foot ring
        st.rcbox(sx, yy, 0.67, 0.44, 0.42, 0.07, r=0.03, mi=0)                             # seat
        st.rcbox(sx + 0.16, yy, 0.86, 0.07, 0.40, 0.26, r=0.03, mi=0)                    # low shell back
    st_ob = st.build("Stools", [M['stool_fabric'], M['black_leg']], smooth=True)
    _up(st_ob)
    # pendants over the island: clear globes on brass caps (photos 08-12)
    pe = MB()
    for yy in (y0 + 0.75, y1 - 0.75):
        px = (x0 + x1) / 2 - 0.05
        pe.cylinder(px, yy, Z_C2 - Z2 - 0.01, Z_C2 - Z2, 0.06, seg=16, mi=0)
        pe.tube((px, yy, Z_C2 - Z2 - 0.01), (px, yy, 1.98), 0.003, 0.003, mi=0)
        pe.cylinder(px, yy, 1.93, 1.99, 0.035, seg=16, mi=0)
        pe.sphere((px, yy, 1.78), 0.16, seg=24, rings=16, mi=1)
        pe.sphere((px, yy, 1.80), 0.03, seg=10, rings=8, mi=2)
        add_light(f"L_Pendant_{yy:.1f}", 'POINT', (px, yy, Z2 + 1.80), 25, color=(1.0, 0.78, 0.52), size=0.03)
    _up(pe.build("Pendants", [M['brass'], M['globe_glass'], M['bulb']], smooth=True))
    for mb_, nm, mt in ((cab, "Cabinets", [M['cab_white'], M['app_black']]), (top, "Counters", [M['quartz']]),
                        (hw, "CabinetPulls", [M['satin_nickel']]), (steel, "KitchenSteel", [M['stainless']]),
                        (black, "KitchenBlack", [M['app_black']]), (glass, "KitchenGlass", [M['app_glass']]),
                        (splash, "Backsplash", [M['backsplash']]), (splash_y, "BacksplashY", [M['backsplash_y']])):
        _up(mb_.build(nm, mt))


# ================================================================ dining + living
def _tripod_lamp(mb, x, y, h=1.55, mi_wood=0, mi_shade=1, lean=0.0):
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.4
        mb.tube((x + 0.28 * math.cos(a), y + 0.28 * math.sin(a), 0.0), (x, y, h - 0.35), 0.012, 0.010, mi=mi_wood)
    mb.tube((x, y, h - 0.4), (x, y, h - 0.1), 0.01, 0.01, mi=mi_wood)
    mb.lathe(x, y, h - 0.30, [(0.24, 0.0), (0.24, 0.36)], seg=32, mi=mi_shade)


def dining_living(M):
    fur = MB()          # slot 0 wood, 1 black metal, 2 cognac leather
    # round pedestal table with six chairs (photos 02, 03, 06)
    tx, ty = 2.70, 5.45
    fur.cylinder(tx, ty, 0.735, 0.765, 0.62, seg=48, mi=0)
    fur.cylinder(tx, ty, 0.70, 0.735, 0.55, seg=48, mi=0)
    for k in range(4):                                                               # x-base splayed legs
        a = k * math.pi / 2 + math.pi / 4
        fur.tube((tx, ty, 0.70), (tx + 0.42 * math.cos(a), ty + 0.42 * math.sin(a), 0.0), 0.035, 0.03, mi=0)
    ch = MB()
    for k in range(6):
        a = k * math.pi / 3 + 0.25
        cx, cy = tx + 0.78 * math.cos(a), ty + 0.78 * math.sin(a)
        rot = a + math.pi / 2
        parts.dining_chair(ch, cx, cy, rot=rot, z=0.0, mi_wood=1, mi_seat=0, w=0.46, d=0.50)
    _up(fur.build("DiningTable", [M['table_wood']]))
    _up(ch.build("DiningChairs", [M['leather_cognac'], M['black_leg']], smooth=True, bevel=0.004))
    # round mirror + slim brass console on the party wall (photos 02, 04)
    my = 5.55
    mir = MB()
    mir.cylinder(0.0, 0.0, 0.0, 0.03, 0.37, seg=48, mi=0)
    mir.cylinder(0.0, 0.0, 0.03, 0.036, 0.33, seg=48, mi=1)
    mo = mir.build("Mirror_Round", [M['brass'], M['mirror_glass']])
    mo.rotation_euler = (0, math.pi / 2, 0)
    mo.location = (XI0 + 0.001, my, Z2 + 1.55)
    cons = MB()
    for (xx, yy) in ((XI0 + 0.04, my - 0.48), (XI0 + 0.30, my - 0.48), (XI0 + 0.04, my + 0.48), (XI0 + 0.30, my + 0.48)):
        cons.box(xx - 0.008, xx + 0.008, yy - 0.008, yy + 0.008, 0.0, 0.78, 0)
    cons.box(XI0 + 0.03, XI0 + 0.31, my - 0.49, my + 0.49, 0.77, 0.79, 0)
    cons.box(XI0 + 0.03, XI0 + 0.31, my - 0.49, my + 0.49, 0.18, 0.19, 0)
    _up(cons.build("Console", [M['brass']]))
    # L sectional: long run on the -X wall, return along the paseo window wall (photos 03-07)
    so = MB()
    pil = MB()
    d, sh, bh = 1.0, 0.44, 0.84
    ya, yb = 7.15, YI1 - 0.05
    xa, xb = XI0 + 0.05, 3.40
    so.rbox(xa, xa + d, ya, yb, 0.08, sh - 0.14, r=0.04, mi=0)                        # long base
    so.rbox(xa + d + 0.003, xb, yb - d + 0.004, yb - 0.004, 0.083, sh - 0.143, r=0.04, mi=0)   # return base
    so.rbox(xa - 0.004, xa + 0.22, ya + 0.006, yb + 0.004, 0.086, bh, r=0.08, mi=0, puff=0.02)          # backs
    so.rbox(xa + d + 0.005, xb + 0.004, yb - 0.22, yb + 0.006, 0.089, bh + 0.004, r=0.08, mi=0, puff=0.02)
    so.rbox(xa + 0.21, xa + d + 0.006, ya - 0.006, ya + 0.20, 0.092, 0.64, r=0.08, mi=0)            # arm at the long end
    so.rbox(xb - 0.20, xb + 0.007, yb - d - 0.007, yb - 0.21, 0.095, 0.645, r=0.08, mi=0)           # arm at the return end
    n = 3
    L = (yb - 0.22 - (ya + 0.20)) / n
    for i in range(n):                                                                # seat cushions (long run)
        c0 = ya + 0.20 + i * L
        so.rbox(xa + 0.22, xa + d, c0 + 0.005, c0 + L - 0.005, sh - 0.14, sh, r=0.06, mi=0, puff=0.03)
    n2 = 2
    L2 = (xb - 0.20 - (xa + d)) / n2
    for i in range(n2):
        c0 = xa + d + i * L2
        so.rbox(c0 + 0.005, c0 + L2 - 0.005, yb - d, yb - 0.22, sh - 0.14, sh, r=0.06, mi=0, puff=0.03)
    for (c0, c1) in ((ya + 0.20, ya + 1.2), (ya + 1.2, ya + 2.2), (ya + 2.2, yb - 0.22)):   # back cushions
        so.rbox(xa + 0.08, xa + 0.36, c0 + 0.01, c1 - 0.01, sh, bh + 0.02, r=0.07, mi=0, puff=0.04)
    for (c0, c1) in ((xa + 0.36, xa + 1.35), (xa + 1.35, xb - 0.20)):
        so.rbox(c0 + 0.01, c1 - 0.01, yb - 0.36, yb - 0.08, sh, bh + 0.02, r=0.07, mi=0, puff=0.04)
    for (px, py, rot, mi) in ((xa + 0.44, ya + 0.50, math.pi / 2 + 0.1, 1), (xa + 0.44, ya + 1.30, math.pi / 2 - 0.1, 0),
                              (xa + 0.44, ya + 2.05, math.pi / 2, 2), (xa + 0.55, yb - 0.50, math.pi * 0.75, 0),
                              (xa + 1.55, yb - 0.44, 0.08, 1), (xa + 2.35, yb - 0.44, -0.08, 2)):
        pil.pillow_sq(px, py, sh + 0.25, 0.46, 0.46, 0.15, mi, rot=rot, pitch=-1.2, seed=int(px * 10 + py))
    _up(so.build("Sectional", [M['sofa_cream']], smooth=True, bevel=0.01))
    _up(pil.build("SofaPillows", [M['sofa_cream'], M['pillow_rust'], M['pillow_grey']], smooth=True))
    # glass coffee table with a walnut shelf on a brass frame (photos 04, 05, 07)
    ct = MB()
    cx0, cx1, cy0, cy1 = 1.55, 2.60, 8.20, 9.05
    for (xx, yy) in ((cx0, cy0), (cx1, cy0), (cx0, cy1), (cx1, cy1)):
        ct.box(xx - 0.01, xx + 0.01, yy - 0.01, yy + 0.01, 0.0, 0.42, 0)
    for z in (0.40, 0.14):
        for (x0_, x1_, y0_, y1_) in ((cx0, cx1, cy0 - 0.01, cy0 + 0.01), (cx0, cx1, cy1 - 0.01, cy1 + 0.01),
                                     (cx0 - 0.01, cx0 + 0.01, cy0, cy1), (cx1 - 0.01, cx1 + 0.01, cy0, cy1)):
            ct.box(x0_, x1_, y0_, y1_, z, z + 0.02, 0)
    ct.box(cx0 + 0.01, cx1 - 0.01, cy0 + 0.01, cy1 - 0.01, 0.42, 0.43, 1)
    ct.box(cx0 + 0.01, cx1 - 0.01, cy0 + 0.01, cy1 - 0.01, 0.14, 0.16, 2)
    _up(ct.build("CoffeeTable", [M['brass'], M['glass'], M['table_wood']]))
    # TV on the TV wall over a fluted blue console (photos 03, 05, 06)
    tvx = X_GRM
    tv = MB()
    tv.box(tvx - 0.04, tvx, 7.25, 8.93, 1.12, 2.06, 0)
    tv.box(tvx - 0.041, tvx - 0.04, 7.27, 8.91, 1.14, 2.04, 1)
    _up(tv.build("TV", [M['app_black'], M['tv'] if 'tv' in M else M['app_glass']]))
    mc = MB()
    mc.box(tvx - 0.42, tvx - 0.01, 7.10, 9.05, 0.10, 0.56, 0)
    for k in range(int(1.95 / 0.035)):
        yy = 7.10 + 0.0175 + k * 0.035
        mc.cylinder(tvx - 0.425, yy, 0.12, 0.54, 0.014, seg=8, mi=0)
    mc.box(tvx - 0.44, tvx - 0.005, 7.08, 9.07, 0.56, 0.59, 1)
    for (yy) in (7.15, 9.0):
        mc.box(tvx - 0.40, tvx - 0.36, yy - 0.02, yy + 0.02, 0.0, 0.10, 2)
    _up(mc.build("MediaConsole", [M['fluted_blue'], M['oak_light'], M['brass']]))
    # tripod floor lamps (photos 02-05)
    lp = MB()
    _tripod_lamp(lp, 0.55, 6.75)
    _tripod_lamp(lp, 3.75, 10.2)
    _up(lp.build("FloorLamps", [M['table_wood'], M['lamp_shade_white']]))
    for (x, y) in ((0.55, 6.75), (3.75, 10.2)):
        add_light(f"L_FloorLamp_{x:.1f}", 'POINT', (x, y, Z2 + 1.4), 20, color=(1.0, 0.78, 0.5), size=0.12)
    # plants: fiddle-leaf fig by the pantry (02, 04, 12), a small plant on the console
    plants.potted("Plant_Fiddle", (0.50, 4.85, Z2), kind='fiddle', height=1.55, pot='concrete', seed=3)


def window_dressing(M):
    """Sheers + string lights at the living window, woven roman shades on each sash (photos 03, 05, 07, 10)."""
    from archviz import stagekit as sk
    win = kit.opening_named('living_win')
    zr = win['z1'] + 0.12
    she = MB()
    for (ac, s) in ((win['a0'] - 0.25, 1), (win['a1'] + 0.25, -1)):
        sk.sheer_tieback(she, 'X', ac, YI1 - 0.12, -1, zr, Z2 + 0.02, w=0.5, gather_z=None, lean=0.0, folds=9, mi=0, seed=int(ac * 10))
    she.build("Sheers", [M['sheer']])
    rod = MB()
    rod.tube((win['a0'] - 0.55, YI1 - 0.10, zr), (win['a1'] + 0.55, YI1 - 0.10, zr), 0.01, 0.01, mi=0)
    rod.build("CurtainRod", [M['black_leg']])
    sl = MB()                                                                          # string lights draped along the rod
    n = 40
    for i in range(n + 1):
        t = i / n
        x = win['a0'] - 0.5 + (win['a1'] - win['a0'] + 1.0) * t
        sag = 0.12 * math.sin(math.pi * ((t * 3) % 1.0))
        sl.sphere((x, YI1 - 0.14, zr - 0.03 - sag), 0.008, seg=6, rings=4, mi=0)
    sl.build("StringLights", [M['string_light']])
    sh = MB()
    units = win.get('units', 1)
    uw = (win['a1'] - win['a0']) / units
    for u in range(units):
        a0 = win['a0'] + u * uw + 0.04
        a1 = a0 + uw - 0.08
        z1 = win['z1'] - 0.05
        drop = 0.42
        for k in range(4):                                                             # folded pleats of the shade
            zz = z1 - k * drop / 4
            sh.rbox(a0, a1, YI1 - 0.06 - 0.03, YI1 - 0.04, zz - drop / 4, zz, r=0.012, mi=0)
    kw = kit.opening_named('kitchen_win')
    for k in range(4):
        zz = kw['z1'] - 0.03 - k * 0.1
        sh.rbox(kw['a0'] + 0.03, kw['a1'] - 0.03, YI0 + 0.03, YI0 + 0.07, zz - 0.1, zz, r=0.012, mi=0)
    sh.build("RomanShades", [M['shade_weave']])


# ================================================================ powder room + laundry (photos 20, 25, 26)
def powder_laundry(M):
    fx = MB()
    # powder: toilet against the party wall, pedestal sink beside it
    px0, px1, py0, py1, _, _ = ROOMS['powder']
    ty = (py0 + py1) / 2 + 0.25
    tx = XI1 - 0.35
    fx.rcbox(tx, ty, 0.20, 0.36, 0.42, 0.40, r=0.08, mi=0)                              # bowl (simplified)
    fx.rcbox(XI1 - 0.10, ty, 0.62, 0.18, 0.46, 0.34, r=0.03, mi=0)                      # tank
    fx.rcbox(tx - 0.03, ty, 0.41, 0.42, 0.40, 0.03, r=0.01, mi=0)                       # seat
    sy = py0 + 0.35
    fx.cylinder(XI1 - 0.25, sy, 0.0, 0.80, 0.07, seg=16, mi=0)                          # pedestal
    fx.rcbox(XI1 - 0.25, sy, 0.84, 0.50, 0.42, 0.10, r=0.04, mi=0)                      # basin
    parts.faucet(fx, XI1 - 0.10, sy, 0.89, h=0.18, mi=1, reach=0.12, dir=(-1, 0))
    mr = MB()
    mr.box(XI1 - 0.02, XI1, sy - 0.30, sy + 0.30, 1.10, 1.85, 0)
    _up(mr.build("PowderMirror", [M['mirror_glass']]))
    # laundry closet: side-by-side washer + dryer against the party wall, a shelf and uppers above
    lx0, lx1, ly0, ly1, _, _ = ROOMS['laundry']
    for (y0, y1) in ((ly0 + 0.02, (ly0 + ly1) / 2 - 0.01), ((ly0 + ly1) / 2 + 0.01, ly1 - 0.02)):
        fx.rbox(XI1 - 0.70, XI1 - 0.03, y0, y1, 0.0, 0.98, r=0.02, mi=2)
        fx.box(XI1 - 0.72, XI1 - 0.70, y0 + 0.05, y1 - 0.05, 0.86, 0.95, 3)                # control panel
    lu = MB()
    _uppers(lu, lu, Face('Y', XI1, -1), ly0 + 0.02, ly1 - 0.02, z0=1.45, z1=2.30, n=2, depth=0.33)
    _up(lu.build("LaundryUppers", [M['cab_white']]))
    _up(fx.build("PowderLaundryFixtures", [M['porcelain'], M['chrome'], M['washer_white'], M['app_black']], smooth=True))


def build(M):
    mats(M)
    kit.skins(M)
    L2 = [r[:4] for k, r in ROOMS.items() if abs(r[4] - Z2) < 0.01] + [(SX0, SX1, 3.87, LF_TOP), (X_GRM, SX0, 3.87, LF_TOP)]
    kit.floor(M, L2, Z2, 'lvp', "Floor_L2")
    kit.ceiling(M, [r[:4] for k, r in ROOMS.items() if abs(r[4] - Z2) < 0.01] + [(SX0, SX1, 3.87, LF_TOP)], Z_C2 - 0.015, "Ceiling_L2")
    kit.baseboards(M, Z2, "Baseboards_L2")
    for (n, hinge, swing, deg) in (('powder_door', 'a0', -1, 0.0), ('laundry_door', 'a1', -1, 0.0)):
        kit.interior_door(M, kit.opening_named(n), hinge=hinge, swing=swing, open_deg=deg)
    kitchen(M)
    dining_living(M)
    window_dressing(M)
    powder_laundry(M)
    cans = [(1.15, 1.20), (2.45, 1.10), (3.30, 2.30), (1.30, 3.90), (3.40, 4.10),
            (1.2, 5.6), (3.9, 5.6), (1.2, 7.6), (2.9, 7.6), (4.3, 7.6), (1.2, 9.5), (2.9, 9.5), (4.3, 9.5),
            (5.95, 2.1), (5.95, 3.3), (5.95, 4.2)]
    kit.downlights(M, cans, Z_C2 - 0.016, "Cans_L2", energy=14.0)
    kit.fill("L_Fill_Kitchen", 'kitchen', 60)
    kit.fill("L_Fill_Living", 'living', 60)
