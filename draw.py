#!/usr/bin/env python3
"""NI28 v3 — 'Saturday in Five Acts'.
Renders entry.png (1024x1024). New framework: five horizontal ACT bands
(the day as five chapters), not a newspaper tile grid. Same 40 verified
stories as v2, reorganised. Pillow only, deterministic.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
PAPER2 = (255, 252, 244)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
RED = (179, 39, 30)
GOLD = (201, 162, 39)
GRAY = (110, 110, 100)
BLUE = (38, 84, 160)
GREEN = (46, 125, 60)
AMBER = (176, 110, 0)
TEAL = (0, 120, 120)
SEA = (220, 230, 238)
LAND = (232, 220, 192)
SKY = (190, 215, 235)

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


def badge(d, x, y, label, fill):
    f = F(SANSB, 10)
    w = d.textlength(label, font=f) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=fill)
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def pin(d, cx, cy, n, r=9):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    f = F(SANSB, 11)
    d.text((cx, cy), str(n), font=f, fill=(255, 255, 255), anchor="mm")


# ---------------------------------------------------------------- scenes
def scene_votes(d, x0, y0, x1, y1):
    """Taiwan seat chart as art: 22 seats on a rainbow arc + ballot box."""
    d.rectangle([x0, y0, x1, y1], fill=(214, 232, 244))
    d.ellipse([x1 - 52, y0 + 8, x1 - 20, y0 + 40], fill=(255, 214, 90))
    cx, cy, R = (x0 + x1) // 2 - 30, y1 - 8, 62
    cols = [BLUE] * 11 + [GREEN] * 10 + [(120, 120, 120)]
    for i, c in enumerate(cols):
        ang = math.radians(180 - i * (180 / 21))
        px = cx + R * math.cos(ang)
        py = cy - R * math.sin(ang) * 0.85
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=c, outline=(255, 255, 255), width=1)
    d.rectangle([cx - 52, cy - 4, cx + 52, cy + 2], fill=NAVY)
    bx, by = x1 - 78, y1 - 58
    d.rectangle([bx, by, bx + 56, by + 46], fill=NAVY)
    d.rectangle([bx + 8, by - 14, bx + 48, by + 2], fill=(255, 255, 255), outline=NAVY)
    d.rectangle([bx + 18, by + 6, bx + 38, by + 10], fill=(255, 255, 255))
    f = F(SANSB, 11)
    d.text((x0 + 10, y1 - 44), "KMT 11", font=f, fill=BLUE)
    d.text((x0 + 10, y1 - 28), "DPP 10", font=f, fill=GREEN)


def scene_blast(d, x0, y0, x1, y1):
    """Kunar school + blast burst, mountains behind."""
    d.rectangle([x0, y0, x1, y1], fill=(250, 224, 170))
    d.polygon([(x0, y1), (x0 + 90, y0 + 26), (x0 + 180, y1)], fill=(150, 150, 145))
    d.polygon([(x0 + 150, y1), (x0 + 260, y0 + 40), (x0 + 340, y1)], fill=(130, 130, 125))
    d.rectangle([x0, y1 - 26, x1, y1], fill=(196, 164, 120))
    sx, sy = x0 + 36, y1 - 78
    d.rectangle([sx, sy, sx + 120, sy + 52], fill=(244, 230, 200), outline=INK)
    d.polygon([(sx - 8, sy), (sx + 60, sy - 26), (sx + 128, sy)], fill=RED)
    for wx in (sx + 14, sx + 52, sx + 90):
        d.rectangle([wx, sy + 14, wx + 22, sy + 34], fill=(120, 180, 220), outline=INK)
    d.rectangle([sx + 52, sy + 34, sx + 68, sy + 52], fill=(120, 80, 40))
    bx, by = x0 + 225, y0 + 34
    pts = []
    for i in range(24):
        ang = math.radians(i * 15)
        r = 34 if i % 2 == 0 else 16
        pts.append((bx + r * math.cos(ang), by + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 140, 0))
    d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=(255, 220, 60))
    for cx, cy, r in ((bx - 44, by + 22, 12), (bx + 42, by + 26, 14), (bx - 20, by - 34, 10)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 115))


def scene_drones(d, x0, y0, x1, y1):
    """Night sky over the war: drones, moon, city silhouette."""
    d.rectangle([x0, y0, x1, y1], fill=(16, 24, 54))
    for sx, sy in ((30, 14), (80, 30), (140, 10), (200, 26), (260, 12), (310, 34),
                   (55, 48), (170, 44), (235, 52), (295, 18)):
        d.ellipse([x0 + sx - 1, y0 + sy - 1, x0 + sx + 1, y0 + sy + 1], fill=(255, 255, 255))
    d.ellipse([x1 - 58, y0 + 10, x1 - 26, y0 + 42], fill=(240, 238, 210))
    d.ellipse([x1 - 50, y0 + 16, x1 - 26, y0 + 42], fill=(16, 24, 54))
    for dx, dy in ((60, 60), (130, 44), (190, 66), (250, 46), (300, 70)):
        cx, cy = x0 + dx, y0 + dy
        d.line([cx - 9, cy, cx + 9, cy], fill=(200, 200, 200), width=2)
        d.line([cx, cy - 4, cx, cy + 4], fill=(200, 200, 200), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 60, 40))
    fx, fy = x0 + 150, y0 + 78
    d.line([fx, fy - 30, fx + 6, fy], fill=(150, 150, 150), width=2)
    for i in range(4):
        r = 5 + i * 3
        d.ellipse([fx - r, fy - 34 - i * 8 - r, fx + r, fy - 34 - i * 8 + r],
                  outline=(150, 150, 150))
    d.rectangle([x0, y1 - 20, x1, y1], fill=(10, 14, 32))
    for bx, bw, bh in ((10, 26, 12), (48, 18, 16), (78, 30, 9), (120, 22, 14),
                       (160, 26, 11), (205, 20, 15), (250, 28, 10), (295, 24, 13)):
        d.rectangle([x0 + bx, y1 - 20 - bh, x0 + bx + bw, y1 - 20], fill=(30, 38, 70))
        d.rectangle([x0 + bx + 6, y1 - 20 - bh - 4, x0 + bx + 10, y1 - 20 - bh],
                    fill=(255, 200, 80))


def scene_planet(d, x0, y0, x1, y1):
    """Left: Kamchatka volcano + seismic zigzag. Right: sea + rescue boat."""
    mid = x0 + (x1 - x0) * 55 // 100
    d.rectangle([x0, y0, mid, y1], fill=(226, 232, 238))
    d.polygon([(x0 + 10, y1), (x0 + 95, y0 + 22), (x0 + 180, y1)], fill=(120, 120, 118))
    d.polygon([(x0 + 78, y0 + 34), (x0 + 95, y0 + 22), (x0 + 112, y0 + 34),
               (x0 + 104, y0 + 52), (x0 + 96, y0 + 42), (x0 + 86, y0 + 52)],
              fill=(200, 40, 30))
    for cx, cy, r in ((x0 + 70, y0 + 16, 12), (x0 + 100, y0 + 8, 14), (x0 + 126, y0 + 18, 10)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 148))
    zz = []
    for i in range(7):
        zz.append((x0 + 14 + i * 24, y1 - 30 - (10 if i % 2 else 0)))
    d.line(zz, fill=RED, width=3)
    d.rectangle([mid, y0, x1, y1], fill=(120, 180, 220))
    for wy in (y0 + 30, y0 + 58, y0 + 86):
        for wx in range(mid + 8, x1 - 20, 34):
            d.arc([wx, wy, wx + 28, wy + 16], 180, 360, fill=(255, 255, 255), width=2)
    hx, hy = mid + 48, y1 - 52
    d.polygon([(hx, hy), (hx + 64, hy), (hx + 56, hy + 16), (hx + 8, hy + 16)], fill=(255, 120, 40))
    d.line([hx + 32, hy, hx + 32, hy - 26], fill=INK, width=2)
    d.polygon([(hx + 32, hy - 26), (hx + 52, hy - 18), (hx + 32, hy - 10)], fill=RED)
    d.ellipse([x1 - 46, y0 + 12, x1 - 18, y0 + 40], fill=(255, 214, 90))


def scene_games(d, x0, y0, x1, y1):
    """Stadium: crowd, green pitch, gold trophy, rugby ball, confetti."""
    d.rectangle([x0, y0, x1, y1], fill=(32, 64, 110))
    for ry in (y0 + 12, y0 + 28, y0 + 44):
        for rx in range(x0 + 10, x1 - 10, 18):
            c = [(255, 220, 90), (255, 255, 255), (255, 120, 90), (140, 220, 255)][(rx + ry) % 4]
            d.ellipse([rx, ry, rx + 7, ry + 7], fill=c)
    d.rectangle([x0, y1 - 44, x1, y1], fill=(46, 125, 60))
    d.line([x0, y1 - 44, x1, y1 - 44], fill=(255, 255, 255), width=2)
    d.ellipse([x0 + 40, y1 - 34, x0 + 300, y1 - 6], outline=(255, 255, 255), width=2)
    tx, ty = x0 + 150, y0 + 52
    d.polygon([(tx - 26, ty), (tx + 26, ty), (tx + 18, ty + 26), (tx - 18, ty + 26)], fill=GOLD)
    d.arc([tx - 34, ty + 2, tx - 14, ty + 22], 90, 270, fill=GOLD, width=4)
    d.arc([tx + 14, ty + 2, tx + 34, ty + 22], 270, 90, fill=GOLD, width=4)
    d.rectangle([tx - 4, ty + 26, tx + 4, ty + 34], fill=GOLD)
    d.rectangle([tx - 14, ty + 34, tx + 14, ty + 40], fill=GOLD)
    d.ellipse([tx - 30, ty - 6, tx - 18, ty + 6], fill=(255, 255, 255))
    bx, by = x1 - 66, y1 - 30
    d.ellipse([bx - 26, by - 14, bx + 26, by + 14], fill=(140, 90, 50))
    d.line([bx - 8, by - 12, bx + 8, by + 12], fill=(255, 255, 255), width=2)
    for cx, cy, c in ((x0 + 30, y0 + 62, (255, 220, 90)), (x0 + 300, y0 + 70, (255, 120, 90)),
                      (x0 + 90, y0 + 78, (255, 255, 255)), (x0 + 240, y0 + 84, (140, 220, 255))):
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=c)


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(40, 60), (150, 40), (230, 70), (250, 130), (200, 190), (130, 200), (60, 150)],
    [(190, 220), (250, 220), (270, 290), (230, 350), (195, 290)],
    [(430, 55), (520, 40), (545, 90), (500, 115), (445, 100)],
    [(445, 140), (540, 140), (555, 230), (500, 290), (455, 230)],
    [(560, 30), (760, 25), (830, 80), (790, 160), (680, 170), (590, 120)],
    [(740, 250), (820, 250), (835, 285), (760, 290)],
]
PINS = [  # (number, lon, lat, dx, dy)
    (1, 121.0, 25.0, 0, 0), (2, 145.0, -38.0, 0, 0), (3, 71.0, 34.5, 0, 0),
    (4, 97.0, 19.5, 0, 0), (5, 37.6, 55.7, 16, -8), (6, 31.9, 51.0, -16, 6),
    (7, 35.2, 31.8, 8, 14), (8, 158.0, 53.0, 0, 0), (9, -118.0, 34.0, 0, 0),
    (10, 25.0, 35.3, 0, 0), (11, -56.0, -34.9, 0, 0), (12, -0.1, 51.5, 0, 0),
    (13, -74.0, 40.7, 0, 0),
]
PIN_NAMES = {1: "Taipei", 2: "Melbourne", 3: "Kunar", 4: "Moe Bye", 5: "Moscow",
             6: "Nizhyn", 7: "Jerusalem", 8: "Kamchatka", 9: "Los Angeles",
             10: "Crete", 11: "Montevideo", 12: "London", 13: "New York"}


def draw_map(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SEA)
    mw, mh = x1 - x0, y1 - y0
    for poly in CONTINENTS:
        pts = [(x0 + px * mw // 880, y0 + py * mh // 380) for px, py in poly]
        d.polygon(pts, fill=LAND, outline=(160, 150, 120))
    for n, lon, lat, dx, dy in PINS:
        px = x0 + (lon + 180) / 360 * mw + dx
        py = y0 + (78 - lat) / 133 * mh + dy
        pin(d, px, py, n, r=9)


# ---------------------------------------------------------------- layout
BADGE_FILL = {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": RED,
              "ON RECORD": NAVY, "OFFICIAL": BLUE}

ACTS = [
    ("I", "THE VOTES", scene_votes, 92, [
        dict(n=1, place="TAIPEI", region="EAST ASIA", cat="ELECTION", badge="CONFIRMED",
             headline="KMT keeps Taipei and 11 posts; DPP doubles to 10",
             body="22 cities and counties · Chiang 53.7%, Shen 45.7% · turnout 72.1%.",
             why="First DPP gains in a decade.",
             meta="08:00 UTC polls close · Focus Taiwan/CNA · AP · Reuters"),
        dict(n=2, place="MELBOURNE", region="OCEANIA", cat="ELECTION", badge="CONFIRMED",
             headline="Victoria votes Labor out after 12 years",
             body="Coalition 49+ of 88 seats; Wilson, 36, to be premier.",
             why="12 yrs of Labor rule ends.",
             meta="09:30 UTC concession · ABC · Guardian"),
    ]),
    ("II", "THE BLAST", scene_blast, 92, [
        dict(n=3, place="KUNAR", region="SOUTH ASIA", cat="DISASTER", badge="CONFIRMED",
             headline="Blast beside an Afghan school kills 10",
             body="10 dead, 110 hurt; depot store blew up in Asadabad.",
             why="Most victims were children.",
             meta="≈05:00 UTC · AP · Reuters"),
        dict(n=4, place="MOE BYE", region="SE ASIA", cat="WAR", badge="REPORTED",
             headline="Myanmar wedding air strike: 21 dead, group says",
             body="21 dead incl. 5 children at a wedding; rights group.",
             why="Civilians pay the price.",
             meta="Reuters · AP"),
    ]),
    ("III", "THE WAR", scene_drones, 116, [
        dict(n=5, place="MOSCOW", region="EUROPE", cat="WAR", badge="CLAIM",
             headline="Russia says it downed 1,246 Ukrainian drones",
             body="1,246 overnight; 123 near Moscow; Kyiv says 7 killed in Nizhyn.",
             why="Near-record count.",
             meta="≈05:00 UTC · Reuters · Globe and Mail"),
        dict(n=6, place="NIZHYN", region="UKRAINE", cat="WAR", badge="CONFIRMED",
             headline="Russian strikes kill 10 across Ukraine",
             body="7 killed in Nizhyn; 162 launched, 141 downed.",
             why="Power grid hit again.",
             meta="AP · Ukrinform"),
        dict(n=7, place="JERUSALEM", region="MIDDLE EAST", cat="POLITICS", badge="ON RECORD",
             headline="Netanyahu offers rival Eisenkot first turn as PM",
             body="Rotation deal offered; no answer yet.",
             why="Unity government, close.",
             meta="≈18:00 UTC · Times of Israel · Haaretz"),
    ]),
    ("IV", "THE PLANET", scene_planet, 116, [
        dict(n=8, place="KAMCHATKA", region="EAST ASIA", cat="QUAKE", badge="OFFICIAL",
             headline="M6.7 quake shakes Kamchatka, no damage",
             body="Deep quake 62 km from Yelizovo; 188 km deep.",
             why="No tsunami reported.",
             meta="13:15 UTC · USGS"),
        dict(n=9, place="LOS ANGELES", region="NORTH AMERICA", cat="QUAKE", badge="CONFIRMED",
             headline="M5.0 quake shakes Los Angeles",
             body="Strongest in 12 yrs; no injuries; 40+ aftershocks.",
             why="40+ aftershocks followed.",
             meta="17:30 UTC · USGS · AP"),
        dict(n=10, place="CRETE", region="EUROPE", cat="RESCUE", badge="OFFICIAL",
             headline="About 1,000 migrants reach Crete in one day",
             body="2 dead, 41 rescued off Gavdos islet; 12+ operations.",
             why="12 rescues in a day.",
             meta="Reuters · AP"),
    ]),
    ("V", "SPORT & SPECTACLE", scene_games, 116, [
        dict(n=11, place="MONTEVIDEO", region="LATIN AMERICA", cat="SPORT", badge="OFFICIAL",
             headline="Palmeiras beat Estudiantes 1-0",
             body="4th Libertadores title; Ramón Sosa header, minute 52.",
             why="Fourth crown.",
             meta="20:00 UTC · FIFA.com · Reuters"),
        dict(n=12, place="LONDON", region="EUROPE", cat="RUGBY", badge="CONFIRMED",
             headline="All Blacks beat England 26-8 at Twickenham",
             body="New Zealand dominate at Twickenham; 26-8.",
             why="A statement win in London.",
             meta="Reuters · AP"),
        dict(n=13, place="NEW YORK", region="NORTH AMERICA", cat="PARADE", badge="CONFIRMED",
             headline="Macy's 100th parade marches, two days late",
             body="First weather delay in parade history; storm moved it.",
             why="First ever delay.",
             meta="13:30 UTC · CBS New York · ABC News · CNN"),
    ]),
]

ALSO = [
    (14, "Falklands court rejects Argentina bid", "CNN"),
    (15, "Mlambo-Ngcuka state funeral held", "News Central TV"),
    (16, "Tiangong crews hand over in orbit", "Xinhua"),
    (17, "Taiwan nuclear vote passes, Yes 61.99%", "Focus Taiwan"),
    (18, "Albania protest turns violent; 30+ hurt", "AP"),
    (19, "Trump-linked WLFI token crashes ~50%", "Reuters"),
    (20, "UN rapporteur Albanese reaches Mexico", "Reuters"),
    (21, "Ukraine marks Holodomor Remembrance Day", "Kyiv Post"),
    (22, "EPA: no lead rise after Iowa blast", "Reuters"),
    (23, "German BSW backs AfD cooperation; 30 quit", "dpa"),
    (24, "Chinese shoppers snub pricey down jackets", "Reuters"),
    (25, "Alavés stun Real Madrid 2-1", "LiveScore"),
    (26, "Paderborn rout Schalke 8-1; Bayern held", "LiveScore"),
    (27, "S&P lifts South Africa to BB+", "BusinessDay"),
    (28, "Nigeria INEC mock accreditation begins", "News Central TV"),
    (29, "Brazil police arrest ex-Banco Master CEO", "Reuters"),
    (30, "Cygnus XL rolls to pad for ISS launch", "NASA"),
    (31, "Ohio State blanks Michigan 45-0", "UBStandard"),
    (32, "Davis Cup: Spain reach final, beat Britain 2-0", "AP"),
    (33, "Malinin wins NHK Trophy in Tokyo", "Reuters"),
    (34, "El Niño floods hit Peru and Ecuador", "AP"),
    (35, "Russell takes Qatar GP pole, 1:21.695", "Reuters"),
    (36, "India 116/6 after NZ 356, Day 2", "ICC"),
    (37, "Honduras bus crash kills 9, hurts 28", "Reuters"),
    (38, "Brentford thrash Man Utd 4-0", "Reuters"),
    (39, "UK confirms DWP cyberattack", "Reuters"),
    (40, "Algeria holds local elections; turnout 34.5%", "APS"),
]

TIMELINE = [("≈05:00", "Kunar blast"), ("08:00", "Taiwan polls"),
            ("09:30", "Victoria"), ("13:15", "Kamchatka"),
            ("13:30", "Macy's parade"), ("17:30", "LA quake"), ("20:00", "Libertadores")]

NUMBERS = [("10", "killed, 110 hurt · Kunar blast"),
           ("1,246", "drones Russia claims downed"),
           ("61.99%", "Taiwan Yes to nuclear power"),
           ("M6.7", "Kamchatka quake, 13:15 UTC"),
           ("M5.0", "LA quake, strongest in 12 yrs"),
           ("49+", "Victoria seats, Coalition")]


def act_band(d, y, h, roman, title, art_fn, stories):
    x0, x1 = 16, 1008
    ax1 = 356
    d.line([x0, y, x1, y], fill=NAVY, width=2)
    art_fn(d, x0, y + 2, ax1, y + h - 2)
    d.rectangle([x0, y + 2, ax1, y + h - 2], outline=NAVY, width=2)
    tab = "ACT %s — %s" % (roman, title)
    f = F(SANSB, 11)
    tw = d.textlength(tab, font=f) + 16
    d.rectangle([x0, y + 2, x0 + tw, y + 22], fill=NAVY)
    d.text((x0 + 8, y + 5), tab, font=f, fill=(255, 255, 255))
    n = len(stories)
    rh = h / n
    sx = ax1 + 14
    sw = x1 - sx
    if n == 3:
        off, fs = (2, 16, 28), (13, 11, 10)
    else:
        off, fs = (4, 20, 34), (14, 12, 11)
    for i, s in enumerate(stories):
        ry = y + i * rh
        pin(d, sx + 10, ry + off[0] + 7, s["n"], r=9)
        tx = sx + 26
        head = "%s · %s" % (s["place"], s["headline"])
        fh = F(SANSB, fs[0])
        fb10 = F(SANSB, 10)
        bw = d.textlength(s["badge"], font=fb10) + 12
        badge(d, x1 - bw, ry + off[0] - 1, s["badge"], BADGE_FILL[s["badge"]])
        max_hw = sw - 26 - bw - 12
        hl = wrap(d, head, fh, max_hw)
        d.text((tx, ry + off[0]), hl[0], font=fh, fill=INK)
        fb = F(SANS, fs[1])
        bl = wrap(d, s["body"], fb, sw - 26)
        d.text((tx, ry + off[1]), bl[0], font=fb, fill=(60, 60, 60))
        fw = F(SANSB, fs[2])
        d.text((tx, ry + off[2]), "WHY IT MATTERS: ", font=fw, fill=RED)
        wx = tx + d.textlength("WHY IT MATTERS: ", font=fw)
        d.text((wx, ry + off[2]), s["why"], font=F(SANS, fs[2]), fill=RED)
        wx2 = wx + d.textlength(s["why"], font=F(SANS, fs[2]))
        d.text((wx2 + 8, ry + off[2]), "— " + s["meta"], font=F(SANS, 9), fill=GRAY)


# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # top dossier band
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((16, 5), "THE WORLD IN ONE DAY", font=F(SANSB, 11), fill=(255, 255, 255))
    d.text((W // 2, 6), "ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026",
           font=F(SANS, 10), fill=GOLD, anchor="ma")
    d.text((W - 16, 5), "40 STORIES · 12 REGIONS · 24 FIELDS",
           font=F(SANSB, 11), fill=GOLD, anchor="ra")
    # date + red sub-headline
    d.text((W // 2, 30), "Saturday 28 November 2026", font=F(SERIFB, 44),
           fill=INK, anchor="ma")
    d.text((W // 2, 78), "Taiwan and Victoria vote, a blast beside an Afghan school kills 10, "
                          "Russia claims 1,246 drones downed",
           font=F(SERIF, 15), fill=RED, anchor="ma")
    # UTC timeline strip
    d.rectangle([0, 96, W, 126], fill=NAVY2)
    tx = 16
    d.text((tx, 103), "SATURDAY IN UTC", font=F(SANSB, 11), fill=GOLD)
    tx += d.textlength("SATURDAY IN UTC", font=F(SANSB, 11)) + 18
    for t, label in TIMELINE:
        d.text((tx, 103), t, font=F(SANSB, 11), fill=(255, 255, 255))
        tx += d.textlength(t, font=F(SANSB, 11)) + 5
        d.text((tx, 103), label, font=F(SANS, 11), fill=(220, 225, 235))
        tx += d.textlength(label, font=F(SANS, 11)) + 12
    # big numbers strip
    y = 126
    for i, (num, label) in enumerate(NUMBERS):
        bx = 16 + i * 166
        if i:
            d.line([bx - 8, y + 6, bx - 8, y + 44], fill=(200, 195, 180), width=1)
        d.text((bx, y + 4), num, font=F(SANSB, 20), fill=NAVY2)
        d.text((bx, y + 30), label, font=F(SANS, 9), fill=GRAY)
    # five acts
    y = 176
    for roman, title, art_fn, h, stories in ACTS:
        act_band(d, y, h, roman, title, art_fn, stories)
        y += h
    # situation map
    d.text((16, y + 2), "WHERE IT HAPPENED — PINS 1–13 · SCHEMATIC, NOT TO SCALE",
           font=F(SANSB, 11), fill=NAVY2)
    draw_map(d, 16, y + 18, 1008, y + 114)
    d.text((16, y + 118), "1 Taipei · 2 Melbourne · 3 Kunar · 4 Moe Bye · 5 Moscow · 6 Nizhyn · "
                          "7 Jerusalem · 8 Kamchatka · 9 Los Angeles · 10 Crete · 11 Montevideo · "
                          "12 London · 13 New York",
           font=F(SANS, 9), fill=GRAY)
    y += 130
    # also index
    d.text((16, y + 2), "ALSO ON SATURDAY 28 NOVEMBER — 27 MORE STORIES, ALL FIRST REPORTED TODAY",
           font=F(SANSB, 11), fill=RED)
    f9 = F(SANS, 10)
    f9b = F(SANSB, 10)
    for col in range(3):
        cx = 16 + col * 336
        for row in range(9):
            n, head, src = ALSO[col * 9 + row]
            iy = y + 20 + row * 11
            d.text((cx, iy), "%d " % n, font=f9b, fill=RED)
            nx = cx + d.textlength("%d " % n, font=f9b)
            d.text((nx, iy), head, font=f9, fill=INK)
            ex = nx + d.textlength(head, font=f9)
            d.text((ex + 4, iy), "— " + src, font=F(SANS, 8), fill=GRAY)
    y += 120
    # not today — date check
    d.rectangle([16, y + 2, 1008, y + 32], outline=RED, width=2)
    d.rectangle([16, y + 2, 16 + 92, y + 32], fill=RED)
    d.text((22, y + 10), "NOT TODAY", font=F(SANSB, 10), fill=(255, 255, 255))
    d.text((118, y + 5), "LEFT OUT, FROM AN EARLIER DAY: Black Friday (Fri 27) · US bank failure "
                         "(Fri 27) · S&P France (Fri 27) · Kenya cult (Fri 27) · MSF Gaza (Fri 27).",
           font=F(SANS, 10), fill=INK)
    d.text((118, y + 18), "Pacific Archer (Thu 26) · NOT YET: Spain votes (Sun 29) · Davis Cup final "
                          "(Sun 29) · Estonia closes Russian crossings (Mon 1 Dec).",
           font=F(SANS, 10), fill=INK)
    y += 32
    # footer
    d.text((16, y + 3), "HOW SURE — OFFICIAL an authority's own word or count · CONFIRMED 2+ "
                        "independent outlets · REPORTED carried by named outlets · ON RECORD "
                        "a named person said it · CLAIM one side's word, unverified.",
           font=F(SANS, 8), fill=GRAY)
    d.text((16, y + 14), "Sources: AP · AFP · Reuters · USGS · Al Jazeera · Focus Taiwan · CNA · "
                         "ABC · Guardian · NASA · Xinhua · FIFA.com · dpa · APS · ICC — "
                         "All art drawn with code; no photographs.",
           font=F(SANS, 8), fill=GRAY)
    print("final y =", y + 24)
    return img


if __name__ == "__main__":
    im = render()
    im.save("entry.png", optimize=True)
    print("saved entry.png", im.size)
