"""11052 Bryce Way — one continuous ~64-second golden-hour take (bpy-free).

Over the paseo row -> down the sunlit paseo walk -> through the gate and the front door -> up the lower flight of
the scissor stair -> the kitchen, island and sink window -> past the dining table -> the living room -> up the upper
flight from the living room's corner -> the L3 hall -> the primary bedroom, ending on its window over the paseo.
One camera, no cuts; keys are timed in seconds in plan.py coordinates (archviz.film interpolates them)."""
from .plan import Z1, Z2, Z3, Z_LAND

TITLES = dict(main="11052 BRYCE WAY", sub="SAN DIEGO, CALIFORNIA", end="A TOWNHOME IN PACIFIC VILLAGE")

H1, H2, H3 = Z1 + 1.55, Z2 + 1.55, Z3 + 1.55


def K(t, cam, tgt, lens, fstop, exp, label=''):
    return dict(t=t, cam=cam, tgt=tgt, lens=lens, fstop=fstop, exp=exp, label=label)


LF = lambda y: Z1 + (8.918 - y) / 0.254 * 0.186 + 1.55            # eye height over the lower flight at y
UF = lambda y: Z_LAND + (9.35 - y) / 0.254 * 0.194 + 1.50         # ... over the upper run

_KEYS = [
    # ---- the paseo at golden hour
    K(0.0,  (-12.0, 30.0, 15.0), (5.0, 8.0, 5.0),        24, 11, 0.1, 'over the paseo row'),
    K(3.5,  (-6.5, 22.5, 8.5),   (4.0, 9.0, 3.5),        23, 11, 0.1, 'descending toward the row'),
    K(7.0,  (-2.5, 14.2, 2.6),   (4.0, 10.0, 2.2),       22, 11, 0.1, 'down to the walk'),
    K(9.5,  (2.2, 13.9, 1.65),   (4.6, 10.3, 1.7),       21, 10, 0.1, 'along the walk to the gate'),
    K(11.3, (4.5, 13.3, 1.62),   (4.52, 9.0, 1.6),       21, 9, 0.1, 'the gate and the front door (opening)'),
    K(13.3, (4.52, 11.5, H1),    (4.6, 8.5, H1),         20, 8, 0.2, 'across the patio'),
    K(15.0, (4.55, 10.2, H1),    (5.6, 8.4, H1 + 0.3),   18, 8, 0.3, 'through the door'),
    # ---- the lower flight (rises toward the lane)
    K(17.0, (5.9, 9.6, H1),      (5.98, 6.5, H1 + 1.2),  18, 8, 0.3, 'at the stair foot, looking up'),
    K(20.6, (5.98, 6.4, LF(6.4)), (5.98, 3.5, H2 + 0.1), 18, 8, 0.3, 'climbing'),
    K(22.4, (5.98, 4.6, H2 - 0.05), (5.0, 3.3, H2 - 0.05), 18, 8, 0.3, 'the top'),
    K(24.2, (5.3, 4.25, H2),     (2.5, 2.6, Z2 + 1.2),   17, 8, 0.3, 'turning into the great room'),
    # ---- kitchen
    K(26.2, (4.45, 4.0, H2),     (0.8, 1.8, Z2 + 1.15),  17, 8, 0.3, 'the kitchen'),
    K(28.8, (4.25, 2.6, H2),     (0.3, 2.1, Z2 + 1.10),  17, 8, 0.3, 'the island and the range wall'),
    K(31.2, (4.15, 2.1, H2),     (1.6, 0.2, Z2 + 1.35),  17, 8, 0.3, 'the sink window'),
    K(33.4, (4.15, 2.4, H2),     (0.8, 5.0, Z2 + 1.20),  17, 8, 0.3, 'turning'),
    K(35.6, (4.05, 3.7, H2),     (2.2, 8.0, Z2 + 1.10),  17, 8, 0.3, 'toward the dining room'),
    # ---- dining + living
    K(38.6, (3.95, 6.3, H2),     (1.0, 9.6, Z2 + 1.00),  17, 8, 0.3, 'past the dining table'),
    K(41.6, (4.25, 7.9, H2),     (2.0, 10.6, Z2 + 1.10), 17, 8, 0.3, 'the living room'),
    K(44.4, (4.1, 8.9, H2),      (3.8, 10.8, Z2 + 1.30), 17, 8, 0.3, 'its window'),
    K(46.6, (4.05, 9.5, H2 + 0.1), (5.6, 10.3, Z2 + 1.7), 17, 8, 0.3, 'toward the stair up'),
    # ---- the upper flight: three steps along +X, the landing, the run toward the lane
    K(48.8, (4.75, 9.97, H2 + 0.39), (6.4, 9.6, H2 + 0.9), 17, 8, 0.3, 'up the first steps'),
    K(50.8, (5.8, 9.95, Z_LAND + 1.5), (6.4, 8.2, Z_LAND + 1.9), 17, 8, 0.3, 'turning on the landing'),
    K(52.4, (5.98, 9.1, UF(9.1)), (5.98, 6.0, Z_LAND + 2.6), 17, 8, 0.3, 'up the run'),
    K(54.6, (5.98, 7.0, UF(7.0)), (5.9, 4.5, H3 + 0.1),   17, 8, 0.3, 'climbing'),
    K(56.4, (5.95, 5.6, H3),     (5.0, 4.4, H3),          17, 8, 0.3, 'the top'),
    K(58.6, (5.4, 5.35, H3),     (3.0, 6.2, Z3 + 1.35),   17, 8, 0.3, 'the upstairs hall'),
    # ---- the primary bedroom
    K(60.8, (4.1, 5.6, H3),      (3.9, 9.0, Z3 + 1.25),   17, 8, 0.3, 'at the bedroom door'),
    K(63.4, (3.9, 7.3, H3),      (1.4, 8.4, Z3 + 1.10),   17, 8, 0.3, 'the primary bedroom'),
    K(66.6, (3.6, 8.1, H3),      (2.2, 10.6, Z3 + 1.20),  18, 8, 0.3, 'toward the window'),
    K(70.0, (2.9, 8.8, H3),      (2.2, 14.0, Z3 + 1.10),  19, 8, 0.2, 'the view over the paseo'),
    K(72.5, (2.85, 9.05, H3),    (2.2, 15.0, Z3 + 1.10),  19, 8, 0.2, 'end'),
]
TAKE = dict(name='take', keys=_KEYS, door_t=11.2, door_secs=1.7, caption=None, exp=0.3, fstop=8, lens=(18, 18),
            sec=_KEYS[-1]['t'], wp=[])
SHOTS = [TAKE]
BY_NAME = {'take': TAKE, 'cinematic': TAKE}
