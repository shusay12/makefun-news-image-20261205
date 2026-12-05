#!/usr/bin/env python3
"""Draw the front page for Saturday 5 December 2026 world news.

One 1024x1024 PNG, drawn programmatically with Pillow. No network,
no external assets: every pixel is computed here from the story list
in STORIES, verified by web search at ~01:10 UTC on 5 Dec 2026.
Run:  python3 build_image.py [output_path]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 235)
INK = (22, 22, 20)
NAVY = (18, 36, 72)
NAVY_SOFT = (44, 68, 116)
RED = (176, 32, 32)
GOLD = (198, 158, 38)
GREY = (96, 93, 86)
RULE = (178, 170, 148)
PANEL = (255, 253, 248)
TICKER = (18, 36, 72)
SKY = (214, 226, 236)

FONTS = "/usr/share/fonts/truetype/dejavu"


def fnt(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def serif_b(s):
    return fnt("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return fnt("DejaVuSerif.ttf", s)


def sans_b(s):
    return fnt("DejaVuSans-Bold.ttf", s)


def sans(s):
    return fnt("DejaVuSans.ttf", s)


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, x, y, text, font, max_w, leading, color=INK):
    """Draw a wrapped paragraph; return y just below it."""
    for line in wrap(d, text, font, max_w):
        d.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def head(d, x, y, text, font, max_w, leading, color=INK):
    return para(d, x, y, text, font, max_w, leading, color)


def kick(d, x, y, text, color=RED):
    d.text((x, y), text, font=sans_b(17), fill=color)


def hline(d, x0, y, x1, width=2, color=RULE):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- scenes
def scene_padlock(d, x0, y0, x1, y1):
    """A browser window whose padlock is cracked: P-256 is dropped."""
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 240),
                outline=NAVY, width=3)
    # browser chrome
    d.rectangle([x0, y0, x1, y0 + 34], fill=NAVY)
    for i, cx in enumerate((x0 + 22, x0 + 44, x0 + 66)):
        d.ellipse([cx - 6, y0 + 11, cx + 6, y0 + 23],
                  fill=(198, 158, 38) if i == 0 else (247, 243, 234))
    d.text((x0 + 84, y0 + 8), "https://  P-256", font=sans_b(16),
           fill=(247, 243, 234))
    # address bar
    d.rectangle([x0 + 18, y0 + 48, x1 - 18, y0 + 84], fill=(255, 255, 255),
                outline=GREY, width=2)
    d.text((x0 + 30, y0 + 56), "P-256  CERTIFICATE", font=sans_b(18),
           fill=GREY)
    # cracked padlock, centre
    lx, ly = (x0 + x1) // 2 - 52, y0 + 108
    d.arc([lx + 14, ly, lx + 90, ly + 76], 180, 330, fill=RED, width=9)
    d.line([(lx + 52, ly + 6), (lx + 40, ly + 34)], fill=RED, width=9)
    d.rectangle([lx, ly + 56, lx + 104, ly + 132], fill=GOLD,
                outline=INK, width=3)
    d.ellipse([lx + 40, ly + 78, lx + 64, ly + 102], fill=INK)
    d.rectangle([lx + 47, ly + 96, lx + 57, ly + 118], fill=INK)
    # red cross over the padlock body only, clear of the caption
    d.line([(lx - 10, ly + 52), (lx + 114, ly + 136)], fill=RED, width=8)
    d.line([(lx + 114, ly + 52), (lx - 10, ly + 136)], fill=RED, width=8)
    d.text((x0 + 18, y1 - 38), "AFTER 15 MARCH: FULL-PAGE WARNING",
           font=sans_b(16), fill=RED)


def scene_chip(d, x0, y0, x1, y1):
    """A chip on a plunging share-price chart."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 226, 214),
                outline=NAVY, width=3)
    d.text((x0 + 16, y0 + 12), "SHARES  -4%  AFTER HOURS",
           font=sans_b(17), fill=RED)
    # chart grid, kept inside the panel with room for the chip
    gx0, gy0, gx1, gy1 = x0 + 22, y0 + 46, x1 - 22, y1 - 58
    for i in range(4):
        gy = gy0 + i * (gy1 - gy0) // 3
        d.line([(gx0, gy), (gx1, gy)], fill=(200, 192, 172), width=1)
    # plunging line, all points inside the grid, ending clear of
    # the chip at the bottom right
    pts = [(gx0, gy0 + 10), (gx0 + 55, gy0 + 18), (gx0 + 110, gy0 + 14),
           (gx0 + 165, gy0 + 40), (gx0 + 200, gy0 + 58)]
    d.line(pts, fill=RED, width=6, joint="curve")
    for px, py in pts[1:]:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED)
    # chip, bottom right, clear of the line's end
    cx0, cy0, cx1, cy1 = x1 - 104, y1 - 50, x1 - 16, y1 - 12
    d.rectangle([cx0, cy0, cx1, cy1], fill=(40, 44, 52), outline=INK,
                width=3)
    d.rectangle([cx0 + 14, cy0 + 9, cx1 - 14, cy1 - 9], fill=GOLD)
    d.text((cx0 + 24, cy0 + 14), "NVDA", font=sans_b(16), fill=INK)
    d.text((x0 + 16, y1 - 38), "FILING DELAYED", font=sans_b(16),
           fill=INK)


def scene_plane(d, x0, y0, x1, y1):
    """A small plane drops leaflets over Havana's domed Capitol."""
    d.rectangle([x0, y0, x1, y1], fill=SKY, outline=NAVY, width=3)
    # sun, top right
    d.ellipse([x1 - 58, y0 + 12, x1 - 24, y0 + 46], fill=GOLD)
    # small plane, upper left, flying right
    px, py = x0 + 28, y0 + 34
    d.polygon([(px, py + 12), (px + 84, py + 5), (px + 84, py + 19),
               (px, py + 23)], fill=(247, 243, 234), outline=INK, width=2)
    d.polygon([(px + 68, py + 5), (px + 92, py - 11), (px + 99, py + 3)],
              fill=RED, outline=INK, width=2)
    d.polygon([(px + 6, py + 23), (px + 26, py + 36), (px + 35, py + 23)],
              fill=RED, outline=INK, width=2)
    # falling leaflets in the open sky right of the building,
    # below the sun, clear of the dome
    for lx, ly in ((x0 + 212, y0 + 84), (x0 + 240, y0 + 100),
                   (x0 + 220, y0 + 118)):
        d.rectangle([lx, ly, lx + 24, ly + 30], fill=(255, 255, 255),
                    outline=INK, width=2)
        d.line([(lx + 4, ly + 9), (lx + 20, ly + 9)], fill=INK, width=2)
        d.line([(lx + 4, ly + 16), (lx + 20, ly + 16)], fill=INK, width=2)
    # capitol, along the bottom left, leaving open sky on the right
    bx0, by0, bx1 = x0 + 24, y1 - 62, x1 - 92
    d.rectangle([bx0, by0, bx1, y1 - 12], fill=(245, 243, 235),
                outline=INK, width=2)
    d.pieslice([bx0 + 32, by0 - 44, bx0 + 148, by0 + 34], 180, 360,
               fill=(150, 140, 110), outline=INK, width=2)
    d.rectangle([bx0 + 82, by0 - 56, bx0 + 98, by0 - 42], fill=GOLD)
    for i in range(3):
        wx = bx0 + 14 + i * 56
        d.rectangle([wx, by0 + 20, wx + 30, by0 + 40],
                    fill=(170, 205, 225), outline=INK, width=2)


def scene_scales(d, x0, y0, x1, y1):
    """Scales of justice and a clock set for 1 p.m.

    Everything is drawn inside the panel (y0..y1): a small clock
    at the top, the scales below it, and the caption at the foot.
    """
    d.rectangle([x0, y0, x1, y1], fill=(226, 228, 214),
                outline=NAVY, width=3)
    cx = (x0 + x1) // 2
    # clock, top centre: 1 o'clock
    d.ellipse([cx - 34, y0 + 8, cx + 34, y0 + 76], fill=(255, 255, 255),
              outline=INK, width=3)
    d.line([(cx, y0 + 42), (cx, y0 + 20)], fill=INK, width=4)
    d.line([(cx, y0 + 42), (cx + 16, y0 + 42)], fill=INK, width=4)
    d.text((cx - 15, y0 + 80), "1 P.M.", font=sans_b(15), fill=INK)
    # scales, middle: post, beam, two pans, base
    top = y0 + 104
    d.line([(cx, top), (cx, top + 26)], fill=INK, width=5)
    d.line([(cx - 58, top + 6), (cx + 58, top + 6)], fill=INK, width=5)
    for s in (-1, 1):
        ex = cx + s * 58
        d.line([(ex, top + 6), (ex - 22, top + 30)], fill=INK, width=3)
        d.line([(ex, top + 6), (ex + 22, top + 30)], fill=INK, width=3)
        d.pieslice([ex - 22, top + 26, ex + 22, top + 44], 0, 180,
                   fill=GOLD, outline=INK, width=2)
    d.rectangle([cx - 46, top + 44, cx + 46, top + 52], fill=INK)
    # no caption: the panel body already says "the military's
    # first since 1961", and the panel has no free strip left.


# ---------------------------------------------------------------- page
def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- masthead ----
    d.rectangle([14, 14, W - 15, 128], fill=NAVY)
    d.text((512, 26), "THE WORLD IN ONE DAY", font=serif_b(52),
           fill=(247, 243, 234), anchor="ma")
    d.text((512, 88), "SATURDAY  5  DECEMBER  2026",
           font=sans_b(26), fill=GOLD, anchor="ma")
    d.text((40, 138), "EARLY EDITION  \u2022  THE DAY'S NEWS IN ONE IMAGE",
           font=sans_b(15), fill=GREY)
    d.text((984, 138), "No. 339", font=sans_b(15), fill=GREY, anchor="ra")
    hline(d, 40, 160, 984, 2, INK)

    # ---- lead story: P-256 ----
    kick(d, 40, 176, "TECHNOLOGY  \u2022  INTERNET SECURITY")
    y = head(d, 40, 200,
             "Browsers to drop\nP-256 encryption",
             serif_b(38), 520, 46)
    y = para(d, 40, y + 8,
             "Google and Mozilla said on Friday they will move away "
             "from the P-256 encryption standard after the US National "
             "Security Agency warned that AI advances threaten the "
             "cryptography in use today.",
             sans(20), 520, 27) + 8
    para(d, 40, y,
         "From 15 March, Chrome will show a full-page warning on "
         "sites whose certificates use P-256. Firefox is working "
         "on the same move with certificate authorities.",
         sans(20), 520, 27)
    scene_padlock(d, 584, 176, 984, 500)

    hline(d, 40, 522, 984, 2, INK)

    # ---- three panels ----
    panels = [
        ("MARKETS", "Nvidia filing delayed",
         "Nvidia told regulators its quarterly report will be late, "
         "citing \u201cmaterial weaknesses\u201d in its financial "
         "controls. Shares fell 4% after hours.",
         scene_chip),
        ("THE AMERICAS", "Leaflet plane over Havana",
         "A small plane flew over Havana on Friday dropping leaflets "
         "calling for a free Cuba. President D\u00edaz-Canel denounced "
         "a \u201cflagrant violation\u201d of Cuban airspace.",
         scene_plane),
        ("UNITED STATES", "Firing squad set for today",
         "The Supreme Court cleared the way on Friday for the firing "
         "squad execution of Nidal Hasan, set for 1 p.m. today at "
         "Fort Hood \u2014 the military's first since 1961.",
         scene_scales),
    ]
    px, pw, gap = 40, 296, 28
    for i, (k, h, body, scene) in enumerate(panels):
        x0 = px + i * (pw + gap)
        x1 = x0 + pw
        kick(d, x0, 540, k)
        head(d, x0, 564, h, serif_b(27), pw, 32)
        scene(d, x0, 640, x1, 800)
        para(d, x0, 814, body, sans(16), pw, 21)

    hline(d, 40, 922, 984, 2, INK)

    # ---- briefs ticker ----
    d.rectangle([40, 936, 984, 994], fill=TICKER)
    d.text((56, 944),
           "ALSO TODAY:   Chess \u2014 Game 9 ends in a 41-move draw; "
           "Sindarov keeps a two-point lead over Gukesh",
           font=sans_b(15), fill=(247, 243, 234))
    d.text((56, 966),
           "Bitcoin slides below $50,000 as the encryption scare "
           "deepens  \u2022  Today is World Soil Day",
           font=sans_b(15), fill=(247, 243, 234))

    # ---- footer ----
    d.text((40, 1002),
           "Early edition \u2014 verified by web search ~01:10 UTC, 5 Dec "
           "2026. All stories first reported Saturday 5 December in "
           "some time zone.",
           font=sans(12), fill=GREY)
    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build(out)
    print("wrote", out, os.path.getsize(out), "bytes")
