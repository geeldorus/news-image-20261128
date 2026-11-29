#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news summary image (1024x1024 PNG).

One front page: a masthead with the date, a hero story, four panels and a
wide sixth story, plus an "also" strip. Every picture is drawn here with
PIL primitives — no photos, no AI generation, no outside files.

Run:  python3 draw.py   -> writes entry.png beside this file.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

PAPER = (244, 239, 228)      # warm newsprint
NAVY = (15, 34, 64)          # masthead
NAVY2 = (26, 52, 92)
GOLD = (226, 178, 66)
GOLD_D = (176, 128, 34)
INK = (22, 28, 36)
GREY = (101, 108, 116)
CARD = (255, 255, 255)
LINE = (214, 206, 190)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns lines that fit inside max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, lines, x, y, font, fill, leading):
    """Draw lines top to bottom; returns the y just below the last line."""
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def burst(d, cx, cy, r_out, r_in, points, fill):
    """Starburst polygon centred at (cx, cy)."""
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def puff(d, x, y, r, fill):
    """A smoke puff: three overlapping ellipses."""
    d.ellipse([x, y, x + 2 * r, y + int(1.5 * r)], fill=fill)
    d.ellipse([x + int(0.9 * r), y - int(0.5 * r), x + int(2.9 * r), y + r], fill=fill)
    d.ellipse([x + int(1.8 * r), y + int(0.2 * r), x + int(3.6 * r), y + int(1.6 * r)], fill=fill)


def band(d, x, y, w, h, top, bottom):
    """Vertical gradient band, drawn as thin horizontal strips."""
    steps = max(1, h // 4)
    for i in range(steps):
        t = i / max(1, steps - 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        y0 = y + i * 4
        d.rectangle([x, y0, x + w, min(y + h, y0 + 4)], fill=col)


# ---------------------------------------------------------------- scenes
# Each scene draws inside the box (x, y, w, h) with flat PIL shapes.

def scene_kunar(d, x, y, w, h):
    """Schoolhouse beside a blast: dusty sky, terracotta roof, burst, smoke."""
    band(d, x, y, w, h, (232, 196, 148), (206, 158, 104))
    d.ellipse([x + w - 78, y + 18, x + w - 38, y + 58], fill=(246, 226, 180))
    gy = y + h - 46
    d.rectangle([x, gy, x + w, y + h], fill=(146, 104, 66))
    d.rectangle([x, gy, x + w, gy + 5], fill=(120, 84, 52))
    # schoolhouse, left of centre
    sx, sy, sw, sh = x + 34, gy - 118, 168, 118
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(250, 244, 226))
    d.polygon([(sx - 12, sy), (sx + sw + 12, sy), (sx + sw // 2, sy - 52)],
              fill=(164, 74, 52))
    d.rectangle([sx + 70, sy + 62, sx + 98, sy + sh], fill=(96, 60, 40))
    for wx in (sx + 18, sx + 124):
        d.rectangle([wx, sy + 26, wx + 34, sy + 58], fill=(52, 84, 110))
        d.line([wx, sy + 26, wx + 34, sy + 58], fill=(250, 244, 226), width=3)
        d.line([wx + 34, sy + 26, wx, sy + 58], fill=(250, 244, 226), width=3)
    # blast, right of the schoolhouse
    bx, by = x + w - 108, gy - 96
    burst(d, bx, by, 74, 34, 10, (238, 122, 34))
    burst(d, bx, by, 52, 24, 10, (248, 196, 66))
    burst(d, bx, by, 30, 14, 10, (255, 240, 170))
    puff(d, bx - 96, by - 104, 26, (110, 104, 96))
    puff(d, bx - 40, by - 118, 22, (132, 126, 118))
    for dx, dy in ((-150, -30), (-120, -64), (-88, -18), (-170, -58)):
        d.ellipse([bx + dx, by + dy, bx + dx + 7, by + dy + 7], fill=(70, 60, 48))


def scene_myanmar(d, x, y, w, h):
    """Dusk over a village house, a flash above the roof."""
    band(d, x, y, w, h, (122, 62, 84), (198, 106, 74))
    d.ellipse([x + w - 64, y + 8, x + w - 30, y + 42], fill=(244, 190, 120))
    gy = y + h - 12
    d.rectangle([x, gy, x + w, y + h], fill=(58, 38, 46))
    hx, hy, hw, hh = x + 30, gy - 36, 140, 36
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=(46, 30, 40))
    d.polygon([(hx - 8, hy), (hx + hw + 8, hy), (hx + hw // 2, hy - 18)],
              fill=(30, 20, 28))
    for wx in (hx + 16, hx + 62, hx + 108):
        d.rectangle([wx, hy + 10, wx + 14, hy + 26], fill=(244, 190, 120))
    fx, fy = x + w - 84, hy - 4
    burst(d, fx, fy, 22, 10, 8, (250, 150, 50))
    burst(d, fx, fy, 12, 6, 8, (255, 226, 140))
    puff(d, fx - 52, fy - 14, 9, (96, 76, 84))


def scene_riyadh(d, x, y, w, h):
    """Night skyline, a missile arc and the interceptor's gold burst."""
    band(d, x, y, w, h, (10, 44, 54), (16, 74, 84))
    for sx, sy in ((x + 26, y + 12), (x + 90, y + 26), (x + 150, y + 8),
                   (x + 210, y + 22), (x + 268, y + 14), (x + 330, y + 26),
                   (x + 390, y + 10), (x + 440, y + 24)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    gy = y + h - 14
    for bx, bw, bh in ((x + 10, 64, 52), (x + 86, 46, 38), (x + 142, 78, 56),
                       (x + 232, 52, 44), (x + 296, 88, 50), (x + 396, 58, 36)):
        d.rectangle([bx, gy - bh, bx + bw, gy], fill=(8, 28, 36))
        for wy in range(gy - bh + 8, gy - 8, 16):
            for wx in range(bx + 8, bx + bw - 8, 16):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(240, 196, 90))
    # missile arc, lower left to upper right, kept inside the strip
    pts = []
    for i in range(21):
        t = i / 20
        pts.append((x + 30 + t * (w - 130), gy - 10 - (math.sin(t * math.pi) * 30 + t * 18)))
    d.line(pts, fill=(255, 255, 255), width=3)
    d.ellipse([pts[-1][0] - 5, pts[-1][1] - 5, pts[-1][0] + 5, pts[-1][1] + 5],
              fill=(255, 240, 180))
    burst(d, x + w - 78, y + 26, 26, 12, 8, (240, 184, 64))
    burst(d, x + w - 78, y + 26, 14, 7, 8, (255, 240, 170))


def scene_ukraine(d, x, y, w, h):
    """Night sky full of drones over a city under a pale shield dome."""
    band(d, x, y, w, h, (18, 32, 58), (38, 58, 92))
    d.ellipse([x + w - 70, y + 12, x + w - 36, y + 46], fill=(238, 232, 205))
    gy = y + h - 14
    for bx, bw, bh in ((x + 8, 56, 46), (x + 72, 40, 62), (x + 120, 66, 38),
                       (x + 194, 48, 56), (x + 250, 70, 44), (x + 328, 44, 66),
                       (x + 380, 62, 40), (x + 448, 40, 52)):
        d.rectangle([bx, gy - bh, bx + bw, gy], fill=(10, 18, 34))
    # shield dome, shallow so it stays inside the strip
    d.arc([x + 40, gy - 56, x + w - 40, gy + 56], start=180, end=360,
          fill=(170, 205, 235), width=4)
    # drones: small crosses with trails
    for dx, dy, ln in ((x + 60, y + 18, 26), (x + 150, y + 34, 30),
                       (x + 250, y + 16, 24), (x + 330, y + 40, 28),
                       (x + 410, y + 22, 26), (x + 110, y + 58, 22),
                       (x + 300, y + 62, 22)):
        d.line([dx - ln, dy, dx, dy], fill=(200, 215, 235), width=2)
        d.line([dx - 6, dy, dx + 6, dy], fill=(255, 255, 255), width=3)
        d.line([dx, dy - 6, dx, dy + 6], fill=(255, 255, 255), width=3)


def scene_taiwan(d, x, y, w, h):
    """A ballot box under a bright sky, a jet high above, green hills below."""
    band(d, x, y, w, h, (206, 232, 226), (168, 208, 196))
    d.ellipse([x + w - 66, y + 12, x + w - 30, y + 48], fill=(248, 220, 120))
    # jet silhouette
    jx, jy = x + w - 150, y + 26
    d.polygon([(jx, jy), (jx + 46, jy + 6), (jx, jy + 12)], fill=(60, 74, 88))
    d.polygon([(jx + 12, jy + 2), (jx + 26, jy - 10), (jx + 30, jy + 4)],
              fill=(60, 74, 88))
    gy = y + h - 18
    d.polygon([(x, gy), (x + w // 2, gy - 26), (x + w, gy), (x + w, y + h),
               (x, y + h)], fill=(96, 150, 96))
    # ballot box
    bx, by, bw, bh = x + w // 2 - 62, gy - 56, 124, 56
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255))
    d.rectangle([bx, by, bx + bw, by + 12], fill=(32, 84, 148))
    d.rectangle([bx + bw // 2 - 22, by + 4, bx + bw // 2 + 22, by + 8],
                fill=(15, 34, 64))
    d.polygon([(bx + bw // 2 - 16, by - 20), (bx + bw // 2 + 18, by - 24),
               (bx + bw // 2 + 22, by - 4), (bx + bw // 2 - 12, by)],
              fill=(240, 244, 250))
    d.rectangle([bx + 8, by + 22, bx + bw - 8, by + 46], fill=(214, 38, 38))
    d.text((bx + bw // 2, by + 26), "VOTE", font=fnt(SANS_B, 15),
           fill=(255, 255, 255), anchor="ma")


def scene_kenya(d, x, y, w, h):
    """A small courthouse: pediment, three columns, steps."""
    band(d, x, y, w, h, (238, 220, 178), (214, 186, 130))
    cx = x + w // 2
    gy = y + h - 12
    d.polygon([(cx - 52, y + 16), (cx + 52, y + 16), (cx, y + 40)],
              fill=(120, 84, 54))
    d.ellipse([cx - 9, y + 22, cx + 9, y + 40], fill=(226, 178, 66))
    for i, ox in enumerate((-38, 0, 38)):
        d.rectangle([cx + ox - 7, y + 42, cx + ox + 7, gy - 14], fill=(250, 244, 226))
        d.rectangle([cx + ox - 10, y + 42, cx + ox + 10, y + 48], fill=(250, 244, 226))
    d.rectangle([x + 8, gy - 14, x + w - 8, gy - 8], fill=(250, 244, 226))
    d.rectangle([x + 4, gy - 8, x + w - 4, gy - 2], fill=(226, 214, 190))


# ---------------------------------------------------------------- layout

def story_panel(d, x, y, w, h, scene, accent, kicker, headline, caption):
    """A white card: scene strip on top, kicker, headline, caption."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD,
                        outline=LINE, width=2)
    d.rounded_rectangle([x, y, x + w, y + 88], radius=10, fill=accent)
    d.rectangle([x, y + 78, x + w, y + 88], fill=accent)
    scene(d, x + 4, y + 4, w - 8, 80)
    tx = x + 18
    ty = y + 98
    d.text((tx, ty), kicker, font=fnt(SANS_B, 15), fill=GOLD_D)
    ty += 22
    hl = fnt(SANS_B, 24)
    lines = wrap(d, headline, hl, w - 36)
    ty = block(d, lines[:2], tx, ty, hl, INK, 28)
    ty += 4
    cf = fnt(SANS, 17)
    clines = wrap(d, caption, cf, w - 36)
    block(d, clines[:2], tx, ty, cf, (58, 64, 72), 21)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16  # outer margin

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.rectangle([0, 96, W, 100], fill=GOLD)
    d.text((M + 8, 14), "THE WORLD · ONE DAY",
           font=fnt(SANS_B, 15), fill=GOLD)
    d.text((M + 8, 34), "THE WORLD IN ONE DAY",
           font=fnt(SERIF_B, 40), fill=(255, 255, 255))
    d.text((W - M - 8, 16), "SATURDAY", font=fnt(SANS_B, 17),
           fill=GOLD, anchor="ra")
    d.text((W - M - 8, 40), "28 NOVEMBER 2026", font=fnt(SANS_B, 26),
           fill=(255, 255, 255), anchor="ra")

    # ---- hero: Kunar ---------------------------------------------------
    hx, hy, hw, hh = M, 108, W - 2 * M, 276
    d.rounded_rectangle([hx, hy, hx + hw, hy + hh], radius=12, fill=CARD,
                        outline=LINE, width=2)
    scene_kunar(d, hx + 4, hy + 4, 400, hh - 8)
    tx = hx + 428
    ty = hy + 26
    d.text((tx, ty), "AFGHANISTAN · DISASTER", font=fnt(SANS_B, 17), fill=GOLD_D)
    ty += 30
    hl = fnt(SANS_B, 38)
    ty = block(d, wrap(d, "Blast beside a school kills 10 pupils", hl, hw - 452),
               tx, ty, hl, INK, 44)
    ty += 8
    cf = fnt(SANS, 21)
    block(d, wrap(d, "An explosion at a depot next to a school in Asadabad, "
                  "Kunar, wounds 110 — most of them children.",
                  cf, hw - 452), tx, ty, cf, (58, 64, 72), 27)
    d.text((tx, hy + hh - 34), "LEAD STORY", font=fnt(SANS_B, 14), fill=GREY)

    # ---- four panels ---------------------------------------------------
    pw = (W - 2 * M - 12) // 2
    ph = 226
    y1 = 396
    y2 = 634
    story_panel(d, M, y1, pw, ph, scene_myanmar, (122, 62, 84),
                "MYANMAR · CONFLICT",
                "Airstrikes kill dozens; wedding venue hit",
                "The military's jets hit towns in Shan State; witnesses say "
                "about 20 died at a wedding.")
    story_panel(d, M + pw + 12, y1, pw, ph, scene_riyadh, (10, 44, 54),
                "SAUDI ARABIA · CONFLICT",
                "Houthi missile aimed at Riyadh shot down",
                "Saudi defences intercept a cruise missile over the capital, "
                "the third weapon type fired in 72 hours.")
    story_panel(d, M, y2, pw, ph, scene_ukraine, (18, 32, 58),
                "UKRAINE · WAR",
                "Record drone night over Russia",
                "Moscow says it downed 1,246 drones overnight; Kyiv offers "
                "a Black Sea ceasefire.")
    story_panel(d, M + pw + 12, y2, pw, ph, scene_taiwan, (32, 84, 148),
                "TAIWAN · ELECTION",
                "Taiwan votes as China circles the island",
                "Local elections and a nuclear referendum, as 33 Chinese "
                "warplanes and eight warships circle.")

    # ---- sixth story: Kenya, wide --------------------------------------
    kx, ky, kw, kh = M, 872, W - 2 * M, 96
    d.rounded_rectangle([kx, ky, kx + kw, ky + kh], radius=10, fill=CARD,
                        outline=LINE, width=2)
    scene_kenya(d, kx + 4, ky + 4, 128, kh - 8)
    tx = kx + 152
    d.text((tx, ky + 14), "KENYA · JUSTICE", font=fnt(SANS_B, 15), fill=GOLD_D)
    d.text((tx, ky + 36), "Doomsday cult leader guilty of 123 deaths",
           font=fnt(SANS_B, 24), fill=INK)
    d.text((tx, ky + 66),
           "A Mombasa court convicts Paul Mackenzie over the Shakahola "
           "fast-to-death cult.",
           font=fnt(SANS, 17), fill=(58, 64, 72))

    # ---- bottom strip --------------------------------------------------
    sy = 980
    d.text((M, sy), "ALSO — Victoria landslide ends 12 years of Labor · "
           "Germany passes a €556bn budget · Spain votes on Sunday",
           font=fnt(SANS, 15), fill=GREY)
    d.text((W - M, sy + 22), "Drawn with code — no photos, no AI generation",
           font=fnt(SANS, 14), fill=GREY, anchor="ra")

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
