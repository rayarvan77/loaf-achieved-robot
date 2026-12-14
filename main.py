"""Loaf Achieved: a flour-dusted robot hoists its first sourdough.

One deterministic 1024x1024 PNG, Python standard library only.
Concept: head-on hero shot -- hopeful glowing face centre, lopsided
loaf sagging off a tilted board above, warm uncluttered kitchen.
Charm first (big squinting eye, rosy cheeks), comedy second (the
drooping loaf, flour everywhere), clarity always (few big shapes).
"""
import math, os, random, struct, zlib

W = 1024
px = bytearray(W * W * 3)
INK = (84, 52, 38)

def put(x, y, c, a=1.0):
    if 0 <= x < W and 0 <= y < W:
        i = (y * W + x) * 3
        if a >= 1.0:
            px[i:i + 3] = bytes(c)
        else:
            for k in range(3):
                px[i + k] = int(px[i + k] * (1 - a) + c[k] * a)

def shade(c, t):  # t in [-1,1]: darken / lighten
    f = 1 + t * 0.35
    return tuple(max(0, min(255, int(v * f))) for v in c)

def ell(cx, cy, rx, ry, c, a=1.0, grad=0.0):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        d = (y - cy) / ry
        if abs(d) > 1: continue
        s = rx * math.sqrt(1 - d * d)
        col = shade(c, grad * -d)
        for x in range(int(cx - s), int(cx + s) + 1):
            put(x, y, col, a)

def rrect(x, y, w, h, r, c, a=1.0, grad=0.0):
    for yy in range(int(y), int(y + h)):
        dy = min(yy - y, y + h - 1 - yy)
        inset = 0 if dy >= r else r - math.sqrt(max(0, r * r - (r - dy) ** 2))
        col = shade(c, grad * (0.5 - (yy - y) / h))
        for xx in range(int(x + inset), int(x + w - inset)):
            put(xx, yy, col, a)

def poly(pts, c, a=1.0):
    ys = [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        xs = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(int(xs[i]), int(xs[i + 1]) + 1):
                put(x, y, c, a)

def line(x1, y1, x2, y2, w, c, a=1.0):
    r = w / 2
    for y in range(int(min(y1, y2) - r), int(max(y1, y2) + r) + 1):
        for x in range(int(min(x1, x2) - r), int(max(x1, x2) + r) + 1):
            t = max(0, min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) /
                           max(1, (x2 - x1) ** 2 + (y2 - y1) ** 2)))
            if math.hypot(x - x1 - t * (x2 - x1), y - y1 - t * (y2 - y1)) <= r:
                put(x, y, c, a)

def curve(pts, w, c, a=1.0):
    for p, q in zip(pts, pts[1:]):
        line(p[0], p[1], q[0], q[1], w, c, a)

def arc(cx, cy, rx, ry, a0, a1, w, c, alpha=1.0):
    pts = [(cx + rx * math.cos(a0 + (a1 - a0) * i / 24),
            cy + ry * math.sin(a0 + (a1 - a0) * i / 24)) for i in range(25)]
    curve(pts, w, c, alpha)

# --- warm kitchen: gradient wall, arched window, one shelf, counter ---
for y in range(W):
    t = y / W
    c = tuple(int((252, 233, 199)[k] * (1 - t) + (243, 188, 138)[k] * t) for k in range(3))
    px[y * W * 3:(y + 1) * W * 3] = bytes(c) * W
ell(512, 430, 470, 430, (255, 246, 220), 0.35)          # soft halo behind hero
rrect(58, 138, 196, 392, 96, INK)
rrect(70, 150, 172, 368, 86, (255, 244, 204), 1, 0.5)
line(156, 158, 156, 512, 10, (196, 138, 92)); line(76, 336, 236, 336, 10, (196, 138, 92))
ell(156, 248, 48, 48, (255, 214, 130), 0.85)            # low sun
rrect(44, 522, 224, 20, 9, (164, 104, 64))              # window sill
rrect(742, 540, 238, 18, 8, (164, 104, 64))             # shelf, clear of the loaf
for jx, jc in ((788, (214, 120, 84)), (862, (110, 168, 150)), (928, (232, 178, 96))):
    rrect(jx - 28, 468, 56, 74, 14, jc, 1, 0.4); rrect(jx - 32, 454, 64, 18, 8, INK)
rrect(0, 824, W, 200, 0, (172, 106, 62), 1, 0.25)
rrect(0, 824, W, 26, 0, (205, 140, 86))
for yy in (896, 956):
    line(0, yy, W, yy, 5, (140, 82, 46), 0.6)
ell(512, 884, 300, 42, (90, 50, 30), 0.30)              # contact shadow

# --- robot: raised arms first, then body, apron, big hopeful head ---
TEAL, MINT, CREAM, AMBER = (62, 158, 156), (172, 218, 205), (255, 248, 232), (255, 190, 64)
for sx, hx, hy in ((378, 272, 384), (648, 812, 330)):   # arms wide, hoisting the board
    line(sx, 628, hx, hy, 68, INK)
    line(sx, 628, hx, hy, 54, TEAL)
    ex, ey = (sx + hx) // 2, (628 + hy) // 2
    ell(ex, ey, 30, 30, INK); ell(ex, ey, 22, 22, shade(TEAL, -0.2))  # elbow joint
rrect(356, 552, 314, 322, 96, INK)
rrect(366, 562, 294, 302, 88, TEAL, 1, 0.45)
ell(402, 660, 26, 110, (255, 255, 255), 0.18)           # body sheen
rrect(414, 606, 198, 252, 58, CREAM, 1, 0.18)           # apron
line(448, 606, 472, 556, 16, CREAM); line(578, 606, 554, 556, 16, CREAM)
rrect(468, 742, 92, 72, 16, (240, 224, 196))             # apron pocket
arc(514, 742, 46, 20, 0.15, 2.99, 7, (214, 188, 150))
ell(514, 668, 17, 17, (232, 120, 96))                   # apron button-heart
ell(330, 452, 34, 46, INK); ell(330, 452, 24, 36, (232, 150, 92))   # ear knobs
ell(696, 452, 34, 46, INK); ell(696, 452, 24, 36, (232, 150, 92))
arc(512, 330, 120, 26, 3.5, 5.9, 10, (255, 255, 250), 0.55)  # flour on its crown
rrect(328, 316, 368, 296, 132, INK)
rrect(338, 326, 348, 276, 124, MINT, 1, 0.5)
rrect(376, 362, 272, 204, 92, (40, 64, 68), 1, 0.35)    # dark face screen
ell(466, 452, 74, 74, AMBER, 0.28)                      # eye glow
ell(466, 452, 50, 56, AMBER, 1, 0.4)                    # one big glowing eye
ell(466, 462, 24, 30, (92, 52, 20))
ell(450, 430, 13, 16, (255, 255, 244))
arc(466, 448, 56, 58, 3.45, 5.95, 17, (40, 64, 68))     # proud squinting lid
arc(466, 442, 58, 60, 3.55, 5.85, 8, AMBER)
arc(592, 462, 34, 26, 3.35, 6.05, 13, AMBER)            # other eye squeezed shut
arc(528, 512, 30, 22, 0.35, 2.55, 10, (255, 226, 170))  # small proud smile
ell(414, 512, 30, 17, (255, 140, 128), 0.75)            # rosy cheeks
ell(622, 512, 30, 17, (255, 140, 128), 0.75)

# --- the loaf: lopsided dome on a tilted board, right end sagging off ---
CRUST, CRUMB = (214, 140, 66), (250, 222, 168)
ell(528, 238, 238, 128, INK)
ell(528, 232, 228, 120, CRUST, 1, 0.55)
ell(452, 182, 128, 52, (255, 205, 130), 0.55)           # baked highlight
ell(392, 252, 74, 62, shade(CRUST, -0.25), 0.8)         # lumpy left shoulder
poly([(222, 322), (802, 242), (830, 290), (250, 374)], INK)
poly([(232, 318), (796, 240), (818, 280), (254, 362)], (196, 138, 84))
line(268, 344, 790, 266, 6, (160, 104, 58), 0.7)
ell(748, 292, 92, 84, INK)                              # drooping end over the edge
ell(748, 286, 82, 76, shade(CRUST, -0.08), 1, 0.5)
ell(770, 330, 44, 34, shade(CRUST, -0.35), 0.85)
for sx, sy in ((408, 196), (512, 168), (616, 178)):     # scored slashes
    arc(sx, sy + 26, 52, 30, 3.6, 5.8, 15, CRUMB)
arc(748, 286, 40, 30, 3.7, 5.7, 12, CRUMB)
for hx, hy in ((272, 384), (812, 330)):                 # hands gripping board ends
    ell(hx, hy, 40, 34, INK); ell(hx, hy, 31, 26, MINT)
    for f in (-18, 0, 18):
        line(hx + f, hy - 22, hx + f, hy + 6, 11, MINT)
for cx, cy in ((700, 420), (770, 470), (650, 500)):     # falling crumbs
    ell(cx, cy, 10, 8, CRUST)
for sx in (430, 560, 680):                              # steam curls
    pts = [(sx + 26 * math.sin(i / 2.4), 118 - i * 11) for i in range(8)]
    curve(pts, 13, (255, 252, 244), 0.65)

# --- flour: the fight it clearly lost (face, apron, air, tipped sack) ---
rng = random.Random(20261214)
for cx, cy, rx, ry, a in ((400, 392, 34, 18, .8), (628, 398, 30, 16, .75),
                          (470, 344, 46, 13, .7), (452, 700, 40, 26, .55),
                          (576, 802, 44, 24, .5), (500, 626, 28, 14, .5),
                          (382, 596, 20, 34, .45), (648, 612, 18, 30, .4)):
    ell(cx, cy, rx, ry, (255, 255, 250), a)             # smudges, not bubbles
    ell(cx + rx // 2, cy + ry // 2, rx // 2, ry // 2, (255, 255, 250), a * 0.8)
for cx, cy, r in ((300, 300, 34), (740, 250, 30), (640, 150, 24), (360, 170, 22)):
    ell(cx, cy, r, int(r * .72), (255, 255, 250), 0.45)  # flour puffs in the air
for _ in range(420):                                    # deterministic dusting
    x = int(rng.gauss(512, 240)); y = int(rng.gauss(470, 260))
    r = rng.choice((2, 2, 3, 3, 4, 6))
    ell(x, y, r, r, (255, 255, 252), rng.uniform(0.35, 0.9))
poly([(128, 826), (118, 724), (158, 678), (208, 678), (248, 724), (238, 826)], INK)  # flour sack
poly([(138, 820), (130, 726), (164, 690), (202, 690), (236, 726), (228, 820)], (238, 220, 188))
line(150, 716, 216, 716, 12, (196, 150, 96))                     # tied sack neck
ell(183, 682, 30, 14, (255, 255, 250))                           # flour escaping the tie
ell(300, 838, 96, 18, (255, 255, 250), 0.9)
for i in range(5):                                               # wheat stalk on sack
    line(196, 812, 196, 756, 6, (196, 150, 80))
    ell(182, 766 + i * 10, 13, 7, (214, 168, 92)); ell(210, 766 + i * 10, 13, 7, (214, 168, 92))
ell(852, 806, 58, 30, INK); ell(852, 796, 52, 26, (150, 190, 200))  # small bowl, right
ell(852, 788, 40, 16, (255, 255, 250), 0.9)

def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

raw = b"".join(b"\0" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(W))
png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
open("/output/entry.png", "wb").write(png)
print("wrote /output/entry.png", len(png), "bytes, 1024x1024")
