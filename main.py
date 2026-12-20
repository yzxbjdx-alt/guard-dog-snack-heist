#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

Draws one wordless comedic scene with PIL primitives: a big, dopey,
overly friendly guard dog enthusiastically tipping a cookie jar toward
a tiny masked raccoon who is stuffing snacks into a sack on the kitchen
counter. No text or lettering anywhere -- the joke is the picture.
Writes /output/entry.png.
"""
import math
import os

from PIL import Image, ImageDraw

W, H = 1200, 900

# Palette: warm kitchen at night.
WALL = (247, 222, 181)
WALL_SHADE = (238, 205, 155)
FLOOR = (176, 116, 72)
FLOOR_LINE = (150, 94, 56)
CABINET = (146, 96, 58)
CABINET_DARK = (118, 74, 42)
COUNTER = (250, 244, 230)
COUNTER_EDGE = (214, 196, 168)
NIGHT = (28, 42, 84)
MOON = (252, 240, 190)
DOG_TAN = (222, 156, 84)
DOG_CREAM = (255, 243, 222)
DOG_BROWN = (140, 84, 44)
NOSE = (52, 38, 34)
TONGUE = (240, 116, 128)
CAP = (38, 54, 104)
CAP_DARK = (26, 38, 76)
GOLD = (244, 190, 64)
RACCOON = (140, 146, 156)
RACCOON_DARK = (84, 90, 102)
RACCOON_LIGHT = (226, 229, 234)
COOKIE = (206, 150, 84)
CHOC = (96, 58, 36)
CHEESE = (250, 196, 64)
CHEESE_DARK = (232, 166, 40)
SACK = (190, 152, 104)
SACK_DARK = (158, 122, 78)
GLASS = (205, 232, 240)
OUTLINE = (74, 48, 32)


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def circle(d, cx, cy, r, fill, outline=None, width=1):
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), fill, outline, width)


def rrect(d, box, radius, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def cookie(d, cx, cy, r):
    circle(d, cx, cy, r, COOKIE, OUTLINE, 3)
    for dx, dy in ((-0.4, -0.3), (0.35, -0.45), (0.05, 0.1), (-0.45, 0.4), (0.45, 0.4)):
        circle(d, cx + dx * r, cy + dy * r, max(3, r * 0.16), CHOC)


def cheese_wedge(d, x, y, s):
    d.polygon([(x, y), (x + s, y - s * 0.45), (x + s, y)], fill=CHEESE, outline=OUTLINE)
    d.line([(x, y), (x + s, y - s * 0.45), (x + s, y), (x, y)], fill=OUTLINE, width=3)
    for dx, dy, r in ((0.3, -0.12, 0.09), (0.62, -0.2, 0.12), (0.82, -0.08, 0.07)):
        circle(d, x + dx * s, y + dy * s, r * s, CHEESE_DARK)


def draw_kitchen(d):
    # Wall and floor.
    d.rectangle((0, 0, W, 690), fill=WALL)
    d.rectangle((0, 690, W, H), fill=FLOOR)
    for x in range(-200, W, 170):
        d.line([(x, H), (x + 260, 690)], fill=FLOOR_LINE, width=4)
    d.rectangle((0, 682, W, 692), fill=WALL_SHADE)

    # Hanging cabinets, top left.
    for i in range(3):
        x = 40 + i * 185
        rrect(d, (x, 40, x + 165, 240), 10, CABINET, CABINET_DARK, 4)
        rrect(d, (x + 18, 58, x + 147, 222), 8, None, CABINET_DARK, 3)
        circle(d, x + 138, 140, 7, GOLD, OUTLINE, 2)
    # Open shelf with jars (plain shapes, no labels).
    d.rectangle((610, 226, 830, 242), fill=CABINET_DARK)
    for jx, jr in ((645, 26), (715, 32), (785, 24)):
        rrect(d, (jx - jr, 226 - jr * 2, jx + jr, 226), 8, GLASS, OUTLINE, 3)
        d.rectangle((jx - jr, 226 - jr * 2 - 12, jx + jr, 226 - jr * 2), fill=CABINET)
        cookie(d, jx - 6, 226 - jr, jr * 0.55)
        cookie(d, jx + 12, 226 - jr * 0.55, jr * 0.45)

    # Window with moon, top right: it is clearly snack-o'clock at night.
    rrect(d, (880, 36, 1150, 330), 14, NIGHT, CABINET_DARK, 10)
    d.line([(1015, 36), (1015, 330)], fill=CABINET_DARK, width=10)
    d.line([(880, 183), (1150, 183)], fill=CABINET_DARK, width=10)
    circle(d, 1085, 105, 42, MOON)
    circle(d, 1070, 92, 9, (236, 218, 160))
    circle(d, 1100, 122, 7, (236, 218, 160))
    for sx, sy in ((925, 80), (965, 140), (930, 250), (1090, 255), (975, 290), (1125, 200)):
        d.line([(sx - 8, sy), (sx + 8, sy)], fill=MOON, width=3)
        d.line([(sx, sy - 8), (sx, sy + 8)], fill=MOON, width=3)
    # Rooftop silhouette outside.
    d.polygon([(880, 330), (960, 272), (1040, 330)], fill=(18, 28, 58))
    d.polygon([(1010, 330), (1085, 282), (1150, 330)], fill=(18, 28, 58))

    # Counter the heist happens on, cabinets below.
    d.rectangle((430, 560, W, 596), fill=COUNTER)
    d.rectangle((430, 596, W, 612), fill=COUNTER_EDGE)
    d.rectangle((452, 612, W, 830), fill=CABINET)
    for i in range(3):
        x = 480 + i * 245
        rrect(d, (x, 640, x + 205, 800), 10, None, CABINET_DARK, 4)
        rrect(d, (x + 62, 656, x + 143, 672), 7, GOLD, OUTLINE, 2)


def draw_dog(d):
    # Wagging tail with motion arcs: this guard is thrilled, not alarmed.
    for r in (86, 112, 138):
        d.arc((58, 470 - r, 58 + 2 * r, 470 + r), start=200, end=320,
              fill=DOG_BROWN, width=7)
    d.polygon([(210, 640), (96, 520), (150, 486), (262, 596)], fill=DOG_TAN, outline=OUTLINE)
    ellipse(d, (96, 486, 176, 556), DOG_CREAM, OUTLINE, 3)

    # Big body standing on hind legs, leaning helpfully toward the counter.
    ellipse(d, (170, 430, 520, 830), DOG_TAN, OUTLINE, 5)
    ellipse(d, (255, 520, 470, 815), DOG_CREAM)
    # Hind paws.
    ellipse(d, (205, 812, 340, 868), DOG_CREAM, OUTLINE, 4)
    ellipse(d, (395, 812, 530, 868), DOG_CREAM, OUTLINE, 4)
    for px in (258, 292, 448, 482):
        d.line([(px, 830), (px, 856)], fill=OUTLINE, width=4)

    # Head: round, dopey, delighted.
    circle(d, 400, 330, 150, DOG_TAN, OUTLINE, 5)
    # Floppy ears.
    ellipse(d, (238, 240, 330, 470), DOG_BROWN, OUTLINE, 4)
    ellipse(d, (472, 232, 562, 452), DOG_BROWN, OUTLINE, 4)
    # Cream muzzle.
    ellipse(d, (345, 345, 565, 478), DOG_CREAM, OUTLINE, 4)
    ellipse(d, (478, 352, 566, 408), NOSE)
    circle(d, 505, 368, 10, (255, 255, 255))
    # Huge open grin with tongue lolling out.
    d.pieslice((380, 372, 540, 512), start=8, end=172, fill=(120, 52, 48), outline=OUTLINE, width=4)
    ellipse(d, (432, 448, 502, 548), TONGUE, OUTLINE, 4)
    d.line([(467, 470), (467, 528)], fill=(205, 84, 98), width=5)
    # Two goofy front teeth hanging over the grin.
    for tx in (404, 434):
        d.polygon([(tx, 408), (tx + 26, 408), (tx + 20, 442), (tx + 6, 442)],
                  fill=(255, 255, 255), outline=OUTLINE)
    # Eyes looking sideways at his new best friend the raccoon.
    for ex in (372, 462):
        circle(d, ex, 302, 27, (255, 255, 255), OUTLINE, 4)
        circle(d, ex + 11, 306, 12, NOSE)
        circle(d, ex + 15, 301, 4, (255, 255, 255))
    # Raised happy brows.
    d.arc((338, 238, 408, 292), start=195, end=330, fill=OUTLINE, width=8)
    d.arc((428, 232, 500, 288), start=200, end=335, fill=OUTLINE, width=8)
    # Rosy cheeks.
    ellipse(d, (292, 368, 352, 408), (248, 178, 150))
    ellipse(d, (520, 330, 566, 364), (248, 178, 150))

    # Guard cap, tilted, with a gold badge: authority, misapplied.
    d.pieslice((268, 118, 540, 330), start=180, end=360, fill=CAP, outline=OUTLINE, width=5)
    d.polygon([(486, 232), (622, 262), (612, 296), (478, 272)], fill=CAP_DARK, outline=OUTLINE)
    d.rectangle((268, 218, 540, 248), fill=CAP_DARK)
    circle(d, 404, 178, 30, GOLD, OUTLINE, 4)
    star = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = 19 if i % 2 == 0 else 8
        star.append((404 + rad * math.cos(ang), 178 + rad * math.sin(ang)))
    d.polygon(star, fill=(255, 226, 130), outline=OUTLINE)

    # Front leg stretched out, offering the jar like a proud waiter.
    d.line([(470, 560), (648, 500)], fill=DOG_TAN, width=64)
    d.line([(470, 560), (648, 500)], fill=OUTLINE, width=4)
    ellipse(d, (612, 462, 700, 538), DOG_CREAM, OUTLINE, 4)
    # Other paw raised in a cheerful wave.
    d.line([(300, 540), (196, 430)], fill=DOG_TAN, width=58)
    ellipse(d, (152, 382, 240, 462), DOG_CREAM, OUTLINE, 4)
    for px in (178, 204):
        d.line([(px, 398), (px, 428)], fill=OUTLINE, width=4)


def draw_jar(d):
    # Cookie jar tipped toward the raccoon, lid flipped open, cookies spilling.
    jar = [(640, 430), (790, 392), (838, 540), (688, 578)]
    d.polygon(jar, fill=GLASS, outline=OUTLINE)
    d.line(jar + [jar[0]], fill=OUTLINE, width=5)
    # Thick glass rim along the tipped mouth, plus a shine streak.
    d.line([(640, 430), (790, 392)], fill=(140, 190, 205), width=16)
    d.line([(640, 430), (790, 392)], fill=OUTLINE, width=4)
    d.line([(668, 462), (700, 548)], fill=(255, 255, 255), width=10)
    cookie(d, 712, 500, 34)
    cookie(d, 772, 472, 30)
    cookie(d, 742, 540, 28)
    # Open lid hanging off the rim.
    ellipse(d, (782, 330, 902, 392), CABINET, OUTLINE, 4)
    circle(d, 842, 344, 13, GOLD, OUTLINE, 3)
    # Spilling cookies mid-air toward the sack.
    cookie(d, 862, 470, 26)
    cookie(d, 902, 522, 22)


def draw_raccoon(d):
    # Striped tail curling up behind him.
    for i, (tx, ty, tr) in enumerate(((1096, 520, 44), (1128, 462, 40), (1132, 400, 34))):
        circle(d, tx, ty, tr, RACCOON if i % 2 == 0 else RACCOON_DARK, OUTLINE, 4)
    # Body sitting on the counter.
    ellipse(d, (930, 428, 1108, 566), RACCOON, OUTLINE, 5)
    ellipse(d, (972, 472, 1066, 562), RACCOON_LIGHT)
    ellipse(d, (946, 538, 1022, 572), RACCOON_DARK, OUTLINE, 3)
    ellipse(d, (1030, 538, 1106, 572), RACCOON_DARK, OUTLINE, 3)
    # Head with pointy ears.
    d.polygon([(952, 356), (972, 292), (1010, 340)], fill=RACCOON, outline=OUTLINE)
    d.polygon([(1048, 340), (1086, 292), (1104, 358)], fill=RACCOON, outline=OUTLINE)
    d.polygon([(966, 344), (976, 312), (996, 338)], fill=(248, 196, 200))
    d.polygon([(1062, 338), (1082, 312), (1090, 346)], fill=(248, 196, 200))
    circle(d, 1028, 402, 82, RACCOON, OUTLINE, 5)
    ellipse(d, (972, 414, 1084, 484), RACCOON_LIGHT)
    # Burglar mask band across the eyes.
    d.polygon([(948, 372), (1108, 372), (1096, 428), (960, 428)],
              fill=(40, 42, 52), outline=OUTLINE)
    for ex in (998, 1058):
        circle(d, ex, 400, 17, (255, 255, 255))
        circle(d, ex - 6, 402, 8, NOSE)  # glancing back at the dog
        circle(d, ex - 3, 398, 3, (255, 255, 255))
    ellipse(d, (1012, 432, 1046, 456), NOSE)
    # Smug little grin.
    d.arc((994, 438, 1064, 492), start=15, end=150, fill=OUTLINE, width=6)
    ellipse(d, (950, 436, 992, 464), (248, 178, 150))
    # Arm reaching for the spilling cookies.
    d.line([(962, 486), (896, 512)], fill=RACCOON, width=34)
    circle(d, 888, 514, 22, RACCOON_DARK, OUTLINE, 3)


def draw_loot(d):
    # The sack, already bulging with stolen snacks.
    d.polygon([(800, 566), (826, 500), (838, 470), (956, 470), (972, 504), (998, 566)],
              fill=SACK, outline=OUTLINE)
    d.line([(800, 566), (826, 500), (838, 470), (956, 470), (972, 504),
            (998, 566), (800, 566)], fill=OUTLINE, width=5)
    ellipse(d, (822, 512, 976, 570), SACK)
    # Stitched patch and a tied rope: a proper burglar's loot bag.
    rrect(d, (862, 508, 928, 556), 6, (214, 182, 132), SACK_DARK, 3)
    for sx in range(868, 926, 12):
        d.line([(sx, 512), (sx + 6, 518)], fill=SACK_DARK, width=3)
        d.line([(sx, 550), (sx + 6, 544)], fill=SACK_DARK, width=3)
    d.rectangle((830, 452, 964, 482), fill=SACK_DARK, outline=OUTLINE, width=4)
    d.line([(838, 467), (956, 467)], fill=(120, 84, 48), width=5)
    cookie(d, 862, 446, 30)
    cookie(d, 922, 440, 26)
    cheese_wedge(d, 886, 462, 74)
    # A sausage poking out for good measure.
    d.line([(846, 462), (812, 404)], fill=(196, 84, 72), width=26)
    circle(d, 810, 402, 14, (214, 104, 92), OUTLINE, 3)
    # Scattered evidence on the counter.
    cookie(d, 1010, 584, 20)
    cheese_wedge(d, 1076, 592, 84)
    for cx, cy in ((768, 584), (806, 590), (1052, 596)):
        circle(d, cx, cy, 5, COOKIE, OUTLINE, 2)


def heart(d, cx, cy, s, fill):
    circle(d, cx - s * 0.45, cy - s * 0.25, s * 0.5, fill)
    circle(d, cx + s * 0.45, cy - s * 0.25, s * 0.5, fill)
    d.polygon([(cx - s * 0.9, cy), (cx + s * 0.9, cy), (cx, cy + s * 1.1)], fill=fill)


def draw_extras(d):
    # Braided rug under the dog.
    ellipse(d, (110, 822, 640, 892), (196, 92, 76), OUTLINE, 4)
    ellipse(d, (160, 834, 590, 882), (232, 170, 96))
    ellipse(d, (220, 844, 530, 874), (150, 170, 150))
    # His own untouched dinner bowl: guarding is not on tonight's menu.
    d.polygon([(56, 812), (196, 812), (172, 862), (80, 862)],
              fill=(96, 140, 180), outline=OUTLINE)
    d.line([(56, 812), (196, 812), (172, 862), (80, 862), (56, 812)],
           fill=OUTLINE, width=4)
    ellipse(d, (56, 796, 196, 826), (130, 176, 214), OUTLINE, 4)
    for bx, by in ((96, 808), (128, 802), (158, 810)):
        circle(d, bx, by, 10, CHOC)
    # Hearts and sparkles drifting between the new best friends.
    heart(d, 640, 300, 22, (240, 116, 128))
    heart(d, 712, 246, 16, (248, 150, 160))
    heart(d, 588, 228, 14, (248, 150, 160))
    for sx, sy, s in ((668, 356, 14), (764, 318, 11), (540, 300, 10)):
        d.polygon([(sx, sy - s), (sx + s * 0.3, sy - s * 0.3), (sx + s, sy),
                   (sx + s * 0.3, sy + s * 0.3), (sx, sy + s),
                   (sx - s * 0.3, sy + s * 0.3), (sx - s, sy),
                   (sx - s * 0.3, sy - s * 0.3)], fill=GOLD, outline=OUTLINE)


def validate(path):
    """Reopen the written PNG and assert it is a whole, usable image.

    Wordless by construction: every mark above is a shape primitive and
    no font or text call exists in this program.
    """
    with Image.open(path) as img:
        img.verify()
    with Image.open(path) as img:
        assert img.format == "PNG", img.format
        assert img.size == (W, H), img.size
        assert img.mode in ("RGB", "RGBA"), img.mode
        colors = img.convert("RGB").getcolors(maxcolors=100000)
        assert colors is not None and len(colors) > 20, "scene looks blank"
    assert os.path.getsize(path) > 10000, "file suspiciously small"
    print("validated", path, (W, H))


def main():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)
    draw_kitchen(d)
    draw_extras(d)
    draw_dog(d)
    draw_jar(d)
    draw_raccoon(d)
    draw_loot(d)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png")
    print("wrote /output/entry.png", img.size)
    validate("/output/entry.png")


if __name__ == "__main__":
    main()
