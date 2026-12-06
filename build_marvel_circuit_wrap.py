import os
import math
import hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

print("=== Starting Avengers Energy Circuit (复联能量回路) Wrap Production ===")

# -------------------------------------------------------------------
# 1. Base files MD5 verification
# -------------------------------------------------------------------
clean_path = 'Marvel_YL_Clean.png'
wraps_clean_path = 'Wraps/Marvel_YL_Clean.png'
baseline_path = 'ModelYL_Baseline_PureWhite.png'
tpl_path = 'custom-wraps/modely-l/template.png'

def get_md5(p):
    with open(p, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

md5_clean_orig = get_md5(clean_path)
md5_wraps_orig = get_md5(wraps_clean_path)
md5_base_orig = get_md5(baseline_path)
print(f"Verified base files MD5 before start:")
print(f"  {clean_path}: {md5_clean_orig}")
print(f"  {wraps_clean_path}: {md5_wraps_orig}")
print(f"  {baseline_path}: {md5_base_orig}")

clean_img = Image.open(clean_path).convert('RGBA')
tpl_img = Image.open(tpl_path).convert('RGBA')

W, H = 1024, 1024
assert clean_img.size == (W, H)
assert tpl_img.size == (W, H)

# -------------------------------------------------------------------
# 2. Template safety mask and hero protection
# -------------------------------------------------------------------
tpl_arr = np.array(tpl_img)
true_tpl_white = (tpl_arr[:, :, 3] == 255) & (tpl_arr[:, :, 0] > 200)

# Distance transform from template borders
dist = np.zeros((H, W), dtype=int)
curr = true_tpl_white.copy()
for d in range(1, 40):
    curr[1:, :] &= true_tpl_white[:-1, :]
    curr[:-1, :] &= true_tpl_white[1:, :]
    curr[:, 1:] &= true_tpl_white[:, :-1]
    curr[:, :-1] &= true_tpl_white[:, 1:]
    dist[curr] = d
    true_tpl_white = curr.copy()
    if not np.any(curr):
        break

# Restore true_tpl_white
true_tpl_white = (tpl_arr[:, :, 3] == 255) & (tpl_arr[:, :, 0] > 200)

# Extract Hero mask from clean wrap
clean_arr = np.array(clean_img)
hero_mask = (clean_arr[:, :, 3] > 0) & ~((clean_arr[:, :, 0] >= 254) & (clean_arr[:, :, 1] >= 254) & (clean_arr[:, :, 2] >= 254))
num_hero_pixels = np.sum(hero_mask)
print(f"Base hero pixels count: {num_hero_pixels}")

# Dilate hero mask by 14px safety buffer
dilated_hero = hero_mask.copy()
for _ in range(14):
    m = dilated_hero.copy()
    m[:-1, :] |= dilated_hero[1:, :]
    m[1:, :] |= dilated_hero[:-1, :]
    m[:, :-1] |= dilated_hero[:, 1:]
    m[:, 1:] |= dilated_hero[:, :-1]
    dilated_hero = m

# Safe printable mask: inside template white with distance >= 6px and outside hero buffer
safe_mask = (dist >= 6) & (~dilated_hero)
print(f"Total safe circuit printable pixels: {np.sum(safe_mask)}")

# -------------------------------------------------------------------
# 3. Circuit Canvas & Exact Procedural Rendering
# -------------------------------------------------------------------
circuit_canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(circuit_canvas)

# Color Palette:
# 主色海军蓝 #163A63, 辅色电光蓝 #4DB9E8, 少量暖红 #C94854
NAVY = (22, 58, 99, 255)       # #163A63
ELEC = (77, 185, 232, 255)     # #4DB9E8
RED  = (201, 72, 84, 255)      # #C94854
CYAN = (168, 230, 255, 255)    # Core glow accent

def draw_node(x, y, r=2, fill_col=CYAN, outline_col=NAVY):
    d.ellipse([(x - r, y - r), (x + r, y + r)], fill=fill_col, outline=outline_col)

# -------------------------------------------------------------------
# A. HOOD (前机盖, Region 1):
# Arc reactor segmented concentric arcs + flanking aerodynamic guide brackets
# Center of radiation: Iron Man chest arc reactor (512, 230)
# -------------------------------------------------------------------
cx, cy = 512, 230

# Left flanking concentric arcs: theta in [160, 200] deg
# Radius 92px (passes through X ~ 420), Radius 108px (passes through X ~ 405)
for r, col, width in [(92, ELEC, 2), (108, NAVY, 1)]:
    for deg in range(158, 203, 3):
        if (deg // 3) % 4 != 0:
            rad = math.radians(deg)
            px = int(cx + r * math.cos(rad))
            py = int(cy + r * math.sin(rad))
            d.point((px, py), fill=col)
            if width > 1:
                d.point((px + 1, py), fill=col)
                d.point((px, py + 1), fill=col)

# Right flanking concentric arcs: theta in [-20, 20] deg (mirrored)
for r, col, width in [(92, ELEC, 2), (108, NAVY, 1)]:
    for deg in range(-20, 23, 3):
        if (deg // 3) % 4 != 0:
            rad = math.radians(deg)
            px = int(cx + r * math.cos(rad))
            py = int(cy + r * math.sin(rad))
            d.point((px, py), fill=col)
            if width > 1:
                d.point((px + 1, py), fill=col)
                d.point((px, py + 1), fill=col)

# Radial calibration ticks on hood flanks
for ang in [165, 195, -15, 15]:
    rad = math.radians(ang)
    p1 = (cx + 98 * math.cos(rad), cy + 98 * math.sin(rad))
    p2 = (cx + 106 * math.cos(rad), cy + 106 * math.sin(rad))
    col = RED if abs(ang) in [165, 15] else ELEC
    d.line([p1, p2], fill=col, width=2)

# Hood lateral guide brackets
hood_left_pts = [(435, 205), (416, 225), (416, 280), (435, 300)]
d.line(hood_left_pts, fill=NAVY, width=2)
d.line([(412, 230), (412, 275)], fill=ELEC, width=1)
draw_node(435, 205, 2, CYAN, ELEC)
draw_node(435, 300, 2, RED, NAVY)
d.line([(416, 252), (406, 252)], fill=RED, width=2)
draw_node(406, 252, 2, ELEC, NAVY)

# Mirrored to right
hood_right_pts = [(1024 - x, y) for x, y in hood_left_pts]
d.line(hood_right_pts, fill=NAVY, width=2)
d.line([(1024 - 412, 230), (1024 - 412, 275)], fill=ELEC, width=1)
draw_node(1024 - 435, 205, 2, CYAN, ELEC)
draw_node(1024 - 435, 300, 2, RED, NAVY)
d.line([(1024 - 416, 252), (1024 - 406, 252)], fill=RED, width=2)
draw_node(1024 - 406, 252, 2, ELEC, NAVY)

# Hood bottom breath tick (under Iron Man feet Y=324, at Y=344)
d.line([(492, 344), (532, 344)], fill=NAVY, width=1)
d.line([(505, 341), (505, 347)], fill=RED, width=2)
d.line([(519, 341), (519, 347)], fill=RED, width=2)
draw_node(512, 344, 2, CYAN, ELEC)

# -------------------------------------------------------------------
# B. FRONT NOSE / BUMPER (前脸 / 前保险杠, Region 2: X in [240, 787], Y in [22, 130])
# Symmetrical aerodynamic flowlines & central tech bracket
# -------------------------------------------------------------------
# Center tech bracket at (512, 72)
d.line([(488, 72), (504, 72)], fill=NAVY, width=2)
d.line([(520, 72), (536, 72)], fill=NAVY, width=2)
draw_node(512, 72, 3, CYAN, ELEC)
d.line([(512, 65), (512, 69)], fill=RED, width=2)
d.line([(512, 75), (512, 79)], fill=RED, width=2)

# Left aerodynamic flowlines
f_left_1 = [(475, 72), (430, 72), (370, 80), (330, 84)]
f_left_2 = [(465, 76), (432, 76), (374, 84), (340, 88)]
d.line(f_left_1, fill=ELEC, width=2)
d.line(f_left_2, fill=NAVY, width=1)
for tx, ty in [(450, 72), (420, 73), (385, 79), (355, 83)]:
    col = RED if tx == 420 else ELEC
    d.line([(tx, ty - 3), (tx, ty + 3)], fill=col, width=1)
draw_node(330, 84, 3, ELEC, NAVY)

# Right aerodynamic flowlines (mirrored)
f_right_1 = [(1024 - x, y) for x, y in f_left_1]
f_right_2 = [(1024 - x, y) for x, y in f_left_2]
d.line(f_right_1, fill=ELEC, width=2)
d.line(f_right_2, fill=NAVY, width=1)
for tx, ty in [(450, 72), (420, 73), (385, 79), (355, 83)]:
    rx = 1024 - tx
    col = RED if tx == 420 else ELEC
    d.line([(rx, ty - 3), (rx, ty + 3)], fill=col, width=1)
draw_node(1024 - 330, 84, 3, ELEC, NAVY)

# Lower intake vents at Y=106
d.line([(455, 106), (480, 106)], fill=NAVY, width=2)
d.line([(544, 106), (569, 106)], fill=NAVY, width=2)
d.point([(460, 103), (475, 103), (549, 103), (564, 103)], fill=ELEC)

# -------------------------------------------------------------------
# C. TRUNK & REAR (后备箱与车尾, Region 16 & Region 9)
# -------------------------------------------------------------------
# Region 16: Upper Trunk (Centerline Y=851, X centered at 512)
t_cx, t_cy = 512, 851
# Circular energy core
d.ellipse([(t_cx - 8, t_cy - 8), (t_cx + 8, t_cy + 8)], outline=NAVY, width=2)
d.ellipse([(t_cx - 5, t_cy - 5), (t_cx + 5, t_cy + 5)], outline=ELEC, width=1)
d.ellipse([(t_cx - 2, t_cy - 2), (t_cx + 2, t_cy + 2)], fill=CYAN)
d.line([(t_cx, t_cy - 10), (t_cx, t_cy - 8)], fill=RED, width=2)
d.line([(t_cx, t_cy + 8), (t_cx, t_cy + 10)], fill=RED, width=2)

# Left trunk circuit with stepped jog
trunk_l1 = [(498, 851), (460, 851), (445, 855), (405, 855)]
trunk_l2 = [(458, 848), (415, 848)]
d.line(trunk_l1, fill=ELEC, width=2)
d.line(trunk_l2, fill=NAVY, width=1)
d.line([(430, 852), (430, 858)], fill=RED, width=2)
d.line([(475, 849), (475, 853)], fill=ELEC, width=1)
draw_node(405, 855, 3, CYAN, NAVY)
# Outward tapering dots
d.point([(395, 855), (385, 855)], fill=ELEC)

# Right trunk circuit (mirrored)
trunk_r1 = [(1024 - x, y) for x, y in trunk_l1]
trunk_r2 = [(1024 - x, y) for x, y in trunk_l2]
d.line(trunk_r1, fill=ELEC, width=2)
d.line(trunk_r2, fill=NAVY, width=1)
d.line([(1024 - 430, 852), (1024 - 430, 858)], fill=RED, width=2)
d.line([(1024 - 475, 849), (1024 - 475, 853)], fill=ELEC, width=1)
draw_node(1024 - 405, 855, 3, CYAN, NAVY)
d.point([(1024 - 395, 855), (1024 - 385, 855)], fill=ELEC)

# Region 9: Lower Trunk (Y in [910, 997], Center 512, 953)
d.line([(460, 942), (430, 942), (420, 950), (408, 950)], fill=NAVY, width=1)
d.line([(564, 942), (594, 942), (604, 950), (616, 950)], fill=NAVY, width=1)
d.line([(445, 939), (445, 945)], fill=ELEC, width=2)
d.line([(579, 939), (579, 945)], fill=ELEC, width=2)
draw_node(408, 950, 2, RED, NAVY)
draw_node(616, 950, 2, RED, NAVY)

# -------------------------------------------------------------------
# D. SIDE DOORS & ROCKER RHYTHM LINES (两侧车门与分段门槛节奏线)
# -------------------------------------------------------------------
# 1. Left Front Door (Region 3: X in [26, 189], Y in [277, 521])
# Rocker lines at X=40, Y in [310, 495] (stops before Y=516!)
d.line([(40, 310), (40, 355)], fill=ELEC, width=2)
d.line([(40, 370), (40, 435)], fill=ELEC, width=2)
d.line([(37, 400), (43, 400)], fill=RED, width=2)
d.line([(40, 450), (40, 490)], fill=ELEC, width=2)
draw_node(40, 490, 2, CYAN, NAVY)

# Left Front Door Spacing circuits (Front of Spider-Man Y=295, Rear Y=485)
d.line([(70, 295), (130, 295)], fill=ELEC, width=2)
d.line([(100, 291), (100, 299)], fill=RED, width=1)
draw_node(70, 295, 2, CYAN, NAVY)

d.line([(70, 485), (130, 485)], fill=ELEC, width=2)
d.line([(100, 481), (100, 489)], fill=RED, width=1)
draw_node(130, 485, 2, CYAN, NAVY)

# 2. Left Rear Door (Region 6: X in [22, 209], Y in [516, 736])
# Rocker lines at X=31, Y in [535, 680] (starts after Y=516!)
d.line([(31, 535), (31, 575)], fill=ELEC, width=2)
draw_node(31, 535, 2, CYAN, NAVY)
d.line([(31, 590), (31, 640)], fill=ELEC, width=2)
d.line([(28, 615), (34, 615)], fill=RED, width=2)
d.line([(31, 650), (31, 680)], fill=ELEC, width=2)
draw_node(31, 680, 2, RED, NAVY)

# Left Rear Door Spacing circuits (Front of Cap Y=535, Rear Y=705)
d.line([(75, 535), (135, 535)], fill=ELEC, width=2)
d.line([(105, 531), (105, 539)], fill=RED, width=1)
draw_node(75, 535, 2, CYAN, NAVY)

d.line([(75, 705), (135, 705)], fill=ELEC, width=2)
d.line([(105, 701), (105, 709)], fill=RED, width=1)
draw_node(135, 705, 2, CYAN, NAVY)

# 3. Right Front Door (Region 4: X in [841, 1003], Y in [277, 521])
# Rocker lines at X=1024 - 40 = 984, Y in [310, 495]
d.line([(984, 310), (984, 355)], fill=ELEC, width=2)
d.line([(984, 370), (984, 435)], fill=ELEC, width=2)
d.line([(981, 400), (987, 400)], fill=RED, width=2)
d.line([(984, 450), (984, 490)], fill=ELEC, width=2)
draw_node(984, 490, 2, CYAN, NAVY)

# Right Front Door Spacing circuits (Front of Strange Y=295, Rear Y=485)
d.line([(1024 - 130, 295), (1024 - 70, 295)], fill=ELEC, width=2)
d.line([(1024 - 100, 291), (1024 - 100, 299)], fill=RED, width=1)
draw_node(1024 - 70, 295, 2, CYAN, NAVY)

d.line([(1024 - 130, 485), (1024 - 70, 485)], fill=ELEC, width=2)
d.line([(1024 - 100, 481), (1024 - 100, 489)], fill=RED, width=1)
draw_node(1024 - 130, 485, 2, CYAN, NAVY)

# 4. Right Rear Door (Region 5: X in [823, 1007], Y in [516, 738])
# Rocker lines at X=1024 - 31 = 993, Y in [535, 680]
d.line([(993, 535), (993, 575)], fill=ELEC, width=2)
draw_node(993, 535, 2, CYAN, NAVY)
d.line([(993, 590), (993, 640)], fill=ELEC, width=2)
d.line([(990, 615), (996, 615)], fill=RED, width=2)
d.line([(993, 650), (993, 680)], fill=ELEC, width=2)
draw_node(993, 680, 2, RED, NAVY)

# Right Rear Door Spacing circuits (Front of Thor Y=535, Rear Y=705)
d.line([(1024 - 135, 535), (1024 - 75, 535)], fill=ELEC, width=2)
d.line([(1024 - 105, 531), (1024 - 105, 539)], fill=RED, width=1)
draw_node(1024 - 75, 535, 2, CYAN, NAVY)

d.line([(1024 - 135, 705), (1024 - 75, 705)], fill=ELEC, width=2)
d.line([(1024 - 105, 701), (1024 - 105, 709)], fill=RED, width=1)
draw_node(1024 - 135, 705, 2, CYAN, NAVY)

# -------------------------------------------------------------------
# E. A/B/C PILLARS & ROOF RAILS (A/B/C 柱与车顶边轨, Region 13 & 12)
# Low-density micro ticks on white spine
# -------------------------------------------------------------------
pillar_left_nodes = [
    (200, 269), (250, 294), (300, 314), (360, 329), (420, 340), (480, 348), (540, 350), (600, 350)
]
for idx, (py, px) in enumerate(pillar_left_nodes):
    col = RED if idx in [2, 5] else ELEC
    d.line([(px - 4, py), (px + 4, py)], fill=col, width=2)
    draw_node(px, py, 1, CYAN, NAVY)
    # Mirrored right pillar (Region 12)
    rx = 1024 - px
    d.line([(rx - 4, py), (rx + 4, py)], fill=col, width=2)
    draw_node(rx, py, 1, CYAN, NAVY)

# -------------------------------------------------------------------
# F. FRONT & REAR FENDERS (前后翼子板, Region 10/11 & Region 8/7)
# -------------------------------------------------------------------
# Left Front Fender (Region 10)
d.line([(178, 170), (178, 220)], fill=NAVY, width=1)
d.line([(178, 195), (172, 195)], fill=RED, width=2)
draw_node(178, 170, 2, ELEC, NAVY)
draw_node(178, 220, 2, ELEC, NAVY)

# Right Front Fender (mirrored)
d.line([(1024 - 178, 170), (1024 - 178, 220)], fill=NAVY, width=1)
d.line([(1024 - 178, 195), (1024 - 172, 195)], fill=RED, width=2)
draw_node(1024 - 178, 170, 2, ELEC, NAVY)
draw_node(1024 - 178, 220, 2, ELEC, NAVY)

# Left Rear Fender (Region 8)
d.line([(186, 800), (186, 850)], fill=NAVY, width=1)
d.line([(186, 825), (180, 825)], fill=RED, width=2)
draw_node(186, 800, 2, ELEC, NAVY)
draw_node(186, 850, 2, ELEC, NAVY)

# Right Rear Fender (mirrored)
d.line([(1024 - 186, 800), (1024 - 186, 850)], fill=NAVY, width=1)
d.line([(1024 - 186, 825), (1024 - 180, 825)], fill=RED, width=2)
draw_node(1024 - 186, 800, 2, ELEC, NAVY)
draw_node(1024 - 186, 850, 2, ELEC, NAVY)

# -------------------------------------------------------------------
# 4. Strict Validation & Mask Clipping
# -------------------------------------------------------------------
circuit_arr = np.array(circuit_canvas)
circuit_drawn = circuit_arr[:, :, 3] > 0
print(f"Total raw circuit pixels drawn: {np.sum(circuit_drawn)}")

# Safety clipping against safe_mask
invalid_circuit_pixels = circuit_drawn & (~safe_mask)
print(f"Raw circuit invalid pixels (touching edge/hero): {np.sum(invalid_circuit_pixels)}")

# Zero-out any invalid pixel (Zero-tolerance guardrail)
circuit_arr[~safe_mask] = 0
clean_circuit_img = Image.fromarray(circuit_arr)

# -------------------------------------------------------------------
# 5. Composite onto Clean Wrap Base
# -------------------------------------------------------------------
final_wrap = clean_img.copy()
final_wrap.alpha_composite(clean_circuit_img)

out_wrap_path = 'Marvel_YL_Circuit.png'
final_wrap.save(out_wrap_path, format='PNG', optimize=True)
print(f"Successfully generated: {out_wrap_path}")

# -------------------------------------------------------------------
# 6. Generate Template Inspection Overlay
# -------------------------------------------------------------------
final_wrap_rgb = np.array(final_wrap.convert('RGB'))
tpl_white_bg = Image.new('RGBA', (W, H), (255, 255, 255, 255))
tpl_white_bg.alpha_composite(tpl_img)
tpl_rgb = np.array(tpl_white_bg.convert('RGB'))

# Overlay blend formula (40% template on top of wrap)
overlay_arr = np.clip(np.round(0.6 * final_wrap_rgb.astype(float) + 0.4 * tpl_rgb.astype(float)), 0, 255).astype(np.uint8)
overlay_img = Image.fromarray(overlay_arr)

out_overlay_path = 'inspect_circuit_overlay.png'
overlay_img.save(out_overlay_path, format='PNG', optimize=True)
print(f"Successfully generated: {out_overlay_path}")

# -------------------------------------------------------------------
# 7. Verification of all criteria
# -------------------------------------------------------------------
final_arr = np.array(final_wrap)
final_colored = (final_arr[:, :, 3] > 0) & ~((final_arr[:, :, 0] >= 254) & (final_arr[:, :, 1] >= 254) & (final_arr[:, :, 2] >= 254))

overflow_pixels = np.sum(final_colored & ~true_tpl_white)
print(f"Verification - Overflow pixels outside template white: {overflow_pixels}")
assert overflow_pixels == 0

# Check hero pixel preservation
hero_clean_pixels = clean_arr[hero_mask]
hero_final_pixels = final_arr[hero_mask]
hero_diff = np.max(np.abs(hero_clean_pixels.astype(int) - hero_final_pixels.astype(int)))
print(f"Verification - Hero pixel max difference: {hero_diff} (must be 0)")
assert hero_diff == 0

# Check base files hashes
md5_clean_after = get_md5(clean_path)
md5_wraps_after = get_md5(wraps_clean_path)
md5_base_after = get_md5(baseline_path)
print(f"Verification - Base files MD5 after generation:")
assert md5_clean_orig == md5_clean_after
assert md5_wraps_orig == md5_wraps_after
assert md5_base_orig == md5_base_after
print("  All 3 baseline file hashes unchanged: PASS")

# Check file size & name length
wrap_stat = os.stat(out_wrap_path)
print(f"Wrap file size: {wrap_stat.st_size} bytes ({wrap_stat.st_size / 1024:.1f} KB, limit <= 1 MB)")
print(f"Wrap filename length: {len(out_wrap_path)} chars (limit <= 30 chars)")
assert wrap_stat.st_size <= 1048576
assert len(out_wrap_path) <= 30

print("=== Wrap and Overlay successfully generated and verified! ===")
