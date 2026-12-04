#!/usr/bin/env python3
"""Render the news-image-20261204 front page (1024x1024 PNG).

Original artwork drawn with Pillow only: flat vector-style panels and
icons, no photos, no external assets. Run: python3 render.py (writes entry.png).

Six stories, all happened or first reported on Friday 4 December 2026:
  1. Three tankers hit by blasts in the Strait of Hormuz; US blockade tightens - Gulf News
  2. Papua riots kill 62, police say; 69 injured, 11,000 evacuated - Reuters / Al Jazeera
  3. Exiled opposition leader Gonzalez returns to Venezuela after Maduro's fall - BBC
  4. Trump signs 63 pardons and commutations, biggest single-day clemency move - AP
  5. Kim Jong Un returns to North Korea after China trip - AFP / Arab News
  6. OECD lifts 2026 world growth forecast to 3.2% - Gulf News
"""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 28
PAPER = (248, 244, 235)
INK = (24, 24, 24)
RED = (178, 30, 40)
BLUE = (30, 58, 96)
TEAL = (16, 96, 88)
GOLD = (196, 140, 30)
GREY = (96, 92, 84)
NAVY = (14, 26, 50)
SEA = (22, 66, 108)
GREEN = (18, 108, 66)
ORANGE = (196, 88, 20)
LIGHT = (233, 228, 216)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_MAST = font("DejaVuSans-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 24)
F_KICK = font("DejaVuSans-Bold.ttf", 16)
F_HEAD = font("DejaVuSans-Bold.ttf", 38)
F_HEAD2 = font("DejaVuSans-Bold.ttf", 25)
F_DECK = font("DejaVuSans.ttf", 20)
F_DECK2 = font("DejaVuSans.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 14)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, lines, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def burst(d, cx, cy, r1, r2, n, fill):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def icon_tanker(d, x, y, s):
    # Strait of Hormuz: dark sea, an oil tanker, a blast above it.
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    cx = x + s // 2
    d.rectangle([x + 26, y + s - 84, x + s - 26, y + s - 48], fill=(255, 255, 255))
    d.rectangle([x + 60, y + s - 118, x + 96, y + s - 84], fill=(255, 255, 255))
    d.rectangle([x + 150, y + s - 104, x + 176, y + s - 84], fill=(255, 255, 255))
    burst(d, cx + 52, y + 62, 34, 14, 9, (250, 200, 40))
    d.ellipse([cx + 40, y + 50, cx + 64, y + 74], fill=RED)
    for wy in (y + s - 36, y + s - 22):
        d.arc([x + 20, wy, x + s - 20, wy + 12], 0, 180, fill=(255, 255, 255), width=4)


def icon_flame(d, x, y, s):
    # Papua unrest: a flame over a dark street.
    d.rectangle([x, y, x + s, y + s], fill=RED)
    cx = x + s // 2
    d.polygon([(cx - 34, y + 118), (cx - 8, y + 62), (cx + 6, y + 92),
               (cx + 18, y + 46), (cx + 40, y + 96), (cx + 52, y + 118)],
              fill=(250, 200, 40))
    d.ellipse([cx - 14, y + 100, cx + 14, y + 128], fill=(255, 255, 255))
    d.rectangle([x + 24, y + s - 26, x + s - 24, y + s - 16], fill=(255, 255, 255))


def icon_flag(d, x, y, s):
    # Venezuela: a flag on a pole, flying home.
    d.rectangle([x, y, x + s, y + s], fill=GREEN)
    d.rectangle([x + 34, y + 24, x + 40, y + s - 24], fill=(255, 255, 255))
    d.polygon([(x + 40, y + 28), (x + s - 30, y + 44), (x + 40, y + 66)],
              fill=(250, 200, 40))
    d.ellipse([x + 30, y + 18, x + 44, y + 32], fill=(255, 255, 255))
    d.rectangle([x + 40, y + 84, x + s - 30, y + 92], fill=(255, 255, 255))
    d.rectangle([x + 40, y + 100, x + s - 44, y + 108], fill=(255, 255, 255))


def icon_capitol(d, x, y, s):
    # Washington: the Capitol dome.
    d.rectangle([x, y, x + s, y + s], fill=BLUE)
    cx = x + s // 2
    d.rectangle([cx - 52, y + s - 46, cx + 52, y + s - 30], fill=(255, 255, 255))
    d.rectangle([cx - 62, y + s - 30, cx + 62, y + s - 18], fill=(255, 255, 255))
    d.pieslice([cx - 34, y + 26, cx + 34, y + 94], 180, 360, fill=(255, 255, 255))
    d.rectangle([cx - 40, y + 76, cx + 40, y + s - 46], fill=(255, 255, 255))
    d.rectangle([cx - 2, y + 14, cx + 2, y + 30], fill=(255, 255, 255))
    d.ellipse([cx - 5, y + 10, cx + 5, y + 20], fill=(255, 255, 255))


def icon_train(d, x, y, s):
    # Kim's return: a train crossing a bridge.
    d.rectangle([x, y, x + s, y + s], fill=TEAL)
    d.rectangle([x + 22, y + 58, x + s - 22, y + 112], fill=(255, 255, 255))
    d.rectangle([x + 22, y + 58, x + s - 22, y + 74], fill=TEAL)
    for wx in (x + 34, x + 66, x + 98):
        d.rectangle([wx, y + 82, wx + 20, y + 98], fill=TEAL)
    d.rectangle([x + 22, y + 118, x + s - 22, y + 126], fill=(255, 255, 255))


def icon_chart(d, x, y, s):
    # OECD growth: rising bars with an arrow.
    d.rectangle([x, y, x + s, y + s], fill=GOLD)
    bars = [(18, 34), (38, 52), (58, 74)]
    for i, (bw, bh) in enumerate(bars):
        bx = x + 16 + i * 26
        d.rectangle([bx, y + s - 22 - bh, bx + bw, y + s - 22], fill=(255, 255, 255))
    d.line([x + 14, y + 34, x + 62, y + 26, x + 82, y + 14], fill=INK, width=5)
    d.polygon([(x + 82, y + 14), (x + 66, y + 12), (x + 80, y + 30)], fill=INK)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.text((M, 26), "THE WORLD TODAY", font=F_MAST, fill=INK)
d.rectangle([M, 104, W - M, 110], fill=RED)
d.text((M, 118), "FRIDAY  \u00b7  4 DECEMBER 2026", font=F_DATE, fill=RED)
_rt = "SIX STORIES \u00b7 ONE DAY"
d.text((W - M - d.textlength(_rt, font=F_DATE), 118), _rt, font=F_DATE, fill=GREY)
d.rectangle([M, 152, W - M, 154], fill=INK)

# ---- Lead story: Strait of Hormuz ----
LY = 168
icon_tanker(d, M, LY, 252)
tx = M + 272
d.text((tx, LY + 2), "MIDDLE EAST  \u00b7  STRAIT OF HORMUZ", font=F_KICK, fill=RED)
y = block(d, tx, LY + 30, wrap(d, "Three tankers hit by blasts in the Strait of Hormuz", F_HEAD, 668), F_HEAD, INK, 46)
y = block(d, tx, y + 8, wrap(d, "Iran says the ships struck naval mines as the US blockade tightens; Trump says Washington no longer seeks a deal with Tehran.", F_DECK, 668), F_DECK, (58, 58, 58), 27)
d.rectangle([M, LY + 268, W - M, LY + 270], fill=INK)

# ---- 2x2 grid ----
GY = 452
GW = (W - 2 * M - 20) // 2
GH = 178
grid = [
    (icon_flame, RED, "ASIA-PACIFIC  \u00b7  INDONESIA",
     "Papua riots kill 62, police say",
     "Two days of unrest after a dormitory attack; 69 injured, 11,000 evacuated."),
    (icon_flag, GREEN, "AMERICAS  \u00b7  VENEZUELA",
     "Gonzalez returns to Venezuela",
     "Exiled opposition leader lands home after Maduro's fall, greeted by crowds."),
    (icon_capitol, BLUE, "UNITED STATES  \u00b7  POLITICS",
     "Trump signs 63 pardons",
     "Biggest single-day clemency move of his second term, covering drug and clean-air cases."),
    (icon_train, TEAL, "ASIA  \u00b7  DIPLOMACY",
     "Kim heads home after China trip",
     "North Korea's leader returns from Beijing, where Xi pledged firm support."),
]
for i, (icon, _c, kick, head, deck) in enumerate(grid):
    gx = M + (i % 2) * (GW + 20)
    gy = GY + (i // 2) * (GH + 16)
    icon(d, gx, gy, 150)
    tx2 = gx + 166
    d.text((tx2, gy + 2), kick, font=F_KICK, fill=RED)
    y2 = block(d, tx2, gy + 26, wrap(d, head, F_HEAD2, GW - 166), F_HEAD2, INK, 30)
    block(d, tx2, y2 + 4, wrap(d, deck, F_DECK2, GW - 166), F_DECK2, (58, 58, 58), 22)

d.rectangle([M, 836, W - M, 838], fill=INK)

# ---- Bottom strip: OECD ----
BY = 852
icon_chart(d, M, BY, 96)
bx = M + 116
d.text((bx, BY + 2), "ECONOMY  \u00b7  GLOBAL GROWTH", font=F_KICK, fill=RED)
d.text((bx, BY + 26), "OECD lifts world growth forecast to 3.2%", font=F_HEAD2, fill=INK)
d.text((bx, BY + 60), "The Paris-based group raises its 2026 outlook from 2.9% as the global economy proves resilient.", font=F_DECK2, fill=(58, 58, 58))

d.rectangle([M, 962, W - M, 964], fill=INK)
d.text((M, 972), "Sources: Gulf News \u00b7 Reuters \u00b7 BBC \u00b7 AP \u00b7 AFP  \u2014  all reported 4 December 2026", font=F_FOOT, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
