"""L1 — the garage (epoxy floor, drywall, the tankless water heater), the foyer and hall, the ground-floor ensuite
(photos 22-24: LVP floor, twin daybed, bath with a vanity and a glass shower) and its closet."""
import math
from .plan import *
from archviz.mesh import MB
from archviz.cladding import Face
from archviz.lights import add_light
from archviz import parts
from archviz import stagekit as sk
from . import kit
from .interior_l2 import mats


def build(M):
    mats(M)
    rooms = [r[:4] for k, r in ROOMS.items() if abs(r[4] - Z1) < 0.01]
    kit.floor(M, rooms, Z1, 'lvp', "Floor_L1")
    kit.floor(M, [ROOMS['garage'][:4]], Z_GAR + 0.005, 'epoxy', "Floor_Garage")
    kit.ceiling(M, rooms + [ROOMS['garage'][:4]], Z_C1 - 0.015, "Ceiling_L1")
    kit.baseboards(M, Z1, "Baseboards_L1", skip=[ROOMS['garage'][:4]])
    for (n, hinge, swing, deg) in (('garage_entry', 'a0', 1, 0.0), ('bed1_door', 'a0', 1, 75.0),
                                   ('bath1_door', 'a1', -1, 80.0), ('closet1_door', 'a0', -1, 0.0)):
        kit.interior_door(M, kit.opening_named(n), hinge=hinge, swing=swing, open_deg=deg)
    # the entry door's interior casing + the foyer window stool are in exterior.py; a daybed (photos 22, 23)
    fx = MB()
    bx0, bx1, by0, by1 = XI0 + 0.05, XI0 + 1.05, 8.9, 10.9 - 0.40
    fx.box(bx0, bx1, by0, by1, 0.20, 0.25, 0)                                    # trundle deck
    for (x, y) in ((bx0, by0), (bx1, by0), (bx0, by1), (bx1, by1)):
        fx.box(x - 0.03, x + 0.03, y - 0.03, y + 0.03, 0.0, 0.62 if x == bx0 else 0.45, 0)
    fx.box(bx0 - 0.03, bx0 + 0.03, by0, by1, 0.35, 0.62, 0)                     # back rail on the wall side
    fx.rbox(bx0 + 0.02, bx1 - 0.02, by0 + 0.02, by1 - 0.02, 0.25, 0.43, r=0.05, mi=1)  # mattress
    fx.box(bx0 + 0.05, bx1 - 0.05, by0 + 0.05, by1 - 0.05, 0.05, 0.19, 2)       # trundle
    fx.build("Daybed", [M['trim_white'], M['linen_white'], M['fabric_grey']]).location.z = Z1
    # bath 1: vanity + toilet + a glass shower (photo 24)
    b = ROOMS['bath1']
    v = MB()
    v.box(b[0] + 0.02, b[0] + 0.95, b[2] + 0.02, b[2] + 0.58, 0.10, 0.84, 0)
    v.box(b[0], b[0] + 0.97, b[2], b[2] + 0.60, 0.84, 0.87, 1)
    v.rcbox(b[0] + 0.48, b[2] + 0.30, 0.83, 0.42, 0.32, 0.04, r=0.01, mi=2)
    v.rcbox(b[1] - 0.40, b[2] + 0.35, 0.22, 0.36, 0.44, 0.40, r=0.08, mi=2)
    v.build("Bath1_Fixtures", [M['cab_white'], M['quartz'], M['porcelain']], smooth=True).location.z = Z1
    # guest suite dressing: sheer panels at the twin window, two striped lumbar pillows on the daybed (photos 22, 23)
    w1 = kit.opening_named('bed1_win')
    dp = MB()
    for ac in (w1['a0'] - 0.22, (w1['a0'] + w1['a1']) / 2, w1['a1'] + 0.22):
        sk.sheer_tieback(dp, 'X', ac, YI1 - 0.12, -1, w1['z1'] - Z1 + 0.12, 0.02, w=0.55, folds=9, mi=0, seed=int(ac * 11))
    dp.build("Drapes_Bed1", [M['sheer']]).location.z = Z1
    pl = MB()
    for yy in (9.55, 10.05):
        pl.pillow_sq(XI0 + 0.30, yy, 0.62, 0.48, 0.30, 0.13, 0, rot=math.pi / 2, pitch=-1.15, seed=int(yy * 10))
    pl.build("Pillows_Bed1", [M['pillow_stripe']], smooth=True).location.z = Z1
    kit.downlights(M, [(1.9, 9.3), (2.9, 7.1), (4.6, 7.6), (4.7, 9.7), (3.0, 3.0)], Z_C1 - 0.016, "Cans_L1", energy=16.0)
    for (room, e) in (('bed1', 100), ('bath1', 40), ('foyer', 50), ('hall1', 40)):
        kit.fill(f"L_Fill_{room}", room, e)
    add_light("L_Garage", 'POINT', (3.3, 3.0, Z_C1 - 0.2), 60, size=0.2)
