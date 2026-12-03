"""11052 Bryce Way — the v2 film: ten shots cut together with short dissolves (~80 s), golden hour outside and in,
ending on the lane facade at dusk from photo 01's solved viewpoint (bpy-free).  The v1 continuous take is kept in
shots_v1_take.py.  Shot format: archviz/filmkit.py (wp evenly spaced in time; ease 0 = come to rest at the cut).

The dusk shot needs the dusk scene: build with BRYCE_DUSK=1 (house.setup_scene); every other shot uses BRYCE_GOLDEN=1."""
from .plan import Z1, Z2, Z3

TITLES = dict(main="11052 BRYCE WAY", sub="SAN DIEGO, CALIFORNIA", end="A TOWNHOME IN PACIFIC VILLAGE")
H1, H2, H3 = Z1 + 1.50, Z2 + 1.50, Z3 + 1.50
INT = dict(fstop=8, exp=0.3)

SHOTS = [
    dict(name='aerial', sec=10.0, lens=(24, 26), fstop=11, exp=0.1, caption=None, ease=(0.0, 0.7),
         wp=[((-30.0, 46.0, 32.0), (6.0, 5.0, 3.0)), ((-10.0, 31.0, 18.0), (5.0, 6.0, 3.0)), ((-2.5, 21.5, 12.5), (4.5, 8.0, 3.5))]),
    dict(name='paseo', sec=9.0, lens=(21, 21), fstop=10, exp=0.1, caption='THE PASEO ENTRY', ease=(0.7, 0.2),
         wp=[((-3.0, 14.1, 1.70), (6.0, 11.0, 2.0)), ((1.5, 13.9, 1.65), (5.0, 10.5, 1.9)), ((3.8, 13.4, 1.60), (4.5, 10.5, 1.7))]),
    dict(name='kitchen', sec=10.0, lens=(17, 17), caption='KITCHEN', ease=(0.4, 0.4),
         wp=[((4.60, 4.30, H2), (0.8, 1.6, Z2 + 1.15)), ((4.30, 2.90, H2), (0.3, 2.1, Z2 + 1.10)),
             ((4.15, 2.30, H2), (1.2, 0.2, Z2 + 1.30))], **INT),
    dict(name='living', sec=10.0, lens=(17, 17), caption='LIVING + DINING', ease=(0.4, 0.4),
         wp=[((4.00, 4.60, H2), (1.5, 7.5, Z2 + 1.00)), ((4.10, 6.60, H2), (1.0, 9.8, Z2 + 1.00)),
             ((4.30, 8.20, H2), (2.0, 10.6, Z2 + 1.10))], **INT),
    dict(name='lane', sec=7.0, lens=(18, 19), fstop=10, exp=0.5, caption='GARAGE + BALCONY', ease=(0.4, 0.4),
         wp=[((-1.4, -3.9, 1.55), (4.0, 1.2, 3.1)), ((-0.2, -4.6, 2.4), (4.7, 0.9, 4.1))]),
    dict(name='guest', sec=7.0, lens=(17, 17), caption='GUEST SUITE', ease=(0.4, 0.4),
         wp=[((3.50, 8.60, H1), (1.2, 10.6, Z1 + 1.10)), ((3.20, 9.30, H1), (0.5, 9.5, Z1 + 0.90))], **INT),
    dict(name='bed3', sec=7.0, lens=(17, 17), caption='BEDROOM THREE', ease=(0.4, 0.4),
         wp=[((4.25, 4.05, H3), (6.3, 1.4, Z3 + 1.00)), ((3.95, 3.40, H3), (6.3, 2.6, Z3 + 1.00))], **INT),
    dict(name='primary', sec=9.0, lens=(17, 17), caption='PRIMARY SUITE', ease=(0.4, 0.4),
         wp=[((3.75, 10.0, H3), (0.1, 8.0, Z3 + 1.20)), ((3.70, 8.60, H3), (0.1, 8.5, Z3 + 1.15)),
             ((3.65, 7.20, H3), (0.2, 9.3, Z3 + 1.10))], **INT),
    dict(name='pbath', sec=6.0, lens=(16, 16), caption='PRIMARY BATH', ease=(0.4, 0.4),
         wp=[((3.15, 6.05, H3), (1.4, 4.42, Z3 + 1.25)), ((2.95, 5.75, H3), (0.6, 4.60, Z3 + 1.15))], **INT),
    dict(name='dusk', sec=10.0, lens=(19, 20), fstop=11, exp=1.3, caption=None, ease=(0.5, 0.0),
         wp=[((15.5, -17.5, 1.50), (11.0, -5.5, 2.6)), ((13.8, -14.4, 1.45), (10.5, -5.0, 2.9))]),
]
BY_NAME = {s['name']: s for s in SHOTS}
