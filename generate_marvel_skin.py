import math
import os
from PIL import Image, ImageDraw, ImageOps, ImageFilter
import numpy as np

# Canvas settings
TARGET_SIZE = 1024

# Color Palette
C_BODY_WHITE = (248, 249, 247, 255)       # Premium Pearl White
C_LINE_DARK = (45, 50, 58, 230)            # Pinstripe Dark
C_LINE_RED = (185, 30, 42, 230)            # Marvel Red Line
C_LINE_SILVER = (180, 186, 195, 200)       # Tech Silver Accent
C_LINE_MUTED = (210, 214, 220, 160)        # Muted Panel Line
C_RED_ACCENT = (195, 32, 45, 255)          # Marvel Red Solid
C_CYAN_ACCENT = (64, 180, 220, 220)        # Stark Arc Light
C_GOLD_ACCENT = (212, 168, 76, 255)        # Stark Gold

# 1. Load Template and Create Base White Canvas
tpl_path = 'custom-wraps/modely-l/template.png'
tpl = Image.open(tpl_path).convert('RGBA')
tpl_w, tpl_h = tpl.size
tpl_alpha = tpl.split()[3]

# Create base layer
base_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
white_paint = Image.new('RGBA', (tpl_w, tpl_h), C_BODY_WHITE)
base_layer.paste(white_paint, (0, 0), mask=tpl_alpha)

# Create decorative drawing layer
decor_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
draw = ImageDraw.Draw(decor_layer)

def load_and_trim(path):
    if not os.path.exists(path):
        return None
    im = Image.open(path).convert('RGBA')
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    return im

def draw_decorations(d):
    # --- Front Hood Aero Lines & Accents ---
    d.line([(410, 160), (395, 240), (385, 360)], fill=C_LINE_DARK, width=2)
    d.line([(406, 160), (391, 240), (381, 360)], fill=C_LINE_RED, width=1)
    d.line([(415, 165), (415, 195)], fill=C_LINE_SILVER, width=1)
    d.polygon([(385, 360), (381, 370), (389, 370)], fill=C_RED_ACCENT)

    d.line([(614, 160), (629, 240), (639, 360)], fill=C_LINE_DARK, width=2)
    d.line([(618, 160), (633, 240), (643, 360)], fill=C_LINE_RED, width=1)
    d.line([(609, 165), (609, 195)], fill=C_LINE_SILVER, width=1)
    d.polygon([(639, 360), (635, 370), (643, 370)], fill=C_RED_ACCENT)

    d.line([(480, 150), (512, 158), (544, 150)], fill=C_LINE_DARK, width=2)
    d.line([(490, 154), (512, 161), (534, 154)], fill=C_LINE_RED, width=1)

    d.line([(432, 335), (592, 335)], fill=C_LINE_SILVER, width=1)
    d.line([(472, 335), (552, 335)], fill=C_LINE_DARK, width=2)
    d.ellipse([(508, 331), (516, 339)], fill=C_CYAN_ACCENT, outline=C_LINE_DARK, width=1)
    d.rectangle([(428, 333), (432, 337)], fill=C_RED_ACCENT)
    d.rectangle([(592, 333), (596, 337)], fill=C_RED_ACCENT)

    # --- Left Flank / Door Rocker Stripes (x=38~44) ---
    d.line([(42, 260), (42, 465)], fill=C_LINE_DARK, width=2)
    d.line([(46, 260), (46, 465)], fill=C_LINE_RED, width=1)
    d.line([(42, 475), (42, 675)], fill=C_LINE_DARK, width=2)
    d.line([(46, 475), (46, 675)], fill=C_LINE_RED, width=1)
    d.line([(42, 260), (55, 275)], fill=C_LINE_DARK, width=2)
    d.rectangle([(40, 462), (48, 465)], fill=C_RED_ACCENT)
    d.rectangle([(40, 672), (48, 675)], fill=C_RED_ACCENT)

    d.line([(180, 270), (180, 460)], fill=C_LINE_MUTED, width=1)
    d.line([(180, 480), (180, 670)], fill=C_LINE_MUTED, width=1)

    # --- Right Flank / Door Rocker Stripes (x=978~984) ---
    d.line([(982, 260), (982, 465)], fill=C_LINE_DARK, width=2)
    d.line([(978, 260), (978, 465)], fill=C_LINE_RED, width=1)
    d.line([(982, 475), (982, 675)], fill=C_LINE_DARK, width=2)
    d.line([(978, 475), (978, 675)], fill=C_LINE_RED, width=1)
    d.line([(982, 260), (969, 275)], fill=C_LINE_DARK, width=2)
    d.rectangle([(976, 462), (984, 465)], fill=C_RED_ACCENT)
    d.rectangle([(976, 672), (984, 675)], fill=C_RED_ACCENT)

    d.line([(844, 270), (844, 460)], fill=C_LINE_MUTED, width=1)
    d.line([(844, 480), (844, 670)], fill=C_LINE_MUTED, width=1)

    # --- Front Fenders (Aero Fins) ---
    for idx, fy in enumerate([150, 165, 180]):
        d.line([(195 - idx*3, fy), (220, fy - 6)], fill=C_LINE_DARK, width=1)
        d.rectangle([(192 - idx*3, fy - 1), (195 - idx*3, fy + 1)], fill=C_RED_ACCENT)
    for idx, fy in enumerate([150, 165, 180]):
        d.line([(829 + idx*3, fy), (804, fy - 6)], fill=C_LINE_DARK, width=1)
        d.rectangle([(829 + idx*3, fy - 1), (832 + idx*3, fy + 1)], fill=C_RED_ACCENT)

    # --- Rear Quarter Panels (Near C-Pillar) ---
    d.line([(160, 750), (185, 765)], fill=C_LINE_SILVER, width=1)
    d.line([(155, 765), (180, 780)], fill=C_LINE_SILVER, width=1)
    d.line([(150, 780), (175, 795)], fill=C_LINE_SILVER, width=1)

    d.line([(864, 750), (839, 765)], fill=C_LINE_SILVER, width=1)
    d.line([(869, 765), (844, 780)], fill=C_LINE_SILVER, width=1)
    d.line([(874, 780), (849, 795)], fill=C_LINE_SILVER, width=1)

    # --- Rear Trunk Sport Rail ---
    d.line([(385, 928), (639, 928)], fill=C_LINE_DARK, width=2)
    d.line([(395, 925), (629, 925)], fill=C_LINE_RED, width=1)
    d.line([(385, 962), (639, 962)], fill=C_LINE_DARK, width=2)
    d.line([(395, 965), (629, 965)], fill=C_LINE_SILVER, width=1)
    d.polygon([(385, 925), (380, 945), (385, 965)], fill=C_LINE_DARK)
    d.polygon([(639, 925), (644, 945), (639, 965)], fill=C_LINE_DARK)

draw_decorations(draw)

def paste_emblem(target, img_path, cx, cy, max_size, angle=0):
    if not os.path.exists(img_path):
        return
    emb = Image.open(img_path).convert('RGBA')
    emb.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
    if angle != 0:
        emb = emb.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    w, h = emb.size
    target.alpha_composite(emb, (int(cx - w // 2), int(cy - h // 2)))

if os.path.exists('Avengers.svg.png'):
    paste_emblem(decor_layer, 'Avengers.svg.png', 512, 178, 30)
if os.path.exists('assets_marvel/shield.svg.png'):
    paste_emblem(decor_layer, 'assets_marvel/shield.svg.png', 72, 275, 22, angle=90)
    paste_emblem(decor_layer, 'assets_marvel/shield.svg.png', 952, 275, 22, angle=-90)

# Helper to place character
def place_character(target, char_path, cx, cy, max_w, max_h, rotate_angle=0, flip_lr=False):
    im = load_and_trim(char_path)
    if im is None:
        return
    if flip_lr:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    if rotate_angle != 0:
        im = im.rotate(rotate_angle, expand=True, resample=Image.Resampling.BICUBIC)
    w, h = im.size
    target.alpha_composite(im, (int(cx - w // 2), int(cy - h // 2)))

# --- 1. Hood Character: Iron Man (Anime Portrait, Centered) ---
# Hood: cx=512, cy=255. Size approx 190x130
place_character(decor_layer, 'assets_marvel/iron-man-bio.png', 512, 255, 195, 135)

# --- 2. Left Doors (Rotate -90: head to +X, feet to -X) ---
# Left Front Door: Spider-Man & Doctor Strange
place_character(decor_layer, 'assets_marvel/spider_man.png', 115, 330, 85, 85, rotate_angle=-90)
place_character(decor_layer, 'assets_marvel/doctor_strange.png', 115, 425, 85, 85, rotate_angle=-90)

# Left Rear Door: Captain America & Thor
place_character(decor_layer, 'assets_marvel/captain-america-bio.png', 115, 540, 85, 90, rotate_angle=-90)
place_character(decor_layer, 'assets_marvel/thor-bio.png', 115, 635, 85, 90, rotate_angle=-90)

# --- 3. Right Doors (Rotate 90: head to -X, feet to +X) ---
# Right Front Door: Black Panther & Deadpool
place_character(decor_layer, 'assets_marvel/black_panther.png', 909, 330, 85, 85, rotate_angle=90)
place_character(decor_layer, 'assets_marvel/deadpool-bio.png', 909, 425, 85, 85, rotate_angle=90)

# Right Rear Door: Hulk & Black Widow
place_character(decor_layer, 'assets_marvel/hulk-bio.png', 909, 540, 85, 90, rotate_angle=90)
place_character(decor_layer, 'assets_marvel/black_widow.png', 909, 635, 85, 85, rotate_angle=90)

# --- 4. Rear Trunk: 9 Micro Anime Heroes Array ---
rear_roster = [
    'assets_marvel/iron-man-bio.png',
    'assets_marvel/spider_man.png',
    'assets_marvel/captain-america-bio.png',
    'assets_marvel/thor-bio.png',
    'assets_marvel/black_panther.png',
    'assets_marvel/doctor_strange.png',
    'assets_marvel/deadpool-bio.png',
    'assets_marvel/hulk-bio.png',
    'assets_marvel/black_widow.png'
]

trunk_cy = 945
start_x = 405
spacing = 27

for i, char_p in enumerate(rear_roster):
    cx = start_x + i * spacing
    place_character(decor_layer, char_p, cx, trunk_cy, 22, 22)

# --- Composite Layers & Apply Official Template Alpha Mask ---
final_img = Image.alpha_composite(base_layer, decor_layer)

# Strictly enforce template alpha mask
final_arr = np.array(final_img)
tpl_alpha_arr = np.array(tpl_alpha)
final_arr[:, :, 3] = np.minimum(final_arr[:, :, 3], tpl_alpha_arr)
final_out = Image.fromarray(final_arr)

# Save deliverables
out_main = 'Marvel_White_ModelYL.png'
out_usb = 'Wraps/Marvel_White_ModelYL.png'
os.makedirs('Wraps', exist_ok=True)

final_out.save(out_main, format='PNG', optimize=True)
final_out.save(out_usb, format='PNG', optimize=True)

size_kb = os.path.getsize(out_main) / 1024
print(f"Generated {out_main} successfully: {final_out.size}, size: {size_kb:.1f} KB")
