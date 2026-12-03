"""The stacked 'scissor' stair in the +X strip (photos 03, 05, 06): the L1 -> L2 flight rising toward the lane, the
L2 -> L3 flight starting with three steps along +X at the living room's paseo corner, a corner landing, then a run
toward the lane over the lower flight.  Carpeted treads and risers (photo 05), white skirt boards, a white wall rail
on the party wall and on the paseo wall (photo 05), the sloped drywall soffit under the upper run (photo 03)."""
from .plan import *
from archviz.mesh import MB

NOSE = 0.02


def build(M):
    st = MB()            # slot 0 carpet, 1 structure (drywall-white), 2 skirt / rail
    # ---- lower flight L1 -> L2: tread k (1..17) at Z1 + k*RISE1, y in [LF_BOT - k*TREAD, LF_BOT - (k-1)*TREAD]
    for k in range(1, 18):
        y0, y1 = LF_BOT - k * TREAD, LF_BOT - (k - 1) * TREAD
        zt = Z1 + k * RISE1
        zb = Z_C1 if y0 < 5.0 else Z1 + 0.002
        st.box(SX0 + 0.01, SX1 - 0.01, y0, y1 + 0.02, zb, zt - 0.015, 1)
        st.box(SX0 + 0.01, SX1 - 0.01, y0, y1 + 0.025, zt - 0.015, zt, 0)                # carpet tread + nosing
        st.box(SX0 + 0.01, SX1 - 0.01, y1 + 0.012, y1 + 0.025, zt - RISE1, zt - 0.015, 0)  # carpet on the riser
    # ---- upper flight L2 -> L3: three steps along +X (y 9.35 .. YI1), the corner landing, twelve treads toward -Y
    ly0, ly1 = UF_LAND[2], UF_LAND[3]
    for k in range(1, 4):
        x0, x1 = UF_X0 + (k - 1) * TREAD, UF_X0 + k * TREAD
        zt = Z2 + k * RISE2
        st.box(x0 - 0.02, SX1 - 0.01, ly0 + 0.01, ly1 - 0.01, Z2 + 0.002, zt - 0.015, 1)
        st.box(x0 - 0.025, SX1 - 0.01, ly0 + 0.01, ly1 - 0.01, zt - 0.015, zt, 0)
    st.box(UF_LAND[0], SX1 - 0.01, ly0 + 0.01, ly1 - 0.01, Z2 + 0.002, Z_LAND - 0.015, 1)  # landing
    st.box(UF_LAND[0] - 0.025, SX1 - 0.01, ly0 + 0.01, ly1 - 0.01, Z_LAND - 0.015, Z_LAND, 0)
    for j in range(1, 13):
        y0, y1 = ly0 - j * TREAD, ly0 - (j - 1) * TREAD
        zt = Z_LAND + j * RISE2
        st.box(SX0 + 0.01, SX1 - 0.01, y0, y1 + 0.02, zt - RISE2 - 0.10, zt - 0.015, 1)
        st.box(SX0 + 0.01, SX1 - 0.01, y0 - 0.025, y1 + 0.02, zt - 0.015, zt, 0)
    # sloped soffit under the upper run (drywall), seen from the dining room through the down-stair opening (photo 03)
    za, zb = Z_LAND - 0.22, Z3 - 0.22
    st.hexa([(SX0 + 0.01, ly0, za - 0.02), (SX1 - 0.01, ly0, za - 0.02), (SX1 - 0.01, UF_TOP, zb - 0.02), (SX0 + 0.01, UF_TOP, zb - 0.02),
             (SX0 + 0.01, ly0, za), (SX1 - 0.01, ly0, za), (SX1 - 0.01, UF_TOP, zb), (SX0 + 0.01, UF_TOP, zb)], 1)
    # skirt boards along the party wall (both flights) and the well wall
    for (y_lo, y_hi, z_lo, z_hi) in ((LF_TOP, LF_BOT, Z2, Z1), (UF_TOP, ly0, Z3, Z_LAND)):
        for xb in (SX1 - 0.012, SX0 + 0.0):
            x0_, x1_ = (xb, xb + 0.012)
            st.hexa([(x0_, y_lo, z_lo - 0.05), (x1_, y_lo, z_lo - 0.05), (x1_, y_hi, z_hi - 0.05), (x0_, y_hi, z_hi - 0.05),
                     (x0_, y_lo, z_lo + 0.20), (x1_, y_lo, z_lo + 0.20), (x1_, y_hi, z_hi + 0.20), (x0_, y_hi, z_hi + 0.20)], 2)
    st.build("Stairs", [M['carpet_stair'], M['drywall'], M['trim_white']])
    # wall rails: round white rails on brackets, 0.86 above the nosings (party wall; the paseo wall at the first steps)
    rl = MB()
    xr = SX1 - 0.075
    rl.tube((xr, LF_BOT + 0.3, Z1 + 0.86), (xr, LF_TOP - 0.3, Z2 + 0.86), 0.022, 0.022, seg=12, mi=0)
    rl.tube((xr, ly0 - 0.3, Z_LAND + 0.86), (xr, UF_TOP - 0.3, Z3 + 0.86), 0.022, 0.022, seg=12, mi=0)
    rl.tube((UF_X0 - 0.3, YI1 - 0.075, Z2 + 0.86), (UF_LAND[0] + 0.4, YI1 - 0.075, Z_LAND + 0.86), 0.022, 0.022, seg=12, mi=0)
    rl.build("StairRails", [M['trim_white']])
