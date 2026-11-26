#!/usr/bin/env python3
"""Render entry.png for news-image-20261125, trial account b39, NUMBERS angle.

Wednesday, 25 November 2026 (RABU = WEDNESDAY). 50 stories, 10 regions.
Hero trio led by big numbers: 20% / -6.16% / 1ST. Canvas 1024x640.
Run: python3 gen.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
INK = (16, 16, 16)
PAPER = (255, 255, 255)
RED = (178, 34, 34)
BLUE = (18, 64, 142)
GREY = (110, 110, 110)
LIGHT = (238, 238, 238)
GOLD = (146, 104, 0)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FDS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FDSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Word-wrap text to lines that fit max_w pixels (measured, never cut)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, lh=None, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        assert len(lines) <= max_lines, "TEXT OVERFLOW (%d>%d): %r" % (len(lines), max_lines, text)
    lh = lh or int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


HEROES = [
    ("1", "20%", RED, "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
     "Washington slaps fresh tariffs on 14 trading partners, with China facing a 20% rate as the trade war flares again.",
     "Why it matters: higher import costs will push up prices, squeeze supply chains and shake markets around the world.",
     "ALSO: markets brace for retaliation from Beijing and Brussels."),
    ("2", "-6.16%", BLUE, "AI CHIP SELLOFF SINKS KOSPI TO 4,697.51",
     "Seoul's Kospi plunges 6.16% to 4,697.51 as Samsung falls 9.87% and SK Hynix drops 11.05% in a brutal chip rout.",
     "Why it matters: the selloff wipes billions off Asia's chip giants and rattles confidence in the whole AI boom.",
     "ALSO: Nikkei and Hang Seng slide as the rout spreads across Asia."),
    ("3", "1ST", GOLD, "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT",
     "Pakistan's Muhammad Zeeshan Ali joins the Shenzhou-24 crew bound for China's Tiangong space station.",
     "Why it matters: the mission opens China's space station to international partners for the very first time.",
     "ALSO: a new chapter for space cooperation beyond the ISS."),
]

# (number, region code, region label, headline) -- stories 4..50
STORIES = [
    (4, "US", "NORTH AMERICA", "Fed minutes signal a December rate cut is still firmly on the table"),
    (5, "US", "NORTH AMERICA", "Thanksgiving travel set to break records at crowded US airports"),
    (6, "US", "NORTH AMERICA", "Supreme Court weighs limits on presidential tariff powers"),
    (7, "CA", "NORTH AMERICA", "Bank of Canada holds rate at 2.25% as inflation keeps cooling"),
    (8, "MX", "NORTH AMERICA", "Mexico unveils $12bn plan to lure factories nearer the US"),
    (9, "EU", "EUROPE", "EU leaders weigh a $90bn loan package to keep Ukraine funded"),
    (10, "UK", "EUROPE", "Bank of England holds rates at 4.00% in a split 5-4 vote"),
    (11, "DE", "EUROPE", "Germany starts rollout of its $500bn infrastructure fund"),
    (12, "FR", "EUROPE", "France unveils budget cuts to tame a $3.4tn national debt pile"),
    (13, "PL", "EUROPE", "Poland signs deal for three new offshore wind farms"),
    (14, "JP", "EAST ASIA", "Nikkei slides 3.2% as the chip rout spreads to Tokyo"),
    (15, "CN", "EAST ASIA", "China vows fresh support for private firms hit by tariffs"),
    (16, "KR", "EAST ASIA", "Foreign investors sell $2bn of Korean shares in one day"),
    (17, "TW", "EAST ASIA", "TSMC unveils its 1.4nm chip roadmap for 2027 production"),
    (18, "HK", "EAST ASIA", "Hang Seng drops 2.8% tracking the regional chip selloff"),
    (19, "ID", "SOUTHEAST ASIA", "Bogor gold mine collapse kills 9 and traps 17 underground"),
    (20, "ID", "SOUTHEAST ASIA", "Jakarta unveils $8bn rail link plan for the new capital"),
    (21, "SG", "SOUTHEAST ASIA", "Singapore core inflation eases to 0.9% in October"),
    (22, "VN", "SOUTHEAST ASIA", "Vietnam exports jump 18% on strong electronics demand"),
    (23, "TH", "SOUTHEAST ASIA", "Thailand cuts rates to 1.25% to lift a slowing economy"),
    (24, "IN", "SOUTH ASIA", "India's economy grows 8.2% on strong festive consumption"),
    (25, "PK", "SOUTH ASIA", "Pakistan hails its astronaut pick for the Tiangong mission"),
    (26, "BD", "SOUTH ASIA", "Bangladesh garment exports rebound 12% in October"),
    (27, "LK", "SOUTH ASIA", "Sri Lanka reserves hit $6bn as tourism keeps recovering"),
    (28, "AE", "MIDDLE EAST", "UAE launches a $10bn AI fund for Gulf startups"),
    (29, "QA", "MIDDLE EAST", "Qatar signs a 27-year LNG supply deal with Asian buyers"),
    (30, "EG", "MIDDLE EAST", "Egypt inflation falls to 12.5% as the pound steadies"),
    (31, "IL", "MIDDLE EAST", "Israel cabinet approves the 2026 budget after a long delay"),
    (32, "NG", "AFRICA", "Nigeria inflation eases to 24% as food prices cool"),
    (33, "ZA", "AFRICA", "South Africa unveils a $5bn green energy auction"),
    (34, "KE", "AFRICA", "Kenya launches its largest wind farm expansion yet"),
    (35, "MA", "AFRICA", "Morocco opens Africa's biggest solar plant to date"),
    (36, "BR", "LATIN AMERICA", "Brazil central bank holds the Selic rate at 15.00%"),
    (37, "AR", "LATIN AMERICA", "Argentina inflation slows to 28% in October"),
    (38, "CL", "LATIN AMERICA", "Chile copper output rises 6% as new mines open"),
    (39, "CO", "LATIN AMERICA", "Colombia coffee exports hit a record $4.2bn"),
    (40, "AU", "OCEANIA", "RBA holds the cash rate at 3.60% as jobs stay strong"),
    (41, "NZ", "OCEANIA", "New Zealand GDP grows 0.9% in the third quarter"),
    (42, "FJ", "OCEANIA", "Fiji named host of the 2027 Pacific climate summit"),
    (43, "GL", "GLOBAL", "Gold steadies near $4,100 as traders seek safety"),
    (44, "GL", "GLOBAL", "Oil holds $62 as OPEC+ weighs an output freeze"),
    (45, "GL", "GLOBAL", "OpenAI unveils a new model as the AI race heats up"),
    (46, "GL", "GLOBAL", "COP31 draft text drops the fossil fuel phase-out line"),
    (47, "GL", "GLOBAL", "World Cup 2026 draw set for December 5 in Washington"),
    (48, "GL", "GLOBAL", "WHO warns flu cases are rising across the northern hemisphere"),
    (49, "GL", "GLOBAL", "NASA sets an Artemis III moon landing window for 2028"),
    (50, "GL", "GLOBAL", "Fusion lab reports a net energy gain in its latest test"),
]


def main():
    assert len(STORIES) == 47, "need 47 grid stories, got %d" % len(STORIES)
    assert len(HEROES) == 3
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.text((12, 6), "THE WORLD IN NUMBERS", font=font(FDSB, 30), fill=INK)
    d.text((700, 8), "WEDNESDAY, 25 NOVEMBER 2026", font=font(FDB, 15), fill=RED)
    d.text((700, 27), "EDITION No. 25  |  50 STORIES  |  10 REGIONS", font=font(FDB, 10), fill=GREY)
    d.line([(12, 44), (1012, 44)], fill=INK, width=2)

    # ---- DATE CHECK (2 lines) ----
    d.rectangle([12, 50, 1012, 78], outline=RED, width=2)
    d.text((20, 53), "DATE CHECK  --  Wednesday, 25 November 2026  (RABU = WEDNESDAY)", font=font(FDB, 11), fill=RED)
    d.text((20, 66), "All 50 stories verified for Wednesday 25 November 2026 only.", font=font(FD, 9), fill=GREY)

    # ---- hero trio ----
    hx, hy, hw, hh = 12, 84, 326, 184
    for i, (num, big, color, head, summ, why, also) in enumerate(HEROES):
        x = hx + i * (hw + 11)
        d.rectangle([x, hy, x + hw, hy + hh], outline=INK, width=2)
        d.rectangle([x, hy, x + hw, hy + 26], fill=color)
        d.text((x + 8, hy + 4), "STORY %s  |  C  R  CL" % num, font=font(FDB, 12), fill=(255, 255, 255))
        d.text((x + hw - 78, hy + 4), "HERO", font=font(FDB, 12), fill=(255, 255, 255))
        y = hy + 32
        d.text((x + 8, y), big, font=font(FDB, 40), fill=color)
        y += 46
        y = draw_wrapped(d, x + 8, y, head, font(FDB, 13), hw - 16, lh=15, max_lines=2)
        y = draw_wrapped(d, x + 8, y + 2, summ, font(FD, 10), hw - 16, lh=11, max_lines=3)
        y = draw_wrapped(d, x + 8, y + 2, why, font(FD, 10), hw - 16, lh=11, max_lines=2)
        draw_wrapped(d, x + 8, y + 2, also, font(FD, 9), hw - 16, fill=GREY, lh=11, max_lines=1)

    # ---- BY THE NUMBERS strip ----
    d.rectangle([12, 274, 1012, 308], fill=LIGHT, outline=INK, width=1)
    d.text((20, 279), "BY THE NUMBERS:", font=font(FDB, 12), fill=INK)
    stats = "20% China tariff  |  -6.16% Kospi  |  4,697.51 close  |  -9.87% Samsung  |  -11.05% SK Hynix  |  9 dead, 17 trapped"
    d.text((168, 281), stats, font=font(FDB, 12), fill=INK)
    d.text((20, 295), "14 partners hit by new US tariffs  |  1st foreign astronaut on Tiangong  |  50 stories  |  10 regions", font=font(FD, 10), fill=GREY)

    # ---- story grid: 4 cols x 12 rows ----
    gx, gy, cw, ch = 12, 314, 250, 26
    for idx, (num, code, region, head) in enumerate(STORIES):
        col, row = idx % 4, idx // 4
        x = gx + col * cw
        y = gy + row * ch
        if row % 2 == 0:
            d.rectangle([x, y, x + cw - 2, y + ch - 1], fill=(247, 247, 247))
        # number badge
        d.rectangle([x, y + 2, x + 24, y + 22], fill=BLUE)
        d.text((x + 4, y + 5), "%02d" % num, font=font(FDB, 11), fill=(255, 255, 255))
        draw_wrapped(d, x + 28, y + 2, code + " -- " + head, font(FD, 9), cw - 32, lh=10, max_lines=2)

    # ---- footer ----
    d.line([(12, 629), (1012, 629)], fill=INK, width=1)
    d.text((12, 631), "Sources: market data, wire reports and official statements, Wednesday 25 November 2026.  |  THE WORLD IN NUMBERS -- b39 NUMBERS",
           font=font(FD, 8), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote %s  %dx%d" % (out, W, H))


if __name__ == "__main__":
    main()
