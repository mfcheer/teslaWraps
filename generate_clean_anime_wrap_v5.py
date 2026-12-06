import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# ==========================================================
# 1. LOAD OFFICIAL TEMPLATE & SETUP LAYERS
# ==========================================================
tpl_path = 'custom-wraps/modely-l/template.png'
tpl = Image.open(tpl_path).convert('RGBA')
tpl_w, tpl_h = tpl.size
tpl_alpha = tpl.split()[-1]

# Canvas setup - Pure crisp pearl white base
canvas = Image.new('RGBA', (tpl_w, tpl_h), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Palette - Clean, sophisticated anime colors (Refined Marvel Livery)
C_WHITE = (255, 255, 255, 255)
C_MARVEL_RED = (229, 36, 33, 255)       # Official Marvel Red #E52421
C_DARK_CHARCOAL = (38, 42, 50, 240)     # Clean dark slate #262A32
C_SOFT_GOLD = (238, 188, 62, 240)       # Warm gold accent #EEBC3E
C_PINSTRIPE = (185, 192, 202, 180)      # Delicate hairline
C_STAR_GOLD = (248, 198, 55, 230)       # Twinkle sparkle gold
C_STAR_RED = (235, 65, 60, 220)         # Twinkle sparkle red
C_ARC_CYAN = (70, 210, 245, 200)        # Arc reactor cyan accent

# Fonts
font_arial_black = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def load_clean_asset(name):
    # Try assets_clean_anime first, then assets_marvel
    p1 = os.path.join('assets_clean_anime', name)
    if os.path.exists(p1):
        return Image.open(p1).convert('RGBA')
    p2 = os.path.join('assets_marvel', name)
    if os.path.exists(p2):
        return Image.open(p2).convert('RGBA')
    print(f"Warning: asset {name} not found in assets_clean_anime or assets_marvel")
    return None

def place_image(target, img, cx, cy, max_w, max_h, rotate_angle=0, flip_lr=False, alpha=255):
    if img is None:
        return
    im = img.copy()
    if flip_lr:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    if rotate_angle != 0:
        im = im.rotate(rotate_angle, expand=True, resample=Image.Resampling.BICUBIC)
    if alpha < 255:
        r, g, b, a = im.split()
        a = a.point(lambda p: int(p * (alpha / 255.0)))
        im = Image.merge('RGBA', (r, g, b, a))
    w, h = im.size
    px = int(cx - w // 2)
    py = int(cy - h // 2)
    target.alpha_composite(im, (px, py))

def draw_delicate_sparkle(d, cx, cy, radius=6, color=C_STAR_GOLD):
    r1 = radius
    r2 = radius * 0.28
    pts = [
        (cx, cy - r1),
        (cx + r2, cy - r2),
        (cx + r1, cy),
        (cx + r2, cy + r2),
        (cx, cy + r1),
        (cx - r2, cy + r2),
        (cx - r1, cy),
        (cx - r2, cy - r2)
    ]
    d.polygon(pts, fill=color)

def draw_round_dot(d, cx, cy, r=2, color=C_SOFT_GOLD):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

def make_marvel_badge(w=76, h=26):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=3, fill=C_MARVEL_RED)
    font = get_font(font_arial_black, int(h * 0.65))
    text = "MARVEL"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((w - tw) // 2, (h - th) // 2 - 2), text, font=font, fill=C_WHITE)
    return img

def make_avengers_mini_icon(size=20):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, size - 1, size - 1], fill=(255, 255, 255, 240), outline=C_DARK_CHARCOAL, width=1)
    font = get_font(font_arial_black, int(size * 0.65))
    text = "A"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((size - tw) // 2 + 1, (size - th) // 2 - 2), text, font=font, fill=C_MARVEL_RED)
    return img

# Load 100% Unified Chibi Anime Cast
print("Loading 100% Unified Chibi Anime Cast...")
ironman   = load_clean_asset('ironman.png')
spiderman = load_clean_asset('spiderman.png')
drstrange = load_clean_asset('drstrange.png')
cap       = load_clean_asset('cap.png')
thor      = load_clean_asset('thor.png')
deadpool  = load_clean_asset('deadpool.png')
hawkeye   = load_clean_asset('hawkeye-bio.png')
hulk      = load_clean_asset('hulk.png')
groot     = load_clean_asset('groot.png')

print("All unified anime character assets loaded successfully.")

# ==========================================================
# 2. 前机盖 (FRONT HOOD) - 居中飞行钢铁侠 + 反应堆光环
# ==========================================================
print("1. Placing Front Hood elements (Iron Man)...")
draw.ellipse([462, 230, 562, 330], outline=C_ARC_CYAN, width=1)
draw.ellipse([482, 250, 542, 310], outline=(70, 210, 245, 120), width=1)

place_image(art_layer, ironman, 512, 265, 175, 195)

badge_hood = make_marvel_badge(72, 24)
place_image(art_layer, badge_hood, 512, 155, 72, 24)

# Cowl base pinstripes
draw.line([(415, 348), (609, 348)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(435, 352), (589, 352)], fill=C_MARVEL_RED, width=1)
draw.line([(455, 355), (569, 355)], fill=C_SOFT_GOLD, width=1)

font_cowl = get_font(font_arial_black, 8)
cowl_text = "✦  AVENGERS INITIATIVE  ✦"
tbox = font_cowl.getbbox(cowl_text)
tw = tbox[2] - tbox[0]
draw.text((512 - tw // 2, 336), cowl_text, font=font_cowl, fill=C_DARK_CHARCOAL)

draw_delicate_sparkle(draw, 405, 348, radius=5, color=C_STAR_RED)
draw_delicate_sparkle(draw, 619, 348, radius=5, color=C_STAR_RED)

# ==========================================================
# 3. 连续有机车顶与 A/C 柱导流气流槽 (FLOWING ROOF RAILS & PILLARS)
# ==========================================================
print("2. Placing Continuous Flowlines for A-Pillars, Roof Rails and C-Pillars...")
# Left A-Pillar flowing smoothly down from cowl to front fender
left_a_pts = [(330, 348), (305, 305), (280, 260), (262, 215), (248, 170), (238, 135)]
draw.line(left_a_pts, fill=C_MARVEL_RED, width=3)
left_a_sub = [(x - 3, y) for (x, y) in left_a_pts]
draw.line(left_a_sub, fill=C_DARK_CHARCOAL, width=1)
left_a_gold = [(x + 3, y) for (x, y) in left_a_pts]
draw.line(left_a_gold, fill=C_SOFT_GOLD, width=1)

# Right A-Pillar (symmetric)
right_a_pts = [(1024 - x, y) for (x, y) in left_a_pts]
draw.line(right_a_pts, fill=C_MARVEL_RED, width=3)
right_a_sub = [(x + 3, y) for (x, y) in right_a_pts]
draw.line(right_a_sub, fill=C_DARK_CHARCOAL, width=1)
right_a_gold = [(x - 3, y) for (x, y) in right_a_pts]
draw.line(right_a_gold, fill=C_SOFT_GOLD, width=1)

# Continuous Roof Edge Rails connecting A-Pillar top down along doors to C-Pillar
draw.line([(192, 135), (192, 345), (192, 680), (240, 845)], fill=C_MARVEL_RED, width=2)
draw.line([(190, 135), (190, 345), (190, 680), (237, 845)], fill=C_DARK_CHARCOAL, width=1)
draw.line([(194, 135), (194, 345), (194, 680), (243, 845)], fill=C_SOFT_GOLD, width=1)

draw.line([(1024 - 192, 135), (1024 - 192, 345), (1024 - 192, 680), (1024 - 240, 845)], fill=C_MARVEL_RED, width=2)
draw.line([(1024 - 190, 135), (1024 - 190, 345), (1024 - 190, 680), (1024 - 237, 845)], fill=C_DARK_CHARCOAL, width=1)
draw.line([(1024 - 194, 135), (1024 - 194, 345), (1024 - 194, 680), (1024 - 243, 845)], fill=C_SOFT_GOLD, width=1)

# C-Pillar flowlines cascading smoothly into rear quarter
left_c_pts = [(330, 680), (308, 725), (288, 770), (265, 810), (242, 850)]
draw.line(left_c_pts, fill=C_MARVEL_RED, width=3)
draw.line([(x - 3, y) for (x, y) in left_c_pts], fill=C_DARK_CHARCOAL, width=1)
draw.line([(x + 3, y) for (x, y) in left_c_pts], fill=C_SOFT_GOLD, width=1)

right_c_pts = [(1024 - x, y) for (x, y) in left_c_pts]
draw.line(right_c_pts, fill=C_MARVEL_RED, width=3)
draw.line([(x + 3, y) for (x, y) in right_c_pts], fill=C_DARK_CHARCOAL, width=1)
draw.line([(x - 3, y) for (x, y) in right_c_pts], fill=C_SOFT_GOLD, width=1)

for (x, y) in [(252, 185), (280, 250), (300, 715), (275, 785)]:
    draw_delicate_sparkle(draw, x, y, radius=6, color=C_STAR_GOLD)
    draw_delicate_sparkle(draw, 1024 - x, y, radius=6, color=C_STAR_GOLD)

av_icon_mini = make_avengers_mini_icon(16)
place_image(art_layer, av_icon_mini, 244, 155, 16, 16)
place_image(art_layer, av_icon_mini, 1024 - 244, 155, 16, 16)
place_image(art_layer, av_icon_mini, 245, 850, 16, 16)
place_image(art_layer, av_icon_mini, 1024 - 245, 850, 16, 16)

# ==========================================================
# 4. LEFT DOORS (主驾侧：顺时针 90° 旋转，同源动漫线稿)
# ==========================================================
print("3. Placing Left Doors (Spider-Man + Strange / Cap + Thor)...")
# Continuous door sill racing ribbon
draw.line([(42, 260), (42, 680)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(44, 265), (44, 675)], fill=C_MARVEL_RED, width=1)
draw.line([(40, 270), (40, 670)], fill=C_SOFT_GOLD, width=1)

# Left Front Door (Spider-Man + Dr. Strange)
place_image(art_layer, spiderman, 122, 345, 145, 150, rotate_angle=-90)
place_image(art_layer, drstrange, 102, 435, 138, 142, rotate_angle=-90)

# Left Rear Door (Captain America + Thor)
place_image(art_layer, cap, 122, 535, 145, 150, rotate_angle=-90)
place_image(art_layer, thor, 102, 620, 140, 144, rotate_angle=-90)

av_icon_door = make_avengers_mini_icon(20)
place_image(art_layer, av_icon_door, 112, 480, 20, 20, rotate_angle=-90)

draw_delicate_sparkle(draw, 172, 305, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 175, 480, radius=6, color=C_STAR_RED)
draw_delicate_sparkle(draw, 172, 645, radius=7, color=C_STAR_GOLD)

# ==========================================================
# 5. RIGHT DOORS (副驾侧：逆时针 90° 旋转，100% 同源动漫线稿)
# ==========================================================
print("4. Placing Right Doors (Deadpool + Hawkeye / Hulk + Groot)...")
draw.line([(982, 260), (982, 680)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(980, 265), (980, 675)], fill=C_MARVEL_RED, width=1)
draw.line([(984, 270), (984, 670)], fill=C_SOFT_GOLD, width=1)

# Right Front Door (Deadpool + Hawkeye)
place_image(art_layer, deadpool, 902, 345, 145, 150, rotate_angle=90)
place_image(art_layer, hawkeye,  922, 435, 138, 142, rotate_angle=90)

# Right Rear Door (Hulk + Groot)
place_image(art_layer, hulk,     902, 535, 148, 152, rotate_angle=90)
place_image(art_layer, groot,    922, 620, 138, 142, rotate_angle=90)

place_image(art_layer, av_icon_door, 912, 480, 20, 20, rotate_angle=90)

draw_delicate_sparkle(draw, 852, 305, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 849, 480, radius=6, color=C_STAR_RED)
draw_delicate_sparkle(draw, 852, 645, radius=7, color=C_STAR_GOLD)

# ==========================================================
# 6. REAR TRUNK (车尾：6位 100% 同源动漫英雄画廊)
# ==========================================================
print("5. Placing Rear Trunk elements (6 Unified Anime Heroes Gallery)...")
trunk_heroes = [ironman, spiderman, cap, thor, deadpool, hulk]
num_heroes = len(trunk_heroes)
start_x = 360
end_x = 664
step_x = (end_x - start_x) / (num_heroes - 1)
trunk_y = 942

marvel_badge_trunk = make_marvel_badge(86, 28)
place_image(art_layer, marvel_badge_trunk, 512, 888, 86, 28)

draw.line([(360, 888), (460, 888)], fill=C_PINSTRIPE, width=1)
draw.line([(564, 888), (664, 888)], fill=C_PINSTRIPE, width=1)
draw_delicate_sparkle(draw, 350, 888, radius=5, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 674, 888, radius=5, color=C_STAR_GOLD)

draw.line([(340, 908), (684, 908)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(355, 911), (669, 911)], fill=C_MARVEL_RED, width=1)

draw.line([(340, 976), (684, 976)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(355, 973), (669, 973)], fill=C_SOFT_GOLD, width=1)

for i, h_img in enumerate(trunk_heroes):
    hx = int(start_x + i * step_x)
    place_image(art_layer, h_img, hx, trunk_y, 56, 58)

font_trunk_sub = get_font(font_arial_black, 8)
trunk_sub_text = "✦   AVENGERS ASSEMBLE   ✦"
tbox = font_trunk_sub.getbbox(trunk_sub_text)
tw = tbox[2] - tbox[0]
draw.text((512 - tw // 2, 982), trunk_sub_text, font=font_trunk_sub, fill=C_DARK_CHARCOAL)

# ==========================================================
# 7. COMPOSITING & ALPHA MASK APPLICATION
# ==========================================================
print("6. Compositing and applying official Alpha mask...")
canvas.alpha_composite(art_layer)
canvas.putalpha(tpl_alpha)

output_path = 'Marvel_White_ModelYL.png'
canvas.save(output_path, 'PNG', optimize=True)

# Update Wraps directory
os.makedirs('Wraps', exist_ok=True)
canvas.save(os.path.join('Wraps', 'Marvel_White_ModelYL.png'), 'PNG', optimize=True)

f_size = os.path.getsize(output_path)
print(f"Successfully generated official wrap: {output_path} ({f_size / 1024:.1f} KB)")
