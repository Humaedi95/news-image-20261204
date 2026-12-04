#!/usr/bin/env python3
"""THE WORLD — one-image front page summing up Friday 4 December 2026.

Draws a 1024x1024 newspaper front page with Pillow and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Deterministic: no network, no randomness, no current time.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 44
PAPER = (253, 248, 238)
INK = (17, 17, 17)
GREY = (96, 90, 82)
RULE = (176, 30, 36)
LEAD_BG = (24, 30, 48)
LEAD_FG = (250, 246, 236)
BURST = (232, 122, 34)
TAG_BG = (176, 30, 36)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Wrap text to fit max_w pixels, using the font's real metrics."""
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


def draw_centered(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 4


# ---------------------------------------------------------------- stories
LEAD_HEADLINE = "Kyiv struck for a third straight day"
LEAD_SUB = "Shopping-mall missile strike kills at least five"

BRIEFS = [
    ("UKRAINE", "Missiles hit Kyiv again",
     "Russian strikes pound the capital for a third day in a row."),
    ("SUDAN", "UAE quits the Quad on Sudan",
     "The UAE withdraws from the four-nation group on Sudan."),
    ("HORN OF AFRICA", "UN seeks $2.8bn against famine",
     "Funding appeal targets hunger and famine risk."),
    ("INDIA", "Women's reservation bills pass",
     "Women's reservation and delimitation bills clear Parliament."),
    ("TECH", "Nvidia chief grilled by US Senate",
     "Huang faces senators; DOJ subpoenas Nvidia over chip smuggling."),
    ("CLIMATE", "Strongest El Niño ever to peak",
     "Record El Niño set to peak in December–January."),
    ("SPORT", "Gukesh draws game 7 in Geneva",
     "Gukesh and Sindarov share the point in Geneva."),
    ("TURKEY", "Magnitude 5.5 quake hits Çorum",
     "A magnitude 5.5 quake strikes Çorum province."),
    ("GAZA", "Storm kills child, wrecks shelters",
     "A five-year-old dies; 5,000 families' shelters hit."),
    ("KOREA", "Kim Ju Ae ends Beijing trip",
     "Kim Ju Ae finishes her diplomatic trip to Beijing."),
    ("MUSIC", "Bad Bunny tops Spotify 2026",
     "Nearly 20 billion streams lead Spotify's year in music."),
    ("SCIENCE", "AI proof of Riemann stirs $1m question",
     "AI-assisted proof stirs questions over the $1m prize."),
]


def draw_skyline(draw, x0, y0, x1, y1):
    """Simple night skyline silhouette with a burst above the city."""
    draw.rectangle([x0, y0, x1, y1], fill=LEAD_BG)
    base = y1
    # buildings: fixed heights, all shorter than the band so the skyline
    # never rises above its panel
    buildings = [70, 110, 85, 125, 95, 120, 75, 105, 90, 115, 70, 100]
    n = len(buildings)
    bw = (x1 - x0) // n
    for i, h in enumerate(buildings):
        bx0 = x0 + i * bw + 2
        bx1 = x0 + (i + 1) * bw - 2
        draw.rectangle([bx0, base - h, bx1, base], fill=(8, 11, 20))
        # lit windows
        for wy in range(base - h + 12, base - 10, 26):
            for wx in (bx0 + 8, bx0 + bw // 2 - 2):
                if (i * 7 + wy) % 3 == 0:
                    draw.rectangle([wx, wy, wx + 7, wy + 9], fill=(242, 200, 90))
    # explosion burst
    cx, cy = x0 + (x1 - x0) * 3 // 4, y0 + 52
    for r, col in ((46, (232, 122, 34)), (30, (240, 170, 60)), (14, (252, 226, 140))):
        pts = []
        import math
        for k in range(16):
            ang = math.pi * k / 8
            rr = r if k % 2 == 0 else r * 0.55
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=col)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    y = 30
    y = draw_centered(d, y, "THE WORLD", F_SERIF_B(96), INK)
    d.line([(MARGIN, y + 2), (W - MARGIN, y + 2)], fill=RULE, width=4)
    y += 12
    y = draw_centered(d, y, "Friday, 4 December 2026", F_SERIF_B(30), INK)
    y = draw_centered(d, y, "ONE DAY  -  ONE IMAGE  -  THE WORLD IN BRIEF",
                      F_SANS(17), GREY)
    d.line([(MARGIN, y + 4), (W - MARGIN, y + 4)], fill=INK, width=2)
    y += 16

    # ---- lead story ----
    lead_h = 300
    draw_skyline(d, MARGIN, y, W - MARGIN, y + 150)
    ly = y + 158
    for line in wrap(d, LEAD_HEADLINE, F_SERIF_B(40), W - 2 * MARGIN):
        d.text((MARGIN, ly), line, font=F_SERIF_B(40), fill=INK)
        ly += 48
    for line in wrap(d, LEAD_SUB, F_SERIF(25), W - 2 * MARGIN):
        d.text((MARGIN, ly), line, font=F_SERIF(25), fill=GREY)
        ly += 32
    d.line([(MARGIN, y + lead_h - 6), (W - MARGIN, y + lead_h - 6)],
           fill=INK, width=2)
    y += lead_h

    # ---- briefs grid: 2 columns x 6 rows ----
    col_w = (W - 2 * MARGIN - 28) // 2
    row_h = 62
    for idx, (tag, head, body) in enumerate(BRIEFS):
        col = idx % 2
        row = idx // 2
        bx = MARGIN + col * (col_w + 28)
        by = y + row * row_h
        # tag chip
        tag_f = F_SANS_B(14)
        tw = d.textlength(tag, font=tag_f)
        d.rectangle([bx, by, bx + tw + 12, by + 20], fill=TAG_BG)
        d.text((bx + 6, by + 3), tag, font=tag_f, fill=(255, 255, 255))
        # headline
        d.text((bx, by + 24), head, font=F_SANS_B(19), fill=INK)
        # body (single line, shortened with an ellipsis if it would clip)
        body_lines = wrap(d, body, F_SANS(15), col_w)
        body_txt = body_lines[0] if body_lines else ""
        while body_txt and d.textlength(body_txt, font=F_SANS(15)) > col_w:
            body_txt = body_txt[:-4].rstrip() + "…"
        d.text((bx, by + 46), body_txt, font=F_SANS(15), fill=GREY)

    # ---- footer ----
    fy = H - 34
    d.line([(MARGIN, fy - 8), (W - MARGIN, fy - 8)], fill=INK, width=2)
    draw_centered(d, fy, "THE WORLD  |  Friday, 4 December 2026  |  All stories dated 4 December 2026",
                  F_SANS(15), GREY)

    os.makedirs(out_dir, exist_ok=True)
    img.save(out_path, format="PNG", optimize=True)
    print("wrote", out_path)


if __name__ == "__main__":
    main()
