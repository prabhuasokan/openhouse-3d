"""L3 — the primary suite on the paseo side (photos 13-16: carpet, a dark accent wall with battens behind the bed,
ceiling fan, window pair, dresser + TV, walk-in closets, the bath with a double vanity and a glass shower), bedroom 3
on the lane side (photos 17-19: yellow accent wall over white beadboard wainscot, window pair toward the lane, a
sliding-door closet) with its bath (photo 21: grey vanity, tub-shower with a patterned curtain), and the hall."""
import math
from .plan import *
from archviz.mesh import MB
from archviz.cladding import Face
from archviz import stagekit as sk
from archviz.lights import add_light
from archviz import parts
from archviz import furnish as fu
from . import kit
from .interior_l2 import mats


def build(M):
    mats(M)
    carpeted = [ROOMS[k][:4] for k in ('bed3', 'closet3', 'bed_p', 'wic_a', 'wic_b', 'hall3')]
    tiled = [ROOMS[k][:4] for k in ('bath3', 'bath_p')]
    kit.floor(M, carpeted, Z3, 'carpet_l3', "Floor_L3")
    kit.floor(M, tiled, Z3, 'lvp', "Floor_L3_Baths")
    kit.ceiling(M, carpeted + tiled + [(SX0, SX1, UF_TOP, UF_LAND[2])], Z_C3 - 0.015, "Ceiling_L3")
    kit.baseboards(M, Z3, "Baseboards_L3")
    for (n, hinge, swing, deg) in (('bed3_door', 'a0', -1, 80.0), ('bath3_door', 'a0', 1, 70.0), ('bath_p_open', 'a0', 1, 0.0),
                                   ('bed_p_door', 'a1', 1, 80.0), ('wic_a_door', 'a0', 1, 70.0), ('wic_b_open', 'a0', 1, 0.0)):
        if n.endswith('_open'):
            continue
        kit.interior_door(M, kit.opening_named(n), hinge=hinge, swing=swing, open_deg=deg)
    # primary bed against the -X party wall, facing +X (photos 13, 14); accent wall with vertical battens
    acc = MB()
    bed_y = 8.45
    acc.box(XI0, XI0 + 0.006, 6.55, YI1 - 0.02, Z3 + 0.12, Z_C3 - 0.02, 0)
    for yy in (7.05, 7.25, 9.65, 9.85):
        acc.box(XI0 + 0.006, XI0 + 0.03, yy - 0.025, yy + 0.025, Z3 + 0.12, Z_C3 - 0.02, 0)
    acc.build("AccentWall_Primary", [M['accent_brown']])
    bd = MB()
    parts.bed(bd, XI0 + 1.22, bed_y, rot=math.pi / 2, z=0.0, w=1.65, l=2.15, mi_frame=0, mi_linen=1, mi_pillow=1, mi_throw=2)
    bd.build("Bed_Primary", [M['oak_light'], M['linen_white'], M['throw']], smooth=True, bevel=0.01).location.z = Z3
    ns = MB()
    for yy in (bed_y - 1.25, bed_y + 1.25):
        parts.nightstand(ns, XI0 + 0.28, yy, z=0.0, w=0.55, d=0.42, h=0.62, mi=0)
        parts.lamp(ns, XI0 + 0.28, yy, 0.62, mi_base=1, mi_shade=2)
    ns.build("Nightstands", [M['cab_white'], M['ceramic_cream'], M['lampshade']], smooth=True).location.z = Z3
    fan = MB()
    fu.hugger_fan(fan, fan, fan, 2.2, 8.45, Z_C3 - 0.015, blade_r=0.66, n_blades=5, lights=1, mi=0, mi_blade=1, mi_glass=2)
    fan.build("Fan_Primary", [M['black_leg'], M['table_wood'], M['globe_glass']])
    # bedroom 3: yellow accent wall + beadboard wainscot on the -X wall, a bed (photos 18, 19)
    b3 = ROOMS['bed3']
    w3 = MB()
    w3.box(XI1 - 0.006, XI1, b3[2], b3[3], Z3 + 1.12, Z_C3 - 0.02, 0)                 # the +X party wall (photo 18)
    w3.build("AccentWall_Bed3", [M['accent_yellow']])
    wb = MB()
    for k in range(int((b3[3] - b3[2]) / 0.1)):
        yy = b3[2] + 0.05 + k * 0.1
        wb.box(XI1 - 0.012, XI1, yy - 0.048, yy + 0.048, Z3, Z3 + 1.10, 0)
    wb.box(XI1 - 0.03, XI1, b3[2], b3[3], Z3 + 1.10, Z3 + 1.14, 0)
    wb.build("Beadboard_Bed3", [M['trim_white']])
    bb = MB()
    parts.bed(bb, XI1 - 1.17, (b3[2] + b3[3]) / 2 + 0.2, rot=-math.pi / 2, z=0.0, w=1.05, l=2.0, mi_frame=0, mi_linen=1, mi_pillow=1, mi_throw=2)
    bb.build("Bed_3", [M['oak_light'], M['linen_white'], M['throw']], smooth=True, bevel=0.01).location.z = Z3
    baths(M)
    staging(M)
    cans = [(1.3, 5.3), (2.6, 5.3), (4.1, 5.2), (5.95, 5.2), (5.0, 3.0), (3.6, 2.5), (1.3, 1.8), (1.4, 7.2), (3.2, 7.2),
            (5.0, 10.0), (4.85, 7.9)]
    kit.downlights(M, cans, Z_C3 - 0.016, "Cans_L3", energy=16.0)
    for (room, e) in (('bed_p', 140), ('bed3', 110), ('bath_p', 50), ('bath3', 40), ('hall3', 40), ('wic_a', 20), ('wic_b', 20)):
        kit.fill(f"L_Fill_{room}", room, e)


def _lift(ob, z=Z3):
    ob.location.z += z
    return ob


def baths(M):
    """Primary bath (photo 16): a glass walk-in shower at the -X end, a double vanity with a wide mirror on the -Y wall,
    the toilet by the +X wall.  Bath 3 (photo 21): a tub-shower on the -X wall with a patterned curtain, a grey vanity
    under the mirror on the +Y wall, the toilet by the window."""
    cab, top, sink, hw, fx, tile, glass, mir = (MB() for _ in range(8))
    x0, x1, y0, y1 = ROOMS['bath_p'][:4]
    sx1 = x0 + 1.15                                                      # shower x0 .. sx1, full depth
    tile.box(x0, x0 + 0.012, y0, y1, 0.0, 2.35, 1)                       # tiled shower walls
    tile.box(x0, sx1, y0, y0 + 0.012, 0.0, 2.35, 0)
    tile.box(x0, sx1, y1 - 0.012, y1, 0.0, 2.35, 0)
    fx.box(x0 + 0.012, sx1, y0 + 0.012, y1 - 0.012, 0.0, 0.06, 1)        # shower pan
    glass.box(sx1 - 0.005, sx1 + 0.005, y0 + 0.012, y1 - 0.75, 0.06, 2.0, 0)   # fixed glass panel
    glass.box(sx1 - 0.005, sx1 + 0.005, y1 - 0.74, y1 - 0.02, 0.06, 2.0, 0)    # glass door
    hw.box(sx1 - 0.02, sx1 + 0.02, y1 - 0.70, y1 - 0.68, 1.0, 1.25, 0)
    hw.tube((x0 + 0.02, (y0 + y1) / 2, 2.0), (x0 + 0.30, (y0 + y1) / 2, 2.0), 0.012, 0.012, mi=0)
    hw.cylinder(x0 + 0.30, (y0 + y1) / 2, 1.93, 1.98, 0.10, seg=20, mi=0)
    f = Face('X', y0, +1)
    kit.vanity(cab, top, sink, hw, f, sx1 + 0.12, sx1 + 1.72, basins=(sx1 + 0.52, sx1 + 1.32))
    mir.box(sx1 + 0.12, sx1 + 1.72, y0 + 0.002, y0 + 0.012, 1.05, 2.05, 0)
    kit.toilet(fx, x1 - 0.02, y1 - 0.55, '-X')
    # bath 3
    b0, b1, c0, c1 = ROOMS['bath3'][:4]
    fx.box(b0, b0 + 0.78, c0, c0 + 1.55, 0.0, 0.56, 1)                   # alcove tub (apron front)
    fx.box(b0 + 0.08, b0 + 0.70, c0 + 0.08, c0 + 1.47, 0.40, 0.561, 0)
    tile.box(b0, b0 + 0.012, c0, c0 + 1.55, 0.56, 2.0, 1)
    tile.box(b0, b0 + 0.78, c0, c0 + 0.012, 0.56, 2.0, 0)
    tile.box(b0, b0 + 0.78, c0 + 1.55, c0 + 1.562, 0.56, 2.0, 0)
    cur = MB()
    sk.shower_curtain(cur, 'Y', c0 + 0.02, c0 + 1.53, b0 + 0.76, 2.0, 0.62, gathered=0.35, folds=12, mi=0, mi_ring=1, seed=4)
    _lift(cur.build("ShowerCurtain_Bath3", [M['curtain_pattern'], M['chrome']], smooth=True))
    f3 = Face('X', c1, -1)
    kit.vanity(cab, top, sink, hw, f3, b0 + 1.05, b0 + 1.95, basins=(b0 + 1.5,), depth=0.53)
    mir.box(b0 + 1.1, b0 + 1.9, c1 - 0.012, c1 - 0.002, 1.05, 1.95, 0)
    kit.toilet(fx, b1 - 0.02, c0 + 0.45, '-X')
    tw = MB()                                                            # towels on a bar by the shower, a folded stack
    tw.tube((x1 - 0.02, y0 + 0.35, 1.25), (x1 - 0.02, y0 + 1.05, 1.25), 0.01, 0.01, mi=1)
    tw.rbox(x1 - 0.06, x1 - 0.02, y0 + 0.42, y0 + 0.98, 0.78, 1.26, r=0.01, mi=0)
    for k in range(3):
        tw.rbox(sx1 + 1.30, sx1 + 1.62, y0 + 0.05, y0 + 0.30, 0.86 + k * 0.045, 0.90 + k * 0.045, r=0.012, mi=0)
    _lift(tw.build("Towels_PrimaryBath", [M['towel'], M['chrome']], smooth=True))
    from archviz import plants
    plants.potted("Plant_PrimaryBath", (sx1 + 0.25, y0 + 0.25, Z3 + 0.86), kind='fern', height=0.22, pot='concrete', seed=12)
    for mb_, nm, mt in ((cab, "BathCabinets_L3", [M['cab_white'], M['app_black']]), (top, "BathTops_L3", [M['quartz']]),
                        (sink, "BathSinks_L3", [M['porcelain']]), (hw, "BathHardware_L3", [M['chrome']]),
                        (fx, "BathFixtures_L3", [M['porcelain'], M['tile_white']]),
                        (tile, "BathTile_L3", [M['tile_white'], M['tile_white_y']]),
                        (glass, "ShowerGlass_L3", [M['glass']]), (mir, "BathMirrors_L3", [M['mirror_glass']])):
        _lift(mb_.build(nm, mt, smooth=nm.startswith("BathFixtures")))


def staging(M):
    """Primary: wire wall art over the bed, a white dresser + TV on the +X wall, patterned drapes (photos 13-15).
    Bedroom 3: a rug, a cube shelf with baskets, framed prints on the yellow wall, a nightstand + lamp, pink drapes
    (photos 18, 19)."""
    art = MB()
    bed_y = 8.45
    for k in range(9):                                                     # wire lattice art (thin brushed bars)
        yy = bed_y - 0.40 + k * 0.10
        art.box(XI0 + 0.03, XI0 + 0.04, yy - 0.004, yy + 0.004, 1.75 + 0.03 * (k % 3), 2.25 - 0.02 * (k % 2), 0)
    for k in range(6):
        zz = 1.80 + k * 0.08
        art.box(XI0 + 0.04, XI0 + 0.05, bed_y - 0.42 + 0.03 * (k % 2), bed_y + 0.42 - 0.02 * (k % 3), zz - 0.004, zz + 0.004, 0)
    _lift(art.build("WireArt_Primary", [M['satin_nickel']]))
    dr = MB()
    sk.chest(dr, 4.05, 8.1, math.pi, 1.30, 0.46, 0.80, mi=0, mi_pull=1, drawers=3, feet='square', pulls='bar', split=True)
    tvm = MB()
    tvm.box(4.28, 4.30, 7.35, 8.85, 1.25, 2.10, 0)
    tvm.box(4.279, 4.28, 7.37, 8.83, 1.27, 2.08, 1)
    _lift(dr.build("Dresser_Primary", [M['cab_white'], M['satin_nickel']], smooth=True))
    _lift(tvm.build("TV_Primary", [M['app_black'], M['app_glass']]))
    # drapes either side of the primary window pair
    win = kit.opening_named('bed_p_win')
    dp = MB()
    for ac in (win['a0'] - 0.28, win['a1'] + 0.28):
        sk.sheer_tieback(dp, 'X', ac, YI1 - 0.12, -1, win['z1'] - Z3 + 0.15, 0.02, w=0.55, folds=9, mi=0, seed=int(ac * 7))
    _lift(dp.build("Drapes_Primary", [M['drape_pattern']]))
    # bedroom 3
    b3 = ROOMS['bed3']
    rug = MB()
    rug.box(b3[0] + 0.7, XI1 - 0.5, b3[2] + 0.5, b3[3] - 0.6, 0.0, 0.012, 0)
    _lift(rug.build("Rug_Bed3", [M['rug_geo']]))
    cs = MB()
    cx0, cx1 = b3[0] + 0.25, b3[0] + 1.35
    cs.box(cx0, cx1, b3[2] + 0.05, b3[2] + 0.40, 0.0, 0.72, 0)
    for i in range(3):
        for j in range(2):
            x = cx0 + 0.04 + i * 0.355
            cs.rbox(x, x + 0.32, b3[2] + 0.02, b3[2] + 0.36, 0.05 + j * 0.34, 0.33 + j * 0.34, r=0.02, mi=1)
    _lift(cs.build("CubeShelf_Bed3", [M['oak_light'], M['basket']], smooth=True))
    pr = MB()
    ymid = (b3[2] + b3[3]) / 2 + 0.2
    for k, dy in enumerate((-0.75, -0.25, 0.25, 0.75)):
        pr.box(XI1 - 0.03, XI1 - 0.006, ymid + dy - 0.17, ymid + dy + 0.17, 1.45, 1.80, 0)
        pr.box(XI1 - 0.031, XI1 - 0.03, ymid + dy - 0.14, ymid + dy + 0.14, 1.48, 1.77, 1 + k % 3)
    _lift(pr.build("Prints_Bed3", [M['oak_light'], M['art_dots'], M['art_abstract'], M['art_stripes']]))
    ns = MB()
    parts.nightstand(ns, XI1 - 0.3, ymid - 1.35, z=0.0, w=0.5, d=0.40, h=0.55, mi=0)
    parts.lamp(ns, XI1 - 0.3, ymid - 1.35, 0.55, mi_base=1, mi_shade=2)
    _lift(ns.build("Nightstand_Bed3", [M['oak_light'], M['ceramic_cream'], M['lampshade']], smooth=True))
    w3 = kit.opening_named('bed3_win')
    dp3 = MB()
    for ac in (w3['a0'] - 0.25, w3['a1'] + 0.25):
        sk.sheer_tieback(dp3, 'X', ac, Y_L3 + EWT + 0.12, 1, w3['z1'] - Z3 + 0.15, 0.02, w=0.45, folds=8, mi=0, seed=int(ac * 9))
    _lift(dp3.build("Drapes_Bed3", [M['drape_pink']]))
    for (x, y) in ((XI1 - 0.3, ymid - 1.35), (0.425, bed_y - 1.25), (0.425, bed_y + 1.25)):
        add_light(f"L_Lamp_{x:.1f}_{y:.1f}", 'POINT', (x, y, Z3 + 0.95), 8, color=(1.0, 0.78, 0.5), size=0.08)
