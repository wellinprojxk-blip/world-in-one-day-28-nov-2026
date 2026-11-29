#!/usr/bin/env python3
"""Draw the NI28 front page: THE WORLD IN ONE DAY - Saturday 28 November 2026.

Renders one 1024x1024 PNG (entry.png) with PIL only. All stories were
verified against at least two sources (or marked CLAIM / single-source in
the research file); neighbour-day news is kept out of the tiles and listed
in the DATE CHECK strip instead. Run: python3 draw.py  ->  entry.png
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---------- palette ----------
NAVY = (27, 42, 74)
NAVY_D = (18, 30, 56)
PAPER = (247, 243, 234)
PAPER_D = (238, 232, 218)
INK = (26, 26, 26)
GREY = (90, 90, 90)
RED = (185, 28, 28)
RED_D = (153, 27, 27)
BLUE = (29, 78, 216)
ORANGE = (234, 88, 12)
GREEN = (21, 128, 61)
TEAL = (13, 115, 119)
GOLD = (176, 141, 26)
WHITE = (255, 255, 255)
LINE = (200, 192, 175)

BADGE = {"OFFICIAL": NAVY, "CONFIRMED": BLUE, "REPORTED": ORANGE, "CLAIM": RED}

# ---------- fonts ----------
def font(name, size):
    paths = {
        "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "serif_i": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
        "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    }
    return ImageFont.truetype(paths[name], size)

F_MAST = font("serif_b", 58)
F_SUB = font("serif_i", 19)
F_SEC = font("sans_b", 13)
F_SEC_S = font("sans_b", 11)
F_BODY = font("sans", 11)
F_SMALL = font("sans", 10)
F_TINY = font("sans", 9)
F_TINY_B = font("sans_b", 9)
F_PILL = font("sans_b", 11)
F_NUM = font("sans_b", 21)
F_NUM_S = font("sans", 10)
F_HERO_H = font("sans_b", 26)
F_HERO_B = font("sans", 12)
F_TILE_H = font("sans_b", 13)
F_TILE_B = font("sans", 10)
F_MAP_T = font("sans_b", 11)
F_ALSO = font("sans", 10)
F_ALSO_B = font("sans_b", 10)

# ---------- helpers ----------
def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)

def rrect(draw, box, fill=None, outline=None, width=1, radius=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def hline(draw, y, x0, x1, fill=LINE, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)

# ---------- data (all verified 28 Nov 2026; see ni28-prep/STORIES-28NOV.md) ----------
# FIELDS v2 (24, granular newspaper sections): ELECTION, DISASTER, CONFLICT, MIGRATION, POLITICS, CULTURE, LAW, FOOTBALL, AM. FOOTBALL, MEMORIAL, SPACE, PROTEST, CYBER, FINANCE, DIPLOMACY, HEALTH, ECONOMY, CRIME, RUGBY, SKATING, TENNIS, WEATHER, MOTORSPORT, CRICKET
TOP_STRIP = "40 STORIES  \u00b7  12 REGIONS  \u00b7  24 FIELDS  \u00b7  13 DRAWN SCENES  \u00b7  ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026"
MASTHEAD = "Saturday 28 November 2026"
SUBHEAD = "Taiwan and Victoria vote, a blast beside an Afghan school kills 10, Russia claims 1,246 drones downed"

UTC_STRIP = [
    ("\u224805:00", "Kunar blast"),
    ("08:00", "Taiwan polls close"),
    ("09:30", "Victoria concession"),
    ("13:30", "Macy's parade"),
    ("17:30", "LA quake"),
    ("20:00", "Libertadores final"),
]

BIG_NUMBERS = [
    ("10", "killed, 110 hurt in Kunar blast"),
    ("1,246", "drones Russia claims downed"),
    ("61.99%", "Taiwan Yes to nuclear power"),
    ("M6.7", "Kamchatka quake, 13:15 UTC"),
    ("M5.0", "LA quake, strongest in 12 yrs"),
]

# tiles 2..13: (num, badge, tag, region, place, headline, body, time, sources, scene, illo_bg)
TILES = [
    (2, "CONFIRMED", "SCHOOL BLAST", "SOUTH ASIA", "Asadabad, Kunar",
     "Blast beside an Afghan school kills 10",
     "10 dead, 110 hurt; store blew up",
     "\u224805:00 UTC", "Al Jazeera \u00b7 UPI \u00b7 AFP", "blast", (226, 214, 196)),
    (3, "CLAIM", "DRONE CLAIM", "EUROPE", "Moscow",
     "Russia says it downed 1,246 Ukrainian drones",
     "1,246 overnight; 123 near Moscow",
     "\u224805:00 UTC", "Reuters \u00b7 Globe and Mail", "drones", (38, 52, 84)),
    (4, "CONFIRMED", "LABOR OUT", "OCEANIA", "Melbourne",
     "Victoria votes Labor out",
     "Coalition \u226549/88; Wilson to be premier",
     "09:30 UTC concession", "ABC \u00b7 Guardian", "vote", (214, 226, 222)),
    (5, "CONFIRMED", "SEA RESCUES", "EUROPE", "Crete, Greece",
     "About 1,000 migrants reach Crete in one day",
     "2 dead, 41 rescued off Gavdos islet",
     "Sat", "Reuters \u00b7 AP", "sea", (186, 214, 222)),
    (6, "REPORTED", "WEDDING HIT", "SE ASIA", "Moe Bye",
     "Myanmar wedding air strike: 21 dead, group says",
     "21 dead incl. 5 children, rights group",
     "\u224812:00 UTC", "AFP \u00b7 Al Jazeera", "strike", (232, 210, 196)),
    (7, "CONFIRMED", "UNITY OFFER", "MIDDLE EAST", "Jerusalem",
     "Netanyahu offers rival Eisenkot first turn as PM",
     "Rotation deal offered; no answer yet",
     "\u224818:00 UTC", "Times of Israel \u00b7 Haaretz", "talks", (222, 214, 190)),
    (8, "CONFIRMED", "M5.0 QUAKE", "NORTH AMERICA", "Los Angeles",
     "M5.0 quake shakes Los Angeles",
     "Strongest in 12 yrs; no injuries",
     "17:30 UTC", "USGS \u00b7 NBC \u00b7 CBS LA", "quake", (206, 200, 190)),
    (9, "CONFIRMED", "100th PARADE", "NORTH AMERICA", "New York",
     "Macy's 100th parade marches, 2 days late",
     "First weather delay in parade history",
     "13:30 UTC", "CBS New York \u00b7 ABC News \u00b7 CNN", "parade", (214, 200, 222)),
    (10, "OFFICIAL", "SEA COURT", "S. ATLANTIC", "Falklands",
     "Sea court rejects Argentina bid to halt Falklands oil",
     "18\u20133 vote; drilling to go ahead",
     "Sat", "CNN \u00b7 BBC", "court", (190, 208, 220)),
    (11, "OFFICIAL", "FINAL", "LATIN AMERICA", "Montevideo",
     "Palmeiras beat Estudiantes 1-0 to win the Libertadores",
     "4th title; Ram\u00f3n Sosa header, minute 52",
     "20:00 UTC kick-off", "FIFA.com", "football", (200, 222, 196)),
    (12, "OFFICIAL", "STATE FUNERAL", "AFRICA", "Eastern Cape",
     "South Africa buries Mlambo-Ngcuka",
     "Aged 71; first woman deputy president. Died 20 Nov; Ramaphosa gives eulogy",
     "\u224808:00 UTC", "SAnews \u00b7 Presidency", "funeral", (222, 216, 200)),
    (13, "OFFICIAL", "CREW HANDOVER", "SPACE", "Tiangong",
     "China's crews hand over at Tiangong",
     "Going home: Pakistan's Zeeshan Ali. First foreigner on Tiangong; back on Shenzhou-23",
     "Sat", "CMSA via Xinhua", "space", (30, 42, 66)),
]

# WHY IT MATTERS (red line on tiles 4 and 8)
WHY = {4: "WHY IT MATTERS: 12 yrs of Labor rule ends.",
       8: "WHY IT MATTERS: 40+ aftershocks followed."}

# ALSO list 14..40: (headline, source) — one line each, all 28 Nov 2026
ALSO = [
    ("Kamchatka Deep M6.7 quake, no damage", "USGS"),
    ("Taiwan nuclear referendum passes, Yes 61.99%", "Focus Taiwan"),
    ("Russian strikes kill 10 across Ukraine", "AP"),
    ("Albania protest turns violent; 30+ hurt", "AP"),
    ("UK welfare dept confirms cyberattack", "Reuters"),
    ("Trump-linked WLFI token crashes ~50%", "Reuters"),
    ("UN rapporteur Albanese reaches Mexico", "Reuters"),
    ("Brentford thrash Man Utd 4-0 at Old Trafford", "Reuters"),
    ("Ukraine marks Holodomor Remembrance Day", "Kyiv Post"),
    ("EPA: no lead rise after Iowa blast", "Reuters"),
    ("German BSW backs AfD cooperation; 30 quit", "dpa"),
    ("Chinese shoppers snub pricey down jackets", "Reuters"),
    ("India claims Kashmir victory; rebels adapt", "Al Jazeera"),
    ("Alav\u00e9s stun Real Madrid 2-1 at Bernab\u00e9u", "LiveScore"),
    ("Paderborn rout Schalke 8-1; Bayern held", "LiveScore"),
    ("Brazil police arrest ex-Banco Master CEO", "Reuters"),
    ("Cygnus XL rolls to pad for ISS cargo launch", "NASA"),
    ("Ohio State blanks Michigan 45-0", "AP"),
    ("Algeria holds local elections; turnout 34.52%", "APS"),
    ("All Blacks beat England 26-8 at Twickenham", "AP"),
    ("Mrauk-U air strikes kill 24+", "AP"),
    ("Malinin wins NHK Trophy in Tokyo", "Reuters"),
    ("Spain reach Davis Cup final, beat Britain 2-0", "AP"),
    ("El Niño floods swamp Piura; 400 rescued", "AP"),
    ("Russell takes Qatar GP pole, 1:21.695", "Reuters"),
    ("India 116/6 after NZ 356 in Christchurch", "ICC"),
    ("Honduras bus crash kills 9, hurts 28", "Reuters"),
]

DATE_CHECK = ("DATE CHECK \u2014 Other days' news, left out: "
    "Spain votes (Sun 29) \u00b7 Black Friday (Fri 27) \u00b7 US bank failure (Fri 27) \u00b7 "
    "S&P France outlook cut (Fri 27) \u00b7 Kenya cult verdict (Fri 27) \u00b7 Nizhyn strike (Fri 27) \u00b7 "
    "Uganda Ebola trial (Fri 27) \u00b7 German budget (Fri 27) \u00b7 MSF Gaza strike (Fri 27) \u00b7 "
    "S&P South Africa upgrade (Fri 27) \u00b7 Pacific Archer (Thu 26).")

MAP_PINS = [
    (1, "Taipei"), (2, "Kunar"), (3, "Moscow"), (4, "Melbourne"), (5, "Crete"),
    (6, "Moe Bye"), (7, "Jerusalem"), (8, "Los Angeles"), (9, "New York"),
    (10, "Falklands"), (11, "Montevideo"), (12, "Eastern Cape"), (13, "orbit"),
]

FOOTER_SOURCES = ("Sources: AP \u00b7 AFP \u00b7 Reuters \u00b7 USGS \u00b7 Al Jazeera \u00b7 Focus Taiwan \u00b7 CNA \u00b7 "
    "ABC \u00b7 Guardian \u00b7 SAnews \u00b7 CMSA/Xinhua \u00b7 FIFA.com \u00b7 NASA \u00b7 APS \u00b7 SBA \u2014 All art drawn; no photographs.")

# ---------- layout ----------
MX = 16                      # side margin
CW = W - 2 * MX               # content width 992

PILL_COLORS = {
    "E. ASIA": (29, 78, 216), "S. ASIA": (13, 115, 119), "SE ASIA": (21, 128, 61),
    "OCEANIA": (120, 90, 160), "EUROPE": (150, 60, 60), "RUS/UKR": (90, 90, 90),
    "MID. EAST": (176, 110, 26), "AFRICA": (140, 90, 40), "N. AMERICA": (27, 42, 74),
    "LATIN AM.": (40, 120, 90), "S. ATLANTIC": (70, 110, 150), "SPACE": (60, 60, 90),
}

def region_counts():
    counts = {}
    NORM = {"SOUTH ASIA": "S. ASIA", "MIDDLE EAST": "MID. EAST",
            "NORTH AMERICA": "N. AMERICA", "LATIN AMERICA": "LATIN AM."}
    def add(region):
        region = NORM.get(region, region)
        counts[region] = counts.get(region, 0) + 1
    add("E. ASIA")  # hero: Taiwan
    for t in TILES:
        add(t[3])
    also_regions = [
        "RUS/UKR", "E. ASIA", "RUS/UKR", "EUROPE", "EUROPE", "N. AMERICA",
        "N. AMERICA", "EUROPE", "RUS/UKR", "N. AMERICA", "EUROPE", "E. ASIA",
        "S. ASIA", "EUROPE", "EUROPE", "LATIN AM.", "SPACE", "N. AMERICA",
        "AFRICA", "EUROPE", "SE ASIA", "E. ASIA", "EUROPE", "LATIN AM.",
        "MID. EAST", "OCEANIA", "LATIN AM.",
    ]
    for r in also_regions:
        add(r)
    return counts

def draw_top_strip(d):
    d.rectangle([0, 0, W, 30], fill=NAVY)
    text(d, (MX, 15), "THE WORLD IN ONE DAY", font("sans_b", 13), fill=WHITE, anchor="lm")
    text(d, (W - MX, 15), TOP_STRIP, font("sans", 11), fill=(220, 225, 235), anchor="rm")

def draw_masthead(d):
    text(d, (W // 2, 66), MASTHEAD, F_MAST, fill=INK, anchor="mm")
    text(d, (W // 2, 108), SUBHEAD, F_SUB, fill=RED, anchor="mm")
    hline(d, 122, MX, W - MX, fill=NAVY, width=2)

def draw_pills(d, y):
    counts = region_counts()
    order = ["N. AMERICA", "LATIN AM.", "EUROPE", "RUS/UKR", "MID. EAST", "AFRICA",
             "S. ASIA", "E. ASIA", "SE ASIA", "OCEANIA", "S. ATLANTIC", "SPACE"]
    labels = [f"{r} {counts.get(r, 0)}" for r in order]
    widths = [d.textlength(l, font=F_PILL) + 14 for l in labels]
    gap = 4
    total = sum(widths) + gap * (len(labels) - 1)
    x = MX + (CW - total) / 2
    for lab, r, wdt in zip(labels, order, widths):
        rrect(d, [x, y, x + wdt, y + 22], fill=PILL_COLORS[r], radius=11)
        text(d, (x + wdt / 2, y + 11), lab, F_PILL, fill=WHITE, anchor="mm")
        x += wdt + gap
    return y + 22

def draw_utc(d, y):
    text(d, (MX, y + 10), "SATURDAY IN UTC", font("sans_b", 11), fill=NAVY, anchor="lm")
    x = MX + 124
    for tm, ev in UTC_STRIP:
        text(d, (x, y + 10), tm, font("sans_b", 11), fill=RED, anchor="lm")
        x += d.textlength(tm, font=font("sans_b", 11)) + 5
        text(d, (x, y + 10), ev, font("sans", 11), fill=INK, anchor="lm")
        x += d.textlength(ev, font=font("sans", 11)) + 10
    hline(d, y + 20, MX, W - MX)
    return y + 20

def draw_bignum(d, y):
    col_w = CW / 5
    for i, (num, lab) in enumerate(BIG_NUMBERS):
        x = MX + i * col_w
        if i:
            d.line([(x, y + 4), (x, y + 34)], fill=LINE, width=1)
        text(d, (x + 10, y + 12), num, F_NUM, fill=RED, anchor="lm")
        text(d, (x + 10, y + 26), lab, F_NUM_S, fill=GREY, anchor="la")
    hline(d, y + 40, MX, W - MX)
    return y + 42

def draw_hero(d, y, h):
    # illustration (left)
    ix, iw = MX, 246
    scene(d, "taipei", ix, y, iw, h, (176, 214, 228))
    d.rectangle([ix, y, ix + iw, y + h], outline=LINE, width=1)
    d.ellipse([ix + 6, y + 6, ix + 26, y + 26], fill=RED, outline=WHITE, width=1)
    text(d, (ix + 16, y + 15), "1", font("sans_b", 11), fill=WHITE, anchor="mm")
    # text (middle)
    tx, tw = MX + iw + 8, 378
    cy = y + 2
    rrect(d, [tx, cy, tx + 92, cy + 15], fill=RED, radius=2)
    text(d, (tx + 46, cy + 7), "LOCAL VOTE", font("sans_b", 10), fill=WHITE, anchor="mm")
    text(d, (tx + 100, cy + 7), "TAIPEI \u00b7 EAST ASIA \u00b7 ELECTION", font("sans_b", 10), fill=GREY, anchor="lm")
    cy += 19
    lines = wrap(d, "KMT keeps Taipei and 11 posts; DPP doubles to 10", F_HERO_H, tw)
    for ln in lines[:2]:
        text(d, (tx, cy), ln, F_HERO_H, fill=INK, anchor="la")
        cy += 29
    text(d, (tx, cy), "22 CITIES AND COUNTIES \u00b7 UNOFFICIAL COUNT", font("sans_b", 10), fill=GREY, anchor="la")
    cy += 15
    # seat chart: 22 squares
    sq = 12
    for i in range(22):
        c = (29, 78, 216) if i < 11 else ((150, 150, 150) if i == 11 else (21, 128, 61))
        d.rectangle([tx + i * (sq + 2), cy, tx + i * (sq + 2) + sq, cy + sq], fill=c)
    cy += 17
    text(d, (tx, cy), "KMT 11", font("sans_b", 11), fill=(29, 78, 216), anchor="la")
    text(d, (tx + 52, cy), "Indep. 1", font("sans_b", 11), fill=GREY, anchor="la")
    text(d, (tx + 122, cy), "DPP 10 (5 in 2022)", font("sans_b", 11), fill=GREEN, anchor="la")
    cy += 15
    text(d, (tx, cy), "Chiang, KMT: 53.7%", font("sans_b", 12), fill=INK, anchor="la")
    text(d, (tx + 150, cy), "Shen 45.7%", font("sans_b", 12), fill=INK, anchor="la")
    cy += 17
    text(d, (tx, cy), "DPP takes Taichung; 33 jets, 8 warships near Taiwan.", F_HERO_B, fill=INK, anchor="la")
    cy += 15
    text(d, (tx, cy), "WHY IT MATTERS: first DPP gains in a decade.",
         font("sans_b", 10), fill=RED, anchor="la")
    cy += 15
    text(d, (tx, cy), "08:00 UTC polls close \u00b7 Focus Taiwan/CNA \u00b7 AP \u00b7 Reuters", F_SMALL, fill=GREY, anchor="la")
    text(d, (tx + tw, cy), "CONFIRMED", font("sans_b", 10), fill=BLUE, anchor="ra")
    # map (right)
    mapx, mapw = MX + iw + 8 + tw + 8, 336
    text(d, (mapx, y + 2), "WHERE IT HAPPENED", font("sans_b", 11), fill=NAVY, anchor="la")
    text(d, (mapx + mapw, y + 2), "pins = picture numbers", font("sans", 10), fill=GREY, anchor="ra")
    draw_map(d, mapx, y + 18, mapw, 126)
    leg = ["1 Taipei \u00b7 2 Kunar \u00b7 3 Moscow \u00b7 4 Melbourne \u00b7 5 Crete",
           "6 Moe Bye \u00b7 7 Jerusalem \u00b7 8 Los Angeles \u00b7 9 New York",
           "10 Falklands \u00b7 11 Montevideo \u00b7 12 Eastern Cape \u00b7 13 orbit"]
    ly = y + 148
    for ln in leg:
        text(d, (mapx, ly), ln, F_TINY, fill=GREY, anchor="la")
        ly += 11
    return y + h

def draw_tile(d, t, x, y, w, h):
    num, badge, tag, region, place, head, body, tm, src, key, bg = t
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    scene(d, key, x + 1, y + 1, w - 2, 52, bg)
    d.ellipse([x + 6, y + 6, x + 26, y + 26], fill=RED, outline=WHITE, width=1)
    text(d, (x + 16, y + 15), str(num), font("sans_b", 11), fill=WHITE, anchor="mm")
    cy = y + 58
    rrect(d, [x + 6, cy, x + 6 + d.textlength(badge, font=F_TINY_B) + 10, cy + 13], fill=BADGE[badge], radius=2)
    text(d, (x + 11, cy + 6), badge, F_TINY_B, fill=WHITE, anchor="lm")
    bx = x + 6 + d.textlength(badge, font=F_TINY_B) + 16
    text(d, (bx, cy + 6), tag, font("sans_b", 10), fill=NAVY, anchor="lm")
    cy += 16
    text(d, (x + 6, cy), f"{region} \u00b7 {place}", font("sans_b", 9), fill=GREY, anchor="la")
    cy += 12
    for ln in wrap(d, head, F_TILE_H, w - 12)[:2]:
        text(d, (x + 6, cy), ln, F_TILE_H, fill=INK, anchor="la")
        cy += 15
    for ln in wrap(d, body, F_TILE_B, w - 12)[:2]:
        text(d, (x + 6, cy), ln, F_TILE_B, fill=INK, anchor="la")
        cy += 12
    if num in WHY:
        text(d, (x + 6, cy), WHY[num], font("sans_b", 9), fill=RED, anchor="la")
    text(d, (x + 6, y + h - 6), f"{tm} \u00b7 {src}", F_TINY, fill=GREY, anchor="lb")

def draw_tiles(d, y):
    tw, th, gap = 242, 140, 8
    for row in range(3):
        for col in range(4):
            t = TILES[row * 4 + col]
            draw_tile(d, t, MX + col * (tw + gap), y + row * (th + gap), tw, th)
    return y + 3 * th + 2 * gap

def draw_also(d, y):
    text(d, (MX, y), "ALSO ON SATURDAY 28 NOVEMBER", font("sans_b", 12), fill=RED, anchor="la")
    text(d, (MX + 268, y), "27 more stories, each with its source", font("sans", 11), fill=GREY, anchor="la")
    y += 14
    col_w = CW / 3
    for i, (head, src) in enumerate(ALSO):
        col, row = i // 9, i % 9
        x = MX + col * col_w
        yy = y + row * 10
        text(d, (x, yy), f"{14 + i}", font("sans_b", 9), fill=RED, anchor="la")
        text(d, (x + 18, yy), head, F_ALSO, fill=INK, anchor="la")
        text(d, (x + col_w - 6, yy), src, F_ALSO, fill=GREY, anchor="ra")
    return y + 9 * 10

def draw_datecheck(d, y):
    lines = wrap(d, DATE_CHECK, font("sans", 10), CW - 16)
    hgt = 6 + len(lines) * 12 + 4
    rrect(d, [MX, y, W - MX, y + hgt], fill=(253, 240, 240), outline=RED, width=1, radius=3)
    ly = y + 6
    for ln in lines:
        text(d, (MX + 8, ly), ln, font("sans", 10), fill=INK, anchor="la")
        ly += 12
    return y + hgt

def draw_footer(d, y):
    text(d, (MX, y), "HOW SURE", font("sans_b", 9), fill=NAVY, anchor="la")
    x = MX + 62
    for lab, c in (("OFFICIAL", NAVY), ("CONFIRMED", BLUE), ("REPORTED", ORANGE), ("CLAIM", RED)):
        rrect(d, [x, y - 1, x + d.textlength(lab, font=F_TINY_B) + 8, y + 11], fill=c, radius=2)
        text(d, (x + 4, y + 5), lab, F_TINY_B, fill=WHITE, anchor="lm")
        x += d.textlength(lab, font=F_TINY_B) + 14
    text(d, (x + 6, y + 5), "an authority's word \u00b7 2+ outlets \u00b7 witnesses or one outlet \u00b7 one side, unverified",
         F_TINY, fill=GREY, anchor="lm")
    text(d, (MX, y + 13), FOOTER_SOURCES, F_TINY, fill=GREY, anchor="la")

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_top_strip(d)
    draw_masthead(d)
    y = draw_pills(d, 124)
    y = draw_utc(d, y + 4)
    y = draw_bignum(d, y + 4)
    y = draw_hero(d, y + 4, 184)
    y = draw_tiles(d, y + 6)
    y = draw_also(d, y + 6)
    y = draw_datecheck(d, y + 4)
    draw_footer(d, y + 4)
    print("final y (footer bottom):", y + 4 + 22, "canvas:", H)
    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT)


# ---------- flat illustrations (one per tile; simple, readable at small size) ----------
def _sun(d, x, y, r, c=(240, 200, 90)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)

def _mountains(d, x, y, w, h, c=(140, 160, 140)):
    pts = [(x, y + h), (x + w * .22, y + h * .25), (x + w * .42, y + h),
           (x + w * .62, y + h * .15), (x + w * .82, y + h), (x + w, y + h)]
    d.polygon(pts, fill=c)

def _tower101(d, x, y, w, h):
    # simplified Taipei 101: stacked tapering boxes + spire
    d.rectangle([x + w * .42, y, x + w * .58, y + h * .12], fill=(70, 110, 130))
    for i in range(5):
        top = y + h * (.12 + i * .16)
        inset = w * (.06 + i * .045)
        d.rectangle([x + inset, top, x + w - inset, top + h * .15], fill=(90, 135, 155))
        d.line([x + inset, top, x + w - inset, top], fill=(60, 95, 115), width=1)
    d.rectangle([x + w * .38, y + h * .92, x + w * .62, y + h], fill=(70, 110, 130))

def _jet(d, x, y, s, c=(60, 60, 70)):
    d.polygon([(x, y - s), (x + s * 1.8, y), (x, y + s), (x + s * .5, y)], fill=c)

def scene(d, key, x, y, w, h, bg):
    d.rectangle([x, y, x + w, y + h], fill=bg)
    if key == "taipei":
        d.rectangle([x, y, x + w, y + h * .62], fill=(176, 214, 228))
        _sun(d, x + w * .82, y + h * .18, 9)
        _mountains(d, x, y + h * .45, w, h * .35, (150, 170, 150))
        _tower101(d, x + w * .30, y + h * .06, w * .40, h * .80)
        _jet(d, x + w * .12, y + h * .20, 5)
        _jet(d, x + w * .68, y + h * .32, 4)
        d.rectangle([x, y + h * .80, x + w, y + h], fill=(96, 120, 96))
    elif key == "blast":
        d.rectangle([x, y, x + w, y + h * .55], fill=(70, 64, 58))
        cx, cy = x + w * .5, y + h * .55
        for r, c in ((26, (240, 120, 30)), (18, (250, 180, 60)), (10, (255, 220, 120))):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        for dx, dy, r in ((-24, -8, 8), (22, -12, 7), (0, -20, 6)):
            d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], fill=(120, 110, 100))
        d.rectangle([x, y + h * .78, x + w, y + h], fill=(110, 100, 88))
    elif key == "drones":
        d.rectangle([x, y, x + w, y + h], fill=(30, 38, 60))
        for dx, dy in ((.18, .3), (.45, .2), (.7, .38), (.32, .55), (.6, .62)):
            px, py = x + w * dx, y + h * dy
            d.line([px - 7, py, px + 7, py], fill=(220, 220, 220), width=2)
            d.line([px, py - 3, px, py + 3], fill=(220, 220, 220), width=2)
        for dx, dy in ((.82, .2), (.15, .65)):
            px, py = x + w * dx, y + h * dy
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(240, 120, 40))
    elif key == "vote":
        d.rectangle([x, y, x + w, y + h * .5], fill=(214, 226, 222))
        d.rectangle([x + w * .32, y + h * .42, x + w * .68, y + h * .82], fill=(150, 60, 60))
        d.rectangle([x + w * .40, y + h * .30, x + w * .60, y + h * .46], fill=(255, 255, 255))
        d.line([x + w * .44, y + h * .40, x + w * .50, y + h * .44, x + w * .58, y + h * .33],
               fill=(21, 128, 61), width=3)
        d.rectangle([x, y + h * .82, x + w, y + h], fill=(96, 120, 96))
    elif key == "sea":
        d.rectangle([x, y, x + w, y + h * .45], fill=(176, 210, 226))
        _sun(d, x + w * .8, y + h * .18, 8)
        d.rectangle([x, y + h * .45, x + w, y + h], fill=(52, 110, 150))
        for wy in (0.55, 0.72, 0.88):
            d.arc([x - 6, y + h * wy - 5, x + w * .5, y + h * wy + 5], 200, 340, fill=(255, 255, 255), width=2)
            d.arc([x + w * .5, y + h * wy - 5, x + w + 6, y + h * wy + 5], 200, 340, fill=(255, 255, 255), width=2)
        bx = x + w * .38
        d.polygon([(bx, y + h * .42), (bx + w * .24, y + h * .42), (bx + w * .18, y + h * .58),
                   (bx + w * .06, y + h * .58)], fill=(200, 90, 60))
        d.line([bx + w * .12, y + h * .42, bx + w * .12, y + h * .24], fill=(90, 60, 40), width=2)
        d.polygon([(bx + w * .12, y + h * .24), (bx + w * .12, y + h * .40), (bx + w * .28, y + h * .40)], fill=(255, 255, 255))
    elif key == "strike":
        d.rectangle([x, y, x + w, y + h * .6], fill=(64, 58, 66))
        for dx, dy in ((.25, .35), (.55, .25), (.8, .45)):
            px, py = x + w * dx, y + h * dy
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(250, 180, 60))
            d.line([px, py + 3, px - 4, py + 14], fill=(250, 180, 60), width=2)
        d.rectangle([x, y + h * .6, x + w, y + h], fill=(110, 100, 88))
        d.ellipse([x + w * .62, y + h * .62, x + w * .82, y + h * .82], fill=(240, 120, 30))
    elif key == "talks":
        d.rectangle([x, y, x + w, y + h * .55], fill=(222, 214, 190))
        for fx, c in ((.22, (60, 90, 160)), (.78, (150, 60, 60))):
            d.line([x + w * fx, y + h * .15, x + w * fx, y + h * .6], fill=(90, 80, 70), width=2)
            d.polygon([(x + w * fx, y + h * .15), (x + w * (fx + .14), y + h * .22),
                       (x + w * fx, y + h * .29)], fill=c)
        d.ellipse([x + w * .42, y + h * .38, x + w * .58, y + h * .54], fill=(240, 200, 90))
        d.rectangle([x, y + h * .62, x + w, y + h], fill=(150, 130, 110))
    elif key == "quake":
        d.rectangle([x, y, x + w, y + h * .55], fill=(206, 200, 190))
        d.line([(x + 4, y + h * .3), (x + w * .25, y + h * .18), (x + w * .4, y + h * .42),
                (x + w * .6, y + h * .15), (x + w * .8, y + h * .38), (x + w - 4, y + h * .25)],
               fill=(185, 28, 28), width=2)
        d.rectangle([x, y + h * .55, x + w, y + h], fill=(120, 108, 92))
        d.line([(x + w * .3, y + h * .55), (x + w * .38, y + h * .75), (x + w * .3, y + h)],
               fill=(60, 55, 50), width=3)
        d.line([(x + w * .62, y + h * .55), (x + w * .56, y + h * .8), (x + w * .64, y + h)],
               fill=(60, 55, 50), width=3)
        for bx in (.12, .82):
            d.rectangle([x + w * bx, y + h * .38, x + w * (bx + .1), y + h * .55], fill=(140, 130, 115))
    elif key == "parade":
        d.rectangle([x, y, x + w, y + h * .6], fill=(170, 200, 228))
        for dx, dy, c in ((.2, .3, (220, 80, 80)), (.5, .2, (80, 140, 220)), (.78, .35, (240, 200, 90))):
            d.ellipse([x + w * dx - 8, y + h * dy - 10, x + w * dx + 8, y + h * dy + 10], fill=c)
        for dx, dy, c in ((.12, .55, (220, 80, 80)), (.35, .5, (80, 140, 220)), (.6, .55, (240, 200, 90)),
                          (.88, .5, (80, 180, 120))):
            d.rectangle([x + w * dx, y + h * dy, x + w * dx + 3, y + h * dy + 3], fill=c)
        d.rectangle([x, y + h * .72, x + w, y + h], fill=(110, 110, 120))
        for bx in (.1, .3, .5, .7, .88):
            d.rectangle([x + w * bx, y + h * .55, x + w * (bx + .08), y + h * .72], fill=(90, 90, 105))
    elif key == "court":
        d.rectangle([x, y, x + w, y + h * .5], fill=(190, 208, 220))
        d.rectangle([x + w * .46, y + h * .18, x + w * .54, y + h * .62], fill=(120, 100, 80))
        d.rectangle([x + w * .34, y + h * .12, x + w * .66, y + h * .18], fill=(120, 100, 80))
        d.line([x + w * .3, y + h * .3, x + w * .3, y + h * .38], fill=(120, 100, 80), width=2)
        d.line([x + w * .7, y + h * .3, x + w * .7, y + h * .38], fill=(120, 100, 80), width=2)
        d.polygon([(x + w * .22, y + h * .38), (x + w * .38, y + h * .38), (x + w * .3, y + h * .5)], fill=(150, 130, 100))
        d.polygon([(x + w * .62, y + h * .38), (x + w * .78, y + h * .38), (x + w * .7, y + h * .5)], fill=(150, 130, 100))
        d.rectangle([x, y + h * .62, x + w, y + h], fill=(150, 140, 120))
    elif key == "football":
        d.rectangle([x, y, x + w, y + h * .3], fill=(176, 214, 228))
        d.rectangle([x, y + h * .3, x + w, y + h], fill=(60, 140, 70))
        d.line([(x + w * .5, y + h * .3), (x + w * .5, y + h)], fill=(255, 255, 255), width=2)
        d.ellipse([x + w * .42, y + h * .55, x + w * .58, y + h * .75], fill=(255, 255, 255), outline=(30, 30, 30), width=2)
        d.rectangle([x + w * .78, y + h * .12, x + w * .95, y + h * .3], fill=(255, 255, 255), outline=(30, 30, 30), width=2)
        d.ellipse([x + w * .16, y + h * .62, x + w * .26, y + h * .74], fill=(255, 255, 255), outline=(30, 30, 30), width=1)
    elif key == "funeral":
        d.rectangle([x, y, x + w, y + h * .5], fill=(222, 216, 200))
        d.rectangle([x + w * .28, y + h * .48, x + w * .72, y + h * .68], fill=(60, 70, 90))
        d.polygon([(x + w * .28, y + h * .48), (x + w * .5, y + h * .38), (x + w * .72, y + h * .48)], fill=(90, 100, 120))
        for fx in (.36, .5, .64):
            d.ellipse([x + w * fx - 4, y + h * .72 - 4, x + w * fx + 4, y + h * .72 + 4],
                      outline=(21, 128, 61), width=2)
        d.rectangle([x, y + h * .82, x + w, y + h], fill=(120, 110, 95))
    elif key == "space":
        d.rectangle([x, y, x + w, y + h], fill=(24, 32, 54))
        for dx, dy in ((.15, .2), (.35, .12), (.6, .25), (.85, .15), (.25, .45), (.7, .5), (.5, .7)):
            d.ellipse([x + w * dx - 1, y + h * dy - 1, x + w * dx + 1, y + h * dy + 1], fill=(255, 255, 255))
        d.ellipse([x + w * .15, y + h * .62, x + w * .55, y + h * 1.05], fill=(70, 120, 180))
        d.rectangle([x + w * .55, y + h * .32, x + w * .75, y + h * .44], fill=(200, 200, 210))
        d.rectangle([x + w * .38, y + h * .35, x + w * .55, y + h * .41], fill=(40, 90, 160))
        d.rectangle([x + w * .75, y + h * .35, x + w * .92, y + h * .41], fill=(40, 90, 160))
        d.rectangle([x + w * .6, y + h * .44, x + w * .7, y + h * .52], fill=(200, 200, 210))

# ---------- simplified world map (schematic, equirectangular-ish) ----------
LAND = (216, 206, 186)
SEA = (206, 222, 230)
CONTINENTS = [
    [(4, 16), (12, 7), (28, 5), (33, 13), (27, 21), (19, 26), (11, 28), (4, 23)],      # N America
    [(26, 50), (34, 48), (39, 58), (33, 73), (27, 66)],                                  # S America
    [(48, 11), (58, 7), (63, 15), (55, 21), (48, 19)],                                   # Europe
    [(48, 29), (58, 27), (63, 39), (57, 53), (51, 47), (46, 35)],                         # Africa
    [(63, 7), (88, 5), (96, 13), (90, 25), (79, 29), (70, 23), (64, 15)],                 # Asia
    [(82, 57), (92, 55), (94, 63), (84, 65)],                                            # Australia
]
PIN_XY = {  # pin number -> (x, y) in 0..100 map space
    1: (86, 30), 2: (72, 25), 3: (61, 12), 4: (88, 61), 5: (55, 21),
    6: (80, 31), 7: (58, 25), 8: (9, 23), 9: (20, 21), 10: (30, 76),
    11: (30, 67), 12: (56, 55), 13: (93, 8),
}

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=LINE, width=1)
    for poly in CONTINENTS:
        pts = [(x + px / 100 * w, y + py / 100 * h) for px, py in poly]
        d.polygon(pts, fill=LAND, outline=(170, 158, 135))
    # orbit pin: little station icon top-right
    sx, sy = x + 93 / 100 * w, y + 8 / 100 * h
    d.rectangle([sx - 8, sy - 3, sx + 8, sy + 3], fill=(200, 200, 210))
    d.rectangle([sx - 14, sy - 2, sx - 8, sy + 2], fill=(40, 90, 160))
    d.rectangle([sx + 8, sy - 2, sx + 14, sy + 2], fill=(40, 90, 160))
    for n, (px, py) in PIN_XY.items():
        if n == 13:
            continue
        cx, cy = x + px / 100 * w, y + py / 100 * h
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE, width=1)
        text(d, (cx, cy - 1), str(n), font("sans_b", 9), fill=WHITE, anchor="mm")
    cx, cy = sx, sy + 12
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE, width=1)
    text(d, (cx, cy - 1), "13", font("sans_b", 9), fill=WHITE, anchor="mm")


if __name__ == "__main__":
    main()

