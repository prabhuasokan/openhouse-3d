"""Landscape (photos 01, 30, 37, 38, 39): strappy clumps in the planters between the garage doors, the planting strip
along the patio walls with agave-like clumps and half-barrel planters, the tall clipped hedge on the far side of the
paseo walk, street trees along the paseo and at the lane's open end.  Species are stand-ins with the photographed
habit (agapanthus-like strap leaves for the grasses / agaves), not identifications."""
from .plan import *
from archviz import plants
from archviz import trees
from archviz.mesh import MB


def build(M):
    # ---- lane: clumps at the stucco pilasters between the garage doors (photos 01, 39)
    g4 = UNITS[3][0]
    for i, x in enumerate((-W - 0.35, 0.0, W, 2 * W + 0.9, g4 + U4_W - 0.5)):
        plants.shrub(f"Lane_Clump_{i}", (x, -0.32, Z_GAR), r=0.42, h=0.75, kind='agapanthus', seed=11 + i)
    # ---- paseo: along the patio walls (photos 30, 37)
    yb = PATIO[1] + 0.25
    k = 0
    for (x0, mirror, ly, kind) in UNITS:
        f = (lambda a, x0=x0, m=mirror: x0 + W - a if m else x0 + a)
        for a in (0.9, 2.4, 6.0):
            plants.shrub(f"Paseo_Clump_{k}", (f(a), yb, Z_WALK), r=0.38, h=0.7, kind='agapanthus', seed=40 + k)
            k += 1
    # half-barrel planters by our gate (photo 37)
    bar = MB()
    for (x, y, r) in ((3.55, PATIO[1] + 0.35, 0.28), (3.05, PATIO[1] + 0.55, 0.24)):
        bar.cylinder(x, y, Z_WALK, Z_WALK + 0.38, r, r * 0.88, seg=24, mi=0)
        bar.cylinder(x, y, Z_WALK + 0.33, Z_WALK + 0.36, r - 0.03, seg=24, mi=1)
        for zz in (0.06, 0.30):
            bar.cylinder(x, y, Z_WALK + zz, Z_WALK + zz + 0.025, r * (0.95 - 0.1 * zz) + 0.004, seg=24, mi=2)
    bar.build("BarrelPlanters", [M['table_wood'], M['soil'], M['black_leg']], coll='Landscape')
    # ---- the tall clipped hedge across the walk (photos 37, 38)
    plants.hedge("Paseo_Hedge", ROW_X0 - 6.0, ROW_X1 + 6.0, WALK[1] + 0.25, WALK[1] + 1.25, Z_WALK, 2.7, seed=5)
    # ---- trees: street trees beyond the hedge (their shadows cross the paseo face in photo 30), the lane's open end
    for i, (x, y, h) in enumerate(((-10.5, WALK[1] + 3.2, 9.5), (6.5, WALK[1] + 3.4, 10.5), (15.0, WALK[1] + 3.4, 9.0))):
        trees.upright(f"Tree_Paseo_{i}", (x, y, Z_WALK), height=h, radius=3.2, crown_base=2.4, seed=21 + i, mats={'bark': [M['bark']]})
    for i, (x, y, h) in enumerate(((ROW_X1 + 4.0, 2.0, 8.5), (ROW_X1 + 5.5, 7.0, 10.0))):
        trees.upright(f"Tree_LaneEnd_{i}", (x, y, Z_GAR), height=h, radius=3.0, crown_base=2.0, seed=31 + i, mats={'bark': [M['bark']]})
