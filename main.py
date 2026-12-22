#!/usr/bin/env python3
"""Draw an original 1024px flat illustration for make.fun."""
from pathlib import Path
import os

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    raise SystemExit("Pillow is required: install it with `python3 -m pip install Pillow`") from exc

S = 2
W = H = 1024
C = {
    "night": "#10243d", "teal": "#125b69", "teal2": "#1a8d92", "mint": "#a3eee3",
    "light": "#ffe9a8", "cream": "#fff7de", "counter": "#e95543", "countertop": "#ffb15e",
    "orange": "#f58a3c", "orange2": "#ffb450", "stripe": "#b94b32", "pink": "#f58ca3",
    "ink": "#182438", "white": "#f7fcf7", "shadow": "#0b172a", "glass": "#1b5273",
    "blue": "#377dd1", "purple": "#7253ad", "green": "#78c77b", "red": "#ec5b62",
}

im = Image.new("RGB", (W * S, H * S), C["night"])
d = ImageDraw.Draw(im)

def box(xy, fill, outline=None, width=1, radius=0):
    xy = tuple(int(v * S) for v in xy)
    if radius:
        d.rounded_rectangle(xy, radius=radius * S, fill=fill, outline=outline, width=width * S)
    else:
        d.rectangle(xy, fill=fill, outline=outline, width=width * S)

def ell(xy, fill, outline=None, width=1):
    d.ellipse(tuple(int(v * S) for v in xy), fill=fill, outline=outline, width=width * S)

def line(points, fill, width=1):
    d.line([(int(x * S), int(y * S)) for x, y in points], fill=fill, width=width * S, joint="curve")

def poly(points, fill, outline=None):
    pts = [(int(x * S), int(y * S)) for x, y in points]
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=2 * S, joint="curve")

def font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default()

def text(pos, label, fill, size, bold=False, anchor="mm"):
    d.text((pos[0] * S, pos[1] * S), label, font=font(size, bold), fill=fill, anchor=anchor)

# Deep blue shop interior and its warm ceiling fixture.
box((0, 0, 1024, 1024), C["night"])
box((26, 62, 998, 740), "#173650", radius=22)
box((62, 94, 962, 135), C["light"], radius=18)
box((85, 106, 585, 120), "#fff9d9", radius=7)
box((616, 106, 934, 120), "#fff9d9", radius=7)
line([(80, 143), (946, 143)], "#477991", 3)

# Night window: moon, stars, and the only intentional shop text.
box((700, 165, 946, 474), C["glass"], C["mint"], 4, 12)
box((713, 178, 933, 461), "#0e2b56", radius=7)
ell((836, 207, 891, 262), "#fff0aa")
ell((855, 196, 903, 244), "#0e2b56")
for x, y in [(747, 215), (786, 280), (911, 248), (741, 364), (895, 390)]:
    ell((x, y, x + 6, y + 6), C["cream"])
box((748, 308, 900, 351), "#152441", "#89e5e0", 2, 7)
text((824, 331), "OPEN", "#8ff6ea", 21, True)
line([(700, 410), (946, 385)], "#38688c", 5)

# Simplified snack shelf at left, intentionally behind the hero.
box((53, 190, 251, 536), "#103149", C["mint"], 3, 10)
for y in (228, 318, 408):
    box((67, y, 237, y + 9), "#75b7b6", radius=3)
    for i, color in enumerate((C["red"], C["orange2"], C["green"], C["purple"], C["blue"])):
        x = 73 + i * 33 + ((y // 10) % 2) * 3
        box((x, y - 35, x + 24, y - 4), color, C["ink"], 1, 5)
        line([(x + 6, y - 13), (x + 18, y - 13)], C["cream"], 2)

# Glowing fridge at right with neat drink rows.
box((774, 474, 960, 704), "#2b7892", C["mint"], 3, 10)
box((787, 487, 947, 690), "#245c78", radius=5)
for y in (520, 580, 640):
    line([(797, y + 28), (938, y + 28)], "#9fded6", 2)
    for i, color in enumerate((C["cream"], C["red"], C["green"], C["orange2"])):
        x = 800 + i * 34
        box((x, y, x + 19, y + 29), color, None, 0, 5)
        box((x + 5, y + 5, x + 14, y + 10), "#dffef3", radius=2)

# Small wall clock makes the all-night joke concrete without adding visual noise.
ell((625, 184, 679, 238), C["cream"], C["ink"], 3)
line([(652, 211), (652, 195)], C["ink"], 3)
line([(652, 211), (665, 219)], C["ink"], 3)
text((652, 258), "3:00", C["mint"], 17, True)

# Counter shadow and two-layer, wide checkout counter.
ell((83, 718, 945, 910), "#0a1728")
box((0, 735, 1024, 1024), C["counter"], radius=18)
box((0, 735, 1024, 791), C["countertop"], radius=15)
box((0, 790, 1024, 810), "#c5403c")
for x in (82, 896):
    box((x, 811, x + 50, 1024), "#c7403d", radius=12)

# Cat tail curls across the counter, then cat body and tiny teal uniform.
line([(489, 670), (539, 709), (585, 698), (600, 669), (587, 651)], C["stripe"], 39)
line([(489, 670), (539, 709), (585, 698), (600, 669), (587, 651)], C["orange"], 29)
ell((359, 538, 647, 779), C["orange"], C["ink"], 4)
box((401, 639, 608, 765), C["teal2"], C["ink"], 4, 28)
poly([(401, 646), (456, 707), (494, 646)], "#b3f0e4", C["ink"])
poly([(608, 646), (553, 707), (516, 646)], "#b3f0e4", C["ink"])
box((478, 690, 550, 722), C["cream"], C["ink"], 2, 5)
text((514, 706), "MISO", C["ink"], 12, True)

# Big rounded tabby head with ears and peach muzzle.
poly([(378, 497), (384, 366), (457, 421)], C["orange"], C["ink"])
poly([(570, 421), (643, 365), (638, 497)], C["orange"], C["ink"])
poly([(395, 455), (400, 394), (437, 431)], "#f3a38f")
poly([(584, 431), (624, 394), (627, 455)], "#f3a38f")
ell((347, 391, 666, 655), C["orange"], C["ink"], 5)
# Tabby stripes / face markings.
for x1, x2 in ((421, 445), (485, 505), (548, 572)):
    poly([(x1, 403), (x2, 398), (x2 - 8, 450), (x1 + 3, 449)], C["stripe"])
for y, offset in ((496, 0), (527, 8)):
    line([(371, y), (414 + offset, y + 10)], C["stripe"], 11)
    line([(642, y), (600 - offset, y + 10)], C["stripe"], 11)
ell((391, 525, 621, 626), "#ffd08a")

# Heavy-lidded professional eyes and a subtly skeptical eyebrow.
ell((410, 478, 477, 528), C["cream"], C["ink"], 3)
ell((536, 478, 603, 528), C["cream"], C["ink"], 3)
ell((437, 493, 461, 522), C["ink"])
ell((552, 493, 576, 522), C["ink"])
box((406, 470, 479, 504), C["orange"], C["ink"], 3, 16)
box((532, 468, 606, 500), C["orange"], C["ink"], 3, 16)
# A high, asymmetric brow and under-eye creases sell the veteran night-shift deadpan.
line([(531, 457), (565, 445), (606, 448)], C["ink"], 7)
line([(420, 535), (471, 539)], C["stripe"], 3)
line([(541, 538), (592, 533)], C["stripe"], 3)
ell((487, 543, 522, 568), C["pink"], C["ink"], 2)
line([(505, 566), (505, 579), (484, 585)], C["ink"], 3)
line([(505, 579), (526, 585)], C["ink"], 3)
for dy in (-10, 7):
    line([(475, 563 + dy), (374, 554 + dy)], C["ink"], 3)
    line([(535, 563 + dy), (636, 554 + dy)], C["ink"], 3)

# Tiny cap makes the uniform read immediately.
box((431, 376, 585, 414), C["teal2"], C["ink"], 4, 18)
ell((454, 353, 558, 406), C["teal2"], C["ink"], 4)
box((431, 398, 608, 422), C["teal"], C["ink"], 3, 10)

# Register, display, scanner and a tiny milk carton in the checkout action.
box((116, 619, 340, 737), "#394b65", C["ink"], 4, 13)
box((157, 564, 295, 642), "#4e627d", C["ink"], 4, 10)
box((174, 578, 278, 623), "#b7f5e9", C["ink"], 2, 5)
text((225, 601), "$ 8.88", C["ink"], 18, True)
for x in range(140, 314, 36):
    box((x, 668, x + 25, 690), "#c9d5dd", C["ink"], 1, 4)

box((651, 677, 748, 712), "#29354c", C["ink"], 3, 8)
box((684, 647, 731, 684), "#4a5a70", C["ink"], 3, 7)
ell((690, 654, 725, 677), "#e9f8ef")
line([(712, 664), (806, 642)], "#ff4255", 4)
poly([(795, 581), (846, 600), (846, 679), (790, 679)], C["cream"], C["ink"])
poly([(795, 581), (812, 561), (861, 580), (846, 600)], "#97d5e1", C["ink"])
box((807, 614, 831, 651), C["blue"], radius=3)
line([(805, 615), (833, 615)], C["cream"], 2)

# Paws establish the physical gag: one is diligently operating the scanner.
ell((637, 648, 715, 704), C["orange2"], C["ink"], 3)
for x in (654, 674, 694):
    line([(x, 677), (x + 5, 692)], C["stripe"], 3)
ell((463, 713, 550, 766), C["orange2"], C["ink"], 3)
for x in (484, 509, 534):
    line([(x, 734), (x + 4, 750)], C["stripe"], 3)

# Coffee cup: an understated third-shift survival detail.
box((888, 656, 940, 735), C["cream"], C["ink"], 3, 8)
box((883, 646, 945, 663), "#d66f4e", C["ink"], 2, 5)
line([(939, 675), (960, 675), (960, 709), (940, 709)], C["cream"], 5)
line([(902, 678), (926, 678)], "#d66f4e", 3)

# Gentle foreground highlights.
line([(25, 761), (98, 761)], "#ffd38a", 5)
line([(827, 761), (873, 761)], "#ffd38a", 5)

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
path = out / "entry.png"
im.resize((W, H), Image.Resampling.LANCZOS).save(path, "PNG", optimize=True)
os.chmod(path, 0o644)
print(f"{path} — {W}x{H}, {path.stat().st_size} bytes")
