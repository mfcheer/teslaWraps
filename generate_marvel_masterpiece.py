import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# 1. Load official template
tpl_path = 'custom-wraps/modely-l/template.png'
tpl = Image.open(tpl_path).convert('RGBA')
tpl_w, tpl_h = tpl.size
tpl_arr = np.array(tpl)
tpl_alpha = tpl.split()[-1]

# Canvas setup - crisp white base
base_layer = Image.new('RGBA', (tpl_w, tpl_h), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Fonts
font_impact = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
font_narrow = '/System/Library/Fonts/Supplemental/Arial Narrow Bold.ttf'
font_marker = '/System/Library/Fonts/MarkerFelt.ttc'

# Colors
C_RED = (229, 37, 33, 255)       # Marvel Red #E52521
C_GOLD = (255, 215, 0, 255)      # Stark Gold #FFD700
C_CYAN = (0, 210, 255, 255)      # Arc Reactor Cyan
C_DARK = (18, 22, 30, 255)       # Comic Dark Ink
C_SLATE = (65, 75, 90, 255)      # Muted slate
C_WHITE = (255, 255, 255, 255)
C_HALFTONE = (229, 37, 33, 40)
C_CYAN_DOT = (0, 210, 255, 35)

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def load_and_trim(path):
    if not os.path.exists(path):
        return None
    im = Image.open(path).convert('RGBA')
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    return im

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

def draw_halftone_grid(target_draw, x1, y1, x2, y2, dot_r=2, spacing=8, color=C_HALFTONE):
    for x in range(x1, x2, spacing):
        for y in range(y1, y2, spacing):
            target_draw.ellipse([x - dot_r, y - dot_r, x + dot_r, y + dot_r], fill=color)

def draw_speed_burst(target_draw, cx, cy, inner_r, outer_r, num_rays=28, color=(255, 215, 0, 70), angle_span=(0, 360)):
    min_a, max_a = angle_span
    step = (max_a - min_a) / num_rays
    for i in range(num_rays):
        a = math.radians(min_a + i * step)
        a_w = math.radians(min_a + i * step + step * 0.45)
        x2 = cx + outer_r * math.cos(a)
        y2 = cy + outer_r * math.sin(a)
        x3 = cx + outer_r * math.cos(a_w)
        y3 = cy + outer_r * math.sin(a_w)
        target_draw.polygon([(cx, cy), (x2, y2), (x3, y3)], fill=color)

def make_comic_burst(text, font_size=20, text_color=C_RED, bg_color=C_GOLD, border_color=C_DARK, num_points=12):
    font = get_font(font_impact, font_size)
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    w = max(tw + 32, 64)
    h = max(th + 22, 42)
    
    img = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = (w + 24) // 2, (h + 24) // 2
    
    rx = w / 2
    ry = h / 2
    pts = []
    for i in range(num_points * 2):
        angle = i * math.pi / num_points
        r_scale = 1.0 if (i % 2 == 0) else 0.65
        px = cx + rx * r_scale * math.cos(angle)
        py = cy + ry * r_scale * math.sin(angle)
        pts.append((px, py))
    
    # Shadow
    shadow_pts = [(x + 2, y + 2) for (x, y) in pts]
    d.polygon(shadow_pts, fill=(0, 0, 0, 140))
    # Outer star
    d.polygon(pts, fill=bg_color, outline=border_color, width=2)
    # Text
    tx = cx - tw // 2
    ty = cy - th // 2 - 2
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            d.text((tx + dx, ty + dy), text, font=font, fill=border_color)
    d.text((tx, ty), text, font=font, fill=text_color)
    return img

def make_marvel_badge(w=110, h=40):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, w - 1, h - 1], fill=(0, 0, 0, 120))
    d.rectangle([0, 0, w - 3, h - 3], fill=C_RED, outline=C_DARK, width=1)
    font = get_font(font_narrow, int(h * 0.72))
    text = "MARVEL"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((w - 3 - tw) // 2, (h - 3 - th) // 2 - 2), text, font=font, fill=C_WHITE)
    return img

def make_avengers_badge(size=40):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([2, 2, size - 1, size - 1], fill=(0, 0, 0, 100))
    d.ellipse([0, 0, size - 3, size - 3], fill=C_DARK, outline=C_GOLD, width=2)
    font = get_font(font_impact, int(size * 0.62))
    text = "A"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((size - 3 - tw) // 2 + 1, (size - 3 - th) // 2 - 2), text, font=font, fill=C_WHITE)
    d.polygon([(size//2 - 6, size//2 + 2), (size - 7, size//2 - 4), (size//2 - 6, size//2 - 1)], fill=C_RED)
    return img

# ==========================================
# 2. FRONT BUMPER & HOOD (前杠与前机盖)
# ==========================================
print("Compositing Hood & Front Bumper...")

# Subtle halftone dots on outer hood shoulders
draw_halftone_grid(draw, 375, 150, 440, 310, dot_r=2, spacing=8, color=(229, 37, 33, 35))
draw_halftone_grid(draw, 584, 150, 649, 310, dot_r=2, spacing=8, color=(229, 37, 33, 35))

# Radiating energy burst behind Iron Man (centered at arc reactor cy=245)
draw_speed_burst(draw, 512, 245, inner_r=35, outer_r=210, num_rays=32, color=(255, 215, 0, 45))
draw_speed_burst(draw, 512, 245, inner_r=20, outer_r=160, num_rays=16, color=(0, 210, 255, 40))

# Aero dynamic guide lines along hood creases
for s in [-1, 1]:
    cx_offset = 512 + s * 110
    draw.line([(cx_offset, 160), (cx_offset - s * 15, 260), (cx_offset - s * 25, 360)], fill=C_DARK, width=2)
    draw.line([(cx_offset - s * 4, 160), (cx_offset - s * 19, 260), (cx_offset - s * 29, 360)], fill=C_RED, width=1)

# Lower front bumper: Bold comic "MARVEL COMICS" lettering curved/centered at y=48
font_bumper = get_font(font_impact, 22)
bumper_text = "MARVEL COMICS"
bbox_b = font_bumper.getbbox(bumper_text)
btw = bbox_b[2] - bbox_b[0]
btx = (tpl_w - btw) // 2
bty = 48
# text outline
for dx in [-2, -1, 0, 1, 2]:
    for dy in [-2, -1, 0, 1, 2]:
        draw.text((btx + dx, bty + dy), bumper_text, font=font_bumper, fill=C_DARK)
draw.text((btx, bty), bumper_text, font=font_bumper, fill=C_RED)

# Front splitter sport accents
draw.polygon([(440, 35), (512, 39), (584, 35), (584, 31), (512, 35), (440, 31)], fill=C_RED)

# Main Hero on Hood: High-res Iron Man (High-impact visual center)
ironman_hood = load_and_trim('assets_hires/ironman_hood.png')
# Place generously across hood: max_w=285, max_h=230, center=(512, 255)
place_image(art_layer, ironman_hood, 512, 255, 285, 230)

# Classic Marvel Red Box Badge at top center of hood
marvel_badge_hood = make_marvel_badge(96, 34)
place_image(art_layer, marvel_badge_hood, 512, 142, 96, 34)

# ==========================================
# 3. LEFT FLANK (左侧车身：门板、车顶拱线、下侧裙)
# ==========================================
print("Compositing Left Flank...")

# Left Doors: rotate -90 degrees (head to +X / roof, feet to -X / ground)
# Pop-art Ben-Day dots on left flank background
draw_halftone_grid(draw, 50, 260, 175, 460, dot_r=2, spacing=9, color=C_HALFTONE)
draw_halftone_grid(draw, 50, 480, 175, 670, dot_r=2, spacing=9, color=C_CYAN_DOT)

# Left Front Door: Spider-Man (dynamic swinging) & Doctor Strange
spiderman_swing = load_and_trim('assets_hires/spiderman_swing.png')
doctor_strange = load_and_trim('assets_hires/doctor-strange_1.png')

# Large, dynamic character placement (height in 3D is along X, length is along Y)
# Spidey: center cx=112, cy=330, size 135 tall x 125 wide
place_image(art_layer, spiderman_swing, 112, 330, 135, 125, rotate_angle=-90)

# Doctor Strange: center cx=110, cy=425, size 130 tall x 115 wide
place_image(art_layer, doctor_strange, 110, 425, 130, 115, rotate_angle=-90)

# Comic sound effect burst "THWIP!" for Spider-Man
burst_thwip = make_comic_burst("THWIP!", font_size=17, text_color=C_RED, bg_color=C_GOLD, num_points=10)
place_image(art_layer, burst_thwip, 145, 290, 60, 42, rotate_angle=-90)

# Left Rear Door: Captain America (vibranium shield forward) & Thor (Mjolnir lightning)
cap_shield = load_and_trim('assets_hires/cap_shield.png')
thor_hammer = load_and_trim('assets_hires/thor_1.png')

# Cap: center cx=112, cy=535, size 135 tall x 125 wide
place_image(art_layer, cap_shield, 112, 535, 135, 125, rotate_angle=-90)

# Thor: center cx=110, cy=635, size 138 tall x 120 wide
place_image(art_layer, thor_hammer, 110, 635, 138, 120, rotate_angle=-90)

# Comic sound effect burst "BOOM!" for Cap/Thor
burst_boom = make_comic_burst("BOOM!", font_size=18, text_color=C_WHITE, bg_color=C_RED, num_points=12)
place_image(art_layer, burst_boom, 145, 595, 62, 42, rotate_angle=-90)

# Left Rocker Panel (车底侧裙 x=38~46, y=260~680)
# Sleek tactical racing band with text
draw.rectangle([40, 260, 46, 680], fill=C_DARK)
draw.rectangle([44, 260, 46, 680], fill=C_RED)
font_rocker = get_font(font_impact, 11)
rocker_img_left = Image.new('RGBA', (380, 20), (0, 0, 0, 0))
d_rl = ImageDraw.Draw(rocker_img_left)
d_rl.text((5, 2), "STARK INDUSTRIES // AVENGERS INITIATIVE", font=font_rocker, fill=C_DARK)
d_rl.polygon([(350, 4), (365, 4), (355, 16), (340, 16)], fill=C_RED)
rocker_rot_left = rocker_img_left.rotate(-90, expand=True)
art_layer.alpha_composite(rocker_rot_left, (25, 280))

# Left Roof Arch & Pillars (A-Pillar, Roof Arch, C-Pillar x=185~225, y=140~760)
# Pop-art dots and mini stars running along the roofline (just like Shin-chan's crayons!)
for py in range(160, 750, 28):
    # Curve profile for roof arch
    px = int(195 + 15 * math.sin((py - 160) / 590 * math.pi))
    draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=C_RED)
    draw.ellipse([px + 8 - 1, py + 12 - 1, px + 8 + 1, py + 12 + 1], fill=C_GOLD)

# Micro badges along Left C-Pillar & A-Pillar
badge_a_left = make_avengers_badge(28)
place_image(art_layer, badge_a_left, 195, 230, 28, 28, rotate_angle=-90)
place_image(art_layer, badge_a_left, 195, 710, 28, 28, rotate_angle=-90)

burst_pow_left = make_comic_burst("POW!", font_size=13, text_color=C_DARK, bg_color=C_CYAN, num_points=8)
place_image(art_layer, burst_pow_left, 205, 470, 45, 30, rotate_angle=-90)

# ==========================================
# 4. RIGHT FLANK (右侧车身：门板、车顶拱线、下侧裙)
# ==========================================
print("Compositing Right Flank...")

# Right Doors: rotate 90 degrees (head to -X / roof, feet to +X / ground)
draw_halftone_grid(draw, 849, 260, 974, 460, dot_r=2, spacing=9, color=C_HALFTONE)
draw_halftone_grid(draw, 849, 480, 974, 670, dot_r=2, spacing=9, color=C_CYAN_DOT)

# Right Front Door: Deadpool (guns blazing) & Iron Man (flying repulsor)
deadpool_guns = load_and_trim('assets_hires/deadpool_guns.png')
ironman_action = load_and_trim('assets_hires/ironman_action.png')

# Deadpool: center cx=912, cy=330, size 135 tall x 125 wide
place_image(art_layer, deadpool_guns, 912, 330, 135, 125, rotate_angle=90)

# Iron Man: center cx=914, cy=425, size 135 tall x 125 wide
place_image(art_layer, ironman_action, 914, 425, 135, 125, rotate_angle=90)

# Comic sound effect burst "BANG!" for Deadpool
burst_bang = make_comic_burst("BANG!", font_size=17, text_color=C_WHITE, bg_color=C_RED, num_points=10)
place_image(art_layer, burst_bang, 878, 290, 60, 42, rotate_angle=90)

# Right Rear Door: Hulk (smashing roar) & Black Panther (vibranium claws)
hulk_smash = load_and_trim('assets_hires/hulk_smash.png')
black_panther = load_and_trim('assets_hires/black-panther_1.png')

# Hulk: center cx=914, cy=535, size 145 tall x 135 wide
place_image(art_layer, hulk_smash, 914, 535, 145, 135, rotate_angle=90)

# Black Panther: center cx=912, cy=635, size 135 tall x 120 wide
place_image(art_layer, black_panther, 912, 635, 135, 120, rotate_angle=90)

# Comic sound effect burst "SMASH!" for Hulk
burst_smash = make_comic_burst("SMASH!", font_size=18, text_color=C_DARK, bg_color=C_GOLD, num_points=12)
place_image(art_layer, burst_smash, 878, 595, 68, 44, rotate_angle=90)

# Right Rocker Panel (x=978~984, y=260~680)
draw.rectangle([978, 260, 984, 680], fill=C_DARK)
draw.rectangle([978, 260, 980, 680], fill=C_RED)
rocker_img_right = Image.new('RGBA', (380, 20), (0, 0, 0, 0))
d_rr = ImageDraw.Draw(rocker_img_right)
d_rr.text((5, 2), "EARTH'S MIGHTIEST HEROES // TACTICAL LIVERY", font=font_rocker, fill=C_DARK)
d_rr.polygon([(350, 4), (365, 4), (355, 16), (340, 16)], fill=C_RED)
rocker_rot_right = rocker_img_right.rotate(90, expand=True)
art_layer.alpha_composite(rocker_rot_right, (986, 280))

# Right Roof Arch & Pillars (x=800~840, y=140~760)
for py in range(160, 750, 28):
    px = int(829 - 15 * math.sin((py - 160) / 590 * math.pi))
    draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=C_RED)
    draw.ellipse([px - 8 - 1, py + 12 - 1, px - 8 + 1, py + 12 + 1], fill=C_GOLD)

# Micro badges along Right C-Pillar & A-Pillar
place_image(art_layer, badge_a_left, 829, 230, 28, 28, rotate_angle=90)
place_image(art_layer, badge_a_left, 829, 710, 28, 28, rotate_angle=90)

burst_zap_right = make_comic_burst("ZAP!", font_size=13, text_color=C_RED, bg_color=C_GOLD, num_points=8)
place_image(art_layer, burst_zap_right, 819, 470, 45, 30, rotate_angle=90)

# ==========================================
# 5. REAR TRUNK (车尾横向微缩英雄阵容贯穿饰条)
# ==========================================
print("Compositing Rear Trunk...")

# Comic filmstrip panel frame across trunk (y=935~965, x=395~629)
draw.rectangle([390, 930, 634, 968], fill=(245, 246, 248, 255), outline=C_DARK, width=2)
draw.line([(390, 928), (634, 928)], fill=C_RED, width=2)
draw.line([(390, 970), (634, 970)], fill=C_DARK, width=2)

# Mini Marvel Red Box Badge centered above strip
marvel_badge_rear = make_marvel_badge(76, 26)
place_image(art_layer, marvel_badge_rear, 512, 915, 76, 26)

# 10 micro-heroes across the strip
roster = [
    'assets_hires/ironman_hood.png',
    'assets_hires/spiderman_swing.png',
    'assets_hires/cap_shield.png',
    'assets_hires/thor_1.png',
    'assets_hires/hulk_smash.png',
    'assets_hires/deadpool_guns.png',
    'assets_hires/black-panther_1.png',
    'assets_hires/doctor-strange_1.png',
    'assets_marvel/black_widow.png',
    'assets_marvel/ant-man-bio.png'
]

start_x = 404
spacing_x = 24
for idx, r_path in enumerate(roster):
    im_r = load_and_trim(r_path)
    cx = start_x + idx * spacing_x
    # Draw micro comic cell divider
    if idx > 0:
        draw.line([(cx - 12, 932), (cx - 12, 966)], fill=(200, 205, 215, 255), width=1)
    place_image(art_layer, im_r, cx, 949, 21, 23)

# ==========================================
# 6. COMPOSITING & ALPHA MASKING
# ==========================================
print("Applying layers and template alpha mask...")

# Composite art over white base
final_img = Image.alpha_composite(base_layer, art_layer)

# Apply official template alpha mask
final_arr = np.array(final_img)
final_arr[:, :, 3] = np.minimum(final_arr[:, :, 3], tpl_arr[:, :, 3])
final_output = Image.fromarray(final_arr)

# Save deliverables
out_main = 'Marvel_White_ModelYL.png'
out_usb = 'Wraps/Marvel_White_ModelYL.png'
os.makedirs('Wraps', exist_ok=True)

final_output.save(out_main, format='PNG', optimize=True)
final_output.save(out_usb, format='PNG', optimize=True)

size_kb = os.path.getsize(out_main) / 1024
print(f"DONE! Saved {out_main} ({final_output.size}), size: {size_kb:.1f} KB")

# Verify size < 1MB
assert size_kb <= 1024, "File size exceeds 1MB!"
