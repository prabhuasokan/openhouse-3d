"""Draw the three floor plans (walls, openings, rooms, stair) to output/plan.png — an adjacency check before geometry."""
import os
from PIL import Image, ImageDraw
from houses.bryce.plan import *

S, M = 60, 40                       # px per metre, margin


def draw_level(z0, z1, title):
    im = Image.new('RGB', (int(W * S) + 2 * M, int(D * S) + 2 * M + 30), 'white')
    g = ImageDraw.Draw(im)
    P = lambda x, y: (M + x * S, M + 30 + (D - y) * S)          # paseo at the top, lane at the bottom
    g.text((M, 8), title, fill='black')
    for n, r in ROOMS.items():
        if z0 <= r[4] < z1:
            (a, b), (c, d) = P(r[0], r[3]), P(r[1], r[2])
            g.rectangle([a, b, c, d], fill=(235, 242, 250))
            g.text((a + 4, b + 4), n, fill=(40, 60, 120))
    for w in WALLS:
        if w['z1'] <= z0 + 0.05 or w['z0'] >= z1 - 0.05:
            continue
        x0, x1, y0, y1 = (w['a0'], w['a1'], w['b0'], w['b1']) if w['along'] == 'X' else (w['b0'], w['b1'], w['a0'], w['a1'])
        (a, b), (c, d) = P(x0, y1), P(x1, y0)
        g.rectangle([a, b, c, d], fill=(60, 60, 60) if w['kind'] != 'int' else (120, 120, 120))
    for o in OPENINGS:
        if o['z1'] <= z0 + 0.05 or o['z0'] >= z1 - 0.3:
            continue
        col = {'window': (40, 140, 230), 'garage_door': (200, 120, 40)}.get(o['kind'], (230, 60, 60))
        if o['along'] == 'X':
            (a, b), (c, d) = P(o['a0'], o['b'] + 0.12), P(o['a1'], o['b'] - 0.12)
        else:
            (a, b), (c, d) = P(o['b'] - 0.12, o['a1']), P(o['b'] + 0.12, o['a0'])
        g.rectangle([a, b, c, d], fill=col)
    for x in (0, W):                                    # party wall centre lines
        g.line([P(x, 0), P(x, D)], fill=(0, 0, 0), width=1)
    return im, P, g


ims = []
for (z0, z1, t) in ((Z_GAR, Z2 - 0.1, 'L1  (lane at the bottom, paseo at the top)'), (Z2 - 0.1, Z3 - 0.1, 'L2'), (Z3 - 0.1, 99, 'L3')):
    im, P, g = draw_level(z0, z1, t)
    if z0 < Z2 - 0.2:        # lower flight: treads in L1 plan
        for i in range(16):
            y = LF_TOP + i * TREAD
            g.line([P(SX0, y), P(SX1, y)], fill=(160, 80, 0))
        g.text(P(SX0 + 0.1, LF_BOT - 0.3), 'up', fill=(160, 80, 0))
    elif z0 < Z3 - 0.2:      # L2: well + upper flight
        (a, b), (c, d) = P(SX0, UF_LAND[2]), P(SX1, LF_TOP)
        g.rectangle([a, b, c, d], outline=(160, 80, 0))
        for i in range(4):
            x = UF_X0 + i * TREAD
            g.line([P(x, UF_LAND[2]), P(x, YI1)], fill=(160, 80, 0))
        for i in range(12):
            y = UF_LAND[2] - i * TREAD
            g.line([P(SX0, y), P(SX1, y)], fill=(160, 80, 0))
        g.text(P(SX0 + 0.05, LF_TOP + 0.4), 'down', fill=(160, 80, 0))
        (a, b), (c, d) = P(BAL[0], BAL[3]), P(BAL[1], BAL[2])
        g.rectangle([a, b, c, d], outline=(0, 150, 0)); g.text((a + 4, b + 4), 'balcony', fill=(0, 120, 0))
    else:
        (a, b), (c, d) = P(SX0, UF_LAND[2]), P(SX1, UF_TOP)
        g.rectangle([a, b, c, d], outline=(160, 80, 0)); g.text((a + 4, b + 4), 'well', fill=(160, 80, 0))
    ims.append(im)
out = Image.new('RGB', (sum(i.width for i in ims), ims[0].height), 'white')
x = 0
for i in ims:
    out.paste(i, (x, 0)); x += i.width
os.makedirs('houses/bryce/output', exist_ok=True)
out.save('houses/bryce/output/plan.png')
print('houses/bryce/output/plan.png')
