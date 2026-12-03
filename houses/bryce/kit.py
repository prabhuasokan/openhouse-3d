"""House-local finishing kit for the interiors: drywall skins on the inner faces of the stucco walls, floors and
ceilings per room, baseboards along every interior wall face (generated from plan.WALLS, skipping door openings,
stair wells and the garage), 2-panel interior doors with casings, shaker cabinet doors and recessed downlights.

Builders add to MB accumulators or build named objects; interior_l1/l2/l3 call them with their own room lists."""
from .plan import *
from archviz.mesh import MB
from archviz.cladding import Face
from archviz.lights import add_light
from archviz import parts

LEVELS = (Z1, Z2, Z3)
BB_H, BB_T = 0.115, 0.013            # 4.5" baseboard (photos 04, 07, 22)
# floor holes per level (x0, x1, y0, y1): the stair wells, where no baseboard / floor may be placed
WELLS = {Z1: [(SX0, SX1, LF_TOP, LF_BOT)],
         Z2: [(SX0, SX1, LF_TOP, UF_LAND[2])],
         Z3: [(SX0, SX1, UF_TOP, UF_LAND[2])]}


def _inside(x, y, rect, pad=0.0):
    x0, x1, y0, y1 = rect[:4]
    return x0 - pad <= x <= x1 + pad and y0 - pad <= y <= y1 + pad


def _faces_of(w):
    """(Face, side point offset) for each interior-visible face of a wall dict."""
    out = []
    if w['kind'] == 'int':
        out.append(Face(w['along'], w['b0'], -1))
        out.append(Face(w['along'], w['b1'], +1))
    else:
        out.append(Face(w['along'], w['b1'] if w['out'] < 0 else w['b0'], -w['out']))
    return out


def wall_faces():
    """Every interior-visible wall face as (face, a0, a1, z0, z1, wall) incl. the party walls' inner faces."""
    fs = []
    for w in WALLS:
        for f in _faces_of(w):
            fs.append((f, w['a0'], w['a1'], w['z0'], w['z1'], w))
    for (b, out) in ((XI0, +1), (XI1, -1)):
        pw = dict(along='Y', a0=YI0, a1=YI1, b0=b - 0.1, b1=b, z0=Z_GAR, z1=Z_PLATE, kind='party', name='party')
        fs.append((Face('Y', b, out), YI0, YI1, Z_GAR, Z_PLATE, pw))
    return fs


def _cut(spans, a0, a1):
    res = []
    for (s0, s1) in spans:
        if a1 <= s0 or a0 >= s1:
            res.append((s0, s1)); continue
        if a0 > s0:
            res.append((s0, a0))
        if a1 < s1:
            res.append((a1, s1))
    return res


def baseboards(M, level, name, skip=()):
    """Baseboards on every wall face at floor `level`, minus door openings, wells, garage faces and `skip` rects."""
    mb = MB()
    for (f, a0, a1, z0, z1, w) in wall_faces():
        if not (z0 <= level + 0.01 and z1 >= level + BB_H):
            continue
        # the room side of the face must be a floor at this level (not the garage, not a well, not outdoors)
        spans = [(a0, a1)]
        for o in OPENINGS:
            if o['along'] == f.along and abs(o['b'] - (w['b0'] + w['b1']) / 2) < 0.2 and o['z0'] <= level + 0.05 \
                    and o['kind'] in ('door_int', 'entry', 'glass_door', 'garage_door'):
                spans = _cut(spans, o['a0'], o['a1'])
        for (s0, s1) in spans:
            n = max(1, int((s1 - s0) / 0.25))
            seg = [s0 + (s1 - s0) * i / n for i in range(n + 1)]
            run = []
            for i in range(n):                                     # keep the parts whose room side is real floor
                am = (seg[i] + seg[i + 1]) / 2
                x, y, _ = f.p(am, 0.08, level)
                ok = any(_inside(x, y, r) and abs(r[4] - level) < 0.02 for r in ROOMS.values())
                ok = ok or _inside(x, y, (SX0, SX1, 3.87, LF_TOP)) and level == Z2
                ok = ok and not any(_inside(x, y, h) for h in WELLS.get(level, ())) and \
                    not any(_inside(x, y, h) for h in skip)
                run.append(ok)
            i = 0
            while i < n:
                if run[i]:
                    j = i
                    while j + 1 < n and run[j + 1]:
                        j += 1
                    f.box(mb, seg[i], seg[j + 1], 0.0, BB_T, level, level + BB_H, 0)
                    i = j + 1
                else:
                    i += 1
    mb.build(name, [M['trim_white']])


def skins(M):
    """Drywall on the inner faces of the stucco walls (holes for the openings) and at the window heads."""
    from archviz.cladding import holed_wall
    mb = MB()
    for w in WALLS:
        if w['kind'] != 'stucco':
            continue
        holes = holes_for(w)
        t = 0.012
        if w['out'] < 0:
            holed_wall(mb, w['along'], w['a0'], w['a1'], w['b1'], w['b1'] + t, max(w['z0'], Z_GAR), w['z1'], holes=holes)
        else:
            holed_wall(mb, w['along'], w['a0'], w['a1'], w['b0'] - t, w['b0'], max(w['z0'], Z_GAR), w['z1'], holes=holes)
    mb.build("Skins", [M['drywall']])


def floor(M, rects, level, mat, name, t=0.015):
    mb = MB()
    for (x0, x1, y0, y1) in rects:
        mb.box(x0, x1, y0, y1, level - t, level, 0)
    return mb.build(name, [M[mat]])


def ceiling(M, rects, z, name):
    mb = MB()
    for (x0, x1, y0, y1) in rects:
        mb.box(x0, x1, y0, y1, z, z + 0.015, 0)
    mb.build(name, [M['ceiling_white']])


def downlights(M, pts, z, name, energy=18.0, lights=True):
    """6" recessed cans: a white trim ring + a warm emissive lens, with a spot per can (photos 02-12 show them lit)."""
    mb = MB()
    for (x, y) in pts:
        mb.cylinder(x, y, z - 0.006, z + 0.001, 0.085, seg=20, mi=0)
        mb.cylinder(x, y, z - 0.008, z - 0.005, 0.062, seg=20, mi=1)
        if lights:
            add_light(f"L_{name}_{x:.1f}_{y:.1f}", 'SPOT', (x, y, z - 0.03), energy, color=(1.0, 0.91, 0.80), size=0.05)
    mb.build(name, [M['trim_white'], M['emit_down']])


def shaker(f, mb, a0, a1, z0, z1, mi=0, t=0.019, rail=0.065):
    """Flat-panel shaker door / drawer front on a Face: frame proud of a recessed centre panel (no coplanar faces)."""
    f.box(mb, a0, a1, 0.0, t - 0.008, z0, z1, mi)                          # panel plane
    f.box(mb, a0, a0 + rail, t - 0.008, t, z0, z1, mi)                    # stiles
    f.box(mb, a1 - rail, a1, t - 0.008, t, z0, z1, mi)
    r = min(rail, (z1 - z0) / 3)
    f.box(mb, a0 + rail, a1 - rail, t - 0.008, t, z0, z0 + r, mi)         # rails
    f.box(mb, a0 + rail, a1 - rail, t - 0.008, t, z1 - r, z1, mi)


def pull(f, mb, a, z, vertical=False, length=0.128, mi=0):
    """Bar pull (brushed nickel / black): two posts and a bar, projecting from a front at d = 0.019."""
    d0 = 0.019
    if vertical:
        for zz in (z - length / 2, z + length / 2):
            f.box(mb, a - 0.005, a + 0.005, d0, d0 + 0.03, zz - 0.005, zz + 0.005, mi)
        f.box(mb, a - 0.006, a + 0.006, d0 + 0.026, d0 + 0.038, z - length / 2 - 0.02, z + length / 2 + 0.02, mi)
    else:
        for aa in (a - length / 2, a + length / 2):
            f.box(mb, aa - 0.005, aa + 0.005, d0, d0 + 0.03, z - 0.005, z + 0.005, mi)
        f.box(mb, a - length / 2 - 0.02, a + length / 2 + 0.02, d0 + 0.026, d0 + 0.038, z - 0.006, z + 0.006, mi)


def interior_door(M, o, hinge='a0', swing=1, open_deg=0.0, name=None, casing=True, style='two'):
    """A 6'8" two-panel interior door in plan opening `o`: jamb liners, casings both sides, the leaf (its own object,
    rotated `open_deg` about the hinge toward side `swing` = +1 / -1 of the wall), lever."""
    import math
    wall = next((w for w in WALLS if w['along'] == o['along'] and w['b0'] - 0.01 <= o['b'] <= w['b1'] + 0.01
                 and w['a0'] <= o['a0'] and w['a1'] >= o['a1'] and w['z0'] <= o['z0'] + 0.01), None)
    b0, b1 = (wall['b0'], wall['b1']) if wall else (o['b'] - 0.06, o['b'] + 0.06)
    fr = MB()
    f0 = Face(o['along'], b0, -1)
    f1 = Face(o['along'], b1, +1)
    depth = b1 - b0
    a0, a1, z0, z1 = o['a0'], o['a1'], o['z0'], o['z1']
    f1.box(fr, a0, a0 + 0.016, -depth, 0.0, z0, z1, 0)                     # jamb liners
    f1.box(fr, a1 - 0.016, a1, -depth, 0.0, z0, z1, 0)
    f1.box(fr, a0, a1, -depth, 0.0, z1 - 0.016, z1, 0)
    if casing:
        cw = 0.066
        for f in (f0, f1):
            f.box(fr, a0 - cw, a0, 0.0, 0.016, z0, z1 + cw, 0)
            f.box(fr, a1, a1 + cw, 0.0, 0.016, z0, z1 + cw, 0)
            f.box(fr, a0 - cw, a1 + cw, 0.0, 0.016, z1, z1 + cw, 0)
    fr.build(f"DoorFrame_{o['name']}", [M['trim_white']])
    # the leaf in its own frame at the hinge, so the film / stills can swing it
    lf = MB()
    lw, lt = a1 - a0 - 0.02, 0.035
    lf.box(0.0, lw, -lt / 2, lt / 2, 0.0, z1 - z0 - 0.02, 0)
    for (r0, r1) in ((0.07, 0.42), (0.50, 0.93)):                           # two recessed panels, both faces
        for s in (-1, 1):
            zz0, zz1 = (z1 - z0) * r0, (z1 - z0) * r1
            lf.box(0.11, lw - 0.11, s * (lt / 2 - 0.004), s * (lt / 2 + 0.001), zz0 + 0.05, zz0 + 0.056, 0)
            lf.box(0.11, lw - 0.11, s * (lt / 2 - 0.004), s * (lt / 2 + 0.001), zz1 - 0.056, zz1 - 0.05, 0)
            lf.box(0.11, 0.116, s * (lt / 2 - 0.004), s * (lt / 2 + 0.001), zz0 + 0.05, zz1 - 0.05, 0)
            lf.box(lw - 0.116, lw - 0.11, s * (lt / 2 - 0.004), s * (lt / 2 + 0.001), zz0 + 0.05, zz1 - 0.05, 0)
    for s in (-1, 1):                                                        # lever handles
        lf.box(lw - 0.07, lw - 0.05, s * lt / 2, s * (lt / 2 + 0.05), 0.95, 0.97, 1)
        lf.box(lw - 0.13, lw - 0.05, s * (lt / 2 + 0.045), s * (lt / 2 + 0.06), 0.95, 0.965, 1)
    ob = lf.build(name or f"Door_{o['name']}", [M['door_white'], M['satin_nickel']])
    hx = a0 + 0.01 if hinge == 'a0' else a1 - 0.01
    ang = math.radians(open_deg) * swing * (1 if hinge == 'a0' else -1)
    if o['along'] == 'X':
        ob.location = (hx, o['b'], z0 + 0.01)
        ob.rotation_euler = (0, 0, (0 if hinge == 'a0' else math.pi) + ang)
    else:
        ob.location = (o['b'], hx, z0 + 0.01)
        ob.rotation_euler = (0, 0, (math.pi / 2 if hinge == 'a0' else -math.pi / 2) - ang)
    return ob


def opening_named(n):
    return next(o for o in OPENINGS if o['name'] == n)


def fill(name, room, energy):
    """Soft area fill at the ceiling of a room (<= ~30 % of the fixtures' light, lessons.md)."""
    from archviz.lights import area_light
    x0, x1, y0, y1, zf, zc = ROOMS[room]
    area_light(name, ((x0 + x1) / 2, (y0 + y1) / 2, zc - 0.05), (max(0.5, (x1 - x0) * 0.7), max(0.5, (y1 - y0) * 0.7)), energy)


__all__ = ['baseboards', 'skins', 'floor', 'ceiling', 'downlights', 'shaker', 'pull', 'interior_door', 'opening_named',
           'fill', 'parts', 'LEVELS', 'WELLS']


# ---------------------------------------------------------------- bath fixtures (z relative to the floor; callers lift)
def toilet(mb, x, y, face, mi=0):
    """Two-piece toilet against a wall; `face` = direction it faces: '+X', '-X', '+Y', '-Y'."""
    import math
    rot = {'+X': 0.0, '-X': math.pi, '+Y': math.pi / 2, '-Y': -math.pi / 2}[face]
    c, s = math.cos(rot), math.sin(rot)
    P = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    bx, by = P(0.30, 0.0)
    mb.rcbox(bx, by, 0.19, 0.40, 0.36, 0.38, r=0.10, mi=mi, rot=rot)                 # bowl
    mb.rcbox(bx + 0.02 * c, by + 0.02 * s, 0.40, 0.46, 0.38, 0.035, r=0.015, mi=mi, rot=rot)   # seat + lid
    tx, ty = P(0.09, 0.0)
    mb.rcbox(tx, ty, 0.62, 0.18, 0.46, 0.38, r=0.03, mi=mi, rot=rot)                  # tank


def vanity(cab, top, sink, hw, f, a0, a1, basins=(), depth=0.56, h=0.86, mi=0):
    """Bath vanity on Face f (d into the room): shaker doors / drawers, a quartz top, undermount basins at the given
    a positions, a faucet behind each basin."""
    f.box(cab, a0, a1, 0.0, depth - 0.02, 0.10, h - 0.03, mi)
    f.box(cab, a0 + 0.003, a1 - 0.003, 0.0, depth - 0.08, 0.0, 0.10, 1)
    fd = Face(f.along, f.b + f.out * (depth - 0.02), f.out)
    n = max(1, round((a1 - a0) / 0.46))
    w = (a1 - a0) / n
    for i in range(n):
        c0, c1 = a0 + i * w + 0.003, a0 + (i + 1) * w - 0.003
        shaker(fd, cab, c0, c1, 0.13, h - 0.06)
        pull(fd, hw, c1 - 0.05 if i % 2 == 0 else c0 + 0.05, h - 0.2, vertical=True)
    f.box(top, a0 - 0.01, a1 + 0.01, 0.0, depth + 0.02, h - 0.03, h, 0)
    for am in basins:
        x, y, z = f.p(am, depth * 0.55, h - 0.005)
        sink.lathe(x, y, z - 0.14, [(0.0, 0.0), (0.16, 0.02), (0.20, 0.10), (0.21, 0.14)], seg=24, mi=0, ry=0.75)
        fx, fy, _ = f.p(am, 0.07, h)
        parts.faucet(hw, fx, fy, h, h=0.24, mi=0, reach=0.14, dir=(f.out if f.along == 'Y' else 0, f.out if f.along == 'X' else 0))
