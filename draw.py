#!/usr/bin/env python3
"""NI28 v3 REBUILD — front-page desk design (from zero).
Inspired by the two reference front pages the user sent (The Day Desk /
The Brass Longitude): red headline bands, 3 large hero tiles, 3-column
tile grid, dark numbers band, region pills, map + UTC + date check band.
All 40 stories are our own verified set (STORIES-28NOV.md + v2 research);
no story, figure or wording is copied from the references.
Renders entry.png (1024x1024). Pillow only, deterministic.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
PAPER2 = (255, 252, 244)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
DARK = (24, 48, 44)
RED = (179, 39, 30)
GOLD = (201, 162, 39)
GRAY = (110, 110, 100)
BLUE = (38, 84, 160)
GREEN = (46, 125, 60)
AMBER = (176, 110, 0)
TEAL = (0, 120, 120)
SEA = (220, 230, 238)
LAND = (232, 220, 192)

SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge_w(d, label, fs=10):
    return d.textlength(label, font=F(SANSB, fs)) + 10


def badge(d, x, y, label, fill, fs=10):
    f = F(SANSB, fs)
    w = d.textlength(label, font=f) + 10
    h = fs + 5
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=fill)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def pin(d, cx, cy, n, r=9):
    fs = 10 if n >= 10 else 11
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    d.text((cx, cy), str(n), font=F(SANSB, fs), fill=(255, 255, 255), anchor="mm")


# ---------------------------------------------------------------- hero art
def art_taiwan(d, x0, y0, x1, y1):
    """Seat chart arc (22 seats) + ballot box + crowd + flag."""
    d.rectangle([x0, y0, x1, y1], fill=(214, 232, 244))
    d.ellipse([x1 - 48, y0 + 8, x1 - 18, y0 + 38], fill=(255, 214, 90))
    for i in range(12):
        ang = math.radians(i * 30)
        r = 26
        rx = x1 - 33 + r * math.cos(ang)
        ry = y0 + 23 + r * math.sin(ang) * 0.7
        d.line([x1 - 33, y0 + 23, rx, ry], fill=(255, 200, 60), width=2)
    cx, cy, R = (x0 + x1) // 2 - 20, y1 - 10, 58
    cols = [BLUE] * 11 + [GREEN] * 10 + [(120, 120, 120)]
    for i, c in enumerate(cols):
        ang = math.radians(180 - i * (180 / 21))
        px = cx + R * math.cos(ang)
        py = cy - R * math.sin(ang) * 0.8
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=c, outline=(255, 255, 255), width=1)
    d.rectangle([cx - 48, cy - 4, cx + 48, cy + 2], fill=NAVY)
    d.text((cx - 22, cy - 22), "22 SEATS", font=F(SANSB, 9), fill=NAVY)
    bx, by = x1 - 72, y1 - 52
    d.line([bx + 26, by - 26, bx + 26, by - 12], fill=INK, width=2)
    d.polygon([(bx + 26, by - 26), (bx + 44, by - 21), (bx + 26, by - 16)], fill=BLUE)
    d.rectangle([bx, by, bx + 52, by + 42], fill=NAVY)
    d.rectangle([bx + 8, by - 12, bx + 44, by + 2], fill=(255, 255, 255), outline=NAVY)
    d.rectangle([bx + 17, by + 6, bx + 35, by + 10], fill=(255, 255, 255))
    f = F(SANSB, 11)
    d.text((x0 + 10, y1 - 42), "KMT 11", font=f, fill=BLUE)
    d.text((x0 + 10, y1 - 26), "DPP 10", font=f, fill=GREEN)
    for i, c in enumerate((BLUE, GREEN, RED, AMBER, NAVY, TEAL)):
        for j in range(3):
            d.ellipse([x0 + 130 + i * 16 + j * 5, y1 - 8 - j * 5,
                       x0 + 134 + i * 16 + j * 5, y1 - 4 - j * 5], fill=c)


def art_kunar(d, x0, y0, x1, y1):
    """School + blast burst (with debris + smoke), mountains, second building."""
    d.rectangle([x0, y0, x1, y1], fill=(250, 224, 170))
    d.polygon([(x0, y1), (x0 + 90, y0 + 24), (x0 + 180, y1)], fill=(150, 150, 145))
    d.polygon([(x0 + 150, y1), (x0 + 250, y0 + 36), (x0 + 320, y1)], fill=(130, 130, 125))
    d.rectangle([x0, y1 - 24, x1, y1], fill=(196, 164, 120))
    d.line([x0, y1 - 24, x1, y1 - 24], fill=(140, 110, 70), width=2)
    sx, sy = x0 + 34, y1 - 64
    d.rectangle([sx, sy, sx + 112, sy + 48], fill=(244, 230, 200), outline=INK)
    d.polygon([(sx - 8, sy), (sx + 56, sy - 18), (sx + 120, sy)], fill=RED)
    for wx in (sx + 13, sx + 48, sx + 83):
        d.rectangle([wx, sy + 13, wx + 20, sy + 31], fill=(120, 180, 220), outline=INK)
        d.line([wx + 10, sy + 13, wx + 10, sy + 31], fill=INK, width=1)
    d.rectangle([sx + 48, sy + 31, sx + 64, sy + 48], fill=(120, 80, 40))
    d.rectangle([x0 + 170, y1 - 52, x0 + 230, y1 - 24], fill=(230, 214, 180), outline=INK)
    d.rectangle([x0 + 182, y1 - 44, x0 + 196, y1 - 32], fill=(120, 180, 220), outline=INK)
    d.rectangle([x0 + 204, y1 - 44, x0 + 218, y1 - 32], fill=(120, 180, 220), outline=INK)
    bx, by = x0 + 245, y0 + 40
    for i in range(16):
        ang = math.radians(i * 22.5)
        r = 34 if i % 2 == 0 else 18
        ex = bx + r * math.cos(ang)
        ey = by + r * math.sin(ang)
        d.line([bx, by, ex, ey], fill=(255, 120, 0), width=3)
    pts = []
    for i in range(24):
        ang = math.radians(i * 15)
        r = 26 if i % 2 == 0 else 13
        pts.append((bx + r * math.cos(ang), by + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 140, 0))
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 220, 60))
    for cx, cy, r in ((bx - 44, by + 22, 11), (bx + 42, by + 26, 13), (bx - 20, by - 34, 9),
                      (bx + 30, by - 30, 8)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(110, 110, 105))
    for dx, dy in ((-60, 10), (-40, 22), (55, 8), (70, 20), (-70, -6), (20, -28)):
        d.ellipse([bx + dx - 2, by + dy - 2, bx + dx + 2, by + dy + 2], fill=(80, 70, 60))


def art_drones(d, x0, y0, x1, y1):
    """Night sky: drones, moon, city silhouette."""
    d.rectangle([x0, y0, x1, y1], fill=(16, 24, 54))
    for sx, sy in ((30, 12), (80, 28), (140, 10), (200, 24), (260, 12), (300, 32),
                   (55, 44), (170, 42), (235, 48), (295, 16), (20, 60), (110, 66),
                   (215, 70), (280, 58)):
        d.ellipse([x0 + sx - 1, y0 + sy - 1, x0 + sx + 1, y0 + sy + 1], fill=(255, 255, 255))
    d.ellipse([x1 - 56, y0 + 10, x1 - 26, y0 + 40], fill=(240, 238, 210))
    d.ellipse([x1 - 48, y0 + 16, x1 - 26, y0 + 40], fill=(16, 24, 54))
    for dx, dy in ((60, 56), (130, 42), (190, 60), (250, 44), (300, 64),
                   (95, 50), (160, 70), (220, 52)):
        cx, cy = x0 + dx, y0 + dy
        d.line([cx - 9, cy, cx + 9, cy], fill=(200, 200, 200), width=2)
        d.line([cx, cy - 4, cx, cy + 4], fill=(200, 200, 200), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 60, 40))
        d.line([cx - 6, cy + 3, cx + 6, cy + 3], fill=(120, 120, 120), width=1)
    d.polygon([(x0 + 40, y1 - 18), (x0 + 70, y1 - 62), (x0 + 100, y1 - 18)],
              fill=(60, 70, 110))
    d.rectangle([x0, y1 - 18, x1, y1], fill=(10, 14, 32))
    for bx, bw, bh in ((10, 26, 10), (48, 18, 14), (78, 30, 8), (120, 22, 12),
                       (160, 26, 10), (205, 20, 13), (250, 28, 9), (295, 24, 11)):
        d.rectangle([x0 + bx, y1 - 18 - bh, x0 + bx + bw, y1 - 18], fill=(30, 38, 70))
        d.rectangle([x0 + bx + 6, y1 - 18 - bh - 4, x0 + bx + 10, y1 - 18 - bh],
                    fill=(255, 200, 80))
        for wy in range(y1 - 18 - bh + 3, y1 - 20, 5):
            d.rectangle([x0 + bx + 4, wy, x0 + bx + 7, wy + 2], fill=(255, 220, 120))
            d.rectangle([x0 + bx + bw - 7, wy, x0 + bx + bw - 4, wy + 2],
                        fill=(255, 220, 120))


# ---------------------------------------------------------------- grid art
def art_grid(d, kind, x0, y0, x1, y1):
    """Small motif per grid tile (320x52). Simple, flat, recognisable."""
    w, h = x1 - x0, y1 - y0
    if kind == "parliament":
        d.rectangle([x0, y0, x1, y1], fill=(214, 232, 244))
        d.ellipse([x1 - 40, y0 + 6, x1 - 16, y0 + 30], fill=(255, 214, 90))
        for cx, cy, r in ((30, 12, 10), (55, 8, 7), (270, 10, 8)):
            d.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r], fill=(255, 255, 255))
        d.rectangle([x0 + 110, y0 + 26, x0 + 210, y1], fill=(240, 236, 220), outline=INK)
        d.polygon([(x0 + 104, y0 + 26), (x0 + 160, y0 + 8), (x0 + 216, y0 + 26)], fill=RED)
        for cx in (128, 150, 172, 194):
            d.rectangle([x0 + cx - 4, y0 + 32, x0 + cx + 4, y1], fill=(120, 110, 90))
        for wx in (118, 138, 158, 178, 198):
            d.rectangle([x0 + wx, y0 + 30, x0 + wx + 8, y0 + 38], fill=(120, 180, 220), outline=INK)
        d.line([x0 + 60, y0 + 8, x0 + 60, y0 + 44], fill=INK, width=2)
        d.polygon([(x0 + 60, y0 + 8), (x0 + 80, y0 + 13), (x0 + 60, y0 + 18)], fill=BLUE)
        for i, c in enumerate((BLUE, RED, GREEN, AMBER, NAVY, TEAL, (120, 80, 160), (200, 60, 60))):
            for j in range(2):
                d.ellipse([x0 + 20 + i * 14 + j * 5, y1 - 8 - j * 5,
                           x0 + 24 + i * 14 + j * 5, y1 - 4 - j * 5], fill=c)
        for i, c in enumerate((RED, BLUE, GREEN, AMBER, NAVY)):
            for j in range(2):
                d.ellipse([x0 + 220 + i * 14 + j * 5, y1 - 8 - j * 5,
                           x0 + 224 + i * 14 + j * 5, y1 - 4 - j * 5], fill=c)
    elif kind == "wedding_blast":
        d.rectangle([x0, y0, x1, y1], fill=(40, 30, 50))
        d.rectangle([x0 + 180, y0 + 30, x1, y1], fill=(25, 20, 35))
        for wx in (195, 225, 255, 285):
            d.polygon([(x0 + wx, y0 + 30), (x0 + wx + 6, y0 + 22), (x0 + wx + 12, y0 + 30)],
                      fill=(255, 220, 120))
        bx, by = x0 + 90, y0 + 28
        for i in range(16):
            ang = math.radians(i * 22.5)
            r = 26 if i % 2 == 0 else 14
            ex = bx + r * math.cos(ang)
            ey = by + r * math.sin(ang)
            d.line([bx, by, ex, ey], fill=(255, 120, 0), width=2)
        pts = []
        for i in range(20):
            ang = math.radians(i * 18)
            r = 20 if i % 2 == 0 else 10
            pts.append((bx + r * math.cos(ang), by + r * math.sin(ang)))
        d.polygon(pts, fill=(255, 140, 0))
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(255, 220, 60))
        for cx, cy, r in ((bx - 36, by + 18, 9), (bx + 34, by + 20, 11), (bx - 14, by - 26, 7)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 85, 95))
        for dx, dy in ((-50, 8), (-30, 16), (48, 6), (60, 14)):
            d.ellipse([bx + dx - 2, by + dy - 2, bx + dx + 2, by + dy + 2], fill=(200, 180, 140))
        d.ellipse([x0 + 228, y0 + 14, x0 + 250, y0 + 36], outline=GOLD, width=4)
        d.ellipse([x0 + 244, y0 + 14, x0 + 266, y0 + 36], outline=(255, 255, 255), width=4)
        d.rectangle([x0 + 244, y0 + 20, x0 + 250, y0 + 24], fill=(40, 30, 50))
    elif kind == "city_smoke":
        d.rectangle([x0, y0, x1, y1], fill=(60, 60, 70))
        for cx, cy, r in ((90, 14, 8), (120, 8, 10), (150, 14, 7), (180, 10, 9)):
            d.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r], fill=(120, 120, 115))
        for bx, bw, bh in ((20, 40, 26), (70, 30, 34), (110, 44, 22), (170, 34, 30),
                           (220, 40, 24), (270, 30, 32)):
            d.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(30, 30, 40))
            for wy in range(y1 - bh + 4, y1 - 4, 7):
                for wx in (bx + 5, bx + bw - 9):
                    d.rectangle([x0 + wx, wy, x0 + wx + 5, wy + 3], fill=(255, 200, 80))
        d.polygon([(x0 + 200, y0 + 22), (x0 + 214, y0 + 8), (x0 + 228, y0 + 22)],
                  fill=(255, 80, 40))
        d.polygon([(x0 + 250, y0 + 30), (x0 + 258, y0 + 20), (x0 + 266, y0 + 30)],
                  fill=(255, 140, 40))
        d.rectangle([x0, y1 - 3, x1, y1], fill=(20, 20, 25))
    elif kind == "podium":
        d.rectangle([x0, y0, x1, y1], fill=(232, 226, 210))
        d.ellipse([x1 - 40, y0 + 6, x1 - 16, y0 + 30], fill=(255, 214, 90))
        d.rectangle([x0 + 130, y0 + 12, x0 + 190, y1], fill=(240, 236, 220), outline=INK)
        d.polygon([(x0 + 124, y0 + 12), (x0 + 160, y0 + 2), (x0 + 196, y0 + 12)], fill=NAVY)
        for cx in (142, 160, 178):
            d.rectangle([x0 + cx - 3, y0 + 18, x0 + cx + 3, y1], fill=(120, 110, 90))
        for wx in (138, 158, 178):
            d.rectangle([x0 + wx, y0 + 16, x0 + wx + 6, y0 + 22], fill=(120, 180, 220), outline=INK)
        d.line([x0 + 60, y0 + 10, x0 + 60, y0 + 44], fill=INK, width=2)
        d.polygon([(x0 + 60, y0 + 10), (x0 + 82, y0 + 16), (x0 + 60, y0 + 22)], fill=BLUE)
        d.line([x0 + 260, y0 + 10, x0 + 260, y0 + 44], fill=INK, width=2)
        d.polygon([(x0 + 260, y0 + 10), (x0 + 282, y0 + 16), (x0 + 260, y0 + 22)], fill=RED)
        d.rectangle([x0 + 145, y1 - 14, x0 + 175, y1 - 4], fill=(90, 60, 40))
        d.line([x0 + 150, y1 - 14, x0 + 146, y1 - 22], fill=INK, width=2)
        d.line([x0 + 170, y1 - 14, x0 + 174, y1 - 22], fill=INK, width=2)
        d.ellipse([x0 + 143, y1 - 25, x0 + 149, y1 - 19], fill=INK)
        d.ellipse([x0 + 171, y1 - 25, x0 + 177, y1 - 19], fill=INK)
        for i, c in enumerate((BLUE, RED, GREEN, AMBER, NAVY, TEAL)):
            for j in range(2):
                d.ellipse([x0 + 20 + i * 14 + j * 5, y1 - 8 - j * 5,
                           x0 + 24 + i * 14 + j * 5, y1 - 4 - j * 5], fill=c)
        for i, c in enumerate((RED, BLUE, GREEN, AMBER)):
            for j in range(2):
                d.ellipse([x0 + 220 + i * 14 + j * 5, y1 - 8 - j * 5,
                           x0 + 224 + i * 14 + j * 5, y1 - 4 - j * 5], fill=c)
    elif kind == "seismo":
        d.rectangle([x0, y0, x1, y1], fill=(244, 238, 224))
        for cx, cy, r in ((30, 10, 8), (290, 8, 6), (250, 14, 5)):
            d.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r], fill=(255, 255, 255))
        pts = [(x0 + 10, y0 + 26)]
        for i, dy in enumerate((0, -14, 12, -8, 16, -12, 4, -6, 0)):
            pts.append((x0 + 20 + i * 30, y0 + 26 + dy))
        pts.append((x1 - 10, y0 + 26))
        d.line(pts, fill=RED, width=3)
        d.line([(x0 + 150, y0 + 40), (x0 + 170, y0 + 48), (x0 + 155, y1 - 12)],
               fill=(120, 100, 80), width=2)
        for bx in (40, 110, 250):
            d.rectangle([x0 + bx, y1 - 12, x0 + bx + 40, y1], fill=(120, 120, 125))
            for wx in (bx + 6, bx + 18, bx + 30):
                d.rectangle([x0 + wx, y1 - 10, x0 + wx + 4, y1 - 6], fill=(255, 220, 120))
    elif kind == "balloon":
        d.rectangle([x0, y0, x1, y1], fill=(190, 215, 235))
        for cx, cy, r in ((30, 12, 9), (60, 8, 6), (280, 10, 8)):
            d.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r], fill=(255, 255, 255))
        d.ellipse([x0 + 112, y0 + 2, x0 + 208, y0 + 44], fill=(200, 40, 40))
        d.ellipse([x0 + 136, y0 + 2, x0 + 184, y0 + 44], fill=(255, 255, 255))
        d.ellipse([x0 + 152, y0 + 2, x0 + 168, y0 + 44], fill=(40, 90, 180))
        d.line([x0 + 136, y0 + 42, x0 + 146, y1 - 10], fill=INK, width=2)
        d.line([x0 + 184, y0 + 42, x0 + 174, y1 - 10], fill=INK, width=2)
        d.rectangle([x0 + 146, y1 - 10, x0 + 174, y1 - 4], fill=(120, 80, 40))
        d.rectangle([x0 + 146, y1 - 10, x0 + 174, y1 - 7], fill=(90, 60, 30))
        for cx, cy, c in ((40, 34, (255, 220, 90)), (280, 32, (255, 120, 90)),
                          (70, 40, (255, 255, 255)), (250, 42, (140, 220, 255)),
                          (20, 44, (255, 120, 200)), (300, 40, (255, 220, 90)),
                          (100, 48, (255, 120, 90)), (220, 48, (255, 220, 90))):
            d.ellipse([x0 + cx - 3, y0 + cy - 3, x0 + cx + 3, y0 + cy + 3], fill=c)
        d.rectangle([x0, y1 - 4, x1, y1], fill=(120, 120, 125))
    elif kind == "oilrig":
        d.rectangle([x0, y0, x1, y1], fill=(120, 180, 220))
        d.ellipse([x1 - 40, y0 + 6, x1 - 16, y0 + 30], fill=(255, 230, 120))
        for cx, cy in ((40, 12), (60, 16), (80, 12)):
            d.ellipse([x0 + cx - 2, y0 + cy - 2, x0 + cx + 2, y0 + cy + 2], fill=(255, 255, 255))
        d.rectangle([x0, y1 - 14, x1, y1], fill=(40, 90, 160))
        d.rectangle([x0 + 120, y0 + 22, x0 + 200, y0 + 34], fill=(200, 60, 40))
        d.line([x0 + 130, y0 + 22, x0 + 150, y0 + 2], fill=INK, width=3)
        d.line([x0 + 190, y0 + 22, x0 + 170, y0 + 2], fill=INK, width=3)
        d.line([x0 + 150, y0 + 2, x0 + 170, y0 + 2], fill=INK, width=3)
        d.line([x0 + 120, y0 + 34, x0 + 120, y0 + 44], fill=INK, width=2)
        d.line([x0 + 200, y0 + 34, x0 + 200, y0 + 44], fill=INK, width=2)
        d.rectangle([x0 + 150, y0 + 36, x0 + 170, y0 + 44], fill=(255, 255, 255), outline=INK)
        for wx in range(x0 + 10, x1 - 10, 26):
            d.arc([wx, y1 - 22, wx + 20, y1 - 10], 180, 360, fill=(255, 255, 255), width=2)
            d.arc([wx + 8, y1 - 14, wx + 28, y1 - 2], 180, 360, fill=(200, 230, 255), width=2)
        d.polygon([(x0 + 40, y1 - 16), (x0 + 52, y1 - 28), (x0 + 64, y1 - 16)], fill=(255, 255, 255))
        d.rectangle([x0 + 44, y1 - 18, x0 + 60, y1 - 14], fill=(120, 80, 40))
    elif kind == "candles":
        d.rectangle([x0, y0, x1, y1], fill=(30, 34, 52))
        d.arc([x0 + 90, y0 - 10, x0 + 230, y0 + 56], 0, 180, fill=(60, 90, 60), width=8)
        for i in range(10):
            ang = math.radians(i * 18)
            cx = x0 + 160 + 62 * math.cos(ang)
            cy = y0 + 26 + 30 * math.sin(ang)
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(200, 60, 60))
        for cx in (100, 130, 160, 190, 220):
            d.rectangle([x0 + cx - 5, y0 + 24, x0 + cx + 5, y1 - 4], fill=(240, 236, 220))
            d.ellipse([x0 + cx - 4, y0 + 14, x0 + cx + 4, y0 + 24], fill=(255, 200, 80))
            d.ellipse([x0 + cx - 2, y0 + 18, x0 + cx + 2, y0 + 22], fill=(255, 240, 180))
        d.ellipse([x0 + 36, y0 + 32, x0 + 58, y1 - 4], fill=(255, 255, 255))
        d.ellipse([x0 + 262, y0 + 32, x0 + 284, y1 - 4], fill=(255, 255, 255))
        d.ellipse([x0 + 44, y0 + 38, x0 + 50, y1 - 10], fill=(255, 220, 120))
        d.ellipse([x0 + 270, y0 + 38, x0 + 276, y1 - 10], fill=(255, 220, 120))
    elif kind == "station":
        d.rectangle([x0, y0, x1, y1], fill=(16, 24, 54))
        d.chord([x0 + 20, y1 - 52, x0 + 300, y1 + 8], 180, 360, fill=(40, 90, 180))
        d.ellipse([x0 + 60, y1 - 40, x0 + 120, y1 - 28], fill=(255, 255, 255))
        d.ellipse([x0 + 200, y1 - 36, x0 + 260, y1 - 26], fill=(200, 230, 255))
        for sx, sy in ((30, 10), (80, 22), (140, 8), (220, 14), (280, 24), (60, 36),
                       (250, 38), (20, 44), (110, 44), (200, 40), (300, 40), (170, 12)):
            d.ellipse([x0 + sx - 1, y0 + sy - 1, x0 + sx + 1, y0 + sy + 1], fill=(255, 255, 255))
        d.ellipse([x1 - 40, y0 + 8, x1 - 14, y0 + 34], fill=(240, 238, 210))
        d.rectangle([x0 + 120, y0 + 20, x0 + 200, y0 + 32], fill=(200, 200, 210))
        d.rectangle([x0 + 60, y0 + 22, x0 + 120, y0 + 30], fill=(40, 90, 180))
        d.rectangle([x0 + 200, y0 + 22, x0 + 260, y0 + 30], fill=(40, 90, 180))
        for wx in (70, 90, 110, 210, 230, 250):
            d.line([x0 + wx, y0 + 22, x0 + wx, y0 + 30], fill=(20, 60, 140), width=1)
        d.ellipse([x0 + 150, y0 + 14, x0 + 170, y0 + 38], fill=(255, 255, 255), outline=INK)
        d.line([x0 + 200, y0 + 26, x0 + 214, y0 + 12], fill=(200, 200, 200), width=2)
        d.ellipse([x0 + 212, y0 + 10, x0 + 216, y0 + 14], fill=(255, 80, 60))


# ---------------------------------------------------------------- map
CONTINENTS_LL = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 62),
     (-65, 60), (-55, 47), (-60, 45), (-75, 35), (-80, 25), (-81, 31),
     (-90, 21), (-95, 19), (-105, 20), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-168, 66)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, 0), (-35, -8), (-40, -20),
     (-50, -30), (-58, -38), (-65, -45), (-70, -55), (-73, -50), (-75, -35),
     (-80, -20), (-80, -5), (-80, 10)],
    [(-10, 36), (-5, 44), (0, 50), (5, 53), (8, 57), (18, 56), (21, 55),
     (28, 60), (30, 70), (40, 68), (45, 60), (40, 55), (35, 50), (30, 46),
     (23, 40), (15, 38), (5, 38), (-2, 37), (-10, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -30), (12, -18), (9, -1), (4, 6), (-8, 5), (-13, 8), (-17, 15)],
    [(40, 68), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72), (160, 70),
     (178, 66), (170, 60), (160, 55), (150, 45), (140, 40), (130, 35),
     (127, 35), (122, 30), (120, 25), (110, 20), (105, 10), (100, 5),
     (95, 15), (90, 22), (80, 8), (75, 20), (65, 25), (55, 25), (50, 30),
     (45, 30), (40, 36), (40, 68)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (150, -22), (146, -19),
     (142, -15), (136, -12), (132, -12), (126, -14), (122, -17), (114, -20),
     (113, -22)],
]
PINS = [  # (number, lon, lat, dx, dy) — 12 heroes; 12 = orbit, placed over Asia
    (1, 121.0, 25.0, 0, 0), (2, 71.0, 34.5, 0, 0), (3, 37.6, 55.7, 22, -10),
    (4, 145.0, -38.0, 0, 0), (5, 97.0, 19.5, 0, 0), (6, 31.9, 51.0, -22, 8),
    (7, 35.2, 31.8, 8, 14), (8, -118.0, 34.0, 0, 0), (9, -74.0, 40.7, 0, 0),
    (10, -59.0, -51.7, 0, 0), (11, 27.0, -32.0, 0, 0), (12, 105.0, 50.0, 18, -12),
]


def draw_map(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SEA)
    mw, mh = x1 - x0, y1 - y0
    for poly in CONTINENTS_LL:
        pts = [(x0 + (lon + 180) / 360 * mw, y0 + (78 - lat) / 133 * mh)
               for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(160, 150, 120))
    for n, lon, lat, dx, dy in PINS:
        px = x0 + (lon + 180) / 360 * mw + dx
        py = max(y0 + 10, min(y1 - 10, y0 + (78 - lat) / 133 * mh + dy))
        pin(d, px, py, n, r=9)


# ---------------------------------------------------------------- data
BADGE_FILL = {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": RED,
              "ON RECORD": NAVY, "OFFICIAL": BLUE}

HEROES = [
    dict(n=1, art=art_taiwan, band="DPP TAKES TAICHUNG",
         place="TAIPEI · TAIWAN LOCAL ELECTIONS", badge="CONFIRMED",
         body="Ruling party gains: DPP wins 10 of 22 top local posts, up from 5. KMT keeps Taipei.",
         why="WHY IT MATTERS: First DPP gains in a decade.",
         meta="Chiang 53.7%, Shen 45.7% · turnout 72.1%",
         source="Focus Taiwan/CNA · AP · Reuters"),
    dict(n=2, art=art_kunar, band="10 PUPILS DEAD",
         place="KUNAR · AFGHANISTAN · DISASTER", badge="CONFIRMED",
         body="Blast by a school in Kunar: officials blame a mining explosives store. About 110 hurt.",
         why="WHY IT MATTERS: Most victims were children.",
         meta="10 dead, 110 hurt · Asadabad",
         source="AP · Reuters"),
    dict(n=3, art=art_drones, band="1,246 DOWNED",
         place="MOSCOW · RUSSIA-UKRAINE · WAR", badge="CLAIM",
         body="Moscow claims it downed 1,246 drones overnight; Kyiv says 7 killed in Nizhyn.",
         why="WHY IT MATTERS: Near-record count.",
         meta="123 near Moscow · near-record count",
         source="Reuters · Globe and Mail"),
]

GRID = [
    dict(n=4, art="parliament", band="LABOR SWEPT OUT",
         place="VICTORIA, AUSTRALIA", badge="CONFIRMED",
         body="Coalition landslide: Jess Wilson will be premier after 12 years of Labor.",
         source="ABC · Guardian"),
    dict(n=5, art="wedding_blast", band="WEDDING BOMBED",
         place="MOE BYE, MYANMAR", badge="REPORTED",
         body="Airstrike hits a wedding: 21 dead incl. 5 children, rights group says.",
         source="Reuters · AP"),
    dict(n=6, art="city_smoke", band="7 KILLED IN NIZHYN",
         place="NIZHYN, UKRAINE", badge="CONFIRMED",
         body="Russian strikes kill 10 across Ukraine; 162 launched, 141 downed.",
         source="AP · Ukrinform"),
    dict(n=7, art="podium", band="ROTATION OFFER",
         place="JERUSALEM, ISRAEL", badge="ON RECORD",
         body="Netanyahu offers rival Eisenkot first turn as PM; no answer yet.",
         source="Times of Israel · Haaretz"),
    dict(n=8, art="seismo", band="M5.0 QUAKE",
         place="LOS ANGELES, CALIFORNIA", badge="CONFIRMED",
         body="Los Angeles shakes: strongest in 12 yrs; no injuries; 40+ aftershocks.",
         source="USGS · AP"),
    dict(n=9, art="balloon", band="100TH PARADE",
         place="NEW YORK CITY", badge="CONFIRMED",
         body="Macy's 100th parade marches, two days late after a storm.",
         source="CBS New York · ABC News · CNN"),
    dict(n=10, art="oilrig", band="OIL HALT REJECTED",
         place="FALKLANDS · SOUTH ATLANTIC", badge="OFFICIAL",
         body="Tribunal rejects Argentina bid to halt Falklands drilling, 18–3.",
         source="CNN · Reuters"),
    dict(n=11, art="candles", band="STATE FUNERAL",
         place="EASTERN CAPE, S. AFRICA", badge="CONFIRMED",
         body="South Africa buries Mlambo-Ngcuka, first woman deputy president, aged 71.",
         source="News Central TV"),
    dict(n=12, art="station", band="CREW HANDOVER",
         place="TIANGONG · SPACE", badge="CONFIRMED",
         body="China's crews hand over at Tiangong; Pakistan's Zeeshan Ali returns on Shenzhou-23.",
         source="Xinhua"),
]

ALSO = [
    (13, "Kamchatka Deep M6.7 quake, no damage", "USGS"),
    (14, "Taiwan nuclear vote passes, Yes 61.99%", "Focus Taiwan"),
    (15, "Albania protest turns violent; 30+ hurt", "AP"),
    (16, "Trump-linked WLFI token crashes ~50%", "Reuters"),
    (17, "UN rapporteur Albanese reaches Mexico", "Reuters"),
    (18, "Ukraine marks Holodomor Remembrance Day", "Kyiv Post"),
    (19, "EPA: no lead rise after Iowa blast", "Reuters"),
    (20, "German BSW backs AfD cooperation; 30 quit", "dpa"),
    (21, "Chess title match level at 2-2 after 4 draws", "Guardian"),
    (22, "Alavés stun Real Madrid 2-1", "LiveScore"),
    (23, "Paderborn rout Schalke 8-1; Bayern held", "LiveScore"),
    (24, "S&P lifts South Africa to BB+", "BusinessDay"),
    (25, "Nigeria INEC mock accreditation begins", "News Central TV"),
    (26, "Brazil police arrest ex-Banco Master CEO", "Reuters"),
    (27, "Cygnus XL rolls to pad for ISS launch", "NASA"),
    (28, "Ohio State blanks Michigan 45-0", "UBStandard"),
    (29, "Davis Cup: Spain reach final, beat Britain 2-0", "AP"),
    (30, "Malinin wins NHK Trophy in Tokyo", "Reuters"),
    (31, "El Niño floods hit Peru and Ecuador", "AP"),
    (32, "Russell takes Qatar GP pole, 1:21.695", "Reuters"),
    (33, "India 116/6 after NZ 356, Day 2", "ICC"),
    (34, "Honduras bus crash kills 9, hurts 28", "Reuters"),
    (35, "Brentford thrash Man Utd 4-0", "Reuters"),
    (36, "UK confirms DWP cyberattack", "Reuters"),
    (37, "Algeria holds local elections; turnout 34.5%", "APS"),
    (38, "About 1,000 migrants reach Crete in one day", "Reuters"),
    (39, "Palmeiras beat Estudiantes 1-0", "FIFA.com"),
    (40, "All Blacks beat England 26-8 at Twickenham", "Reuters"),
]

NUMBERS = [("10 OF 22", "DPP wins · local elections"),
           ("110", "Kunar wounded · officials"),
           ("1,246", "Drones · Russian claim"),
           ("12 YEARS", "Labor rule in Victoria"),
           ("61.99%", "Taiwan Yes · nuclear power")]

PILLS = [("N. AMERICA", 6, NAVY), ("LATIN AM.", 4, TEAL), ("EUROPE", 11, BLUE),
         ("RUS/UKR", 3, RED), ("MID. EAST", 2, AMBER), ("AFRICA", 2, GREEN),
         ("S. ASIA", 2, (120, 80, 160)), ("E. ASIA", 3, NAVY2),
         ("SE ASIA", 2, TEAL), ("OCEANIA", 2, BLUE), ("S. ATLANTIC", 1, GRAY),
         ("SPACE", 2, (90, 90, 90))]

TIMELINE = [("05:00", "Kunar blast"), ("08:00", "Taiwan polls close"),
            ("09:30", "Victoria concession"), ("13:15", "Kamchatka"),
            ("13:30", "Macy's parade"), ("17:30", "LA quake"), ("20:00", "Libertadores final")]


# ---------------------------------------------------------------- tiles
def hero_tile(d, x, y, w, h, t):
    d.rectangle([x, y, x + w, y + h], fill=PAPER2, outline=NAVY, width=1)
    t["art"](d, x + 1, y + 1, x + w - 1, y + 88)
    d.rectangle([x, y + 88, x + w, y + 114], fill=RED)
    d.text((x + 8, y + 93), t["band"], font=F(SANSB, 15), fill=(255, 255, 255))
    d.text((x + 2, y + 117), t["place"], font=F(SANSB, 10), fill=GRAY)
    bw = badge_w(d, t["badge"], fs=9)
    badge(d, x + w - 2 - bw, y + 115, t["badge"], BADGE_FILL[t["badge"]], fs=9)
    fb = F(SANS, 11)
    bl = wrap(d, t["body"], fb, w - 4)
    d.text((x + 2, y + 131), bl[0], font=fb, fill=INK)
    if len(bl) > 1:
        d.text((x + 2, y + 144), bl[1], font=fb, fill=INK)
    d.text((x + 2, y + 157), t["why"], font=F(SANSB, 10), fill=RED)
    d.text((x + 2, y + 170), t["meta"], font=F(SANSB, 10), fill=NAVY2)
    d.text((x + 2, y + 181), t["source"], font=F(SANS, 9), fill=GRAY)


def grid_tile(d, x, y, w, h, t):
    d.rectangle([x, y, x + w, y + h], fill=PAPER2, outline=NAVY, width=1)
    art_grid(d, t["art"], x + 1, y + 1, x + w - 1, y + 57)
    d.rectangle([x, y + 57, x + w, y + 75], fill=RED)
    d.text((x + 8, y + 60), t["band"], font=F(SANSB, 12), fill=(255, 255, 255))
    d.text((x + 2, y + 79), t["place"], font=F(SANSB, 9), fill=GRAY)
    bw = badge_w(d, t["badge"], fs=8)
    badge(d, x + w - 2 - bw, y + 78, t["badge"], BADGE_FILL[t["badge"]], fs=8)
    fb = F(SANS, 10)
    bl = wrap(d, t["body"], fb, w - 4)
    d.text((x + 2, y + 92), bl[0], font=fb, fill=INK)
    if len(bl) > 1:
        d.text((x + 2, y + 104), bl[1], font=fb, fill=INK)
    d.text((x + 2, y + 117), t["source"], font=F(SANS, 8), fill=GRAY)


# ---------------------------------------------------------------- render
def render():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    y = 0
    # top band
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((16, 4), "THE WORLD IN ONE DAY", font=F(SANSB, 12), fill=(255, 255, 255))
    mid = "ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026"
    d.text((512, 5), mid, font=F(SANSB, 10), fill=GOLD, anchor="mt")
    d.text((1008, 5), "40 STORIES · 12 REGIONS · 25 FIELDS",
           font=F(SANSB, 10), fill=GOLD, anchor="rt")
    y = 24
    # date
    d.text((512, y + 3), "Saturday 28 November 2026", font=F(SERIFB, 41),
           fill=INK, anchor="mt")
    y += 52
    # red sub-headline
    d.text((512, y + 1), "Taiwan and Victoria vote, a blast beside an Afghan school kills 10, "
           "Russia claims 1,246 drones downed",
           font=F(SERIF, 15), fill=RED, anchor="mt")
    y += 18
    # top-3 strip
    y3 = y
    d.rectangle([0, y3, W, y3 + 22], fill=NAVY2)
    strips = [("01", "DPP takes Taichung"), ("02", "Blast by a school kills 10"),
              ("03", "Russia claims 1,246 drones downed")]
    for i, (n, t) in enumerate(strips):
        sx = 16 + i * 336
        d.text((sx, y3 + 4), n, font=F(SANSB, 12), fill=GOLD)
        d.text((sx + 26, y3 + 4), t, font=F(SANSB, 12), fill=(255, 255, 255))
    y += 22
    # hero row
    for i, t in enumerate(HEROES):
        hero_tile(d, 16 + i * 336, y, 320, 190, t)
    y += 190
    # grid 3x3
    for r in range(3):
        for c in range(3):
            grid_tile(d, 16 + c * 336, y + r * 128, 320, 128, GRID[r * 3 + c])
    y += 384
    # numbers band
    d.rectangle([0, y, W, y + 44], fill=DARK)
    d.text((16, y + 13), "SATURDAY\nIN NUMBERS", font=F(SANSB, 10), fill=GOLD)
    seg = (1008 - 160) // 5
    for i, (num, lab) in enumerate(NUMBERS):
        sx = 176 + i * seg
        d.text((sx, y + 5), num, font=F(SANSB, 20), fill=(255, 255, 255))
        d.text((sx, y + 28), lab, font=F(SANS, 9), fill=(200, 200, 190))
    y += 44
    # region pills
    d.text((16, y + 6), "REGIONS:", font=F(SANSB, 9), fill=GRAY)
    px = 84
    for name, cnt, col in PILLS:
        f = F(SANSB, 9)
        lab = f"{name} {cnt}"
        w = d.textlength(lab, font=f) + 12
        d.rounded_rectangle([px, y + 3, px + w, y + 21], radius=9, fill=col)
        d.text((px + 6, y + 6), lab, font=f, fill=(255, 255, 255))
        px += w + 4
    y += 24
    # bottom band: map + utc + date check
    by = y
    d.text((16, by + 2), "WHERE IT HAPPENED — PINS 1–12 · SCHEMATIC, NOT TO SCALE",
           font=F(SANSB, 10), fill=NAVY)
    draw_map(d, 16, by + 18, 560, by + 94)
    leg = ("1 Taipei · 2 Kunar · 3 Moscow · 4 Melbourne · 5 Moe Bye · 6 Nizhyn · "
           "7 Jerusalem · 8 Los Angeles")
    leg2 = "9 New York · 10 Falklands · 11 E. Cape · 12 orbit (Tiangong)"
    d.text((16, by + 96), leg, font=F(SANS, 8), fill=GRAY)
    d.text((16, by + 106), leg2, font=F(SANS, 8), fill=GRAY)
    rx = 576
    d.text((rx, by + 2), "THE DAY IN UTC", font=F(SANSB, 10), fill=NAVY)
    tl = " · ".join(f"{t} {s}" for t, s in TIMELINE)
    for i, line in enumerate(wrap(d, tl, F(SANS, 10), 1008 - rx)):
        d.text((rx, by + 16 + i * 13), line, font=F(SANS, 10), fill=INK)
    d.rectangle([rx, by + 46, 1008, by + 110], outline=RED, width=2)
    d.text((rx + 8, by + 51), "DATE CHECK — LEFT OUT / NOT YET",
           font=F(SANSB, 10), fill=RED)
    dc = ["LEFT OUT: Black Friday (Fri 27) · US bank failure (Fri 27) · S&P France (Fri 27)",
          "Kenya cult (Fri 27) · MSF Gaza (Fri 27) · Pacific Archer (Thu 26)",
          "NOT YET: Spain votes (Sun 29) · Davis Cup final (Sun 29) · Estonia (Mon 1 Dec)"]
    for i, line in enumerate(dc):
        d.text((rx + 8, by + 66 + i * 13), line, font=F(SANS, 9), fill=INK)
    y += 112
    # ALSO
    d.text((16, y + 2), "ALSO ON SATURDAY 28 NOVEMBER — 28 MORE STORIES, ALL FIRST REPORTED TODAY",
           font=F(SANSB, 11), fill=NAVY)
    cols = [ALSO[i::3] for i in range(3)]
    f9 = F(SANS, 9)
    for ci, col in enumerate(cols):
        cx = 16 + ci * 336
        for ri, (n, head, src) in enumerate(col):
            yy = y + 18 + ri * 10.4
            d.text((cx, yy), f"{n} {head} — {src}", font=f9, fill=INK)
    y += 122
    # footer
    d.text((16, y + 1), "HOW SURE: OFFICIAL — an authority or party says · CONFIRMED — directly "
           "acknowledged · REPORTED — attributed · CLAIM — one side's word, unverified",
           font=F(SANS, 8), fill=GRAY)
    d.text((16, y + 11), "SOURCES: AP · Reuters · USGS · Al Jazeera · Focus Taiwan · CNA · ABC · "
           "Guardian · NASA · Xinhua · FIFA.com · dpa · APS · ICC — All art drawn with code; no photographs.",
           font=F(SANS, 8), fill=GRAY)
    y += 22
    print("final y =", y)
    assert y <= H, y
    im.save("entry.png", optimize=True)
    print("saved entry.png (1024, 1024)")


if __name__ == "__main__":
    render()
