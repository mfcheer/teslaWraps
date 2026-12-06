import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

print("=== Generating Marvel Model Y L Pure Livery Foundation (Base Draft) ===")

W, H = 1024, 1024
canvas = Image.new('RGBA', (W, H), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Palette
C_PEARL_WHITE    = (250, 252, 255, 255)
C_MARVEL_RED      = (225, 32, 38, 255)
C_MARVEL_RED_DARK = (185, 20, 26, 255)
C_STARK_NAVY      = (24, 38, 68, 255)
C_NAVY_DARK       = (16, 25, 46, 255)
C_TACTICAL_GRAY   = (38, 42, 52, 255)
C_SOLAR_GOLD      = (245, 198, 60, 255)
C_GOLD_LIGHT      = (255, 222, 110, 255)
C_SPEED_WHITE     = (255, 255, 255, 240)
C_CHARCOAL_DARK   = (26, 28, 34, 255)

# Fonts
font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'
font_en = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

# Load official template alpha mask
tpl_path = 'custom-wraps/modely-l/template.png'
tpl_img = Image.open(tpl_path)
tpl_alpha = tpl_img.split()[3]

# ==========================================================
# 1. DRAW SIDE LIVERY SYSTEM (LEFT SIDE & RIGHT SIDE)
# ==========================================================
print("1. Constructing side livery system...")

def draw_side_livery(draw_obj, is_right=False):
    # Mapping helper: if is_right, mirror X across 512
    def map_pt(x, y):
        return (1024 - x, y) if is_right else (x, y)

    def map_poly(pts):
        return [map_pt(x, y) for (x, y) in pts]

    # A. Rocker Panel Grounding (车门下沿深色重装包围)
    # Tapers at front (Y=240) and rear (Y=780), solid across doors (Y=300..740)
    rocker_poly = [
        (28, 250), (48, 230),
        (54, 760), (32, 785)
    ]
    draw_obj.polygon(map_poly(rocker_poly), fill=C_CHARCOAL_DARK)
    
    # Rocker accent pinstripes
    draw_obj.line(map_poly([(50, 240), (56, 765)]), fill=C_MARVEL_RED, width=3)
    draw_obj.line(map_poly([(54, 245), (60, 760)]), fill=C_SOLAR_GOLD, width=1)

    # B. Primary Dynamic Sweeping Livery Bands (贯穿式战术动感色带)
    # Band 1: Deep Stark Navy Foundation (Bottom/Rear Layer)
    # Flows from front fender (X~55, Y~250) across doors to rear quarter (X~145, Y~820)
    navy_main_poly = [
        (55, 255), (75, 245),
        (130, 680), (160, 810),
        (140, 825), (100, 710),
        (50, 480), (45, 340)
    ]
    draw_obj.polygon(map_poly(navy_main_poly), fill=C_STARK_NAVY)

    # Band 2: Marvel Crimson Dynamic Speed Wing (Middle Primary Layer)
    # Sweeps boldly above navy, providing the fiery hero visual core
    red_main_poly = [
        (72, 250), (96, 235),
        (158, 660), (175, 780),
        (160, 795), (138, 685),
        (82, 380), (62, 300)
    ]
    draw_obj.polygon(map_poly(red_main_poly), fill=C_MARVEL_RED)

    # Band 3: Solar Gold High-Speed Accent Edge
    gold_edge_pts = [
        (94, 238), (128, 480), (160, 665), (178, 785)
    ]
    draw_obj.line(map_poly(gold_edge_pts), fill=C_SOLAR_GOLD, width=3)
    draw_obj.line(map_poly([(x + 2, y) for (x, y) in gold_edge_pts]), fill=C_SPEED_WHITE, width=1)

    # C. Dynamic Forward-Raking Speed Slashes (前冲式速度切线 ///)
    # Front Fender Slashes
    for offset_y in [-25, 0, 25]:
        slash_pts = [(45, 290 + offset_y), (85, 260 + offset_y)]
        draw_obj.line(map_poly(slash_pts), fill=C_SOLAR_GOLD, width=2)

    # Rear Door / Quarter Muscular Slashes (后门动感气流羽翼)
    for i, offset_y in enumerate([0, 30, 60]):
        w = 4 if i == 0 else 3
        slash_poly = [
            (95, 590 + offset_y), (145, 550 + offset_y),
            (150, 555 + offset_y), (100, 595 + offset_y)
        ]
        col = C_MARVEL_RED if i == 0 else (C_STARK_NAVY if i == 1 else C_SOLAR_GOLD)
        draw_obj.polygon(map_poly(slash_poly), fill=col)

    # D. Mid-Door Aerodynamic Baseline & Speed Ribbon
    # Subtle waistline accent linking front to rear
    waist_pts = [
        (65, 330), (85, 450), (105, 570), (128, 690), (150, 790)
    ]
    draw_obj.line(map_poly(waist_pts), fill=C_SPEED_WHITE, width=2)
    draw_obj.line(map_poly([(x - 2, y) for (x, y) in waist_pts]), fill=C_MARVEL_RED_DARK, width=1)

    # E. Technical Callout / Aero Tag (门板下沿微型机能标示)
    font_tag = get_font(font_en, 9)
    tag_text = "MARVEL RACING // AVENGERS TACTICAL SPEC"
    # Create text image and rotate to align with vehicle side
    tag_im = Image.new('RGBA', (300, 20), (0, 0, 0, 0))
    t_draw = ImageDraw.Draw(tag_im)
    t_draw.text((0, 2), tag_text, font=font_tag, fill=C_SPEED_WHITE)
    
    # Left side needs rotate -90, right side rotate 90
    rot_angle = 90 if is_right else -90
    tag_rot = tag_im.rotate(rot_angle, expand=True)
    if is_right:
        art_layer.alpha_composite(tag_rot, (970, 420))
    else:
        art_layer.alpha_composite(tag_rot, (38, 420))

draw_side_livery(draw, is_right=False)
draw_side_livery(draw, is_right=True)

# ==========================================================
# 2. DRAW FRONT HOOD RACING LIVERY SYSTEM (机盖一体化赛车拉花)
# ==========================================================
print("2. Constructing front hood racing livery system...")
# Symmetrical twin power-bulge racing stripes
# Sweeps from front lip (Y=80) to windshield cowl (Y=325)
# Left half:
hood_navy_left = [
    (450, 85), (465, 85),
    (455, 325), (435, 325)
]
draw.polygon(hood_navy_left, fill=C_STARK_NAVY)

hood_red_left = [
    (468, 85), (496, 85),
    (492, 325), (458, 325)
]
draw.polygon(hood_red_left, fill=C_MARVEL_RED)

draw.line([(497, 85), (493, 325)], fill=C_SOLAR_GOLD, width=2)
draw.line([(450, 85), (435, 325)], fill=C_GOLD_LIGHT, width=1)

# Right half (symmetrical across 512):
hood_navy_right = [(1024 - x, y) for (x, y) in hood_navy_left]
draw.polygon(hood_navy_right, fill=C_STARK_NAVY)

hood_red_right = [(1024 - x, y) for (x, y) in hood_red_left]
draw.polygon(hood_red_right, fill=C_MARVEL_RED)

draw.line([(1024 - 497, 85), (1024 - 493, 325)], fill=C_SOLAR_GOLD, width=2)
draw.line([(1024 - 450, 85), (1024 - 435, 325)], fill=C_GOLD_LIGHT, width=1)

# Front Aero Chevron / Nose Arrow (车头前导流箭头)
front_arrow_poly = [
    (512, 105), (535, 78), (530, 72), (512, 92), (494, 72), (489, 78)
]
draw.polygon(front_arrow_poly, fill=C_SOLAR_GOLD)

# Cowl Aero Trim (挡风玻璃下沿导流条)
draw.line([(430, 325), (594, 325)], fill=C_TACTICAL_GRAY, width=3)
draw.line([(440, 328), (584, 328)], fill=C_MARVEL_RED, width=1)

# ==========================================================
# 3. DRAW REAR TRUNK AERO LIVERY SYSTEM (车尾一体化扰流拉花)
# ==========================================================
print("3. Constructing rear trunk aero livery system...")
# Ground-effect and spoiler matching stripes
draw.polygon([(360, 910), (664, 910), (670, 935), (354, 935)], fill=C_STARK_NAVY)
draw.polygon([(365, 938), (659, 938), (652, 958), (372, 958)], fill=C_MARVEL_RED)
draw.line([(354, 935), (670, 935)], fill=C_SOLAR_GOLD, width=2)
draw.line([(372, 958), (652, 958)], fill=C_SPEED_WHITE, width=1)

# Clean pillars & roof verification:
# Verify that X in [180..340] and [684..844] at Y in [100..850] has ZERO drawn pixels!
print("4. Applying official Model Y L Alpha mask...")
canvas.alpha_composite(art_layer)
canvas.putalpha(tpl_alpha)

output_base_wrap = 'Marvel_White_ModelYL_Livery_Base.png'
canvas.save(output_base_wrap, 'PNG', optimize=True)

# Also update the official wrap file so it can be previewed/tested directly
output_official = 'Marvel_White_ModelYL.png'
canvas.save(output_official, 'PNG', optimize=True)
os.makedirs('Wraps', exist_ok=True)
usb_official = os.path.join('Wraps', 'Marvel_White_ModelYL.png')
canvas.save(usb_official, 'PNG', optimize=True)

f_size = os.path.getsize(output_base_wrap)
print(f"✅ Generated Livery Base: {output_base_wrap} ({f_size} bytes, {f_size / 1024:.1f} KB)")
