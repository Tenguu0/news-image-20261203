#!/usr/bin/env python3
"""The World in One Page — Thursday 3 December 2026.

Fresh build for make.fun news-image-20261203. Draws the day's world
news as one 1024x1024 PNG with PIL + DejaVu fonts, in three variant
compositions (A front page, B map lead, C hero cover) so they can be
scored against the judging criteria and only the best kept. Every
picture is a flat procedural pictogram drawn here; all text is
composited crisply by PIL. No network, no randomness, no clock:
every run writes the same bytes.

Run: python3 build_page.py [a|b|c] [out.png]
"""
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 28

PAPER = (251, 247, 238)
INK = (22, 21, 19)
NAVY = (16, 36, 62)
RED = (180, 35, 24)
GOLD = (201, 162, 39)
SKY = (220, 231, 242)
SEA = (127, 179, 213)
DEEPSEA = (46, 95, 122)
GREY = (107, 102, 94)
GREEN = (46, 125, 50)
ORANGE = (224, 120, 48)
YELLOW = (242, 194, 48)
WHITE = (255, 255, 255)
CREAM = (245, 238, 218)
DARKGREY = (58, 55, 51)
LIGHTGREY = (143, 138, 130)
DARKRED = (140, 20, 16)
NIGHT = (24, 32, 54)
TAN = (232, 222, 200)
LANDB = (196, 222, 178)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, fnt, leading, color, lines, max_lines=None):
    if max_lines is not None and len(lines) > max_lines:
        raise ValueError("text overflow: %r (%d lines > %d)"
                         % (lines, len(lines), max_lines))
    yy = y
    for ln in lines:
        draw.text((x, yy), ln, font=fnt, fill=color)
        yy += fnt.size + leading
    return yy


def centered(draw, cx, y, fnt, color, text):
    draw.text((cx, y), text, font=fnt, fill=color, anchor="ma")


def fit_head(draw, text, max_w, path, start_size):
    """Largest bold font size (<= start_size) whose text fits max_w."""
    size = start_size
    while size > 12:
        fnt = font(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
        size -= 1
    return font(path, 12)


def masthead(d):
    """Shared masthead + date + markets strip. Returns y after the rule."""
    img_w = W
    d.rectangle([16, 16, img_w - 17, H - 17], outline=INK, width=2)
    d.rectangle([M, M, W - M, M + 104], fill=NAVY)
    centered(d, W // 2, 38, font(SERIF_B, 54), WHITE, "THE GLOBAL HERALD")
    d.rectangle([60, 102, W - 60, 105], fill=GOLD)
    centered(d, W // 2, 110, font(SANS_B, 22), WHITE,
             "THURSDAY, 3 DECEMBER 2026")
    centered(d, W // 2, 138, font(SANS_B, 15), INK,
             "BRENT $92.11  •  WTI $86.60  •  BITCOIN $59,308  •  "
             "DOW +0.63%  •  SENSEX -263")
    d.line([M, 160, W - M, 160], fill=INK, width=2)
    return 166


def meanwhile_block(d, y_top, items, n_items=5):
    """MEANWHILE strip + DATE CHECK + sources. Returns y after sources."""
    d.text((M, y_top), "MEANWHILE", font=font(SANS_B, 16), fill=RED)
    mw_w = d.textlength("MEANWHILE", font=font(SANS_B, 16))
    d.text((M + mw_w + 10, y_top),
           "DATE CHECK: EVERY ITEM HAPPENED OR WAS FIRST REPORTED "
           "THU 3 DEC 2026", font=font(SANS, 14), fill=INK)
    yy = y_top + 22
    for label, rest in items[:n_items]:
        d.text((M, yy), label, font=font(SANS_B, 14), fill=RED)
        d.text((M + d.textlength(label, font=font(SANS_B, 14)), yy),
               rest, font=font(SANS, 14), fill=INK)
        yy += 17
    d.text((M, yy + 7),
           "SOURCES: REUTERS, AP, BBC, AL JAZEERA, JUST SECURITY, "
           "CNBC, NNN  •  PICTURES ARE DRAWN ILLUSTRATIONS",
           font=font(SANS, 13), fill=GREY)
    return yy + 24


# ---------------------------------------------------------------- pictograms
def pic_tanker(d, x, y, w, h):
    # Night over the Strait: tanker, spiked sea mine, flames, trail.
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in [(20, 12), (70, 22), (150, 10), (230, 26), (290, 14)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    d.line([x + 30, y + 6, x + 140, y + 100], fill=YELLOW, width=2)
    d.ellipse([x + 136, y + 96, x + 144, y + 104], fill=YELLOW)
    d.rectangle([x, y + 118, x + w, y + h], fill=DEEPSEA)
    d.line([x, y + 118, x + w, y + 118], fill=SKY, width=2)
    # Tanker hull + containers.
    d.polygon([(x + 24, y + 128), (x + 200, y + 128), (x + 186, y + 152),
               (x + 38, y + 152)], fill=DARKGREY)
    for cx in (x + 52, x + 88, x + 124, x + 160):
        d.rectangle([cx, y + 108, cx + 28, y + 128],
                    fill=RED if cx % 72 == 52 else NAVY)
    d.rectangle([x + 188, y + 104, x + 206, y + 128], fill=WHITE)
    # Flames on the tanker.
    d.polygon([(x + 88, y + 108), (x + 102, y + 78), (x + 114, y + 108)],
              fill=ORANGE)
    d.polygon([(x + 110, y + 108), (x + 122, y + 84), (x + 134, y + 108)],
              fill=YELLOW)
    # Spiked mine floating right of the tanker.
    mx, my = x + w - 62, y + 132
    for ang in range(0, 360, 45):
        ax = mx + int(16 * math.cos(math.radians(ang)))
        ay = my + int(16 * math.sin(math.radians(ang)))
        d.line([mx, my, ax, ay], fill=INK, width=2)
    d.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=INK)
    d.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=RED)


def pic_drones(d, x, y, w, h):
    # Night sky, searchlights, drone silhouettes, blast glow.
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in [(30, 8), (110, 14), (220, 6), (300, 12)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    d.polygon([(x + 40, y + h), (x + 80, y + 4), (x + 94, y + 4),
               (x + 80, y + h)], fill=(70, 90, 130))
    d.polygon([(x + 280, y + h), (x + 250, y + 4), (x + 262, y + 4),
               (x + 300, y + h)], fill=(70, 90, 130))
    for dx, dy in [(90, 18), (180, 10), (260, 20)]:
        d.ellipse([x + dx - 5, y + dy - 3, x + dx + 5, y + dy + 3],
                  fill=INK)
        d.line([x + dx - 12, y + dy, x + dx + 12, y + dy], fill=GREY,
               width=2)
    d.ellipse([x + 140, y + h - 22, x + 200, y + h + 6], fill=ORANGE)
    d.ellipse([x + 156, y + h - 14, x + 184, y + h + 2], fill=YELLOW)


def pic_capitol(d, x, y, w, h):
    # Capitol dome + columns + a document with a seal.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x + 16, y + 24, x + 96, y + h - 4], fill=NAVY)
    d.pieslice([x + 16, y + 2, x + 96, y + 32], 180, 360, fill=NAVY)
    for c in range(3):
        d.rectangle([x + 24 + c * 22, y + 34, x + 34 + c * 22, y + h - 10],
                    fill=WHITE)
    d.rectangle([x + 130, y + 10, x + w - 16, y + h - 10], fill=WHITE)
    d.rectangle([x + 130, y + 10, x + w - 16, y + h - 10], outline=INK,
                width=2)
    for i in range(4):
        d.line([x + 140, y + 22 + i * 9, x + w - 26, y + 22 + i * 9],
               fill=GREY, width=2)
    d.ellipse([x + w - 44, y + h - 34, x + w - 22, y + h - 12], fill=RED)


def pic_chips(d, x, y, w, h):
    # Microchip with pins + a magnifier over it.
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    cx, cy = x + w // 2 - 20, y + h // 2
    for i in range(4):
        d.line([cx - 26, cy - 14 + i * 10, cx - 34, cy - 14 + i * 10],
               fill=INK, width=2)
        d.line([cx + 26, cy - 14 + i * 10, cx + 34, cy - 14 + i * 10],
               fill=INK, width=2)
    d.rectangle([cx - 26, cy - 22, cx + 26, cy + 22], fill=INK)
    d.rectangle([cx - 14, cy - 10, cx + 14, cy + 10], fill=GOLD)
    d.ellipse([x + w - 62, y + 6, x + w - 22, y + 46], outline=RED,
              width=4)
    d.line([x + w - 30, y + 42, x + w - 14, y + h - 8], fill=RED, width=4)


def pic_flood(d, x, y, w, h):
    # Rain over rooftops poking out of flood water.
    d.rectangle([x, y, x + w, y + h], fill=(214, 222, 232))
    for rx, ry in [(30, 6), (90, 14), (160, 4), (230, 12), (290, 8)]:
        d.line([x + rx, y + ry, x + rx - 6, y + ry + 12], fill=GREY,
               width=2)
    d.polygon([(x + 30, y + 34), (x + 90, y + 34), (x + 60, y + 18)],
              fill=DARKRED)
    d.rectangle([x + 38, y + 34, x + 82, y + 52], fill=DARKGREY)
    d.polygon([(x + 180, y + 40), (x + 250, y + 40), (x + 215, y + 22)],
              fill=NAVY)
    d.rectangle([x + 188, y + 40, x + 242, y + 56], fill=DARKGREY)
    d.rectangle([x, y + h - 22, x + w, y + h], fill=DEEPSEA)
    d.line([x + 20, y + h - 14, x + 90, y + h - 14], fill=SKY, width=2)
    d.line([x + 200, y + h - 10, x + 280, y + h - 10], fill=SKY, width=2)


def pic_boat(d, x, y, w, h):
    # Small boat capsizing on big waves.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=DEEPSEA)
    for wx in (20, 120, 220):
        d.arc([x + wx, y + h - 34, x + wx + 60, y + h - 6], 0, 180,
              fill=WHITE, width=3)
    d.polygon([(x + 110, y + 20), (x + 210, y + 34), (x + 120, y + 48)],
              fill=DARKGREY)
    d.line([x + 150, y + 20, x + 150, y + 2], fill=INK, width=3)
    d.polygon([(x + 150, y + 2), (x + 178, y + 12), (x + 150, y + 14)],
              fill=RED)


def pic_nuclear(d, x, y, w, h):
    # Two flags + an atom symbol.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # Denmark flag (red, white cross).
    d.rectangle([x + 16, y + 10, x + 76, y + 42], fill=RED)
    d.rectangle([x + 36, y + 10, x + 44, y + 42], fill=WHITE)
    d.rectangle([x + 16, y + 22, x + 76, y + 30], fill=WHITE)
    # France flag (blue white red).
    d.rectangle([x + 92, y + 10, x + 152, y + 42], fill=NAVY)
    d.rectangle([x + 112, y + 10, x + 132, y + 42], fill=WHITE)
    d.rectangle([x + 132, y + 10, x + 152, y + 42], fill=RED)
    # Atom: gold nucleus + two crossing orbits.
    cx, cy = x + w - 70, y + h - 24
    d.ellipse([cx - 26, cy - 12, cx + 26, cy + 12], outline=INK, width=2)
    d.ellipse([cx - 12, cy - 26, cx + 12, cy + 26], outline=INK, width=2)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)


def pic_cyber(d, x, y, w, h):
    # Laptop + warning triangle.
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    d.rectangle([x + 30, y + 10, x + 190, y + h - 18], fill=NAVY)
    d.rectangle([x + 38, y + 16, x + 182, y + h - 26], fill=(70, 90, 130))
    d.rectangle([x + 20, y + h - 18, x + 200, y + h - 10], fill=DARKGREY)
    d.polygon([(x + w - 84, y + 8), (x + w - 46, y + 8),
               (x + w - 65, y + h - 22)], fill=YELLOW)
    d.text((x + w - 70, y + 14), "!", font=font(SANS_B, 22), fill=INK)


def pic_sport(d, x, y, w, h):
    # Green pitch, goal, ball in the net.
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 178))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=GREEN)
    d.rectangle([x + 30, y + 8, x + 110, y + 40], outline=WHITE, width=3)
    for gx in range(36, 106, 10):
        d.line([x + gx, y + 8, x + gx, y + 40], fill=WHITE, width=1)
    d.ellipse([x + w - 52, y + h - 30, x + w - 30, y + h - 8],
              fill=WHITE)
    d.polygon([(x + w - 48, y + h - 26), (x + w - 40, y + h - 14),
               (x + w - 34, y + h - 26)], fill=INK)
    d.ellipse([x + 150, y + 10, x + 168, y + 28], fill=WHITE)


def pic_gaza(d, x, y, w, h):
    # New barrier wall + watchtower + damaged block.
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    d.rectangle([x + 20, y + 20, x + w - 20, y + h - 10], fill=DARKGREY)
    for bx in range(30, w - 30, 28):
        d.line([x + bx, y + 20, x + bx, y + h - 10], fill=GREY, width=1)
    d.rectangle([x + w - 70, y + 4, x + w - 30, y + 26], fill=NAVY)
    d.rectangle([x + w - 66, y + 26, x + w - 34, y + h - 10], fill=INK)
    d.ellipse([x + 30, y + 4, x + 56, y + 22], fill=GREY)
    d.ellipse([x + 50, y + 12, x + 72, y + 28], fill=GREY)


def pic_kim(d, x, y, w, h):
    # Two banners (red / blue) + gold star, state-visit handshake feel.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x + 24, y + 8, x + 104, y + h - 8], fill=DARKRED)
    d.rectangle([x + 120, y + 8, x + 200, y + h - 8], fill=NAVY)
    d.ellipse([x + 210, y + 10, x + 262, y + 62], fill=GOLD)
    for i in range(5):
        ang = -90 + i * 72
        ax = x + 236 + int(20 * math.cos(math.radians(ang)))
        ay = y + 36 + int(20 * math.sin(math.radians(ang)))
        d.line([x + 236, y + 36, ax, ay], fill=GOLD, width=3)
    d.rectangle([x + 24, y + h - 16, x + 200, y + h - 8], fill=GOLD)


def pic_marbles(d, x, y, w, h):
    # Ballot bowl with coloured marbles (Gambia votes with marbles).
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x + 30, y + 26), (x + 150, y + 26), (x + 140, y + h - 8),
               (x + 40, y + h - 8)], fill=NAVY)
    for cx, cy, col in [(70, 18, RED), (95, 12, GOLD), (120, 18, GREEN),
                        (145, 12, WHITE), (82, 26, WHITE), (110, 26, RED),
                        (135, 26, GOLD)]:
        d.ellipse([x + cx - 7, y + cy - 7, x + cx + 7, y + cy + 7],
                  fill=col, outline=INK, width=1)
    d.rectangle([x + 190, y + 10, x + w - 16, y + h - 10], fill=WHITE)
    d.rectangle([x + 190, y + 10, x + w - 16, y + h - 10], outline=INK,
                width=2)
    d.text((x + 200, y + 16), "VOTE", font=font(SANS_B, 16), fill=RED)
    d.text((x + 200, y + 36), "SAT", font=font(SANS_B, 14), fill=INK)


def thumb(d, picfn, x, y, w, h, nw, nh):
    """Render a pictogram at its native size, then paste it scaled."""
    tmp = Image.new("RGB", (nw, nh), PAPER)
    td = ImageDraw.Draw(tmp)
    picfn(td, 0, 0, nw, nh)
    tmp = tmp.resize((w, h), Image.LANCZOS)
    d._image.paste(tmp, (x, y))


def pic_hero(d, x, y, w, h):
    """Big Hormuz scene for variant C, coordinates proportional to w/h."""
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for fx, fy in [(0.05, 0.06), (0.2, 0.1), (0.45, 0.04), (0.7, 0.09),
                   (0.9, 0.05), (0.35, 0.14), (0.6, 0.12)]:
        sx, sy = x + int(fx * w), y + int(fy * h)
        d.ellipse([sx, sy, sx + 4, sy + 4], fill=WHITE)
    # Missile trails.
    d.line([x + int(0.08 * w), y + 6,
            x + int(0.42 * w), y + int(0.62 * h)], fill=YELLOW, width=3)
    d.line([x + int(0.92 * w), y + 6,
            x + int(0.58 * w), y + int(0.58 * h)], fill=ORANGE, width=3)
    d.ellipse([x + int(0.42 * w) - 5, y + int(0.62 * h) - 5,
               x + int(0.42 * w) + 5, y + int(0.62 * h) + 5], fill=YELLOW)
    # Sea.
    d.rectangle([x, y + int(0.66 * h), x + w, y + h], fill=DEEPSEA)
    d.line([x, y + int(0.66 * h), x + w, y + int(0.66 * h)], fill=SKY,
           width=3)
    # Tanker hull + containers, spanning most of the width.
    hx0, hx1 = x + int(0.04 * w), x + int(0.82 * w)
    hy0, hy1 = y + int(0.70 * h), y + int(0.88 * h)
    d.polygon([(hx0, hy0), (hx1, hy0), (hx1 - 24, hy1), (hx0 + 16, hy1)],
              fill=DARKGREY)
    nbox = 8
    bw = (hx1 - hx0 - 40) // nbox
    for i in range(nbox):
        cx = hx0 + 20 + i * bw
        d.rectangle([cx, hy0 - 34, cx + bw - 6, hy0],
                    fill=RED if i % 3 == 0 else NAVY)
    d.rectangle([hx1 - 6, hy0 - 52, hx1 + 26, hy0], fill=WHITE)
    # Flames.
    for fx, fh in [(0.18, 84), (0.24, 108), (0.30, 76)]:
        bx = x + int(fx * w)
        d.polygon([(bx - 20, hy0 - 34), (bx, hy0 - 34 - fh),
                   (bx + 20, hy0 - 34)], fill=ORANGE)
        d.polygon([(bx - 11, hy0 - 34), (bx, hy0 - 34 - fh + 28),
                   (bx + 11, hy0 - 34)], fill=YELLOW)
    # Spiked mine, right of the tanker, fully inside the panel.
    mx, my = x + int(0.90 * w), y + int(0.79 * h)
    for ang in range(0, 360, 30):
        ax = mx + int(20 * math.cos(math.radians(ang)))
        ay = my + int(20 * math.sin(math.radians(ang)))
        d.line([mx, my, ax, ay], fill=INK, width=3)
    d.ellipse([mx - 14, my - 14, mx + 14, my + 14], fill=INK)
    d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=RED)


MEANWHILE_BC = [
    ("NVIDIA:", " HUANG FACES SENATE HEARING 10AM ON CHIPS TO CHINA"),
    ("RIYADH:", " HOUTHI MISSILE DEBRIS INJURES 4; 4 CHILDREN KILLED IN YEMEN"),
    ("S. SUDAN:", " PARTIES THREATEN ELECTION BOYCOTT; CUEIBET TOLL 23"),
]


# ---------------------------------------------------------------- variant A
MEANWHILE_A = [
    ("NVIDIA:", " HUANG FACES SENATE HEARING 10AM ON CHIPS TO CHINA"),
    ("BITCOIN:", " BELOW $60,000 AT $59,308, A TWO-YEAR LOW"),
    ("KIM:", " ENDS FIRST STATE VISIT TO CHINA; XI PLEDGES CLOSER TIES"),
    ("RIYADH:", " HOUTHI MISSILE DEBRIS INJURES 4; 4 CHILDREN KILLED IN YEMEN"),
    ("GAMBIA:", " VOTES SATURDAY WITH MARBLES, NOT BALLOTS"),
]


def variant_a():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)

    # Lead: picture left, text right.
    pic_tanker(d, M, 166, 330, 186)
    d.rectangle([M, 166, M + 330, 166 + 186], outline=INK, width=2)
    tx, tw2 = 376, 620
    d.text((tx, 166), "IRAN WAR  •  STRAIT OF HORMUZ",
           font=font(SANS_B, 16), fill=RED)
    d.text((tx, 188), "MINE IN THE STRAIT", font=font(SERIF_B, 50),
           fill=INK)
    deck = wrap(d, "IRGC: TANKER HIT A SEA MINE LEAVING HORMUZ AND "
                "CAUGHT FIRE UNDER US AIR COVER; BRENT $92.11.",
                font(SANS, 18), tw2)
    draw_lines(d, tx, 248, font(SANS, 18), 6, INK, deck, max_lines=3)
    d.text((tx, 330), "TRANSITS 3/DAY, WAS 78  •  UBL CUT OFF BY US "
           "TREASURY", font=font(SANS_B, 16), fill=RED)

    d.line([M, 360, W - M, 360], fill=INK, width=2)

    # Row 2: two columns (Ukraine, USA Epstein).
    r2y = 368
    col_w2 = 467
    d.line([512, r2y, 512, r2y + 160], fill=GREY, width=1)
    pic_drones(d, M, r2y, col_w2, 62)
    d.text((M, r2y + 66), "UKRAINE  •  KYIV", font=font(SANS_B, 15),
           fill=RED)
    d.text((M, r2y + 84), "25 KILLED IN STRIKES",
           font=fit_head(d, "25 KILLED IN STRIKES", col_w2, SERIF_B, 30),
           fill=INK)
    deck = wrap(d, "KYIV MALL HIT, 4 DEAD; GERMAN EMBASSY DAMAGED. "
                "RUBIO: WAR COULD SPREAD.", font(SANS, 16), col_w2)
    draw_lines(d, M, r2y + 122, font(SANS, 16), 4, INK, deck,
               max_lines=2)

    bx = 529
    pic_capitol(d, bx, r2y, col_w2, 62)
    d.text((bx, r2y + 66), "USA  •  WASHINGTON", font=font(SANS_B, 15),
           fill=RED)
    d.text((bx, r2y + 84), "EPSTEIN FILES ACT PASSES",
           font=fit_head(d, "EPSTEIN FILES ACT PASSES", col_w2,
                         SERIF_B, 30), fill=INK)
    deck = wrap(d, "SENATE VOTES UNANIMOUSLY, A DAY AFTER HOUSE 419-4. "
                "BILL GOES TO TRUMP.", font(SANS, 16), col_w2)
    draw_lines(d, bx, r2y + 122, font(SANS, 16), 4, INK, deck,
               max_lines=2)

    d.line([M, 536, W - M, 536], fill=INK, width=2)

    # Row 3: three columns (Israel, Nepal, Europe).
    r3y = 544
    col_w3 = 308
    c3x = [M, 358, 686]
    d.line([343, r3y, 343, r3y + 140], fill=GREY, width=1)
    d.line([671, r3y, 671, r3y + 140], fill=GREY, width=1)
    panels3 = [
        ("ISRAEL  •  JERUSALEM", "EISENKOT BACK ON TRACK",
         "BID TO UNSEAT NETANYAHU REVIVES; GAZA FORCE APPROVED.",
         pic_gaza),
        ("NEPAL  •  KATHMANDU", "FLOOD TOLL 5,366",
         "AUGUST TOLL NEARLY DOUBLES AS MISSING ARE DECLARED DEAD.",
         pic_flood),
        ("EUROPE  •  PARIS", "NUCLEAR PACT SIGNED",
         "DENMARK + FRANCE SIGN DETERRENCE PACT; NOBEL CHAIR OUSTED.",
         pic_nuclear),
    ]
    for (kick, head, deck_txt, pic), px in zip(panels3, c3x):
        pic(d, px, r3y, col_w3, 54)
        d.text((px, r3y + 58), kick, font=font(SANS_B, 14), fill=RED)
        d.text((px, r3y + 76), head,
               font=fit_head(d, head, col_w3, SERIF_B, 21), fill=INK)
        deck = wrap(d, deck_txt, font(SANS, 14), col_w3)
        draw_lines(d, px, r3y + 102, font(SANS, 14), 3, INK, deck,
                   max_lines=2)

    d.line([M, 692, W - M, 692], fill=INK, width=2)

    # Row 4: three columns (Mauritania, Cyber, Sport).
    r4y = 700
    panels4 = [
        ("AFRICA  •  MAURITANIA", "BOAT SINKS, 100+ FEARED DEAD",
         "MIGRANT BOAT SINKS OFF MAURITANIA. REPORTED.", pic_boat),
        ("CYBER  •  CANADA + UK", "AI CYBERATTACKS HIT",
         "CANADA TAKES EXPORT SYSTEM OFFLINE; UK PROBES PENSIONS "
         "HACK.", pic_cyber),
        ("SPORT  •  PREMIER LEAGUE", "HAALAND'S 100TH HOME GOAL",
         "CITY 2-0 LEEDS; ARSENAL HELD 1-1; MAN UTD LOSE AGAIN.",
         pic_sport),
    ]
    for (kick, head, deck_txt, pic), px in zip(panels4, c3x):
        pic(d, px, r4y, col_w3, 54)
        d.text((px, r4y + 58), kick, font=font(SANS_B, 14), fill=RED)
        d.text((px, r4y + 76), head,
               font=fit_head(d, head, col_w3, SERIF_B, 21), fill=INK)
        deck = wrap(d, deck_txt, font(SANS, 14), col_w3)
        draw_lines(d, px, r4y + 102, font(SANS, 14), 3, INK, deck,
                   max_lines=2)

    d.line([M, 848, W - M, 848], fill=INK, width=2)
    meanwhile_block(d, 856, MEANWHILE_A)
    return img


# ---------------------------------------------------------------- variant B
MAP_PINS = [
    # (lon, lat, number, headline, deck)
    (56.5, 26.5, "1", "TANKER HITS MINE IN HORMUZ",
     "IRGC: tanker afire leaving the strait; Brent $92.11."),
    (30.5, 50.5, "2", "25 KILLED IN UKRAINE STRIKES",
     "Kyiv mall hit, 4 dead; German embassy damaged."),
    (-77.0, 38.9, "3", "EPSTEIN FILES ACT PASSES",
     "Senate unanimous, day after House 419-4; to Trump."),
    (35.2, 31.8, "4", "EISENKOT BACK; GAZA FORCE OK",
     "Bid to unseat Netanyahu revives; 500 troops readied."),
    (84.0, 28.4, "5", "NEPAL FLOOD TOLL 5,366",
     "August toll nearly doubles as missing declared dead."),
    (-16.0, 21.0, "6", "BOAT SINKS, 100+ FEARED DEAD",
     "Migrant boat sinks off Mauritania. REPORTED."),
    (2.3, 48.9, "7", "DENMARK-FRANCE NUCLEAR PACT",
     "Deterrence pact signed; Nobel chair ousted."),
    (116.4, 39.9, "8", "KIM ENDS CHINA STATE VISIT",
     "Kim, Xi pledge closer ties, trade + infrastructure."),
    (-100.0, 55.0, "9", "AI CYBERATTACK HITS CANADA",
     "Export-permit system offline; UK probes pensions hack."),
]

MAP_CONTINENTS = [
    # (lon, lat) polygons; projected with the same formula as the pins.
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 25), (-90, 21), (-97, 16),
     (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-45, 78), (-58, 75),
     (-55, 65)],
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-35, -8), (-35, -20),
     (-48, -28), (-58, -35), (-65, -41), (-70, -52), (-73, -37),
     (-80, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (0, 46), (-2, 50), (5, 53), (8, 57), (18, 56),
     (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50),
     (30, 45), (28, 40), (20, 40), (12, 44), (3, 42), (-2, 37)],
    [(-17, 15), (-10, 31), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (32, -28),
     (20, -35), (15, -27), (12, -18), (9, 4), (-8, 4), (-13, 8)],
    [(40, 68), (60, 70), (75, 73), (100, 76), (120, 73), (140, 72),
     (160, 70), (178, 66), (170, 60), (160, 55), (140, 45), (130, 42),
     (127, 35), (120, 30), (110, 20), (105, 10), (100, 8), (95, 15),
     (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (55, 26), (50, 30),
     (48, 30), (44, 29), (40, 35), (38, 42)],
    [(109, 1), (117, 4), (119, -2), (113, -4), (109, -1)],
    [(95, 5), (104, -3), (106, -6), (100, -1)],
    [(105, -6), (114, -7), (114, -9), (105, -8)],
    [(131, -1), (141, -3), (147, -6), (141, -8), (136, -4)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
     (137, -35), (140, -38), (147, -39), (150, -37), (153, -27),
     (150, -22), (146, -19), (142, -11), (136, -12), (132, -11),
     (126, -14), (122, -17), (114, -20)],
]


def variant_b():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)

    # Map panel (left).
    mx, my, mw, mh = M, 166, 552, 394
    d.rectangle([mx, my, mx + mw, my + mh], outline=INK, width=2)
    d.text((mx + 10, my + 8), "THE WORLD ON 3 DECEMBER — 9 STORIES, "
           "9 PINS", font=font(SANS_B, 15), fill=NAVY)
    ox, oy, ow, oh = mx + 8, my + 34, mw - 16, mh - 44
    d.rectangle([ox, oy, ox + ow, oy + oh], fill=SKY)
    for poly in MAP_CONTINENTS:
        pts = [(ox + (lon + 180) / 360 * ow,
                oy + (90 - lat) / 180 * oh) for lon, lat in poly]
        d.polygon(pts, fill=LANDB, outline=INK)
    for lon, lat, num, _h, _dk in MAP_PINS:
        px = ox + (lon + 180) / 360 * ow
        py = oy + (90 - lat) / 180 * oh
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED,
                  outline=WHITE, width=2)
        d.text((px, py - 7), num, font=font(SANS_B, 13), fill=WHITE,
               anchor="ma")

    # Numbered story list (right).
    lx, lw = 596, 400
    yy = 170
    for _lon, _lat, num, head, deck in MAP_PINS:
        d.ellipse([lx, yy + 2, lx + 22, yy + 24], fill=RED)
        d.text((lx + 11, yy + 5), num, font=font(SANS_B, 13),
               fill=WHITE, anchor="ma")
        d.text((lx + 30, yy), head, font=font(SANS_B, 15), fill=INK)
        d.text((lx + 30, yy + 19), deck, font=font(SANS, 13),
               fill=DARKGREY)
        yy += 43

    # Bottom band: 4 more stories.
    d.line([M, 568, W - M, 568], fill=INK, width=2)
    rows = [
        ("SPORT  •  PREMIER LEAGUE", "HAALAND'S 100TH HOME GOAL",
         "CITY 2-0 LEEDS; ARSENAL HELD 1-1; MAN UTD LOSE AGAIN.",
         pic_sport, 308, 54),
        ("MARKETS  •  CRYPTO", "BITCOIN BELOW $60,000",
         "$59,308, A TWO-YEAR LOW; DOW +0.63%, 7TH STRAIGHT WIN.",
         pic_chips, 308, 54),
        ("TECH  •  AI", "GEMINI 4 LIVE FROM GOOGLE",
         "REAL-TIME AI, THREE TIMES FASTER; OPENAI SHIPS GPT-6.1 SOL.",
         pic_cyber, 308, 54),
        ("AFRICA  •  GAMBIA", "VOTES WITH MARBLES SATURDAY",
         "PRESIDENTIAL ELECTION USES MARBLES, NOT BALLOTS.",
         pic_marbles, 308, 54),
    ]
    ry = 576
    for kick, head, deck, pic, nw, nh in rows:
        thumb(d, pic, M, ry, 90, 56, nw, nh)
        d.rectangle([M, ry, M + 90, ry + 56], outline=INK, width=1)
        d.text((130, ry), kick, font=font(SANS_B, 13), fill=RED)
        d.text((130, ry + 17), head, font=font(SERIF_B, 20), fill=INK)
        d.text((130, ry + 40), deck, font=font(SANS, 13), fill=INK)
        ry += 66

    d.line([M, 848, W - M, 848], fill=INK, width=2)
    meanwhile_block(d, 856, MEANWHILE_BC, n_items=3)
    return img


# ---------------------------------------------------------------- variant C
def variant_c():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)

    # Hero: big Hormuz scene with headline over it.
    hx, hy, hw, hh = M, 166, W - 2 * M, 354
    pic_hero(d, hx, hy, hw, hh)
    d.rectangle([hx, hy, hx + hw, hy + hh], outline=INK, width=2)
    d.rectangle([hx + 12, hy + 12, hx + 212, hy + 40], fill=RED)
    d.text((hx + 22, hy + 17), "LEAD  •  IRAN WAR",
           font=font(SANS_B, 15), fill=WHITE)
    d.rectangle([hx, hy + hh - 96, hx + hw, hy + hh], fill=NAVY)
    d.text((hx + 16, hy + hh - 88), "MINE IN THE STRAIT",
           font=font(SERIF_B, 44), fill=WHITE)
    d.text((hx + 16, hy + hh - 38),
           "IRGC: TANKER HIT A SEA MINE LEAVING HORMUZ — AFIRE UNDER "
           "US AIR COVER  •  BRENT $92.11",
           font=font(SANS, 16), fill=WHITE)

    # Six story rows.
    d.line([M, 528, W - M, 528], fill=INK, width=2)
    rows = [
        ("UKRAINE  •  KYIV", "25 KILLED IN STRIKES",
         "KYIV MALL HIT, 4 DEAD; GERMAN EMBASSY DAMAGED; RUBIO: WAR "
         "COULD SPREAD.", pic_drones, 330, 186),
        ("USA  •  WASHINGTON", "EPSTEIN FILES ACT PASSES",
         "SENATE UNANIMOUS, DAY AFTER HOUSE 419-4; BILL GOES TO "
         "TRUMP.", pic_capitol, 330, 186),
        ("ISRAEL  •  JERUSALEM", "EISENKOT BACK ON TRACK",
         "BID TO UNSEAT NETANYAHU REVIVES; GAZA FORCE APPROVED.",
         pic_gaza, 308, 54),
        ("NEPAL  •  KATHMANDU", "FLOOD TOLL 5,366",
         "AUGUST TOLL NEARLY DOUBLES AS MISSING DECLARED DEAD.",
         pic_flood, 308, 54),
        ("SPORT  •  PREMIER LEAGUE", "HAALAND'S 100TH HOME GOAL",
         "CITY 2-0 LEEDS; ARSENAL HELD 1-1; MAN UTD LOSE AGAIN.",
         pic_sport, 308, 54),
        ("MARKETS  •  CRYPTO", "BITCOIN BELOW $60,000",
         "$59,308, A TWO-YEAR LOW; DOW +0.63%, 7TH STRAIGHT WIN.",
         pic_chips, 308, 54),
    ]
    ry = 536
    for kick, head, deck, pic, nw, nh in rows:
        thumb(d, pic, M, ry, 64, 40, nw, nh)
        d.rectangle([M, ry, M + 64, ry + 40], outline=INK, width=1)
        d.text((104, ry), kick, font=font(SANS_B, 12), fill=RED)
        d.text((104, ry + 14), head, font=font(SERIF_B, 18), fill=INK)
        d.text((104, ry + 35), deck, font=font(SANS, 12), fill=INK)
        ry += 52

    d.line([M, 848, W - M, 848], fill=INK, width=2)
    meanwhile_block(d, 856, MEANWHILE_BC, n_items=3)
    return img


VARIANTS = {"a": variant_a, "b": variant_b, "c": variant_c}


def main():
    variant = sys.argv[1] if len(sys.argv) > 1 else "a"
    if variant not in VARIANTS:
        print("unknown variant %r (a, b, c)" % variant, file=sys.stderr)
        return 2
    out = sys.argv[2] if len(sys.argv) > 2 else "entry.png"
    img = VARIANTS[variant]()
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    raise SystemExit(main())
