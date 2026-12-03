"""Site: the lane (asphalt motor court) with its concrete apron and garage planters, the walled entry patios with
their gates, the paseo walk and its hedge, and the rows across the lane and across the paseo as stucco massing with
tile roofs (photos 01, 29, 30, 37).  Plants: landscape.py."""
from .plan import *
from archviz.mesh import MB


def patio(M, x0, mirror, name):
    """A unit's entry patio: stucco wall (~1.05 m) with a black metal gate at the walk to the door (photo 30)."""
    f = (lambda a: x0 + W - a) if mirror else (lambda a: x0 + a)
    ga, gb = sorted((f(4.05), f(4.96)))
    xa, xb = x0 + 0.05, x0 + W - 0.05
    y1 = PATIO[1]
    w = MB()
    w.box(xa, ga - 0.08, y1 - 0.20, y1, Z_WALK, Z_WALK + PATIO_WALL_H, 0)
    w.box(gb + 0.08, xb, y1 - 0.20, y1, Z_WALK, Z_WALK + PATIO_WALL_H, 0)
    for xs in (xa, xb - 0.20):                                        # side walls between the neighbours' patios
        w.box(xs, xs + 0.20, D, y1, Z_WALK, Z_WALK + PATIO_WALL_H, 0)
    w.box(xa - 0.02, ga - 0.06, y1 - 0.22, y1 + 0.02, Z_WALK + PATIO_WALL_H, Z_WALK + PATIO_WALL_H + 0.05, 0)   # cap
    w.box(gb + 0.06, xb + 0.02, y1 - 0.22, y1 + 0.02, Z_WALK + PATIO_WALL_H, Z_WALK + PATIO_WALL_H + 0.05, 0)
    w.build(f"PatioWall_{name}", [M['stucco_trim']])
    p = MB()
    p.box(xa + 0.2, xb - 0.2, D, y1 - 0.2, Z_WALK - 0.1, Z_PATIO, 0)                    # patio slab
    p.box(ga - 0.08, gb + 0.08, D - 0.02, y1 + 0.3, Z_WALK - 0.1, Z_PATIO + 0.005, 0)   # walk to the door
    p.build(f"Patio_{name}", [M['concrete']])
    g = MB()                                                                            # gate: frame + pickets
    zg0, zg1 = Z_WALK + 0.06, Z_WALK + 1.12
    yg = y1 - 0.10
    for (xa_, xb_) in ((ga - 0.08, ga - 0.03), (gb + 0.03, gb + 0.08)):
        g.box(xa_, xb_, yg - 0.025, yg + 0.025, Z_WALK, zg1 + 0.03, 0)                  # posts
    n = int((gb - ga) / 0.10)
    if name == 'U2':                    # this unit's gate stands open into the patio (the film walks through it)
        L = gb - ga
        g.box(ga - 0.015, ga + 0.015, yg - L, yg, zg1 - 0.03, zg1, 0)
        g.box(ga - 0.015, ga + 0.015, yg - L, yg, zg0, zg0 + 0.03, 0)
        for i in range(1, n):
            y = yg - L * i / n
            g.box(ga - 0.008, ga + 0.008, y - 0.008, y + 0.008, zg0, zg1, 0)
    else:
        g.box(ga, gb, yg - 0.015, yg + 0.015, zg1 - 0.03, zg1, 0)
        g.box(ga, gb, yg - 0.015, yg + 0.015, zg0, zg0 + 0.03, 0)
        for i in range(1, n):
            x = ga + (gb - ga) * i / n
            g.box(x - 0.008, x + 0.008, yg - 0.008, yg + 0.008, zg0, zg1, 0)
    g.build(f"Gate_{name}", [M['rail']])


def neighbour_rows():
    """The facing rows as instances of this whole row (collection 'House': shells, windows, roofs, patios; interiors
    unlit): across the lane (garages facing ours, photo 29), across the paseo beyond the hedge and trees, and the next
    row to the left (photo 01's left edge).  Placement by eye from the aerials 31-36, not solved."""
    import math
    import bpy
    src = bpy.data.collections.get('House')
    coll = bpy.data.collections.get('Neighbours') or bpy.data.collections.new('Neighbours')
    if coll.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(coll)
    for (name, loc, rot) in (("Row_AcrossLane", (-5.0, -8.5, 0.0), math.pi), ("Row_AcrossLane2", (-38.4, -8.5, 0.0), math.pi),
                             ("Row_AcrossPaseo", (12.0, 38.8, 0.0), math.pi), ("Row_Left", (-36.5, 0.0, 0.0), 0.0)):
        ob = bpy.data.objects.new(name, None)
        ob.instance_type = 'COLLECTION'
        ob.instance_collection = src
        ob.location = loc
        ob.rotation_euler = (0.0, 0.0, rot)
        coll.objects.link(ob)


def hills(M):
    """Low chaparral hills on the horizon (the aerials 31-36: Black Mountain and the canyon slopes), a heightfield
    that stays flat within ~180 m and rises with smooth noise beyond."""
    import math
    import random
    rnd = random.Random(5)
    waves = [(rnd.uniform(0, 6.28), rnd.uniform(0.0015, 0.004), rnd.uniform(0, 6.28)) for _ in range(6)]
    def h(x, y):
        r = math.hypot(x - 6.0, y - 5.0)
        ramp = max(0.0, min(1.0, (r - 180.0) / 700.0))
        n = sum(math.sin(x * f * math.cos(a) + y * f * math.sin(a) + p) for (a, f, p) in waves) / len(waves)
        peak = 260.0 * math.exp(-(((x - 1400.0) / 700.0) ** 2 + ((y + 900.0) / 600.0) ** 2))   # the mountain to the NE/E
        return ramp * (70.0 + 60.0 * n) + peak * ramp
    N, R = 90, 2600.0
    vs, fs = [], []
    for j in range(N + 1):
        for i in range(N + 1):
            x, y = -R + 2 * R * i / N + 6.0, -R + 2 * R * j / N + 5.0
            vs.append((x, y, h(x, y) - 0.45))
    for j in range(N):
        for i in range(N):
            a = j * (N + 1) + i
            fs.append((a, a + 1, a + N + 2, a + N + 1))
    mb = MB()
    mb._add(vs, fs, 0)
    mb.build("Hills", [M['hill']], coll='Site', smooth=True)


def outdoor_staging(M):
    """Our balcony (photo 29): two black bistro chairs, a small round table, a potted plant; our patio (photo 30): a
    covered grill, two sling chairs and a side table."""
    from archviz import plants
    import math
    f = MB()
    zb = Z_BAL
    tx, ty = 4.55, 0.62
    f.cylinder(tx, ty, zb + 0.70, zb + 0.72, 0.30, seg=32, mi=0)
    f.cylinder(tx, ty, zb, zb + 0.70, 0.02, seg=10, mi=0)
    f.cylinder(tx, ty, zb, zb + 0.02, 0.20, seg=24, mi=0)
    for (cx, cy, rot) in ((3.95, 0.62, 0.0), (5.20, 0.62, math.pi)):
        for (dx, dy) in ((-0.2, -0.2), (0.2, -0.2), (-0.2, 0.2), (0.2, 0.2)):
            f.tube((cx + dx, cy + dy, zb), (cx + dx * 0.9, cy + dy * 0.9, zb + 0.45), 0.01, 0.01, mi=0)
        f.cylinder(cx, cy, zb + 0.44, zb + 0.47, 0.21, seg=24, mi=0)
        bx = cx - 0.2 * math.cos(rot)
        f.box(bx - 0.015, bx + 0.015, cy - 0.2, cy + 0.2, zb + 0.47, zb + 0.85, 0)
    # patio: grill under a cover, two sling chairs, a side table
    px, py = 1.0, D + 0.75
    f.rbox(px - 0.55, px + 0.55, py - 0.30, py + 0.30, Z_PATIO, Z_PATIO + 1.05, r=0.06, mi=1)
    for (cx, cy) in ((2.55, D + 1.25), (3.25, D + 1.25)):
        f.box(cx - 0.28, cx + 0.28, cy - 0.30, cy + 0.30, Z_PATIO + 0.38, Z_PATIO + 0.41, 2)
        f.box(cx - 0.28, cx + 0.28, cy + 0.26, cy + 0.30, Z_PATIO + 0.41, Z_PATIO + 0.85, 2)
        for (dx, dy) in ((-0.26, -0.28), (0.26, -0.28), (-0.26, 0.28), (0.26, 0.28)):
            f.box(cx + dx - 0.012, cx + dx + 0.012, cy + dy - 0.012, cy + dy + 0.012, Z_PATIO, Z_PATIO + 0.40, 0)
    f.cylinder(2.90, D + 0.75, Z_PATIO, Z_PATIO + 0.50, 0.20, seg=24, mi=0)
    f.build("OutdoorFurniture", [M['rail'], M['grill_cover'], M['fabric_grey']], smooth=True)
    plants.potted("Plant_Balcony", (6.05, 0.45, zb), kind='palm', height=1.0, pot='terracotta', seed=7)


def build(M):
    outdoor_staging(M)
    g = MB()
    g.box(-80, 90, -80, 90, -0.40, Z_LANE - 0.01, 0)
    g.build("Ground", [M['dry_lawn']], coll='Site')
    a = MB()
    a.box(ROW_X0 - 12.0, ROW_X1 + 12.0, LANE[0], LANE[1], Z_LANE - 0.1, Z_LANE, 0)
    a.box(9.0, ROW_X1 + 12.0, -24.0, LANE[0], Z_LANE - 0.1, Z_LANE, 0)          # the court widens past the facing row (p01)
    a.build("Lane", [M['asphalt']], coll='Site')
    c = MB()
    c.box(ROW_X0 - 0.2, UNITS[3][0], APRON[0], 0.0, Z_LANE - 0.1, Z_GAR, 0)
    c.box(UNITS[3][0], ROW_X1 + 0.2, APRON[0], UNITS[3][2], Z_LANE - 0.1, Z_GAR, 0)
    c.box(ROW_X0 - 12.0, ROW_X1 + 12.0, LANE[0] - 0.9, LANE[0], Z_LANE - 0.1, Z_GAR, 0)          # the facing row's apron
    c.box(ROW_X0 - 12.0, ROW_X1 + 12.0, (LANE[0] + LANE[1]) / 2 - 0.3, (LANE[0] + LANE[1]) / 2 + 0.3,
          Z_LANE - 0.1, Z_LANE + 0.003, 0)                                                        # ribbon gutter
    c.box(ROW_X0 - 1.0, ROW_X1 + 1.0, D, WALK[1] + 0.2, Z_WALK - 0.2, Z_WALK - 0.02, 1)           # paseo planting base
    c.box(ROW_X0 - 6.0, ROW_X1 + 6.0, WALK[0], WALK[1], Z_WALK - 0.2, Z_WALK, 0)                   # the walk
    c.build("Hardscape", [M['concrete'], M['mulch']], coll='Site')
    for (x0, mirror, ly, kind) in UNITS:
        patio(M, x0, mirror, f"U{UNITS.index((x0, mirror, ly, kind)) + 1}")
    neighbour_rows()
    hills(M)
