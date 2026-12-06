import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# 1. Load official template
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

def make_marvel_badge(w=76, h=26):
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

def make_avengers_mini_icon(size=20):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, size - 1, size - 1], fill=(255, 255, 255, 245), outline=C_DARK_CHARCOAL, width=1)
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

print("Starting layout compositing...")

# ==========================================================
# 1. FRONT HOOD (车机盖：单核心角色 + 高级留白 + 极简花边微标)
# ==========================================================
print("1. Placing Front Hood elements...")

# Elegant hood crease pinstripes
for s in [-1, 1]:
    cx_off = 512 + s * 105
    draw.line([(cx_off, 165), (cx_off - s * 14, 255), (cx_off - s * 24, 355)], fill=C_PINSTRIPE, width=1)
    draw.line([(cx_off - s * 3, 165), (cx_off - s * 17, 255), (cx_off - s * 27, 355)], fill=(229, 36, 33, 130), width=1)

# Main Hero: Dynamic Flying Anime Iron Man (Centered with generous white margin)
place_image(art_layer, ironman, 512, 270, 195, 215)

# Classic Minimalist MARVEL Badge at top center of hood (y=155)
marvel_badge_hood = make_marvel_badge(74, 25)
place_image(art_layer, marvel_badge_hood, 512, 155, 74, 25)

# Playful delicate sparkles around Iron Man
draw_delicate_sparkle(draw, 438, 210, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 586, 218, radius=6, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 424, 305, radius=5, color=C_STAR_RED)
draw_delicate_sparkle(draw, 600, 300, radius=7, color=C_STAR_GOLD)
draw_round_dot(draw, 456, 182, r=2, color=C_ARC_CYAN)
draw_round_dot(draw, 568, 185, r=2, color=C_ARC_CYAN)

# ==========================================================
# 2. 前挡 (FRONT WINDSHIELD COWL & BASE)
# ==========================================================
print("2. Placing Front Windshield Cowl elements...")
# Trailing edge of hood right before front windshield (y=348~358, x=410~614)
# High-tech aerodynamic speed band & typography
draw.line([(415, 348), (609, 348)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(435, 352), (589, 352)], fill=C_MARVEL_RED, width=1)
draw.line([(455, 355), (569, 355)], fill=C_SOFT_GOLD, width=1)

# Subtle text badge centered above cowl
font_cowl = get_font(font_arial_black, 8)
cowl_text = "✦  AVENGERS INITIATIVE  ✦"
tbox = font_cowl.getbbox(cowl_text)
tw = tbox[2] - tbox[0]
draw.text((512 - tw // 2, 337), cowl_text, font=font_cowl, fill=C_DARK_CHARCOAL)

# Delicate starbursts at cowl corners
draw_delicate_sparkle(draw, 405, 348, radius=5, color=C_STAR_RED)
draw_delicate_sparkle(draw, 619, 348, radius=5, color=C_STAR_RED)

# ==========================================================
# 3. 前挡两侧 (FRONT WINDSHIELD SIDES / A-PILLARS)
# ==========================================================
print("3. Placing Front Windshield Sides (A-Pillars)...")
# Smooth curving dynamic speed streams along A-pillars
# Left A-pillar: (255, 170) -> (265, 210) -> (280, 250) -> (302, 290) -> (320, 345)
left_a_pts = [(255, 170), (266, 210), (280, 250), (300, 290), (318, 345)]
for i in range(len(left_a_pts) - 1):
    draw.line([left_a_pts[i], left_a_pts[i+1]], fill=C_MARVEL_RED, width=3)
    draw.line([(left_a_pts[i][0]-3, left_a_pts[i][1]), (left_a_pts[i+1][0]-3, left_a_pts[i+1][1])], fill=C_DARK_CHARCOAL, width=1)
    draw.line([(left_a_pts[i][0]+3, left_a_pts[i][1]), (left_a_pts[i+1][0]+3, left_a_pts[i+1][1])], fill=C_SOFT_GOLD, width=1)

# Right A-pillar (Mirror: x -> 1024 - x)
right_a_pts = [(1024 - x, y) for (x, y) in left_a_pts]
for i in range(len(right_a_pts) - 1):
    draw.line([right_a_pts[i], right_a_pts[i+1]], fill=C_MARVEL_RED, width=3)
    draw.line([(right_a_pts[i][0]+3, right_a_pts[i][1]), (right_a_pts[i+1][0]+3, right_a_pts[i+1][1])], fill=C_DARK_CHARCOAL, width=1)
    draw.line([(right_a_pts[i][0]-3, right_a_pts[i][1]), (right_a_pts[i+1][0]-3, right_a_pts[i+1][1])], fill=C_SOFT_GOLD, width=1)

# Floating sparkles along A-pillars
for (x, y) in [(250, 190), (272, 235), (292, 275), (312, 320)]:
    draw_delicate_sparkle(draw, x, y, radius=6, color=C_STAR_GOLD)
    draw_delicate_sparkle(draw, 1024 - x, y, radius=6, color=C_STAR_GOLD)

# Micro Avengers insignia at base of A-pillars
av_icon_mini = make_avengers_mini_icon(16)
place_image(art_layer, av_icon_mini, 246, 175, 16, 16)
place_image(art_layer, av_icon_mini, 1024 - 246, 175, 16, 16)

# ==========================================================
# 4. 后挡两侧 (REAR WINDSHIELD SIDES / C-PILLARS)
# ==========================================================
print("4. Placing Rear Windshield Sides (C-Pillars)...")
# Smooth curving dynamic speed streams down C-pillars
# Left C-pillar: (322, 690) -> (318, 730) -> (305, 770) -> (285, 805) -> (255, 840)
left_c_pts = [(322, 690), (318, 730), (305, 770), (285, 805), (255, 840)]
for i in range(len(left_c_pts) - 1):
    draw.line([left_c_pts[i], left_c_pts[i+1]], fill=C_MARVEL_RED, width=3)
    draw.line([(left_c_pts[i][0]-3, left_c_pts[i][1]), (left_c_pts[i+1][0]-3, left_c_pts[i+1][1])], fill=C_DARK_CHARCOAL, width=1)
    draw.line([(left_c_pts[i][0]+3, left_c_pts[i][1]), (left_c_pts[i+1][0]+3, left_c_pts[i+1][1])], fill=C_SOFT_GOLD, width=1)

# Right C-pillar (Mirror: x -> 1024 - x)
right_c_pts = [(1024 - x, y) for (x, y) in left_c_pts]
for i in range(len(right_c_pts) - 1):
    draw.line([right_c_pts[i], right_c_pts[i+1]], fill=C_MARVEL_RED, width=3)
    draw.line([(right_c_pts[i][0]+3, right_c_pts[i][1]), (right_c_pts[i+1][0]+3, right_c_pts[i+1][1])], fill=C_DARK_CHARCOAL, width=1)
    draw.line([(right_c_pts[i][0]-3, right_c_pts[i][1]), (right_c_pts[i+1][0]-3, right_c_pts[i+1][1])], fill=C_SOFT_GOLD, width=1)

# Floating sparkles along C-pillars
for (x, y) in [(320, 710), (310, 750), (292, 790), (268, 825)]:
    draw_delicate_sparkle(draw, x, y, radius=6, color=C_STAR_GOLD)
    draw_delicate_sparkle(draw, 1024 - x, y, radius=6, color=C_STAR_GOLD)

# Micro Avengers insignia on C-pillar sail panel
place_image(art_layer, av_icon_mini, 255, 845, 16, 16)
place_image(art_layer, av_icon_mini, 1024 - 255, 845, 16, 16)

# Connecting roof side rails (A-pillar to C-pillar continuity)
draw.line([(190, 345), (190, 690)], fill=C_MARVEL_RED, width=1)
draw.line([(192, 350), (192, 685)], fill=(238, 188, 62, 140), width=1)
draw.line([(834, 345), (834, 690)], fill=C_MARVEL_RED, width=1)
draw.line([(832, 350), (832, 685)], fill=(238, 188, 62, 140), width=1)

# ==========================================================
# 5. LEFT DOORS (左侧车门：尺寸大幅放大，视觉张力拉满)
# ==========================================================
print("5. Placing Left Doors elements (Larger Heroes)...")
# Note: Left doors rotate -90 deg so Head faces roof (+X), Feet face ground (-X)

# Fine Rocker Panel Pinstripe (Lower door skirt x=40~44, y=270~670)
draw.line([(42, 270), (42, 670)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(44, 275), (44, 665)], fill=C_MARVEL_RED, width=1)

# Left Front Door (y ≈ 300 ~ 465)
# Spider-Man: large dynamic swinging pose (cx=122, cy=350, max size 148x152)
place_image(art_layer, spiderman, 122, 350, 148, 152, rotate_angle=-90)

# Doctor Strange: casting glowing magic circle (cx=100, cy=435, max size 138x142)
place_image(art_layer, drstrange, 100, 435, 138, 142, rotate_angle=-90)

# Left Rear Door (y ≈ 485 ~ 655)
# Captain America: dynamic shield charge (cx=122, cy=535, max size 148x152)
place_image(art_layer, cap, 122, 535, 148, 152, rotate_angle=-90)

# Thor: airborne hammer strike with thunder (cx=100, cy=615, max size 142x146)
place_image(art_layer, thor, 100, 615, 142, 146, rotate_angle=-90)

# B-pillar micro Avengers icon
av_icon_door = make_avengers_mini_icon(20)
place_image(art_layer, av_icon_door, 110, 475, 20, 20, rotate_angle=-90)

# Delicate sparkles and stars along waistline
draw_delicate_sparkle(draw, 172, 310, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 175, 475, radius=6, color=C_STAR_RED)
draw_delicate_sparkle(draw, 172, 640, radius=7, color=C_STAR_GOLD)

# ==========================================================
# 6. RIGHT DOORS (右侧车门：尺寸大幅放大，视觉张力拉满)
# ==========================================================
print("6. Placing Right Doors elements (Larger Heroes)...")
# Note: Right doors rotate +90 deg so Head faces roof (-X), Feet face ground (+X)

# Fine Rocker Panel Pinstripe (Lower door skirt x=980~984, y=270~670)
draw.line([(982, 270), (982, 670)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(980, 275), (980, 665)], fill=C_MARVEL_RED, width=1)

# Right Front Door (y ≈ 300 ~ 465)
# Deadpool: dual guns pose (cx=902, cy=350, max size 148x152)
place_image(art_layer, deadpool, 902, 350, 148, 152, rotate_angle=90)

# Ant-Man: dynamic superhero pose (cx=924, cy=435, max size 138x142)
place_image(art_layer, antman, 924, 435, 138, 142, rotate_angle=90)

# Right Rear Door (y ≈ 485 ~ 655)
# Hulk: roaring punch pose (cx=902, cy=535, max size 148x152)
place_image(art_layer, hulk, 902, 535, 148, 152, rotate_angle=90)

# Black Panther: dynamic pouncing pose (cx=924, cy=615, max size 142x146)
place_image(art_layer, blackpanther, 924, 615, 142, 146, rotate_angle=90)

# B-pillar micro Avengers icon
place_image(art_layer, av_icon_door, 914, 475, 20, 20, rotate_angle=90)

# Delicate sparkles and stars along waistline
draw_delicate_sparkle(draw, 852, 310, radius=7, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 849, 475, radius=6, color=C_STAR_RED)
draw_delicate_sparkle(draw, 852, 640, radius=7, color=C_STAR_GOLD)

# ==========================================================
# 7. REAR TRUNK (车尾：降低人数至6位，大幅增大面积与竖向空间)
# ==========================================================
print("7. Placing Rear Trunk elements (6 Large Heroes + Complete Livery Framing)...")

# 6 Core Iconic Heroes across the trunk:
# Iron Man, Spider-Man, Captain America, Thor, Hulk, Deadpool
trunk_heroes = [ironman, spiderman, cap, thor, hulk, deadpool]
num_heroes = len(trunk_heroes)
start_x = 360
end_x = 664
step_x = (end_x - start_x) / (num_heroes - 1)
trunk_y = 942

# Bold, classic MARVEL Badge centered above heroes (cx=512, cy=888, size 86x28)
marvel_badge_trunk = make_marvel_badge(86, 28)
place_image(art_layer, marvel_badge_trunk, 512, 888, 86, 28)

# Subtle wing pinstripes flanking the MARVEL badge
draw.line([(360, 888), (460, 888)], fill=C_PINSTRIPE, width=1)
draw.line([(564, 888), (664, 888)], fill=C_PINSTRIPE, width=1)
draw_delicate_sparkle(draw, 350, 888, radius=5, color=C_STAR_GOLD)
draw_delicate_sparkle(draw, 674, 888, radius=5, color=C_STAR_GOLD)

# Upper Guideline Rail (Framing above heroes, y=908)
draw.line([(340, 908), (684, 908)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(355, 911), (669, 911)], fill=C_MARVEL_RED, width=1)

# Lower Guideline Rail (Framing below heroes, y=976)
draw.line([(340, 976), (684, 976)], fill=C_DARK_CHARCOAL, width=2)
draw.line([(355, 973), (669, 973)], fill=C_SOFT_GOLD, width=1)

# Place 6 noticeably larger heroes (size 56w x 60h, over 2.5x previous size!)
for i, h_img in enumerate(trunk_heroes):
    hx = int(start_x + i * step_x)
    place_image(art_layer, h_img, hx, trunk_y, 56, 60)

# Bottom typography strip below heroes (y=988)
font_trunk_sub = get_font(font_arial_black, 8)
trunk_sub_text = "✦   AVENGERS ASSEMBLE   ✦"
tbox = font_trunk_sub.getbbox(trunk_sub_text)
tw = tbox[2] - tbox[0]
draw.text((512 - tw // 2, 982), trunk_sub_text, font=font_trunk_sub, fill=C_DARK_CHARCOAL)

# ==========================================================
# 8. COMPOSITE & OFFICIAL TEMPLATE ALPHA MASKING
# ==========================================================
print("8. Compositing and applying official template mask...")

canvas.alpha_composite(art_layer)
r, g, b, _ = canvas.split()
final_img = Image.merge('RGBA', (r, g, b, tpl_alpha))

out_file = 'Marvel_White_ModelYL.png'
usb_file = 'Wraps/Marvel_White_ModelYL.png'
os.makedirs('Wraps', exist_ok=True)

final_img.save(out_file, 'PNG', optimize=True)
final_img.save(usb_file, 'PNG', optimize=True)

size_kb = os.path.getsize(out_file) / 1024
print(f"Successfully generated: {out_file} ({size_kb:.1f} KB)")
print(f"USB Ready file: {usb_file}")
