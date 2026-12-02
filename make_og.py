#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Rústico Coffee & Bakery demo host (t_48dfb5af, 2026-12-02).
Lane painter pattern (chai-caafi/ortaya lineage): hard text column (measured lines
end <= TEXT_RIGHT), art geometry >= ART_LEFT, asserted before save. Own palette:
terracotta/caramel/espresso; art = cinnamon roll + coffee cup + cookies."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 742
ART_LEFT = 780
fails = []

BASE_HI = (42, 19, 10)     # deep espresso
BASE_LO = (19, 8, 3)
CREAM = (246, 234, 212)
TERRA = (185, 83, 31)
TERRA_DEEP = (138, 61, 19)
TERRA_LIT = (224, 122, 62)
CARAMEL = (217, 160, 91)
BUTTER = (242, 211, 160)
CHOC = (107, 60, 27)
MUTED = (190, 161, 132)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=(2 if bold else 0) if "Avenir" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size):
    for cand in (
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf" if size >= 40 else "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "/System/Library/Fonts/Times.ttc",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(BASE_HI[0] + (BASE_LO[0] - BASE_HI[0]) * t)
    g = int(BASE_HI[1] + (BASE_LO[1] - BASE_HI[1]) * t)
    b = int(BASE_HI[2] + (BASE_LO[2] - BASE_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
d.rectangle([0, 0, W, 10], fill=TERRA)
d.rectangle([0, H - 10, W, H], fill=TERRA_DEEP)

# art right column: big cinnamon roll (side view, spiral + icing), cup beside, cookies below
roll_cx, roll_cy, roll_r = 908, 300, 122
# roll body
d.ellipse([roll_cx - roll_r, roll_cy - roll_r, roll_cx + roll_r, roll_cy + roll_r], fill=CARAMEL, outline=(80, 42, 15), width=7)
# spiral: arcs of decreasing radius, offset to fake swirl
import math
for ring, rad in enumerate([96, 74, 52, 30, 14]):
    pts = []
    a0 = math.radians(20 + ring * 13)
    for i in range(37):
        a = a0 + i * math.radians(196 / 36)
        rr = rad - (rad - max(rad - 22, 4)) * (i / 36.0)
        pts.append((roll_cx + rr * math.cos(a), roll_cy + rr * math.sin(a)))
    d.line(pts, fill=(132, 68, 28), width=6, joint="curve")
# icing band across the top
d.pieslice([roll_cx - roll_r - 4, roll_cy - roll_r - 4, roll_cx + roll_r + 4, roll_cy + roll_r + 4], start=200, end=340, fill=None)
d.chord([roll_cx - 112, roll_cy - 130, roll_cx + 112, roll_cy - 12], start=140, end=40, fill=CREAM, outline=(190, 170, 120))
d.arc([roll_cx - 96, roll_cy - 120, roll_cx + 96, roll_cy - 20], start=150, end=30, fill=TERRA_LIT, width=6)
if roll_cx + roll_r > W - 16: fails.append("roll clipped right")
if roll_cy - roll_r < 90: fails.append("roll too high")
# cup bottom-right of roll
cx0, cy0 = 1035, 400
d.ellipse([cx0 - 64, cy0 + 84, cx0 + 64, cy0 + 108], fill=(12, 5, 2))
d.polygon([(cx0 - 52, cy0), (cx0 + 52, cy0), (cx0 + 40, cy0 + 82), (cx0 - 40, cy0 + 82)], fill=CREAM, outline=TERRA_DEEP)
d.polygon([(cx0 - 46, cy0 + 14), (cx0 + 46, cy0 + 14), (cx0 + 36, cy0 + 70), (cx0 - 36, cy0 + 70)], fill=CHOC)
d.polygon([(cx0 - 46, cy0 + 14), (cx0 + 46, cy0 + 14), (cx0 + 43, cy0 + 34), (cx0 - 43, cy0 + 34)], fill=BUTTER)
# steam
for (sx, col, w) in [(cx0 - 20, TERRA_LIT, 7), (cx0 + 4, (120, 70, 60), 6), (cx0 + 30, TERRA_LIT, 7)]:
    pts = []
    for i in range(5):
        pts.append((sx + (11 if i % 2 else -11), cy0 - 22 - i * 11))
    d.line(pts, fill=col, width=w, joint="curve")
if cx0 + 52 > W - 16: fails.append("cup clipped right")
# cookies bottom-left of roll
for (kx, ky, kr, kcol) in [(846, 470, 40, CARAMEL), (918, 512, 32, (201, 137, 66)), (836, 548, 26, (217, 160, 91))]:
    if kx - kr < ART_LEFT: fails.append(f"cookie crosses ART_LEFT at x={kx}")
    d.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], fill=kcol, outline=(80, 42, 15), width=4)
    for (ox, oy) in [(-0.32, -0.3), (0.25, -0.1), (-0.05, 0.35), (0.3, 0.3)]:
        d.ellipse([kx + ox * kr - 5, ky + oy * kr - 5, kx + ox * kr + 5, ky + oy * kr + 5], fill=(60, 30, 10))
# terra sparks
for (px, py, r) in [(790, 92, 6), (1128, 120, 5), (824, 590, 5), (1140, 540, 6), (1075, 190, 4)]:
    d.ellipse([px - r, py - r, px + r, py + r], fill=TERRA_LIT)

# text column
x = 72
def line(y, font, text, col, max_right):
    bb = d.textbbox((x, y), text, font=font)
    if bb[2] > max_right: fails.append(f"line past TEXT_RIGHT: {text!r} ({bb[2]}px)")
    d.text((x, y), text, font=font, fill=col)
    return bb

line(62, F(24, True), "NOW OPEN  ·  NORTH END  ·  TACOMA, WA", TERRA_LIT, TEXT_RIGHT)
line(108, SERIF(108), "Rústico", CREAM, TEXT_RIGHT)
line(238, SERIF(40), "Coffee & Bakery", TERRA_LIT, TEXT_RIGHT)
line(318, F(26, True), "“A taste of home in the heart of Tacoma”", CARAMEL, TEXT_RIGHT)
line(398, F(23), "Cookies · cinnamon rolls · cakes & more", MUTED, TEXT_RIGHT)
line(436, F(23), "Coffee & hand crafted drinks", MUTED, TEXT_RIGHT)
line(474, F(23), "Baked in-house · family owned & operated", MUTED, TEXT_RIGHT)
line(540, F(21), "1312 N I St, Tacoma, WA 98403", MUTED, TEXT_RIGHT)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "B")
if fails:
    print("FAILS:"); [print(" -", f) for f in fails]; sys.exit(1)
print("paint asserts OK")
