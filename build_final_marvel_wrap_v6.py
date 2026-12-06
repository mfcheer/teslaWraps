import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

print("=== Starting Marvel White Model Y L Wrap Generation (V6 Final Release) ===")

# Base canvas specifications
W, H = 1024, 1024
canvas = Image.new('RGBA', (W, H), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Palette
C_PEARL_WHITE   = (250, 252, 255, 255)
C_MARVEL_RED     = (229, 36, 33, 255)
C_DARK_CHARCOAL  = (38, 42, 50, 255)
C_SOFT_GOLD      = (238, 188, 62, 255)
C_STAR_GOLD      = (255, 215, 0, 230)
C_STAR_RED       = (229, 36, 33, 230)
C_PINSTRIPE      = (180, 185, 195, 255)

# Fonts
font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'
font_en = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

# 1. Load official template alpha mask
tpl_path = 'custom-wraps/modely-l/template.png'
if not os.path.exists(tpl_path):
    raise FileNotFoundError(f"Official template not found at {tpl_path}")
tpl_img = Image.open(tpl_path)
tpl_alpha = tpl_img.split()[3]

# 2. Helper functions
def make_marvel_badge(w, h):
    badge = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    b_draw = ImageDraw.Draw(badge)
    b_draw.rounded_rectangle([0, 0, w - 1, h - 1], radius=3, fill=C_MARVEL_RED)
    b_draw.rounded_rectangle([1, 1, w - 2, h - 2], radius=2, outline=(255, 255, 255, 200), width=1)
    f_size = int(h * 0.72)
    font_badge = get_font(font_en, f_size)
    text = "MARVEL"
    tbox = font_badge.getbbox(text)
    tw = tbox[2] - tbox[0]
    th = tbox[3] - tbox[1]
    tx = (w - tw) // 2
    ty = (h - th) // 2 - tbox[1]
    b_draw.text((tx, ty), text, font=font_badge, fill=(255, 255, 255, 255))
    return badge

def make_avengers_mini_icon(size):
    icon = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(icon)
    d.ellipse([1, 1, size - 2, size - 2], fill=C_MARVEL_RED, outline=C_SOFT_GOLD, width=1)
    f_sz = int(size * 0.7)
    f_av = get_font(font_en, f_sz)
    tbox = f_av.getbbox("A")
    tw = tbox[2] - tbox[0]
    th = tbox[3] - tbox[1]
    tx = (size - tw) // 2
    ty = (size - th) // 2 - tbox[1]
    d.text((tx, ty), "A", font=f_av, fill=(255, 255, 255, 255))
    return icon

def draw_delicate_sparkle(draw_obj, cx, cy, radius=6, color=C_STAR_GOLD):
    draw_obj.line([(cx - radius, cy), (cx + radius, cy)], fill=color, width=1)
    draw_obj.line([(cx, cy - radius), (cx, cy + radius)], fill=color, width=1)
    r_sub = int(radius * 0.5)
    draw_obj.line([(cx - r_sub, cy - r_sub), (cx + r_sub, cy + r_sub)], fill=color, width=1)
    draw_obj.line([(cx - r_sub, cy + r_sub), (cx + r_sub, cy - r_sub)], fill=color, width=1)

def place_image(target, img, cx, cy, max_w, max_h, rotate_angle=0):
    im = img.convert('RGBA')
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    
    # Calculate aspect ratio
    w, h = im.size
    aspect = w / h
    if max_w / max_h > aspect:
        new_h = max_h
        new_w = max(1, int(new_h * aspect))
    else:
        new_w = max_w
        new_h = max(1, int(new_w / aspect))
    
    im_resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    if rotate_angle != 0:
        im_resized = im_resized.rotate(rotate_angle, expand=True, resample=Image.Resampling.BICUBIC)
    
    rw, rh = im_resized.size
    x = int(cx - rw // 2)
    y = int(cy - rh // 2)
    target.alpha_composite(im_resized, (x, y))

# Load character assets
hero_files = {
    'ironman': 'assets_dynamic_heroes/ironman.png',
    'spiderman': 'assets_dynamic_heroes/spiderman.png',
    'cap': 'assets_dynamic_heroes/cap.png',
    'drstrange': 'assets_dynamic_heroes/drstrange.png',
    'thor': 'assets_dynamic_heroes/thor.png',
    'hulk': 'assets_dynamic_heroes/hulk.png'
}

heroes = {}
for name, path in hero_files.items():
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing hero asset: {path}")
    heroes[name] = Image.open(path).convert('RGBA')
print("Successfully loaded all 6 hero assets.")

# ==========================================================
# 1. FRONT HOOD & COWL (前机盖：飞行钢铁侠 + 方舟反应堆 + 铭牌)
# ==========================================================
print("1. Placing Front Hood elements...")
# Arc Reactor energy glow
draw.ellipse([467, 220, 557, 310], outline=(70, 210, 245, 140), width=2)
draw.ellipse([477, 230, 547, 300], outline=(238, 188, 62, 160), width=1)
draw.ellipse([487, 240, 537, 290], outline=(255, 255, 255, 200), width=1)

# Iron Man flying dynamic hero
place_image(art_layer, heroes['ironman'], 512, 265, 175, 200)

# MARVEL Hood Badge
badge_hood = make_marvel_badge(76, 25)
place_image(art_layer, badge_hood, 512, 155, 76, 25)

# Hood Cowl base pinstripes
draw.line([(415, 348), (609, 348)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(435, 352), (589, 352)], fill=C_MARVEL_RED, width=1)
draw.line([(455, 355), (569, 355)], fill=C_SOFT_GOLD, width=1)

font_cowl = get_font(font_en, 8)
cowl_text = "✦  AVENGERS INITIATIVE  ✦"
tbox = font_cowl.getbbox(cowl_text)
tw = tbox[2] - tbox[0]
draw.text((512 - tw // 2, 336), cowl_text, font=font_cowl, fill=C_DARK_CHARCOAL)

draw_delicate_sparkle(draw, 405, 348, radius=6, color=C_STAR_RED)
draw_delicate_sparkle(draw, 619, 348, radius=6, color=C_STAR_RED)

# ==========================================================
# 2. CONTINUOUS FLOWLINES & ROOF RAILS & A/C PILLARS
# ==========================================================
print("2. Drawing Continuous Organic Flowlines for Pillars & Rails...")
left_a_pts = [(330, 348), (305, 305), (280, 260), (262, 215), (248, 170), (238, 135)]
draw.line(left_a_pts, fill=C_MARVEL_RED, width=3)
draw.line([(x - 3, y) for (x, y) in left_a_pts], fill=C_DARK_CHARCOAL, width=1)
draw.line([(x + 3, y) for (x, y) in left_a_pts], fill=C_SOFT_GOLD, width=1)

right_a_pts = [(1024 - x, y) for (x, y) in left_a_pts]
draw.line(right_a_pts, fill=C_MARVEL_RED, width=3)
draw.line([(x + 3, y) for (x, y) in right_a_pts], fill=C_DARK_CHARCOAL, width=1)
draw.line([(x - 3, y) for (x, y) in right_a_pts], fill=C_SOFT_GOLD, width=1)

# Continuous Roof Edge Rails
draw.line([(192, 135), (192, 345), (192, 680), (240, 845)], fill=C_MARVEL_RED, width=2)
draw.line([(190, 135), (190, 345), (190, 680), (237, 845)], fill=C_DARK_CHARCOAL, width=1)
draw.line([(194, 135), (194, 345), (194, 680), (243, 845)], fill=C_SOFT_GOLD, width=1)

draw.line([(1024 - 192, 135), (1024 - 192, 345), (1024 - 192, 680), (1024 - 240, 845)], fill=C_MARVEL_RED, width=2)
draw.line([(1024 - 190, 135), (1024 - 190, 345), (1024 - 190, 680), (1024 - 237, 845)], fill=C_DARK_CHARCOAL, width=1)
draw.line([(1024 - 194, 135), (1024 - 194, 345), (1024 - 194, 680), (1024 - 243, 845)], fill=C_SOFT_GOLD, width=1)

# C-Pillar flowlines cascading down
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

av_icon_mini = make_avengers_mini_icon(18)
place_image(art_layer, av_icon_mini, 244, 155, 18, 18)
place_image(art_layer, av_icon_mini, 1024 - 244, 155, 18, 18)
place_image(art_layer, av_icon_mini, 245, 850, 18, 18)
place_image(art_layer, av_icon_mini, 1024 - 245, 850, 18, 18)

# ==========================================================
# 3. LEFT DOORS (主驾侧：顺时针 90° 旋转，蜘蛛侠 + 美国队长)
# ==========================================================
print("3. Placing Left Doors (Spider-Man on Front Door, Captain America on Rear Door)...")
# Sill racing ribbon
draw.line([(38, 275), (38, 730)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(41, 280), (41, 725)], fill=C_MARVEL_RED, width=1)
draw.line([(35, 285), (35, 720)], fill=C_SOFT_GOLD, width=1)

# Left Front Door: Spider-Man (rotate -90, clockwise 90)
# Centered at (109, 390), max_w=175, max_h=145 (before rotation) -> becomes max_w=145, max_h=175 in UV
place_image(art_layer, heroes['spiderman'], 112, 390, 175, 145, rotate_angle=-90)

# Left Rear Door: Captain America (rotate -90, clockwise 90)
# Centered at (115, 622), max_w=135, max_h=145 (before rotation) -> becomes max_w=145, max_h=135 in UV
place_image(art_layer, heroes['cap'], 115, 622, 135, 145, rotate_angle=-90)

# B-pillar divide accent
av_icon_door = make_avengers_mini_icon(22)
place_image(art_layer, av_icon_door, 112, 510, 22, 22, rotate_angle=-90)

draw_delicate_sparkle(draw, 175, 330, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 175, 510, radius=6, color=C_STAR_RED)
draw_delicate_sparkle(draw, 175, 675, radius=7, color=C_STAR_GOLD)

# ==========================================================
# 4. RIGHT DOORS (副驾侧：逆时针 90° 旋转，奇异博士 + 雷神托尔)
# ==========================================================
print("4. Placing Right Doors (Doctor Strange on Front Door, Thor on Rear Door)...")
# Sill racing ribbon
draw.line([(986, 275), (986, 730)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(983, 280), (983, 725)], fill=C_MARVEL_RED, width=1)
draw.line([(989, 285), (989, 720)], fill=C_SOFT_GOLD, width=1)

# Right Front Door: Doctor Strange (rotate 90, counter-clockwise 90)
# Centered at (915, 390), max_w=135, max_h=145 (before rotation) -> becomes max_w=145, max_h=135 in UV
place_image(art_layer, heroes['drstrange'], 912, 390, 135, 145, rotate_angle=90)

# Right Rear Door: Thor (rotate 90, counter-clockwise 90)
# Centered at (909, 622), max_w=185, max_h=142 (before rotation) -> becomes max_w=142, max_h=185 in UV
place_image(art_layer, heroes['thor'], 909, 622, 185, 142, rotate_angle=90)

# B-pillar divide accent
place_image(art_layer, av_icon_door, 912, 510, 22, 22, rotate_angle=90)

draw_delicate_sparkle(draw, 849, 330, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 849, 510, radius=6, color=C_STAR_RED)
draw_delicate_sparkle(draw, 849, 675, radius=7, color=C_STAR_GOLD)

# ==========================================================
# 5. REAR TRUNK (车尾：6 位全员动漫英雄画廊 + 居中 MARVEL 铭牌)
# ==========================================================
print("5. Placing Rear Trunk elements (6 Unified Anime Heroes Gallery)...")
trunk_heroes = [
    heroes['ironman'],
    heroes['spiderman'],
    heroes['cap'],
    heroes['drstrange'],
    heroes['thor'],
    heroes['hulk']
]

num_heroes = len(trunk_heroes)
start_x = 358
end_x = 666
step_x = (end_x - start_x) / (num_heroes - 1)
trunk_y = 942

marvel_badge_trunk = make_marvel_badge(88, 28)
place_image(art_layer, marvel_badge_trunk, 512, 888, 88, 28)

draw.line([(360, 888), (458, 888)], fill=C_PINSTRIPE, width=1)
draw.line([(566, 888), (664, 888)], fill=C_PINSTRIPE, width=1)
draw_delicate_sparkle(draw, 350, 888, radius=5, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 674, 888, radius=5, color=C_STAR_GOLD)

draw.line([(340, 908), (684, 908)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(355, 911), (669, 911)], fill=C_MARVEL_RED, width=1)

draw.line([(340, 976), (684, 976)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(355, 973), (669, 973)], fill=C_SOFT_GOLD, width=1)

for i, h_img in enumerate(trunk_heroes):
    hx = int(start_x + i * step_x)
    place_image(art_layer, h_img, hx, trunk_y, 56, 58)

font_trunk_sub = get_font(font_en, 8)
trunk_sub_text = "✦   AVENGERS ASSEMBLE   ✦"
tbox = font_trunk_sub.getbbox(trunk_sub_text)
tw = tbox[2] - tbox[0]
draw.text((512 - tw // 2, 982), trunk_sub_text, font=font_trunk_sub, fill=C_DARK_CHARCOAL)

# ==========================================================
# 6. COMPOSITING & OFFICIAL ALPHA MASK APPLICATION
# ==========================================================
print("6. Compositing and applying official Model Y L Alpha mask...")
canvas.alpha_composite(art_layer)
canvas.putalpha(tpl_alpha)

output_path = 'Marvel_White_ModelYL.png'
canvas.save(output_path, 'PNG', optimize=True)

# Update Wraps directory
os.makedirs('Wraps', exist_ok=True)
usb_path = os.path.join('Wraps', 'Marvel_White_ModelYL.png')
canvas.save(usb_path, 'PNG', optimize=True)

f_size = os.path.getsize(output_path)
usb_size = os.path.getsize(usb_path)

print(f"✅ Generated Wrap: {output_path} ({f_size} bytes, {f_size / 1024:.1f} KB)")
print(f"✅ Updated USB Mirror: {usb_path} ({usb_size} bytes, {usb_size / 1024:.1f} KB)")

assert f_size <= 1048576, f"File size {f_size} exceeds 1MB limit!"
assert canvas.size == (1024, 1024), f"Canvas size {canvas.size} is not 1024x1024!"
assert canvas.mode == 'RGBA', f"Canvas mode {canvas.mode} is not RGBA!"
print("🎉 ALL SPECIFICATIONS VERIFIED!")
