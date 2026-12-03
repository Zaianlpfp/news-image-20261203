#!/usr/bin/env python3
"""Draw the news-image-20261203 entry: a one-page newspaper front page summing up
Thursday 3 December 2026. Flat PIL vector art + clean type. Run: python3 compose.py
Writes entry.png (1024x1024) next to this file.

Each illustration is drawn on its own tile and pasted, so nothing can overflow its
box and cover neighbouring text."""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (17, 17, 17)
RED = (179, 38, 30)
NAVY = (20, 33, 61)
GREY = (90, 90, 90)
MARGIN = 40

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"
SANS_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)


def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_tracked(d, cx, y, text, fnt, fill, tracking=6):
    widths = [d.textlength(c, font=fnt) for c in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=fnt, fill=fill)
        x += w + tracking


def tile(draw_fn, w, h):
    """Draw one illustration on its own tile; overflow is clipped by the paste."""
    t = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(t)
    draw_fn(d, w, h)
    d.rectangle([0, 0, w - 1, h - 1], outline=INK, width=2)
    return t


def draw_kyiv(d, w, h):
    d.rectangle([0, 0, w, h], fill=NAVY)
    rnd = random.Random(7)
    for _ in range(26):
        sx, sy = rnd.randint(4, w - 4), rnd.randint(4, h // 2)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(230, 230, 220))
    for dx, dy in [(60, 30), (300, 52), (190, 18)]:
        d.line([dx - 12, dy, dx + 12, dy], fill=(10, 10, 14), width=3)
        d.line([dx, dy - 5, dx, dy + 5], fill=(10, 10, 14), width=3)
    base = h
    builds = [(8, 70, 120), (92, 80, 90), (186, 66, 140), (266, 84, 100), (352, 66, 128)]
    for bx, bw, bh in builds:
        d.rectangle([bx, base - bh, bx + bw, base], fill=(8, 10, 18))
        for wy in range(base - bh + 10, base - 8, 16):
            for wx in range(bx + 8, bx + bw - 8, 16):
                if rnd.random() < 0.45:
                    d.rectangle([wx, wy, wx + 6, wy + 8], fill=(255, 196, 90))
    fx = 226
    d.ellipse([fx - 48, base - 62, fx + 48, base + 6], fill=(255, 122, 26))
    d.polygon([(fx - 26, base), (fx - 10, base - 52), (fx + 4, base - 20),
               (fx + 18, base - 46), (fx + 30, base)], fill=(255, 196, 60))
    for sx, sy, r in [(fx - 8, base - 96, 26), (fx + 6, base - 128, 32),
                      (fx - 16, base - 158, 24), (fx + 2, base - 182, 18)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 120))


def draw_dunes(d, w, h):
    d.rectangle([0, 0, w, h], fill=(233, 214, 170))
    d.ellipse([w - 62, 12, w - 14, 60], fill=(232, 148, 60))
    d.polygon([(0, h), (0, 96), (90, 70), (180, 104), (w, 78), (w, h)], fill=(214, 178, 120))
    d.polygon([(0, h), (0, 128), (110, 108), (w, 132), (w, h)], fill=(190, 148, 88))
    px = 46
    d.line([px, 58, px, h - 14], fill=(60, 48, 36), width=4)
    d.polygon([(px, 58), (px + 62, 66), (px + 48, 78), (px + 62, 88), (px, 94)], fill=RED)


def draw_aid(d, w, h):
    d.rectangle([0, 0, w, h], fill=(214, 232, 240))
    cx, cy = w // 2, 22
    d.polygon([(cx - 52, cy), (cx + 52, cy - 4), (cx + 66, cy + 2), (cx + 20, cy + 8),
               (cx - 20, cy + 10), (cx - 58, cy + 8)], fill=(40, 60, 80))
    d.polygon([(cx - 6, cy - 16), (cx + 10, cy - 14), (cx + 8, cy + 2), (cx - 10, cy + 2)],
              fill=(40, 60, 80))
    for bx, by, s in [(16, h - 62, 52), (76, h - 62, 52), (46, h - 116, 52)]:
        d.rectangle([bx, by, bx + s, by + s], fill=(176, 128, 74))
        d.rectangle([bx, by, bx + s, by + s], outline=(90, 60, 30), width=2)
        d.line([bx, by + s // 2, bx + s, by + s // 2], fill=(90, 60, 30), width=2)
        d.line([bx + s // 2, by, bx + s // 2, by + s], fill=(90, 60, 30), width=2)
    f = font(SANS_B, 24)
    d.text((46 + 26, h - 116 + 26), "AID", font=f, fill=(255, 255, 255), anchor="mm")


def draw_chip(d, w, h):
    d.rectangle([0, 0, w, h], fill=(16, 42, 54))
    cx, cy = w // 2, h // 2
    for gx in range(12, w - 8, 22):
        d.line([gx, 8, gx, 26], fill=(90, 200, 180), width=2)
        d.line([gx, h - 26, gx, h - 8], fill=(90, 200, 180), width=2)
    for gy in range(12, h - 8, 22):
        d.line([8, gy, 26, gy], fill=(90, 200, 180), width=2)
        d.line([w - 26, gy, w - 8, gy], fill=(90, 200, 180), width=2)
    d.rectangle([cx - 42, cy - 42, cx + 42, cy + 42], fill=(30, 90, 96))
    d.rectangle([cx - 42, cy - 42, cx + 42, cy + 42], outline=(140, 230, 210), width=2)
    d.rectangle([cx - 18, cy - 18, cx + 18, cy + 18], fill=(140, 230, 210))


def draw_satellite(d, w, h):
    d.rectangle([0, 0, w, h], fill=NAVY)
    rnd = random.Random(11)
    for _ in range(22):
        sx, sy = rnd.randint(4, w - 4), rnd.randint(4, h - 40)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(230, 230, 220))
    # Earth as a chord fully inside the tile
    d.chord([-30, h - 62, w + 30, h + 58], 0, 180, fill=(46, 110, 180))
    d.arc([-30, h - 62, w + 30, h + 58], 180, 360, fill=(140, 200, 240), width=3)
    cx, cy = w // 2, 62
    d.rectangle([cx - 52, cy - 8, cx - 16, cy + 8], fill=(70, 120, 190))
    d.rectangle([cx + 16, cy - 8, cx + 52, cy + 8], fill=(70, 120, 190))
    for gx in range(cx - 52, cx - 14, 12):
        d.line([gx, cy - 8, gx, cy + 8], fill=(140, 190, 230), width=1)
    for gx in range(cx + 18, cx + 52, 12):
        d.line([gx, cy - 8, gx, cy + 8], fill=(140, 190, 230), width=1)
    d.rectangle([cx - 16, cy - 14, cx + 16, cy + 14], fill=(200, 200, 200))
    d.rectangle([cx - 16, cy - 14, cx + 16, cy + 14], outline=INK, width=2)
    d.line([cx + 10, cy - 14, cx + 26, cy - 30], fill=(200, 200, 200), width=3)
    d.ellipse([cx + 22, cy - 34, cx + 30, cy - 26], fill=(255, 196, 60))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    xL, xR = MARGIN, W - MARGIN

    # masthead
    f_kicker = font(SERIF, 30)
    draw_tracked(d, W // 2, 30, "THE WORLD IN ONE DAY", f_kicker, INK, tracking=8)
    f_date = font(SERIF_B, 104)
    d.text((W // 2, 66), "3 DECEMBER 2026", font=f_date, fill=INK, anchor="ma")
    f_day = font(SERIF, 34)
    d.text((W // 2, 178), "T H U R S D A Y", font=f_day, fill=RED, anchor="ma")
    d.rectangle([xL, 224, xR, 230], fill=RED)
    d.rectangle([xL, 234, xR, 236], fill=INK)

    # lead story: Kyiv
    ly0, ly1 = 258, 522
    img.paste(tile(draw_kyiv, 430, ly1 - ly0 - 16), (xL, ly0 + 8))
    tx = xL + 430 + 26
    tw = xR - tx
    d.text((tx, ly0 + 12), "UKRAINE  •  LEAD STORY", font=font(SANS_B, 26), fill=RED)
    f_head = font(SANS_B, 62)
    y = ly0 + 48
    for line in wrap(d, "KYIV UNDER ATTACK", f_head, tw):
        d.text((tx, y), line, font=f_head, fill=INK)
        y += 66
    f_sub = font(SANS_REG, 29)
    y += 8
    for line in wrap(d, "Russian strikes kill 25 across Ukraine; German embassy damaged",
                     f_sub, tw):
        d.text((tx, y), line, font=f_sub, fill=INK)
        y += 36
    d.line([xL, 548, xR, 548], fill=INK, width=2)

    # 2x2 grid
    stories = [
        (draw_dunes, "UAE QUITS SUDAN PEACE GROUP",
         "Quartet effort to end Sudan's war falters"),
        (draw_aid, "TRUMP CLEARS SYRIA AID",
         "US military assistance approved"),
        (draw_chip, "NVIDIA ON THE HILL",
         "Huang grilled as AI chips reach China"),
        (draw_satellite, "GERMANY'S SPACE SHIELD",
         "Berlin plans €6.7bn defence package"),
    ]
    gy0, gh, gap = 574, 168, 24
    cw = (xR - xL - gap) // 2
    for i, (draw_fn, head, sub) in enumerate(stories):
        gx = xL + (i % 2) * (cw + gap)
        gy = gy0 + (i // 2) * (gh + gap)
        img.paste(tile(draw_fn, 150, 150), (gx, gy))
        tx = gx + 164
        tw = gx + cw - tx
        f_h = font(SANS_B, 32)
        y = gy + 4
        for line in wrap(d, head, f_h, tw):
            d.text((tx, y), line, font=f_h, fill=INK)
            y += 36
        f_s = font(SANS_REG, 25)
        y += 4
        for line in wrap(d, sub, f_s, tw):
            d.text((tx, y), line, font=f_s, fill=GREY)
            y += 30
        if i % 2 == 0:
            d.line([gx + cw + gap // 2, gy, gx + cw + gap // 2, gy + 150],
                   fill=(200, 195, 185), width=1)
    d.line([xL, gy0 + 2 * gh + gap, xR, gy0 + 2 * gh + gap], fill=INK, width=2)

    # footer
    f_f = font(SANS, 24)
    d.text((W // 2, 962), "WORLD NEWS  •  EVENTS REPORTED ON THURSDAY 3 DECEMBER 2026",
           font=f_f, fill=GREY, anchor="ma")
    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
