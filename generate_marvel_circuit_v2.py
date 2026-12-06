import os
import math
import hashlib
import numpy as np
from PIL import Image, ImageDraw

print("=== Starting Avengers Energy Circuit V2 (复联能量回路 V2) Wrap Production ===")

clean_path = 'Marvel_YL_Clean.png'
wraps_clean_path = 'Wraps/Marvel_YL_Clean.png'
baseline_path = 'ModelYL_Baseline_PureWhite.png'
v1_circuit_path = 'Marvel_YL_Circuit.png'
tpl_path = 'custom-wraps/modely-l/template.png'

def get_md5(p):
    with open(p, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

md5_clean_orig = get_md5(clean_path)
md5_wraps_orig = get_md5(wraps_clean_path)
md5_base_orig = get_md5(baseline_path)
md5_v1_orig = get_md5(v1_circuit_path)

print(f"Verified base files MD5 before start:")
print(f"  {clean_path}: {md5_clean_orig}")
print(f"  {wraps_clean_path}: {md5_wraps_orig}")
print(f"  {baseline_path}: {md5_base_orig}")
print(f"  {v1_circuit_path}: {md5_v1_orig}")

clean_img = Image.open(clean_path).convert('RGBA')
tpl_img = Image.open(tpl_path).convert('RGBA')

W, H = 1024, 1024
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

true_tpl_white = (tpl_arr[:, :, 3] == 255) & (tpl_arr[:, :, 0] > 200)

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

# Safe mask: inside template white with dist >= 6 and outside hero buffer
safe_mask = (dist >= 6) & (~dilated_hero)
print(f"Total safe circuit printable pixels: {np.sum(safe_mask)}")

circuit_canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(circuit_canvas)

# Color Palette:
NAVY = (22, 58, 99, 255)       # #163A63 (主色海军蓝)
ELEC = (77, 185, 232, 255)     # #4DB9E8 (辅色电光蓝)
RED  = (201, 72, 84, 255)      # #C94854 (少量暖红)
CYAN = (168, 230, 255, 255)    # Core glow accent

def draw_node(x, y, r=2.5, fill_col=CYAN, outline_col=NAVY):
    d.ellipse([(x - r, y - r), (x + r, y + r)], fill=fill_col, outline=outline_col)

# -------------------------------------------------------------------
# A. HOOD (前机盖, Region 1): Concentric Segmented Arc Circuits & Flank Brackets
# -------------------------------------------------------------------
cx, cy = 512, 230

# Left flanking concentric arcs: theta in [158, 202] deg
for r, col, width in [(88, ELEC, 2), (104, NAVY, 2), (120, ELEC, 1)]:
    for deg in range(158, 203, 3):
        if (deg // 3) % 4 != 0:
            rad = math.radians(deg)
            px = int(cx + r * math.cos(rad))
            py = int(cy + r * math.sin(rad))
            d.point((px, py), fill=col)
            if width > 1:
                d.point((px + 1, py), fill=col)
                d.point((px, py + 1), fill=col)

# Right flanking concentric arcs: theta in [-22, 22] deg (mirrored)
for r, col, width in [(88, ELEC, 2), (104, NAVY, 2), (120, ELEC, 1)]:
    for deg in range(-22, 23, 3):
        if (deg // 3) % 4 != 0:
            rad = math.radians(deg)
            px = int(cx + r * math.cos(rad))
            py = int(cy + r * math.sin(rad))
            d.point((px, py), fill=col)
            if width > 1:
                d.point((px + 1, py), fill=col)
                d.point((px, py + 1), fill=col)

# Radial calibration ticks on hood flanks
for ang in [165, 180, 195, -15, 0, 15]:
    rad = math.radians(ang)
    p1 = (cx + 96 * math.cos(rad), cy + 96 * math.sin(rad))
    p2 = (cx + 108 * math.cos(rad), cy + 108 * math.sin(rad))
    col = RED if abs(ang) in [180, 0] else ELEC
    d.line([p1, p2], fill=col, width=2)

# Hood lateral guide brackets
hood_left_pts = [(435, 195), (414, 215), (414, 280), (435, 305)]
d.line(hood_left_pts, fill=NAVY, width=2)
d.line([(410, 222), (410, 275)], fill=ELEC, width=2)
draw_node(435, 195, 3, CYAN, ELEC)
draw_node(435, 305, 3, RED, NAVY)
d.line([(414, 250), (402, 250)], fill=RED, width=2)
draw_node(402, 250, 2.5, ELEC, NAVY)

# Mirrored to right
hood_right_pts = [(1024 - x, y) for x, y in hood_left_pts]
d.line(hood_right_pts, fill=NAVY, width=2)
d.line([(1024 - 410, 222), (1024 - 410, 275)], fill=ELEC, width=2)
draw_node(1024 - 435, 195, 3, CYAN, ELEC)
draw_node(1024 - 435, 305, 3, RED, NAVY)
d.line([(1024 - 414, 250), (1024 - 402, 250)], fill=RED, width=2)
draw_node(1024 - 402, 250, 2.5, ELEC, NAVY)

# Hood top apex tick (above Iron Man head at Y=160)
d.line([(488, 160), (536, 160)], fill=NAVY, width=2)
d.line([(502, 157), (502, 163)], fill=RED, width=2)
d.line([(522, 157), (522, 163)], fill=RED, width=2)
draw_node(512, 160, 2.5, CYAN, ELEC)

# Hood bottom breath tick (under Iron Man feet Y=324, at Y=344)
d.line([(488, 344), (536, 344)], fill=NAVY, width=2)
d.line([(504, 341), (504, 347)], fill=RED, width=2)
d.line([(520, 341), (520, 347)], fill=RED, width=2)
draw_node(512, 344, 2.5, CYAN, ELEC)

# -------------------------------------------------------------------
# B. FRONT NOSE / BUMPER (前脸 / 前保险杠, Region 2: X in [240, 787], Y in [22, 130])
# -------------------------------------------------------------------
# Center tech bracket at (512, 72)
d.line([(484, 72), (502, 72)], fill=NAVY, width=2)
d.line([(522, 72), (540, 72)], fill=NAVY, width=2)
draw_node(512, 72, 3.5, CYAN, ELEC)
d.line([(512, 64), (512, 68)], fill=RED, width=2)
d.line([(512, 76), (512, 80)], fill=RED, width=2)

# Left aerodynamic flowlines (extended for high visibility at car scale)
f_left_1 = [(475, 72), (430, 72), (370, 80), (320, 84), (280, 88)]
f_left_2 = [(465, 76), (432, 76), (374, 84), (325, 88), (285, 92)]
d.line(f_left_1, fill=ELEC, width=2)
d.line(f_left_2, fill=NAVY, width=2)
for tx, ty in [(450, 72), (415, 73), (360, 81), (310, 85)]:
    col = RED if tx == 415 else ELEC
    d.line([(tx, ty - 3), (tx, ty + 3)], fill=col, width=2)
draw_node(280, 88, 3.5, ELEC, NAVY)

# Right aerodynamic flowlines (mirrored)
f_right_1 = [(1024 - x, y) for x, y in f_left_1]
f_right_2 = [(1024 - x, y) for x, y in f_left_2]
d.line(f_right_1, fill=ELEC, width=2)
d.line(f_right_2, fill=NAVY, width=2)
for tx, ty in [(450, 72), (415, 73), (360, 81), (310, 85)]:
    rx = 1024 - tx
    col = RED if tx == 415 else ELEC
    d.line([(rx, ty - 3), (rx, ty + 3)], fill=col, width=2)
draw_node(1024 - 280, 88, 3.5, ELEC, NAVY)

# Lower intake vents at Y=106
d.line([(445, 106), (485, 106)], fill=NAVY, width=2)
d.line([(539, 106), (579, 106)], fill=NAVY, width=2)
d.line([(465, 103), (465, 109)], fill=RED, width=2)
d.line([(559, 103), (559, 109)], fill=RED, width=2)
draw_node(445, 106, 2.5, ELEC, NAVY)
draw_node(579, 106, 2.5, ELEC, NAVY)

# -------------------------------------------------------------------
# C. FRONT FENDERS (前翼子板, Region 10 & Region 11: Y in [15, 276])
# Enhanced dual-trace aerodynamic wheel arch flow
# -------------------------------------------------------------------
# Left Front Fender (Region 10: X in [30, 242])
ff_l1 = [(195, 90), (185, 130), (180, 180), (168, 230)]
ff_l2 = [(190, 100), (180, 140), (175, 180), (162, 225)]
d.line(ff_l1, fill=NAVY, width=2)
d.line(ff_l2, fill=ELEC, width=2)
draw_node(195, 90, 3, CYAN, NAVY)
draw_node(168, 230, 3, RED, NAVY)
# Ticks
for fy, fx in [(130, 182), (180, 178)]:
    col = RED if fy == 180 else ELEC
    d.line([(fx - 4, fy), (fx + 4, fy)], fill=col, width=2)

# Right Front Fender (Region 11: mirrored)
ff_r1 = [(1024 - x, y) for x, y in ff_l1]
ff_r2 = [(1024 - x, y) for x, y in ff_l2]
d.line(ff_r1, fill=NAVY, width=2)
d.line(ff_r2, fill=ELEC, width=2)
draw_node(1024 - 195, 90, 3, CYAN, NAVY)
draw_node(1024 - 168, 230, 3, RED, NAVY)
for fy, fx in [(130, 182), (180, 178)]:
    rx = 1024 - fx
    col = RED if fy == 180 else ELEC
    d.line([(rx - 4, fy), (rx + 4, fy)], fill=col, width=2)

# -------------------------------------------------------------------
# D. REAR FENDERS / QUARTER PANELS (后翼子板, Region 8 & Region 7: Y in [739, 939])
# Muscular shoulder-line dual trace
# -------------------------------------------------------------------
# Left Rear Fender (Region 8: X in [117, 283])
rf_l1 = [(205, 760), (195, 795), (185, 840), (180, 885)]
rf_l2 = [(200, 770), (190, 805), (180, 840), (174, 880)]
d.line(rf_l1, fill=NAVY, width=2)
d.line(rf_l2, fill=ELEC, width=2)
draw_node(205, 760, 3, CYAN, NAVY)
draw_node(180, 885, 3, RED, NAVY)
for ry, rx in [(795, 192), (840, 182)]:
    col = RED if ry == 840 else ELEC
    d.line([(rx - 4, ry), (rx + 4, ry)], fill=col, width=2)

# Right Rear Fender (Region 7: mirrored)
rf_r1 = [(1024 - x, y) for x, y in rf_l1]
rf_r2 = [(1024 - x, y) for x, y in rf_l2]
d.line(rf_r1, fill=NAVY, width=2)
d.line(rf_r2, fill=ELEC, width=2)
draw_node(1024 - 205, 760, 3, CYAN, NAVY)
draw_node(1024 - 180, 885, 3, RED, NAVY)
for ry, rx in [(795, 192), (840, 182)]:
    rx_m = 1024 - rx
    col = RED if ry == 840 else ELEC
    d.line([(rx_m - 4, ry), (rx_m + 4, ry)], fill=col, width=2)

# -------------------------------------------------------------------
# E. SIDE DOORS & ROCKER RHYTHM LINES (两侧车门与分段门槛节奏线)
# -------------------------------------------------------------------
# 1. Left Front Door (Region 3: X in [26, 189], Y in [277, 521])
# Dual rocker lines: X=40 (ELEC, w=2), X=44 (NAVY, w=2)
# Segment 1: Y=310..360
d.line([(40, 310), (40, 360)], fill=ELEC, width=2)
d.line([(44, 315), (44, 360)], fill=NAVY, width=2)
draw_node(40, 310, 2.5, CYAN, NAVY)
# Segment 2: Y=375..435 (with warm red rhythm tick)
d.line([(40, 375), (40, 435)], fill=ELEC, width=2)
d.line([(44, 375), (44, 435)], fill=NAVY, width=2)
d.line([(37, 405), (47, 405)], fill=RED, width=2)
# Segment 3: Y=450..490 (stops at 490, > 25px clear of door gap Y=516!)
d.line([(40, 450), (40, 490)], fill=ELEC, width=2)
d.line([(44, 450), (44, 490)], fill=NAVY, width=2)
draw_node(40, 490, 3, CYAN, NAVY)

# Left Front Door Character Framing (Around Spider-Man)
# Front bracket at Y=295:
d.line([(65, 295), (135, 295)], fill=ELEC, width=2)
d.line([(70, 298), (130, 298)], fill=NAVY, width=1)
d.line([(100, 291), (100, 302)], fill=RED, width=2)
draw_node(65, 295, 3, CYAN, NAVY)

# Rear bracket at Y=485:
d.line([(65, 485), (135, 485)], fill=ELEC, width=2)
d.line([(70, 482), (130, 482)], fill=NAVY, width=1)
d.line([(100, 478), (100, 489)], fill=RED, width=2)
draw_node(135, 485, 3, CYAN, NAVY)

# 2. Left Rear Door (Region 6: X in [22, 209], Y in [516, 736])
# Dual rocker lines: X=31 (ELEC, w=2), X=35 (NAVY, w=2)
# Segment 1: Y=535..580 (starts after door gap Y=516!)
d.line([(31, 535), (31, 580)], fill=ELEC, width=2)
d.line([(35, 540), (35, 580)], fill=NAVY, width=2)
draw_node(31, 535, 3, CYAN, NAVY)
# Segment 2: Y=595..645 (with warm red rhythm tick)
d.line([(31, 595), (31, 645)], fill=ELEC, width=2)
d.line([(35, 595), (35, 645)], fill=NAVY, width=2)
d.line([(28, 620), (38, 620)], fill=RED, width=2)
# Segment 3: Y=655..680 (stops at 680, > 25px clear of rear arch!)
d.line([(31, 655), (31, 680)], fill=ELEC, width=2)
d.line([(35, 655), (35, 680)], fill=NAVY, width=2)
draw_node(31, 680, 3, RED, NAVY)

# Left Rear Door Character Framing (Around Cap)
# Front bracket at Y=535:
d.line([(70, 535), (140, 535)], fill=ELEC, width=2)
d.line([(75, 538), (135, 538)], fill=NAVY, width=1)
d.line([(105, 531), (105, 542)], fill=RED, width=2)
draw_node(70, 535, 3, CYAN, NAVY)

# Rear bracket at Y=705:
d.line([(70, 705), (140, 705)], fill=ELEC, width=2)
d.line([(75, 702), (135, 702)], fill=NAVY, width=1)
d.line([(105, 698), (105, 709)], fill=RED, width=2)
draw_node(140, 705, 3, CYAN, NAVY)

# 3. Right Front Door (Region 4: X in [841, 1003], Y in [277, 521])
# Rocker lines at X=984 (ELEC, w=2), X=980 (NAVY, w=2)
d.line([(984, 310), (984, 360)], fill=ELEC, width=2)
d.line([(980, 315), (980, 360)], fill=NAVY, width=2)
draw_node(984, 310, 2.5, CYAN, NAVY)
d.line([(984, 375), (984, 435)], fill=ELEC, width=2)
d.line([(980, 375), (980, 435)], fill=NAVY, width=2)
d.line([(977, 405), (987, 405)], fill=RED, width=2)
d.line([(984, 450), (984, 490)], fill=ELEC, width=2)
d.line([(980, 450), (980, 490)], fill=NAVY, width=2)
draw_node(984, 490, 3, CYAN, NAVY)

# Right Front Door Character Framing (Around Strange)
d.line([(1024 - 135, 295), (1024 - 65, 295)], fill=ELEC, width=2)
d.line([(1024 - 130, 298), (1024 - 70, 298)], fill=NAVY, width=1)
d.line([(1024 - 100, 291), (1024 - 100, 302)], fill=RED, width=2)
draw_node(1024 - 65, 295, 3, CYAN, NAVY)

d.line([(1024 - 135, 485), (1024 - 65, 485)], fill=ELEC, width=2)
d.line([(1024 - 130, 482), (1024 - 70, 482)], fill=NAVY, width=1)
d.line([(1024 - 100, 478), (1024 - 100, 489)], fill=RED, width=2)
draw_node(1024 - 135, 485, 3, CYAN, NAVY)

# 4. Right Rear Door (Region 5: X in [823, 1007], Y in [516, 738])
# Rocker lines at X=993 (ELEC, w=2), X=989 (NAVY, w=2)
d.line([(993, 535), (993, 580)], fill=ELEC, width=2)
d.line([(989, 540), (989, 580)], fill=NAVY, width=2)
draw_node(993, 535, 3, CYAN, NAVY)
d.line([(993, 595), (993, 645)], fill=ELEC, width=2)
d.line([(989, 595), (989, 645)], fill=NAVY, width=2)
d.line([(986, 620), (996, 620)], fill=RED, width=2)
d.line([(993, 655), (993, 680)], fill=ELEC, width=2)
d.line([(989, 655), (989, 680)], fill=NAVY, width=2)
draw_node(993, 680, 3, RED, NAVY)

# Right Rear Door Character Framing (Around Thor)
d.line([(1024 - 140, 535), (1024 - 70, 535)], fill=ELEC, width=2)
d.line([(1024 - 135, 538), (1024 - 75, 538)], fill=NAVY, width=1)
d.line([(1024 - 105, 531), (1024 - 105, 542)], fill=RED, width=2)
draw_node(1024 - 70, 535, 3, CYAN, NAVY)

d.line([(1024 - 140, 705), (1024 - 70, 705)], fill=ELEC, width=2)
d.line([(1024 - 135, 702), (1024 - 75, 702)], fill=NAVY, width=1)
d.line([(1024 - 105, 698), (1024 - 105, 709)], fill=RED, width=2)
draw_node(1024 - 140, 705, 3, CYAN, NAVY)

# -------------------------------------------------------------------
# F. TRUNK & REAR (后备箱与后保险杠, Region 16 & Region 9)
# -------------------------------------------------------------------
# Region 16: Upper Trunk (Centerline Y=851)
t_cx, t_cy = 512, 851
# Prominent circular energy core
d.ellipse([(t_cx - 9, t_cy - 9), (t_cx + 9, t_cy + 9)], outline=NAVY, width=2)
d.ellipse([(t_cx - 6, t_cy - 6), (t_cx + 6, t_cy + 6)], outline=ELEC, width=1)
d.ellipse([(t_cx - 3, t_cy - 3), (t_cx + 3, t_cy + 3)], fill=CYAN)
d.line([(t_cx, t_cy - 12), (t_cx, t_cy - 9)], fill=RED, width=2)
d.line([(t_cx, t_cy + 9), (t_cx, t_cy + 12)], fill=RED, width=2)

# Left trunk circuit with stepped jog
trunk_l1 = [(498, 851), (455, 851), (440, 856), (390, 856)]
trunk_l2 = [(455, 847), (400, 847)]
d.line(trunk_l1, fill=ELEC, width=2)
d.line(trunk_l2, fill=NAVY, width=2)
d.line([(425, 853), (425, 859)], fill=RED, width=2)
d.line([(470, 849), (470, 853)], fill=ELEC, width=2)
draw_node(390, 856, 3.5, CYAN, NAVY)
# Outward tapering dots
for dx in [380, 370, 360]:
    d.ellipse([(dx - 1, 855), (dx + 1, 857)], fill=ELEC)

# Right trunk circuit (mirrored)
trunk_r1 = [(1024 - x, y) for x, y in trunk_l1]
trunk_r2 = [(1024 - x, y) for x, y in trunk_l2]
d.line(trunk_r1, fill=ELEC, width=2)
d.line(trunk_r2, fill=NAVY, width=2)
d.line([(1024 - 425, 853), (1024 - 425, 859)], fill=RED, width=2)
d.line([(1024 - 470, 849), (1024 - 470, 853)], fill=ELEC, width=2)
draw_node(1024 - 390, 856, 3.5, CYAN, NAVY)
for dx in [380, 370, 360]:
    rx = 1024 - dx
    d.ellipse([(rx - 1, 855), (rx + 1, 857)], fill=ELEC)

# Region 9: Lower Trunk / Bumper (Dual-tier diffuser guides)
# Tier 1 at Y=940
d.line([(410, 940), (465, 940)], fill=NAVY, width=2)
d.line([(559, 940), (614, 940)], fill=NAVY, width=2)
# Tier 2 at Y=960
d.line([(425, 960), (475, 960)], fill=ELEC, width=2)
d.line([(549, 960), (599, 960)], fill=ELEC, width=2)
# Connecting diagonal
d.line([(465, 940), (475, 960)], fill=ELEC, width=1)
d.line([(559, 940), (549, 960)], fill=ELEC, width=1)
draw_node(410, 940, 2.5, RED, NAVY)
draw_node(614, 940, 2.5, RED, NAVY)
draw_node(425, 960, 2.5, CYAN, NAVY)
draw_node(599, 960, 2.5, CYAN, NAVY)

# -------------------------------------------------------------------
# G. A/B/C PILLARS & ROOF RAILS (Region 13 & Region 12)
# Clearly visible micro-ticks and centerline cadence
# -------------------------------------------------------------------
pillar_left_nodes = [
    (200, 269), (240, 289), (280, 306), (320, 321), (360, 329), (400, 336), (440, 342), (480, 348), (520, 350), (560, 350), (600, 350)
]
# Connect with faint dashed centerline
for i in range(len(pillar_left_nodes) - 1):
    pA = (pillar_left_nodes[i][1], pillar_left_nodes[i][0])
    pB = (pillar_left_nodes[i+1][1], pillar_left_nodes[i+1][0])
    d.line([pA, pB], fill=(77, 185, 232, 140), width=1)
    # Mirrored
    pA_m = (1024 - pA[0], pA[1])
    pB_m = (1024 - pB[0], pB[1])
    d.line([pA_m, pB_m], fill=(77, 185, 232, 140), width=1)

for idx, (py, px) in enumerate(pillar_left_nodes):
    col = RED if idx in [2, 6, 9] else ELEC
    d.line([(px - 4, py), (px + 4, py)], fill=col, width=2)
    draw_node(px, py, 1.5, CYAN, NAVY)
    # Mirrored right pillar (Region 12)
    rx = 1024 - px
    d.line([(rx - 4, py), (rx + 4, py)], fill=col, width=2)
    draw_node(rx, py, 1.5, CYAN, NAVY)

# -------------------------------------------------------------------
# Strict Validation & Guardrail Clipping
# -------------------------------------------------------------------
circuit_arr = np.array(circuit_canvas)
circuit_drawn = circuit_arr[:, :, 3] > 0
print(f"Total raw circuit pixels drawn: {np.sum(circuit_drawn)}")

invalid_circuit_pixels = circuit_drawn & (~safe_mask)
print(f"Raw circuit invalid pixels (touching edge/hero): {np.sum(invalid_circuit_pixels)}")

# Zero-out any invalid pixel (Zero-tolerance guardrail)
circuit_arr[~safe_mask] = 0
clean_circuit_img = Image.fromarray(circuit_arr)

# Composite onto Clean Wrap Base
final_wrap = clean_img.copy()
final_wrap.alpha_composite(clean_circuit_img)

out_v2_path = 'Marvel_YL_Circuit_V2.png'
final_wrap.save(out_v2_path, format='PNG', optimize=True)
print(f"Successfully generated V2 wrap: {out_v2_path}")

# Generate Template Inspection Overlay for V2
final_wrap_rgb = np.array(final_wrap.convert('RGB'))
tpl_white_bg = Image.new('RGBA', (W, H), (255, 255, 255, 255))
tpl_white_bg.alpha_composite(tpl_img)
tpl_rgb = np.array(tpl_white_bg.convert('RGB'))

overlay_arr = np.clip(np.round(0.6 * final_wrap_rgb.astype(float) + 0.4 * tpl_rgb.astype(float)), 0, 255).astype(np.uint8)
overlay_img = Image.fromarray(overlay_arr)

out_v2_overlay_path = 'inspect_circuit_v2_overlay.png'
overlay_img.save(out_v2_overlay_path, format='PNG', optimize=True)
print(f"Successfully generated V2 overlay: {out_v2_overlay_path}")

# Verification of all criteria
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

# Check all 4 baseline files hashes remain strictly unchanged
assert md5_clean_orig == get_md5(clean_path)
assert md5_wraps_orig == get_md5(wraps_clean_path)
assert md5_base_orig == get_md5(baseline_path)
assert md5_v1_orig == get_md5(v1_circuit_path)
print("  All 4 baseline files hashes (v1, Clean, Wraps/Clean, PureWhite) strictly unchanged: PASS")

wrap_stat = os.stat(out_v2_path)
print(f"V2 file size: {wrap_stat.st_size} bytes ({wrap_stat.st_size / 1024:.1f} KB, limit <= 1 MB)")
print(f"V2 filename length: {len(out_v2_path)} chars (limit <= 30 chars)")
assert wrap_stat.st_size <= 1048576
assert len(out_v2_path) <= 30

print("=== V2 Generation and Verification Complete! ===")
