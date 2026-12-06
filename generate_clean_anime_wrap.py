import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# 1. Load official template
tpl_path = 'custom-wraps/modely-l/template.png'
tpl = Image.open(tpl_path).convert('RGBA')
tpl_w, tpl_h = tpl.size
tpl_alpha = tpl.split()[-1]

# Canvas setup - Crisp pure white base
canvas = Image.new('RGBA', (tpl_w, tpl_h), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Palette - Clean, refined anime colors (Breathable & Minimalist)
C_WHITE = (255, 255, 255, 255)
C_MARVEL_RED = (229, 36, 33, 255)       # Official Marvel Red #E52421
C_DARK_CHARCOAL = (38, 42, 50, 240)     # Clean dark slate
C_SOFT_GOLD = (238, 188, 62, 240)       # Warm gold accent
C_PINSTRIPE = (185, 192, 202, 180)      # Delicate hairline
C_STAR_GOLD = (248, 198, 55, 230)       # Twinkle sparkle gold
C_STAR_RED = (235, 65, 60, 200)         # Twinkle sparkle red
C_ARC_CYAN = (70, 210, 245, 180)
C_CYAN_GLOW = (70, 210, 245, 180)       # Arc reactor micro accent

# Fonts
font_bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
font_arial_black = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def load_clean_asset(name):
    p = os.path.join('assets_clean_anime', name)
    if not os.path.exists(p):
        print(f"Warning: asset {p} not found")
        return None
    return Image.open(p).convert('RGBA')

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
    target.alpha_composite(im, (int(cx - w // 2), int(cy - h // 2)))

def draw_delicate_sparkle(d, cx, cy, radius=7, color=C_STAR_GOLD):
    # 4-point star (✦)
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

def make_marvel_badge(w=72, h=24):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=3, fill=C_MARVEL_RED)
    font = get_font(font_arial_black, int(h * 0.68))
    text = "MARVEL"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((w - tw) // 2, (h - th) // 2 - 2), text, font=font, fill=C_WHITE)
    return img

def make_avengers_mini_icon(size=18):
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

# Load assets
ironman = load_clean_asset('ironman.png')
spiderman = load_clean_asset('spiderman.png')
cap = load_clean_asset('cap.png')
thor = load_clean_asset('thor.png')
hulk = load_clean_asset('hulk.png')
drstrange = load_clean_asset('drstrange.png')
deadpool = load_clean_asset('deadpool.png')
blackpanther = load_clean_asset('blackpanther.png')
antman = load_clean_asset('ant-man.png')
groot = load_clean_asset('groot.png')

print("Starting layout compositing...")

# ==========================================================
# 1. FRONT HOOD (车机盖：单核心角色 + 高级留白 + 极简花边微标)
# ==========================================================
print("1. Placing Front Hood elements...")

# Elegant hood crease pinstripes (Subtle, 1.5px curved hairline)
for s in [-1, 1]:
    cx_off = 512 + s * 105
    draw.line([(cx_off, 165), (cx_off - s * 14, 255), (cx_off - s * 24, 355)], fill=C_PINSTRIPE, width=1)
    draw.line([(cx_off - s * 3, 165), (cx_off - s * 17, 255), (cx_off - s * 27, 355)], fill=(229, 36, 33, 120), width=1)

# Main Hero: Dynamic Flying Anime Iron Man (Centered with generous white margin)
# Hood center cx=512, cy=275, max size 185w x 205h
place_image(art_layer, ironman, 512, 275, 185, 205)

# Classic Minimalist MARVEL Badge at top center of hood (y=155)
marvel_badge_hood = make_marvel_badge(72, 24)
place_image(art_layer, marvel_badge_hood, 512, 155, 72, 24)

# Playful delicate sparkles around Iron Man (like Shin-chan's cute stars)
draw_delicate_sparkle(draw, 442, 215, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 582, 225, radius=6, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 428, 310, radius=5, color=C_STAR_RED)
draw_delicate_sparkle(draw, 596, 305, radius=7, color=C_STAR_GOLD)
draw_round_dot(draw, 460, 185, r=2, color=C_ARC_CYAN)
draw_round_dot(draw, 564, 188, r=2, color=C_ARC_CYAN)

# ==========================================================
# 2. LEFT FLANK (左侧车门：蜘蛛侠+奇异博士，美队+雷神)
# ==========================================================
print("2. Placing Left Doors elements (Driver Side)...")
# Note: Left doors rotate -90 deg so Head faces roof (+X), Feet face ground (-X)

# Fine Rocker Panel Pinstripe (Lower door skirt x=40~44, y=270~670)
draw.line([(42, 270), (42, 670)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(44, 275), (44, 665)], fill=C_SOFT_GOLD, width=1)

# Left Front Door (y ≈ 310 ~ 455, cx ≈ 112)
# Spider-Man: dynamic swinging pose (cx=112, cy=340, size 112x118)
place_image(art_layer, spiderman, 112, 340, 112, 118, rotate_angle=-90)

# Doctor Strange: casting magic circle (cx=110, cy=425, size 108x112)
place_image(art_layer, drstrange, 110, 425, 108, 112, rotate_angle=-90)

# Left Rear Door (y ≈ 490 ~ 645, cx ≈ 112)
# Captain America: charging with shield (cx=112, cy=525, size 112x118)
place_image(art_layer, cap, 112, 525, 112, 118, rotate_angle=-90)

# Thor: airborne hammer strike (cx=110, cy=615, size 115x118)
place_image(art_layer, thor, 110, 615, 115, 118, rotate_angle=-90)

# Subtle accents on left side:
# Mini Avengers 'A' badge between front and rear doors (cx=112, cy=475)
avengers_icon = make_avengers_mini_icon(18)
place_image(art_layer, avengers_icon, 112, 475, 18, 18, rotate_angle=-90)

# Delicate sparkles and dots along roofline and doors
draw_delicate_sparkle(draw, 142, 300, radius=6, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 146, 580, radius=6, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 195, 230, radius=7, color=C_STAR_RED)
draw_delicate_sparkle(draw, 195, 710, radius=7, color=C_STAR_GOLD)
draw_round_dot(draw, 140, 390, r=2, color=C_MARVEL_RED)
draw_round_dot(draw, 140, 500, r=2, color=C_ARC_CYAN)

# ==========================================================
# 3. RIGHT FLANK (右侧车门：死侍+蚁人/钢铁侠，浩克+格鲁特/黑豹)
# ==========================================================
print("3. Placing Right Doors elements (Passenger Side)...")
# Note: Right doors rotate +90 deg so Head faces roof (-X), Feet face ground (+X)

# Fine Rocker Panel Pinstripe (Lower door skirt x=980~984, y=270~670)
draw.line([(982, 270), (982, 670)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(980, 275), (980, 665)], fill=C_SOFT_GOLD, width=1)

# Right Front Door (y ≈ 310 ~ 455, cx ≈ 912)
# Deadpool: dual guns pose (cx=912, cy=340, size 112x118)
place_image(art_layer, deadpool, 912, 340, 112, 118, rotate_angle=90)

# Ant-Man: miniature superhero pose (cx=912, cy=425, size 105x112)
place_image(art_layer, antman, 912, 425, 105, 112, rotate_angle=90)

# Right Rear Door (y ≈ 490 ~ 645, cx ≈ 912)
# Hulk: roaring flex pose (cx=912, cy=525, size 118x122)
place_image(art_layer, hulk, 912, 525, 118, 122, rotate_angle=90)

# Groot: cute waving anime pose (cx=912, cy=615, size 105x115)
place_image(art_layer, groot, 912, 615, 105, 115, rotate_angle=90)

# Subtle accents on right side:
# Mini Avengers 'A' badge between doors (cx=912, cy=475)
place_image(art_layer, avengers_icon, 912, 475, 18, 18, rotate_angle=90)

# Delicate sparkles and dots
draw_delicate_sparkle(draw, 882, 300, radius=6, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 878, 580, radius=6, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 829, 230, radius=7, color=C_STAR_RED)
draw_delicate_sparkle(draw, 829, 710, radius=7, color=C_STAR_GOLD)
draw_round_dot(draw, 884, 390, r=2, color=C_MARVEL_RED)
draw_round_dot(draw, 884, 500, r=2, color=C_ARC_CYAN)

# ==========================================================
# 4. REAR TRUNK (车尾横向微缩英雄阵列：贯穿排布，尺寸小巧，多角色)
# ==========================================================
print("4. Placing Rear Trunk elements...")

# Roster of 10 micro-heroes across the trunk
trunk_heroes = [ironman, spiderman, cap, thor, hulk, deadpool, drstrange, blackpanther, antman, groot]
num_heroes = len(trunk_heroes)
start_x = 405
end_x = 619
step_x = (end_x - start_x) / (num_heroes - 1)
trunk_y = 952

# Elegant dual guideline rails above and below the hero strip
draw.line([(395, 938), (629, 938)], fill=C_PINSTRIPE, width=1)
draw.line([(395, 966), (629, 966)], fill=C_PINSTRIPE, width=1)

# Centered Micro MARVEL Badge above the rail (cx=512, cy=926)
mini_marvel_trunk = make_marvel_badge(54, 18)
place_image(art_layer, mini_marvel_trunk, 512, 926, 54, 18)

# Place 10 micro-heroes along the strip
for i, h_img in enumerate(trunk_heroes):
    hx = int(start_x + i * step_x)
    place_image(art_layer, h_img, hx, trunk_y, 24, 24)

# ==========================================================
# 5. COMPOSITE & OFFICIAL TEMPLATE ALPHA MASKING
# ==========================================================
print("5. Compositing and applying official template mask...")

# Composite art over pure white canvas
canvas.alpha_composite(art_layer)

# Apply official template alpha mask (Clean cutout of glass, lamps, trim)
r, g, b, _ = canvas.split()
final_img = Image.merge('RGBA', (r, g, b, tpl_alpha))

# Save outputs
out_file = 'Marvel_White_ModelYL.png'
usb_file = 'Wraps/Marvel_White_ModelYL.png'
os.makedirs('Wraps', exist_ok=True)

final_img.save(out_file, 'PNG', optimize=True)
final_img.save(usb_file, 'PNG', optimize=True)

size_kb = os.path.getsize(out_file) / 1024
print(f"Successfully generated: {out_file} ({size_kb:.1f} KB)")
print(f"USB Ready file: {usb_file}")
