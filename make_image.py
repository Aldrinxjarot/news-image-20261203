#!/usr/bin/env python3
"""Draw the news-image-20261203 collage: "The World in One Day" for
Thursday, 3 December 2026.

Run locally at build time with Pillow available; the committed result
is entry.png, which main.py copies to the output directory unchanged.

Every story below was verified against real reporting of 3 Dec 2026:
  hero   Reuters - Russian drone wave on Ukraine: at least 21 killed,
         German embassy and National Opera damaged in Kyiv, six killed
         at a Kharkiv bus station; the rising toll reported Thursday.
  panel1 Reuters (Riyadh/Cairo, 3 Dec) - debris from an intercepted
         Houthi cruise missile hit an Olaya-district office tower at
         1:59 a.m., injuring four (two Saudis, two Egyptian residents).
  panel2 AP / KCNA via Reuters - Kim Jong Un's first state visit to
         China (1-3 Dec), the first by a North Korean leader since
         1982; Kim called China ties his "first strategic task" and Xi
         Jinping pledged unwavering support.
  panel3 Reuters (Jakarta, 3 Dec) - Papua riot death toll rises to 10;
         President Prabowo Subianto orders an investigation.
  panel4 The Times / Fox Business - Nvidia CEO Jensen Huang faces his
         first public hearing (Senate Banking Committee, 3 Dec) after
         admitting some AI chips were diverted to China; DOJ subpoenas
         Nvidia in the chip-smuggling probes.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
SERIF_BOLD = FONT_DIR + "LiberationSerif-Bold.ttf"
SANS_BOLD = FONT_DIR + "LiberationSans-Bold.ttf"
SANS = FONT_DIR + "LiberationSans-Regular.ttf"
SANS_ITALIC = FONT_DIR + "LiberationSans-Italic.ttf"

NAVY = (13, 27, 46)
CREAM = (244, 238, 222)
PAPER = (246, 243, 236)
INK = (26, 26, 30)
GREY = (92, 96, 104)
RED = (178, 34, 44)
GOLD = (198, 152, 52)
WHITE = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, xy, text, fnt, fill, max_width, leading=1.18,
               max_lines=None):
    """Draw wrapped text; return the y just below the block."""
    x, y = xy
    lines = wrap(draw, text, fnt, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    step = int(fnt.size * leading)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def drone(draw, cx, cy, s, color):
    """Tiny quadcopter silhouette: an X body with four rotor discs."""
    draw.line([cx - s, cy - s, cx + s, cy + s], fill=color, width=3)
    draw.line([cx - s, cy + s, cx + s, cy - s], fill=color, width=3)
    r = max(3, s // 2)
    for dx, dy in ((-s, -s), (s, -s), (-s, s), (s, s)):
        draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                     outline=color, width=2)
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)


def burst(draw, cx, cy, r, color):
    """Explosion star."""
    pts = []
    for i in range(16):
        ang = math.pi * i / 8.0
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=color)


def smoke(draw, x, y, scale, color):
    """A rising smoke plume made of stacked ellipses."""
    for i in range(5):
        r = int((8 + i * 5) * scale)
        cx = x + int(i * 7 * scale)
        cy = y - int(i * 10 * scale)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def hero_scene(draw, box):
    """Night over Kyiv: skyline, opera house, embassy, drones, fire."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(16, 24, 44))
    for i in range(26):
        sx = x0 + (i * 173) % (x1 - x0)
        sy = y0 + (i * 57) % 80
        draw.point((sx, sy), fill=(210, 215, 230))
    ground = y1 - 40
    rng = [26, 44, 34, 58, 40, 66, 30, 50, 38, 60, 28, 46]
    bx = x0 + 6
    for hgt in rng:
        draw.rectangle([bx, ground - hgt, bx + 34, ground], fill=(30, 40, 66))
        bx += 42
    draw.polygon([(x0 + 60, ground), (x0 + 300, y0 + 8), (x0 + 330, y0 + 8)],
                 fill=(52, 66, 96))
    draw.polygon([(x1 - 60, ground), (x1 - 300, y0 + 20), (x1 - 330, y0 + 20)],
                 fill=(52, 66, 96))
    # opera house: pediment, columns, dome
    ox = x0 + 96
    draw.rectangle([ox, ground - 62, ox + 190, ground], fill=(196, 178, 138))
    draw.polygon([(ox - 8, ground - 62), (ox + 95, ground - 92),
                  (ox + 198, ground - 62)], fill=(150, 132, 96))
    for i in range(6):
        cx = ox + 14 + i * 30
        draw.rectangle([cx, ground - 56, cx + 10, ground - 8],
                       fill=(110, 96, 66))
    draw.pieslice([ox + 55, ground - 128, ox + 135, ground - 62],
                  180, 360, fill=(88, 120, 92))
    # embassy block with lit and blown-out windows
    ex = x1 - 300
    draw.rectangle([ex, ground - 84, ex + 130, ground], fill=(120, 116, 108))
    for r in range(3):
        for c in range(5):
            wx = ex + 10 + c * 24
            wy = ground - 76 + r * 24
            lit = (240, 200, 90) if (r + c) % 3 else (52, 54, 60)
            draw.rectangle([wx, wy, wx + 13, wy + 13], fill=lit)
    drone(draw, x0 + 330, y0 + 46, 13, (190, 198, 214))
    drone(draw, x0 + 520, y0 + 30, 10, (170, 178, 196))
    drone(draw, x1 - 180, y0 + 58, 12, (190, 198, 214))
    drone(draw, x0 + 640, y0 + 80, 9, (160, 168, 186))
    # fire and smoke where a drone came down by the embassy
    fx = ex + 40
    burst(draw, fx, ground - 6, 24, (232, 116, 40))
    burst(draw, fx + 6, ground - 2, 14, (246, 178, 60))
    smoke(draw, fx + 4, ground - 24, 0.7, (70, 72, 80))
    smoke(draw, x0 + 560, ground - 58, 0.5, (60, 62, 72))
    draw.rectangle([x0, ground, x1, y1], fill=(10, 14, 24))


def scene_image(kind, w, h):
    """Draw one panel's small illustration on its own tile."""
    tile = Image.new("RGB", (w, h), PAPER)
    d = ImageDraw.Draw(tile)
    if kind == "riyadh":
        d.rectangle([0, 0, w, h], fill=(24, 30, 52))
        tx = 52
        d.rectangle([tx, 14, tx + 40, h - 4], fill=(96, 110, 138))
        for r in range(4):
            for c in range(3):
                wx = tx + 5 + c * 12
                wy = 19 + r * 12
                d.rectangle([wx, wy, wx + 7, wy + 7], fill=(238, 205, 110))
        burst(d, tx + 20, 13, 10, (232, 116, 40))
        smoke(d, tx + 18, 8, 0.45, (110, 112, 122))
        d.line([4, 6, tx + 8, 20], fill=(230, 90, 60), width=3)
        d.line([12, 3, tx + 14, 16], fill=(240, 160, 80), width=2)
        # second, plainer tower for a skyline feel
        d.rectangle([104, 26, 128, h - 4], fill=(60, 72, 96))
    elif kind == "beijing":
        d.rectangle([0, 0, w, h], fill=(122, 26, 32))
        ty = h - 16
        d.rectangle([10, ty - 24, w - 52, ty], fill=(38, 52, 44))
        d.rectangle([w - 52, ty - 18, w - 26, ty], fill=(30, 42, 36))
        for i in range(4):
            wx = 18 + i * 22
            d.rectangle([wx, ty - 18, wx + 12, ty - 7],
                        fill=(240, 214, 130))
        for i in range(4):
            wx = 24 + i * 28
            d.ellipse([wx, ty - 2, wx + 10, ty + 8], fill=(14, 16, 18))
        d.rectangle([4, ty + 6, w - 18, ty + 9], fill=(14, 16, 18))
        d.rectangle([w - 20, 6, w - 17, ty - 26], fill=(220, 220, 220))
        d.rectangle([w - 17, 6, w + 10, 26], fill=(196, 30, 40))
        d.ellipse([w - 13, 11, w - 8, 16], fill=GOLD)
    elif kind == "papua":
        d.rectangle([0, 0, w, h], fill=(30, 58, 44))
        d.polygon([(0, h), (52, 16), (104, h)], fill=(22, 44, 34))
        d.polygon([(70, h), (124, 8), (w, h)], fill=(18, 38, 30))
        for i, bx in enumerate((16, 58, 98)):
            by = h - 22 - (i % 2) * 5
            d.rectangle([bx, by, bx + 28, h - 4], fill=(52, 40, 32))
            d.polygon([(bx - 3, by), (bx + 14, by - 10), (bx + 31, by)],
                      fill=(28, 22, 18))
            burst(d, bx + 14, by - 10, 8, (232, 116, 40))
            burst(d, bx + 14, by - 9, 5, (246, 178, 60))
            smoke(d, bx + 11, by - 14, 0.4, (96, 96, 100))
    elif kind == "nvidia":
        d.rectangle([0, 0, w, h], fill=(18, 22, 30))
        cx, cy = w // 2 - 8, h // 2
        d.rectangle([cx - 28, cy - 24, cx + 28, cy + 24], fill=(44, 120, 60))
        d.rectangle([cx - 16, cy - 13, cx + 16, cy + 13], fill=(30, 88, 44))
        for i in range(5):
            px = cx - 22 + i * 11
            d.line([px, cy - 24, px, cy - 33], fill=(200, 200, 200), width=3)
            d.line([px, cy + 24, px, cy + 33], fill=(200, 200, 200), width=3)
            py = cy - 18 + i * 9
            d.line([cx - 28, py, cx - 37, py], fill=(200, 200, 200), width=3)
            d.line([cx + 28, py, cx + 37, py], fill=(200, 200, 200), width=3)
        d.rectangle([w - 52, h - 14, w - 8, h - 7], fill=(150, 116, 70))
        d.line([w - 46, h - 16, w - 22, h - 30], fill=(170, 132, 80),
               width=5)
        d.ellipse([w - 28, h - 37, w - 16, h - 25], fill=(170, 132, 80))
    return tile


def panel(img, box, label, kind, headline, caption, source):
    draw = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PAPER)
    draw.rectangle([x0, y0, x0 + 8, y1], fill=RED)
    # label row, source at the right end of the same row
    draw.text((x0 + 18, y0 + 10), label, font=font(SANS_BOLD, 16), fill=RED)
    sf = font(SANS_ITALIC, 14)
    draw.text((x1 - 12 - draw.textlength(source, font=sf), y0 + 11),
              source, font=sf, fill=GREY)
    # illustration tile, left column
    img.paste(scene_image(kind, 140, 72), (x0 + 18, y0 + 34))
    # headline beside the tile
    text_block(draw, (x0 + 170, y0 + 34), headline, font(SANS_BOLD, 22),
               INK, x1 - (x0 + 170) - 12, leading=1.14, max_lines=3)
    # caption under both
    text_block(draw, (x0 + 18, y0 + 118), caption, font(SANS, 17),
               (44, 46, 52), x1 - x0 - 30, leading=1.18, max_lines=3)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead ----
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.rectangle([0, 118, W, 124], fill=RED)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_BOLD, 56)
    tw = draw.textlength(title, font=tf)
    draw.text(((W - tw) / 2, 12), title, font=tf, fill=CREAM)
    date = "THURSDAY, 3 DECEMBER 2026"
    df = font(SANS_BOLD, 25)
    dw = draw.textlength(date, font=df)
    draw.text(((W - dw) / 2, 80), date, font=df, fill=GOLD)

    # ---- hero: Ukraine ----
    hx0, hy0, hx1, hy1 = 24, 136, 1000, 580
    draw.rectangle([hx0, hy0, hx1, hy1], fill=(16, 24, 44))
    hero_scene(draw, (hx0, hy0, hx1, hy0 + 210))
    draw.rectangle([hx0, hy0, hx0 + 8, hy1], fill=RED)
    draw.text((hx0 + 24, hy0 + 222), "KYIV, UKRAINE — THE WAR",
              font=font(SANS_BOLD, 18), fill=(240, 160, 90))
    text_block(
        draw, (hx0 + 24, hy0 + 248),
        "DRONE WAVE BATTERS UKRAINE: AT LEAST 21 DEAD, "
        "GERMAN EMBASSY HIT",
        font(SANS_BOLD, 40), WHITE, hx1 - hx0 - 48, leading=1.12,
        max_lines=2)
    text_block(
        draw, (hx0 + 24, hy0 + 348),
        "Russia's all-day Shahed drone assault struck Kyiv's historic "
        "centre, damaging Germany's embassy and the National Opera; six "
        "more people were killed at a Kharkiv bus station. President "
        "Zelenskyy called it a \u201cdespicable act of Russian terror.\u201d",
        font(SANS, 20), (214, 220, 232), hx1 - hx0 - 48, leading=1.2,
        max_lines=3)
    draw.text((hx1 - 24 - draw.textlength("Reuters",
               font=font(SANS_ITALIC, 15)), hy1 - 26),
              "Reuters", font=font(SANS_ITALIC, 15), fill=(150, 158, 175))

    # ---- four panels ----
    panels = [
        ((24, 592, 500, 796), "RIYADH, SAUDI ARABIA", "riyadh",
         "HOUTHI MISSILE DEBRIS HITS RIYADH TOWER, FOUR HURT",
         "Debris from a Houthi cruise missile intercepted over Riyadh "
         "crashed onto an office tower in the Olaya district at "
         "1:59 a.m., injuring four people.",
         "Reuters"),
        ((524, 592, 1000, 796), "BEIJING, CHINA", "beijing",
         "KIM ENDS FIRST STATE VISIT TO CHINA SINCE 1982",
         "Kim called ties with Beijing his \u2018first strategic "
         "task\u2019, as Xi Jinping pledged unwavering support on "
         "the visit's final day.",
         "AP / KCNA"),
        ((24, 808, 500, 988), "PAPUA, INDONESIA", "papua",
         "PAPUA RIOT TOLL RISES TO 10; PRABOWO ORDERS INVESTIGATION",
         "Deaths from riots across Papua climbed to 10 after protests "
         "marking the 1961 independence-declaration anniversary "
         "turned violent.",
         "Reuters"),
        ((524, 808, 1000, 988), "WASHINGTON, UNITED STATES", "nvidia",
         "NVIDIA CHIEF FACES PUBLIC SENATE GRILLING ON CHIP "
         "SMUGGLING",
         "Jensen Huang faces his first public Senate hearing after "
         "admitting under oath that some AI chips were diverted to "
         "China; the Justice Department has subpoenaed Nvidia.",
         "The Times / Fox Business"),
    ]
    for box, label, kind, headline, caption, source in panels:
        panel(img, box, label, kind, headline, caption, source)

    # ---- footer ----
    draw.rectangle([0, 998, W, H], fill=NAVY)
    foot = ("Reported Thursday, 3 December 2026  ·  Sources: Reuters, "
            "AP, KCNA, The Times, Fox Business")
    ff = font(SANS, 16)
    fw = draw.textlength(foot, font=ff)
    draw.text(((W - fw) / 2, 1003), foot, font=ff, fill=(168, 176, 192))

    return img


if __name__ == "__main__":
    image = build()
    image.save("entry.png", format="PNG", optimize=True)
    print("entry.png written")
