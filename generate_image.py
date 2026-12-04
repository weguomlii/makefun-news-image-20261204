#!/usr/bin/env python3
"""Build-time only: render entry.png for the make.fun news-image-20261204 entry.

Run locally (needs Pillow + Liberation fonts, both present on this machine):
    python3 generate_image.py
The graded program (main.py) does NOT use Pillow -- it only copies the
entry.png this script produces. The grader runs stdlib-only Python, so the
image must be pre-rendered and committed to the repository.

All facts below are from reporting published on 4 December 2026
(Associated Press wire, via WDBO/AP; Senate Banking Committee hearing
coverage; see NEWS.md). No numbers are invented: 3 tankers, 5 killed in
Kyiv, 5 dead at Sarov, 62 dead in Papua, "third straight day" are all as
reported that day.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 253, 250)
INK = (17, 17, 17)
RED = (155, 27, 27)
GREY = (90, 90, 90)
RULE = (17, 17, 17)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    """Draw wrapped lines; returns y after the last line."""
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, s, size=19):
    f = font(SANS_B, size)
    draw.text((x, y), s, font=f, fill=RED)
    return y + int(size * 1.5)


def headline(draw, x, y, s, max_w, size, leading=None):
    f = font(SERIF_B, size)
    lines = wrap(draw, s, f, max_w)
    return text_block(draw, x, y, lines, f, leading=leading)


def deck(draw, x, y, s, max_w, size=20):
    f = font(SERIF, size)
    lines = wrap(draw, s, f, max_w)
    return text_block(draw, x, y, lines, f, leading=int(size * 1.25))


def hrule(draw, x0, x1, y, width=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def vrule(draw, x, y0, y1, width=1):
    draw.line([(x, y0), (x, y1)], fill=(200, 200, 195), width=width)


def draw_globe(draw, cx, cy, r):
    """Simple line globe glyph (decoration only, no data)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3)
    draw.ellipse([cx - int(r * 0.45), cy - r, cx + int(r * 0.45), cy + r],
                 outline=INK, width=2)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=INK, width=2)
    draw.arc([cx - r, cy - int(r * 0.55), cx + r, cy + int(r * 0.55)],
             200, 340, fill=INK, width=2)
    draw.arc([cx - r, cy - int(r * 0.55), cx + r, cy + int(r * 0.55)],
             20, 160, fill=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 36                 # side margin
    RX = W - MX             # right edge

    # ---------- masthead ----------
    draw_globe(d, 78, 74, 30)
    title_f = font(SERIF_B, 92)
    d.text((118, 18), "THE WORLD", font=title_f, fill=INK)
    date_f = font(SANS_B, 27)
    date = "FRIDAY,  4  DECEMBER  2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 118), date, font=date_f, fill=INK)
    sub_f = font(SANS, 18)
    sub = "THE DAY'S WORLD NEWS — IN ONE IMAGE"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 152), sub, font=sub_f, fill=GREY)
    hrule(d, MX, RX, 182, width=4)
    hrule(d, MX, RX, 189, width=1)

    # ---------- lead row: Hormuz (left) + Kyiv (right) ----------
    y = 206
    # Hormuz
    lx, lw = MX, 596
    y1 = kicker(d, lx, y, "STRAIT OF HORMUZ")
    y1 = headline(d, lx, y1, "Three tankers hit mines in Strait of Hormuz",
                  lw, 52, leading=56)
    y1 = deck(d, lx, y1 + 6,
              "Iran says the vessels caught fire after striking mines, "
              "as a US naval blockade of its oil exports takes hold.",
              lw, 23)
    # Kyiv
    rx, rw = 668, RX - 668
    y2 = kicker(d, rx, y, "UKRAINE")
    y2 = headline(d, rx, y2, "Russian strikes hit Kyiv mall",
                  rw, 34, leading=38)
    y2 = deck(d, rx, y2 + 4,
              "Five civilians killed, officials say, on the third straight "
              "day of daylight raids on the capital. The German Embassy "
              "was damaged.",
              rw, 21)
    vrule(d, 652, y, 430)
    lead_bottom = max(y1, y2)

    # ---------- mid row: 3 columns ----------
    y = 458
    hrule(d, MX, RX, 440, width=2)
    cols3 = [(MX, 300), (368, 300), (700, RX - 700)]
    mid = [
        ("RUSSIA",
         "Five dead in incident at Russian nuclear centre",
         "Fire at the Sarov research complex, the Emergency "
         "Ministry says."),
        ("TECHNOLOGY",
         "Nvidia chief tells Senate AI chips were smuggled to China",
         "Jensen Huang faces senators over export curbs."),
        ("DIPLOMACY",
         "Moscow summons UK and French envoys over 'fake' transcript",
         "Russia protests over a fabricated record of a Macron call."),
    ]
    bottom = y
    for (cx, cw), (kick, head, dk) in zip(cols3, mid):
        yy = kicker(d, cx, y, kick, size=17)
        yy = headline(d, cx, yy, head, cw, 29, leading=33)
        yy = deck(d, cx, yy + 4, dk, cw, 19)
        bottom = max(bottom, yy)
    vrule(d, 352, y, 650)
    vrule(d, 684, y, 650)

    # ---------- bottom row: 4 columns ----------
    y = 686
    hrule(d, MX, RX, 668, width=2)
    cols4 = [(MX, 220), (272, 220), (508, 220), (744, RX - 744)]
    bot = [
        ("ASIA",
         "Kim Jong Un wraps up rare state visit to China",
         "North Korean leader ends talks with Xi Jinping."),
        ("INDONESIA",
         "Papua unrest death toll reaches 62",
         "Deaths rise after independence anniversary violence."),
        ("PHILIPPINES",
         "Vice president testifies at impeachment trial",
         "Sara Duterte faces questions over unexplained wealth."),
        ("VENEZUELA",
         "Exiled opposition leader returns home",
         "Edmundo González back after years in exile."),
    ]
    bottom2 = y
    for (cx, cw), (kick, head, dk) in zip(cols4, bot):
        yy = kicker(d, cx, y, kick, size=15)
        yy = headline(d, cx, yy, head, cw, 24, leading=27)
        yy = deck(d, cx, yy + 3, dk, cw, 17)
        bottom2 = max(bottom2, yy)
    for vx in (256, 492, 728):
        vrule(d, vx, y, 940)

    # ---------- footer ----------
    hrule(d, MX, RX, 952, width=2)
    foot_f = font(SANS, 16)
    foot = "Sources: Associated Press  •  All events reported on 4 December 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 966), foot, font=foot_f, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
