"""Draw the 6 December 2026 world-news poster as a 1024x1024 PNG.

Original layout coded for this entry: a dated masthead, four story
panels with simple vector-style icons, and a ticker strip carrying
the day's other headlines. Run once locally to produce entry.png;
the submitted program (main.py) only copies that file, so the
grader needs nothing beyond the standard library.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 22, 34)
PAPER = (244, 241, 234)
RED = (178, 34, 52)
TEAL = (13, 110, 110)
GOLD = (201, 138, 20)
NAVY = (30, 58, 95)
GREY = (90, 96, 110)
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, accent, kicker, headline, body):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=18, fill=WHITE, outline=(200, 196, 186), width=2)
    draw.rectangle([x0, y0, x1, y0 + 14], fill=accent)
    draw.text((x0 + 24, y0 + 30), kicker, font=font(BOLD, 25), fill=accent)
    y = y0 + 68
    for line in wrap(draw, headline, font(BOLD, 37), x1 - x0 - 48):
        draw.text((x0 + 24, y), line, font=font(BOLD, 37), fill=INK)
        y += 44
    y += 4
    for line in wrap(draw, body, font(REG, 24), x1 - x0 - 168):
        draw.text((x0 + 24, y), line, font=font(REG, 24), fill=(52, 58, 74))
        y += 30


def icon_mine(draw, cx, cy):
    draw.polygon([(cx - 52, cy + 38), (cx, cy - 42), (cx + 52, cy + 38)], fill=(120, 84, 50))
    draw.polygon([(cx - 16, cy - 8), (cx, cy - 42), (cx + 16, cy - 8)], fill=WHITE)
    draw.rectangle([cx - 10, cy + 8, cx + 10, cy + 38], fill=INK)


def icon_jet(draw, cx, cy):
    draw.polygon([(cx - 55, cy + 10), (cx + 20, cy - 22), (cx + 55, cy - 6), (cx + 8, cy + 6),
                  (cx + 30, cy + 30), (cx + 6, cy + 30), (cx - 8, cy + 14), (cx - 38, cy + 30)], fill=NAVY)
    draw.ellipse([cx - 60, cy + 26, cx + 60, cy + 44], fill=TEAL)


def icon_star(draw, cx, cy):
    pts = []
    import math
    for i in range(10):
        r = 46 if i % 2 == 0 else 19
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=RED)


def icon_stars(draw, cx, cy):
    for dx, dy, r in [(-38, -22, 7), (6, -34, 9), (40, -12, 6), (-14, 8, 8), (26, 26, 7), (-42, 28, 5)]:
        draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], fill=GOLD)
    draw.ellipse([cx - 16, cy + 6, cx + 18, cy + 40], outline=NAVY, width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 196], fill=INK)
    d.rectangle([0, 196, W, 208], fill=RED)
    d.text((48, 26), "SUNDAY 6 DECEMBER 2026", font=font(BOLD, 54), fill=WHITE)
    d.text((48, 100), "THE WORLD IN ONE DAY", font=font(BOLD, 40), fill=(255, 205, 90))
    d.text((48, 152), "What happened, where, and why it matters", font=font(REG, 26), fill=(200, 206, 220))

    pw, ph, gap = 452, 306, 24
    x_left, x_right = 48, 48 + pw + gap
    y_top, y_bot = 232, 232 + ph + gap
    panel(d, (x_left, y_top, x_left + pw, y_top + ph), RED, "PAKISTAN",
          "Mine attack kills eight",
          "Militants stormed the Reko Diq mine camp in Balochistan; eight workers died.")
    panel(d, (x_right, y_top, x_right + pw, y_top + ph), TEAL, "STRAIT OF HORMUZ",
          "F-16 down, tankers ablaze",
          "A US jet fell off Oman; pilot rescued by drone boat. Iran said five tankers burned.")
    panel(d, (x_left, y_bot, x_left + pw, y_bot + ph), NAVY, "UNITED STATES",
          "First execution since 1961",
          "The US military executed Nidal Hasan by firing squad at Fort Hood.")
    panel(d, (x_right, y_bot, x_right + pw, y_bot + ph), GOLD, "SCIENCE",
          "Gaia maps two billion stars",
          "ESA released half of Gaia's 11-year survey of the Milky Way.")

    icon_mine(d, x_left + pw - 70, y_top + ph - 58)
    icon_jet(d, x_right + pw - 70, y_top + ph - 58)
    icon_star(d, x_left + pw - 70, y_bot + ph - 58)
    icon_stars(d, x_right + pw - 70, y_bot + ph - 58)

    ty = y_bot + ph + 24
    d.rounded_rectangle([48, ty, W - 48, ty + 104], radius=14, fill=INK)
    d.text((72, ty + 14), "ALSO TODAY", font=font(BOLD, 24), fill=(255, 205, 90))
    ticker = ("China tunnel fire kills 26  -  Gaza: Israel says Hamas chief killed  -  "
              "Ukraine dam hit  -  Gambia votes for president  -  Bitcoin below $42,000")
    y = ty + 48
    for line in wrap(d, ticker, font(REG, 23), W - 144):
        d.text((72, y), line, font=font(REG, 23), fill=WHITE)
        y += 28

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
