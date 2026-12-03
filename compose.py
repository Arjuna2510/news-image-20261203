#!/usr/bin/env python3
"""Compose the news-image-20261203 front page (build-time only).

Reads the four original generated panels in assets/, lays out a
1024x1024 newspaper front page with PIL, and writes entry.png.
Deterministic: fixed inputs, fixed fonts, fixed layout, no timestamps.
The graded entrypoint (main.py) only copies entry.png to /output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 33, 61)
RED = (178, 34, 34)
MUTED = (90, 90, 88)
RULE = (20, 33, 61)
AQUA = (64, 160, 165)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF_R = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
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


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, max_w=None):
    lh = leading or int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def crop_to(img, tw, th):
    """Center-crop to target aspect, then resize to exact size."""
    sw, sh = img.size
    ta, sa = tw / th, sw / sh
    if sa > ta:
        nw = int(sh * ta)
        x0 = (sw - nw) // 2
        img = img.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / ta)
        y0 = (sh - nh) // 2
        img = img.crop((0, y0, sw, y0 + nh))
    return img.resize((tw, th), Image.LANCZOS)


def panel(name):
    return Image.open(os.path.join(ASSETS, name)).convert("RGB")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.text((W // 2, 6), "ONE DAY  •  ONE IMAGE  •  THE WORLD'S NEWS",
           font=font(SANS_B, 15), fill=MUTED, anchor="ma")
    d.text((W // 2, 24), "THURSDAY, 3 DECEMBER 2026",
           font=font(SERIF, 42), fill=INK, anchor="ma")
    d.line([(12, 72), (1012, 72)], fill=RULE, width=3)

    # ---- Lead: India, Rajya Sabha ----
    lead_img = crop_to(panel("media-generation-lead-parliament-0-10545a86-8b29-4533-80bd-8cb135e1e47a.png"), 548, 252)
    img.paste(lead_img, (12, 80))
    d.rectangle([12, 80, 560, 332], outline=RULE, width=2)
    lx = 576
    d.text((lx, 84), "LEAD  •  INDIA", font=font(SANS_B, 16), fill=RED)
    y = text_block(d, lx, 108,
                   wrap(d, "RAJYA SABHA DECIDES TODAY", font(SERIF, 34), 436),
                   font(SERIF, 34), leading=40)
    y = text_block(d, lx, y + 8,
                   wrap(d, "Upper house takes up the women's-quota and "
                           "delimitation bills today — Lok Sabha passed "
                           "them 363-166 on 1 Dec.",
                        font(SANS, 19), 436),
                   font(SANS, 19), leading=25)
    d.text((lx, 300), "● REPORTED — Times of India, 3 Dec",
           font=font(SANS_B, 13), fill=RED)

    # ---- Four cards ----
    cards = [
        ("media-generation-card-chess-0-e1089771-1615-4f4e-a625-887f93c7d442.png",
         "SPORT  •  CHESS", "GAME 8 IN GENEVA",
         "Sindarov leads Gukesh 4-2. First to 7.5 points wins.",
         "● REPORTED — FIDE"),
        ("media-generation-card-pantone-0-f384e9f1-72ba-4dc9-a66c-fc8e491d5ce3.png",
         "CULTURE  •  MIAMI", "AQUA SPLASH OPENS",
         "Aqua Splash (14-4812) opens at Miami's Rubell Museum.",
         "● CONFIRMED — Pantone"),
        ("media-generation-card-fire-0-5cb822f2-0f4d-46f0-99a9-115124b0f2ff.png",
         "AUSTRALIA  •  TASMANIA", "FIRE ON FLINDERS ISLAND",
         "Residents urged to leave as a major fire threatens.",
         "● CONFIRMED — West Australian"),
        (None,
         "ENERGY  •  AUSTRALIA", "BATTERY THAT LASTS 8 HOURS",
         "Australian-built eight-hour battery begins operation.",
         "● CONFIRMED — Aust. Manufacturing"),
    ]
    cy, chh = 342, 224
    for i, (name, kicker, head, body, tag) in enumerate(cards):
        x = 12 + i * 256
        d.rectangle([x, cy, x + 244, cy + chh], outline=RULE, width=1)
        if name:
            p = crop_to(panel(name), 242, 96)
            img.paste(p, (x + 1, cy + 1))
        else:
            # PIL-drawn battery panel: sun, cells, charge bars.
            d.rectangle([x + 1, cy + 1, x + 243, cy + 97], fill=(30, 80, 88))
            d.ellipse([x + 168, cy + 12, x + 228, cy + 72], fill=(255, 196, 66))
            for j in range(4):
                bx = x + 16 + j * 38
                d.rectangle([bx, cy + 28, bx + 28, cy + 90], outline=(247, 243, 234), width=2)
                d.rectangle([bx + 4, cy + 86 - j * 14, bx + 24, cy + 86], fill=(64, 200, 170))
            d.text((x + 16, cy + 8), "8-HOUR FLOW BATTERY", font=font(SANS_B, 12), fill=(247, 243, 234))
        ty = cy + 104
        d.text((x + 10, ty), kicker, font=font(SANS_B, 12), fill=RED)
        ty = text_block(d, x + 10, ty + 18,
                        wrap(d, head, font(SANS_B, 18), 224),
                        font(SANS_B, 18), leading=22)
        ty = text_block(d, x + 10, ty + 4,
                        wrap(d, body, font(SANS, 14), 224)[:2],
                        font(SANS, 14), leading=18)
        d.text((x + 10, cy + chh - 17), tag, font=font(SANS_B, 10), fill=MUTED)

    # ---- Briefs strip ----
    by = 578
    d.line([(12, by), (1012, by)], fill=RULE, width=2)
    d.text((12, by + 8), "ALSO TODAY", font=font(SANS_B, 14), fill=RED)
    briefs = [
        ("BEIJING", "Kim's visit, day 3; Seoul expects him home — "
         "REPORTED, Reuters 1 Dec"),
        ("NEW DELHI", "Parliament's special sitting ends today — "
         "REPORTED, Daily Jagran 2 Dec"),
        ("AUSTRALIA", "Heatwave past 40°C in all states — "
         "REPORTED, West Australian 3 Dec"),
    ]
    for i, (place, body) in enumerate(briefs):
        x = 12 + i * 340
        if i:
            d.line([(x - 8, by + 30), (x - 8, by + 66)], fill=MUTED, width=1)
        lines = wrap(d, place + " — " + body, font(SANS, 13), 320)
        text_block(d, x, by + 30, lines[:2], font(SANS, 13), leading=17)
    d.line([(12, by + 72), (1012, by + 72)], fill=RULE, width=2)

    # ---- Map strip (left) + timeline (right) ----
    my = 658
    d.text((12, my), "WHERE — AROUND THE WORLD", font=font(SANS_B, 14), fill=RED)
    d.text((524, my), "THE DAY SO FAR", font=font(SANS_B, 14), fill=RED)
    # schematic longitude map: dots by longitude on a band
    mx0, mx1, my0, my1 = 12, 500, my + 26, my + 112
    d.rectangle([mx0, my0, mx1, my1], outline=RULE, width=1, fill=(226, 236, 238))
    for lon in range(-180, 181, 30):
        gx = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        d.line([(gx, my0), (gx, my1)], fill=(200, 212, 214), width=1)
    cities = [("MIAMI", -80, 1), ("GENEVA", 6, 0), ("NEW DELHI", 77, 1),
              ("BEIJING", 116, 0), ("E. AUSTRALIA", 150, 1)]
    for name, lon, above in cities:
        cx = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        cy2 = (my0 + my1) // 2
        d.ellipse([cx - 5, cy2 - 5, cx + 5, cy2 + 5], fill=RED, outline=INK)
        ly = cy2 - 24 if above else cy2 + 10
        d.text((cx, ly), name, font=font(SANS_B, 10), fill=INK, anchor="ma")
    # timeline: one line per row
    tl = [
        ("00:00 UTC", "3 December begins around the world."),
        ("Morning, Asia-Pacific", "Flinders fire; Eraring battery live."),
        ("Daytime, New Delhi", "Rajya Sabha takes up the quota bills."),
        ("Afternoon, Geneva", "Chess Game 8; evening, Miami: Aqua Splash."),
    ]
    ty = my + 26
    for t, txt in tl:
        d.text((524, ty), t + " — " + txt, font=font(SANS, 13), fill=INK)
        ty += 22

    # ---- DATE CHECK box ----
    dy = 804
    d.rectangle([12, dy, 1012, dy + 132], outline=RED, width=2)
    d.text((24, dy + 8), "DATE CHECK — NOT 3 DECEMBER: deliberately left out",
           font=font(SANS_B, 15), fill=RED)
    left = ["Buffett died 1 Dec  •  Caine died 1 Dec",
            "Kim arrived in Beijing 1 Dec",
            "Lok Sabha vote 1 Dec, 363-166",
            "UN Lebanon report 1 Dec",
            "PNG rejected Bougainville 2 Dec",
            "US Senate Epstein bill 2 Dec"]
    right = ["Mexico quake 30 Nov  •  Alaska quake 29 Nov",
             "MSF Gaza strike 27 Nov",
             "Myanmar bus crash 29 Nov",
             "Pantone announced 1 Dec; show opens today",
             "'Slopaganda' word of the year 30 Nov",
             "India-NZ Test drawn 1 Dec"]
    y = dy + 32
    for a, b in zip(left, right):
        d.text((24, y), "✕ " + a, font=font(SANS, 13), fill=INK)
        d.text((524, y), "✕ " + b, font=font(SANS, 13), fill=INK)
        y += 16

    # ---- Footer ----
    fy = 944
    d.line([(12, fy), (1012, fy)], fill=RULE, width=2)
    d.text((12, fy + 8),
           "Sources: Times of India • Daily Jagran • Reuters • PR Newswire • "
           "Hospitality Design • The West Australian • Australian Manufacturing • FIDE.",
           font=font(SANS, 12), fill=MUTED)
    d.text((12, fy + 26),
           "Every story dated 3 December 2026. Early v1 — built 00:45 UTC; "
           "the full day's news comes in a late v2.",
           font=font(SANS, 12), fill=MUTED)
    d.text((12, fy + 44),
           "make.fun news-image-20261203  •  Entry by calm-koala-24",
           font=font(SANS_B, 12), fill=INK)
    d.text((1012, fy + 44), "1/1", font=font(SANS, 12), fill=MUTED, anchor="ra")

    img.save(OUT, optimize=True, compress_level=9)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
