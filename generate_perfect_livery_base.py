import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

print("=== Generating Enhanced Continuous Livery Foundation (Full Wrap Livery) ===")

W, H = 1024, 1024
canvas = Image.new('RGBA', (W, H), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Palette
C_MARVEL_RED      = (225, 32, 38, 255)
C_MARVEL_RED_DARK = (180, 20, 26, 255)
C_STARK_NAVY      = (22, 36, 66, 255)
C_NAVY_DARK       = (14, 22, 42, 255)
C_TACTICAL_CHARCOAL = (28, 30, 36, 255)
C_SOLAR_GOLD      = (245, 198, 55, 255)
C_GOLD_LIGHT      = (255, 225, 115, 255)
C_SPEED_WHITE     = (255, 255, 255, 245)

font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'
font_en = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

tpl_path = 'custom-wraps/modely-l/template.png'
tpl_img = Image.open(tpl_path)
tpl_alpha = tpl_img.split()[3]

# ==========================================================
# 1. FULL FLANK CONTINUOUS LIVERY (FRONT NOSE TO REAR BUMPER)
# ==========================================================
def draw_flank_livery(draw_obj, is_right=False):
    def map_pt(x, y):
        return (1024 - x, y) if is_right else (x, y)

    def map_poly(pts):
        return [map_pt(x, y) for (x, y) in pts]

    # --- A. Rocker Panel Grounding (门板下沿深色重装包围) ---
    # Continuous from front wheel arch (Y=245) to rear wheel arch (Y=740)
    rocker_poly = [
        (26, 250), (46, 235),
        (56, 745), (32, 755)
    ]
    draw_obj.polygon(map_poly(rocker_poly), fill=C_TACTICAL_CHARCOAL)
    draw_obj.line(map_poly([(48, 240), (56, 745)]), fill=C_MARVEL_RED, width=3)
    draw_obj.line(map_poly([(52, 245), (60, 740)]), fill=C_SOLAR_GOLD, width=1)

    # --- B. Ahead of Front Wheel: Front Corner Wrap (车头前轮之前连贯包角) ---
    # Links front nose (Y=100..200, X=145..205) into front fender
    front_corner_navy = [
        (165, 100), (195, 95),
        (175, 220), (145, 225)
    ]
    draw_obj.polygon(map_poly(front_corner_navy), fill=C_STARK_NAVY)

    front_corner_red = [
        (175, 100), (205, 95),
        (190, 220), (160, 225)
    ]
    draw_obj.polygon(map_poly(front_corner_red), fill=C_MARVEL_RED)
    draw_obj.line(map_poly([(205, 95), (190, 220)]), fill=C_SOLAR_GOLD, width=2)

    # --- C. Behind Rear Wheel: Rear Quarter & Bumper Wrap (后轮之后延伸包角) ---
    # Wraps rear haunches (Y=760..880, X=140..215)
    rear_haunch_navy = [
        (135, 755), (165, 750),
        (205, 875), (175, 880)
    ]
    draw_obj.polygon(map_poly(rear_haunch_navy), fill=C_STARK_NAVY)

    rear_haunch_red = [
        (150, 755), (180, 750),
        (220, 875), (190, 880)
    ]
    draw_obj.polygon(map_poly(rear_haunch_red), fill=C_MARVEL_RED)
    draw_obj.line(map_poly([(180, 750), (220, 875)]), fill=C_SOLAR_GOLD, width=2)

    # --- D. Main Body Sweeping Primary Livery Bands (贯穿式战术动感主色带) ---
    # Connects continuously across Front Fender -> Front Door -> Rear Door -> Rear Haunch
    # Seamless transition at B-pillar seam (Y=505..515): slope and height match perfectly!
    
    # Primary Stark Navy Foundation
    navy_pts = [
        (145, 225), (175, 220),
        (75, 250), (60, 340),
        (52, 480), (68, 510),  # Front door side of seam
        (72, 515), (105, 700), # Rear door side of seam
        (135, 755), (165, 750),
        (140, 765), (120, 710),
        (90, 515),  (85, 510),
        (45, 480),  (40, 340)
    ]
    draw_obj.polygon(map_poly([
        (65, 245), (145, 225), (175, 220), (88, 240),
        (95, 380), (110, 508), (112, 515), (155, 710),
        (165, 750), (135, 755),
        (95, 700), (68, 515), (66, 508), (48, 480), (45, 340)
    ]), fill=C_STARK_NAVY)

    # Primary Marvel Crimson Hero Band
    draw_obj.polygon(map_poly([
        (85, 240), (160, 225), (190, 220), (105, 235),
        (118, 380), (138, 508), (140, 515), (180, 700),
        (180, 750), (150, 755),
        (135, 700), (108, 515), (106, 508), (75, 380)
    ]), fill=C_MARVEL_RED)

    # High-Speed Solar Gold Accent Edge & Crisp White Highlights
    gold_spine = [
        (190, 220), (105, 235), (120, 380), (140, 508), (142, 515), (182, 700), (180, 750), (220, 875)
    ]
    draw_obj.line(map_poly(gold_spine), fill=C_SOLAR_GOLD, width=3)
    draw_obj.line(map_poly([(x + 2, y) for (x, y) in gold_spine]), fill=C_SPEED_WHITE, width=1)

    # Dynamic aero chevron slashes (///)
    for off_y in [-25, 0, 25]:
        draw_obj.line(map_poly([(60, 280 + off_y), (105, 250 + off_y)]), fill=C_SOLAR_GOLD, width=2)

    for i, off_y in enumerate([0, 30, 60]):
        slash_poly = [
            (95, 590 + off_y), (145, 550 + off_y),
            (150, 555 + off_y), (100, 595 + off_y)
        ]
        col = C_MARVEL_RED if i == 0 else (C_STARK_NAVY if i == 1 else C_SOLAR_GOLD)
        draw_obj.polygon(map_poly(slash_poly), fill=col)

    # Waistline speed pinstripe
    waist_line = [
        (175, 100), (145, 225), (75, 340), (95, 460), (115, 570), (140, 690), (170, 790), (205, 875)
    ]
    draw_obj.line(map_poly(waist_line), fill=C_SPEED_WHITE, width=2)
    draw_obj.line(map_poly([(x - 2, y) for (x, y) in waist_line]), fill=C_MARVEL_RED_DARK, width=1)

    # Technical Aero Tag on Rocker
    tag_im = Image.new('RGBA', (320, 22), (0, 0, 0, 0))
    t_draw = ImageDraw.Draw(tag_im)
    t_draw.text((0, 2), "MARVEL RACING // AVENGERS TACTICAL SPEC", font=get_font(font_en, 9), fill=C_SPEED_WHITE)
    rot_angle = 90 if is_right else -90
    tag_rot = tag_im.rotate(rot_angle, expand=True)
    if is_right:
        art_layer.alpha_composite(tag_rot, (970, 420))
    else:
        art_layer.alpha_composite(tag_rot, (38, 420))

draw_flank_livery(draw, is_right=False)
draw_flank_livery(draw, is_right=True)

# ==========================================================
# 2. FRONT HOOD RACING LIVERY (SEAMLESS NOSE CONNECTION)
# ==========================================================
print("2. Front Hood racing stripes with front nose connection...")
# Symmetrical dual racing stripes extending from front bumper nose (Y=50) to cowl (Y=325)
hood_navy_left = [
    (455, 50), (470, 50),
    (465, 325), (445, 325)
]
draw.polygon(hood_navy_left, fill=C_STARK_NAVY)

hood_red_left = [
    (472, 50), (500, 50),
    (495, 325), (468, 325)
]
draw.polygon(hood_red_left, fill=C_MARVEL_RED)
draw.line([(500, 50), (495, 325)], fill=C_SOLAR_GOLD, width=2)
draw.line([(455, 50), (445, 325)], fill=C_GOLD_LIGHT, width=1)

# Right half (symmetrical across 512):
hood_navy_right = [(1024 - x, y) for (x, y) in hood_navy_left]
draw.polygon(hood_navy_right, fill=C_STARK_NAVY)

hood_red_right = [(1024 - x, y) for (x, y) in hood_red_left]
draw.polygon(hood_red_right, fill=C_MARVEL_RED)
draw.line([(1024 - 500, 50), (1024 - 495, 325)], fill=C_SOLAR_GOLD, width=2)
draw.line([(1024 - 455, 50), (1024 - 445, 325)], fill=C_GOLD_LIGHT, width=1)

# Front Nose Chevron / Arrow (车头导流箭头)
front_arrow_poly = [
    (512, 95), (540, 68), (535, 62), (512, 82), (489, 62), (484, 68)
]
draw.polygon(front_arrow_poly, fill=C_SOLAR_GOLD)

# Cowl Aero Trim
draw.line([(435, 325), (589, 325)], fill=C_TACTICAL_CHARCOAL, width=3)
draw.line([(445, 328), (579, 328)], fill=C_MARVEL_RED, width=1)

# ==========================================================
# 3. REAR TRUNK & BUMPER CONTINUOUS LIVERY
# ==========================================================
print("3. Rear trunk & bumper aero stripes...")
draw.polygon([(350, 910), (674, 910), (680, 935), (344, 935)], fill=C_STARK_NAVY)
draw.polygon([(355, 938), (669, 938), (662, 958), (362, 958)], fill=C_MARVEL_RED)
draw.line([(344, 935), (680, 935)], fill=C_SOLAR_GOLD, width=2)
draw.line([(362, 958), (662, 958)], fill=C_SPEED_WHITE, width=1)

# ==========================================================
# 4. COMPOSITING & ALPHA MASK APPLICATION
# ==========================================================
print("4. Applying official Model Y L Alpha mask...")
canvas.alpha_composite(art_layer)
canvas.putalpha(tpl_alpha)

output_base_wrap = 'Marvel_White_ModelYL_Livery_Base.png'
canvas.save(output_base_wrap, 'PNG', optimize=True)

output_official = 'Marvel_White_ModelYL.png'
canvas.save(output_official, 'PNG', optimize=True)

os.makedirs('Wraps', exist_ok=True)
usb_official = os.path.join('Wraps', 'Marvel_White_ModelYL.png')
canvas.save(usb_official, 'PNG', optimize=True)

f_size = os.path.getsize(output_base_wrap)
print(f"✅ Generated Enhanced Livery Base: {output_base_wrap} ({f_size} bytes, {f_size / 1024:.1f} KB)")
