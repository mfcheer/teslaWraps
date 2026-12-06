import math
import numpy as np
from PIL import Image, ImageDraw

def create_circuit_wrap():
    # 1. Load base clean wrap and template
    clean_path = 'Marvel_YL_Clean.png'
    tpl_path = 'custom-wraps/modely-l/template.png'
    
    clean_img = Image.open(clean_path).convert('RGBA')
    tpl_img = Image.open(tpl_path).convert('RGBA')
    
    W, H = 1024, 1024
    
    # Analyze template white painted zones
    tpl_arr = np.array(tpl_img)
    tpl_white = (tpl_arr[:, :, 3] == 255) & (tpl_arr[:, :, 0] > 200)
    
    # Distance transform from template borders
    dist = np.zeros((H, W), dtype=int)
    curr = tpl_white.copy()
    for d in range(1, 40):
        curr[1:, :] &= tpl_white[:-1, :]
        curr[:-1, :] &= tpl_white[1:, :]
        curr[:, 1:] &= tpl_white[:, :-1]
        curr[:, :-1] &= tpl_white[:, 1:]
        dist[curr] = d
        tpl_white = curr.copy()
        if not np.any(curr):
            break
            
    # Hero mask from clean wrap
    clean_arr = np.array(clean_img)
    hero_mask = (clean_arr[:, :, 3] > 0) & ~((clean_arr[:, :, 0] >= 254) & (clean_arr[:, :, 1] >= 254) & (clean_arr[:, :, 2] >= 254))
    
    # Dilate hero mask by 14px safety buffer
    dilated_hero = hero_mask.copy()
    for _ in range(14):
        m = dilated_hero.copy()
        m[:-1, :] |= dilated_hero[1:, :]
        m[1:, :] |= dilated_hero[:-1, :]
        m[:, :-1] |= dilated_hero[:, 1:]
        m[:, 1:] |= dilated_hero[:, :-1]
        dilated_hero = m
        
    print(f"Template white painted pixels: {np.sum(dist > 0)}")
    print(f"Hero pixels: {np.sum(hero_mask)}, Hero+Buffer pixels: {np.sum(dilated_hero)}")
    
    # Palettes
    NAVY = (22, 58, 99, 255)       # #163A63
    ELEC = (77, 185, 232, 255)     # #4DB9E8
    RED  = (201, 72, 84, 255)      # #C94854
    CYAN = (168, 230, 255, 255)    # Core accent
    NAVY_TRANSP = (22, 58, 99, 180)
    ELEC_TRANSP = (77, 185, 232, 180)

    # Circuit drawing layer
    circuit_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(circuit_layer)
    
    # ----------------------------------------------------
    # A. HOOD: Arc Reactor Circuit framing Iron Man
    # Center around Iron Man's chest (512, 226)
    # ----------------------------------------------------
    cx, cy = 512, 226
    
    # Segmented concentric rings
    # Ring 1: R=74
    for ang in range(0, 360, 15):
        # Sparse ticks at multiples of 30 deg
        rad = math.radians(ang)
        if ang in [30, 60, 120, 150, 210, 240, 300, 330]:
            p1 = (cx + 70 * math.cos(rad), cy + 70 * math.sin(rad))
            p2 = (cx + 78 * math.cos(rad), cy + 78 * math.sin(rad))
            col = RED if ang in [30, 150, 210, 330] else ELEC
            d.line([p1, p2], fill=col, width=2)
            
    # Top arc segment (Y < 180, above Iron Man's head/shoulders)
    # Iron Man head top is Y=175.
    # At R=92 and R=110, Y = cy - R = 226 - 110 = 116..134 (safely in hood white area, which starts at Y=150)
    # Wait, hood white area starts at Y=150! So cy - R must be >= 152 + 10 = 162!
    # If cy = 226, cy - R >= 162 => R <= 64!
    # Ah! Iron Man head is at Y=175. Hood top is at Y=151.
    # So above Iron Man, space is only Y in [151, 175] (24px)!
    # Therefore, concentric arcs around (512, 226) cannot go full circle on top without exceeding hood upper edge!
    # Instead, the arcs should sweep mainly to the LEFT, RIGHT, and LOWER-SIDES!
    
    # Let's verify angles where (cx + R*cos, cy + R*sin) stays inside hood:
    # Hood is roughly X in [390, 634], Y in [160, 365].
    for r, width, col in [(68, 2, ELEC), (88, 1, NAVY), (108, 2, ELEC)]:
        for ang in range(-60, 241, 4):
            # Exclude top apex (ang between -130 and -50 would have Y < 160)
            rad = math.radians(ang)
            px = cx + r * math.cos(rad)
            py = cy + r * math.sin(rad)
            # Dotted or dash pattern
            if (ang // 4) % 3 != 0:
                d.point((int(px), int(py)), fill=col)
                if width > 1:
                    d.point((int(px)+1, int(py)), fill=col)
                    d.point((int(px), int(py)+1), fill=col)

    # Lateral tech wings on hood (left & right flank of Iron Man)
    # Left wing: X in [395, 445], Y in [200, 320]
    hood_left_pts = [
        (440, 205), (415, 230), (415, 290), (435, 310)
    ]
    d.line(hood_left_pts, fill=NAVY, width=2)
    d.line([(x-3, y) for x, y in [(415, 235), (415, 285)]], fill=ELEC, width=1)
    # Micro nodes and ticks
    d.ellipse([(438, 203), (442, 207)], fill=CYAN, outline=ELEC)
    d.ellipse([(433, 308), (437, 312)], fill=RED, outline=NAVY)
    d.line([(415, 250), (405, 250)], fill=RED, width=2)
    d.line([(415, 270), (407, 270)], fill=ELEC, width=2)
    d.ellipse([(403, 248), (407, 252)], fill=ELEC)

    # Right wing: mirrored X around 512
    hood_right_pts = [(1024 - x, y) for x, y in hood_left_pts]
    d.line(hood_right_pts, fill=NAVY, width=2)
    d.line([(1024 - (x-3), y) for x, y in [(415, 235), (415, 285)]], fill=ELEC, width=1)
    d.ellipse([(1024 - 442, 203), (1024 - 438, 207)], fill=CYAN, outline=ELEC)
    d.ellipse([(1024 - 437, 308), (1024 - 433, 312)], fill=RED, outline=NAVY)
    d.line([(1024 - 415, 250), (1024 - 405, 250)], fill=RED, width=2)
    d.line([(1024 - 415, 270), (1024 - 407, 270)], fill=ELEC, width=2)
    d.ellipse([(1024 - 407, 248), (1024 - 403, 252)], fill=ELEC)

    # ----------------------------------------------------
    # B. FRONT NOSE / BUMPER (Region 2: X in [240, 787], Y in [22, 130])
    # Symmetrical aerodynamic flowlines & central tech core
    # ----------------------------------------------------
    # Center bracket at (512, 70)
    d.line([(485, 68), (505, 68)], fill=NAVY, width=2)
    d.line([(519, 68), (539, 68)], fill=NAVY, width=2)
    d.ellipse([(509, 66), (515, 72)], fill=CYAN, outline=ELEC)
    d.line([(512, 60), (512, 64)], fill=RED, width=2)
    d.line([(512, 74), (512, 78)], fill=RED, width=2)
    
    # Left front bumper guide lines:
    f_left_line1 = [(475, 68), (430, 68), (360, 82), (320, 88)]
    f_left_line2 = [(465, 73), (432, 73), (365, 87), (330, 93)]
    d.line(f_left_line1, fill=ELEC, width=2)
    d.line(f_left_line2, fill=NAVY, width=1)
    # Ticks on left bumper
    for tx, ty in [(450, 68), (420, 70), (380, 79), (350, 85)]:
        d.line([(tx, ty - 3), (tx, ty + 3)], fill=RED if tx == 420 else ELEC, width=1)
    d.ellipse([(317, 86), (323, 92)], fill=ELEC, outline=NAVY)
    
    # Right front bumper guide lines (mirrored):
    f_right_line1 = [(1024 - x, y) for x, y in f_left_line1]
    f_right_line2 = [(1024 - x, y) for x, y in f_left_line2]
    d.line(f_right_line1, fill=ELEC, width=2)
    d.line(f_right_line2, fill=NAVY, width=1)
    for tx, ty in [(450, 68), (420, 70), (380, 79), (350, 85)]:
        rx = 1024 - tx
        d.line([(rx, ty - 3), (rx, ty + 3)], fill=RED if tx == 420 else ELEC, width=1)
    d.ellipse([(1024 - 323, 86), (1024 - 317, 92)], fill=ELEC, outline=NAVY)

    # Lower intake accent ticks at Y=108
    d.line([(450, 108), (480, 108)], fill=NAVY, width=2)
    d.line([(544, 108), (574, 108)], fill=NAVY, width=2)
    d.point([(460, 105), (470, 105), (554, 105), (564, 105)], fill=ELEC)

    # ----------------------------------------------------
    # C. TRUNK & REAR (Region 16 & Region 9)
    # Central mini energy core & tapering horizontal circuits
    # ----------------------------------------------------
    # Region 16: Upper Trunk (Y in [837, 889], X in [364, 662], Center ~ 512, 863)
    t_cx, t_cy = 512, 863
    # Circular energy core
    d.ellipse([(t_cx - 9, t_cy - 9), (t_cx + 9, t_cy + 9)], outline=NAVY, width=2)
    d.ellipse([(t_cx - 6, t_cy - 6), (t_cx + 6, t_cy + 6)], outline=ELEC, width=1)
    d.ellipse([(t_cx - 3, t_cy - 3), (t_cx + 3, t_cy + 3)], fill=CYAN)
    d.line([(t_cx, t_cy - 12), (t_cx, t_cy - 9)], fill=RED, width=2)
    d.line([(t_cx, t_cy + 9), (t_cx, t_cy + 12)], fill=RED, width=2)
    
    # Left trunk circuit with stepped jog
    trunk_left = [
        (498, 863), (460, 863), (450, 869), (395, 869)
    ]
    trunk_left_sub = [
        (458, 859), (410, 859)
    ]
    d.line(trunk_left, fill=ELEC, width=2)
    d.line(trunk_left_sub, fill=NAVY, width=1)
    # Ticks & nodes
    d.line([(430, 866), (430, 872)], fill=RED, width=2)
    d.line([(475, 860), (475, 866)], fill=ELEC, width=1)
    d.ellipse([(392, 867), (398, 873)], fill=CYAN, outline=NAVY)
    # Sparse dots
    for dx in [385, 375]:
        d.ellipse([(dx - 1, 869), (dx + 1, 871)], fill=ELEC)
        
    # Right trunk circuit (mirrored)
    trunk_right = [(1024 - x, y) for x, y in trunk_left]
    trunk_right_sub = [(1024 - x, y) for x, y in trunk_left_sub]
    d.line(trunk_right, fill=ELEC, width=2)
    d.line(trunk_right_sub, fill=NAVY, width=1)
    d.line([(1024 - 430, 866), (1024 - 430, 872)], fill=RED, width=2)
    d.line([(1024 - 475, 860), (1024 - 475, 866)], fill=ELEC, width=1)
    d.ellipse([(1024 - 398, 867), (1024 - 392, 873)], fill=CYAN, outline=NAVY)
    for dx in [385, 375]:
        rx = 1024 - dx
        d.ellipse([(rx - 1, 869), (rx + 1, 871)], fill=ELEC)

    # Region 9: Lower Trunk / Bumper (Y in [910, 997], Center 512, 953)
    d.line([(460, 940), (430, 940), (420, 950), (405, 950)], fill=NAVY, width=1)
    d.line([(564, 940), (594, 940), (604, 950), (619, 950)], fill=NAVY, width=1)
    d.line([(445, 937), (445, 943)], fill=ELEC, width=2)
    d.line([(579, 937), (579, 943)], fill=ELEC, width=2)
    d.ellipse([(403, 948), (407, 952)], fill=RED)
    d.ellipse([(617, 948), (621, 952)], fill=RED)

    # ----------------------------------------------------
    # D. SIDE DOORS & ROCKER RHYTHM LINES
    # Left: ground at -X (left edge), door gap at Y=516..521
    # Right: ground at +X (right edge), door gap at Y=516..521
    # ----------------------------------------------------
    # --- 1. Left Front Door (Region 3: X in [26, 189], Y in [277, 521]) ---
    # Rocker lines at X=35, 39, Y in [305, 495] (stops cleanly before Y=516!)
    # Segment 1: Y=305..355
    d.line([(35, 305), (35, 355)], fill=ELEC, width=2)
    d.line([(39, 315), (39, 355)], fill=NAVY, width=1)
    # Segment 2: Y=370..435
    d.line([(35, 370), (35, 435)], fill=ELEC, width=2)
    d.line([(39, 370), (39, 435)], fill=NAVY, width=1)
    d.line([(33, 400), (41, 400)], fill=RED, width=2)
    # Segment 3: Y=450..495
    d.line([(35, 450), (35, 495)], fill=ELEC, width=2)
    d.line([(39, 450), (39, 490)], fill=NAVY, width=1)
    d.ellipse([(33, 493), (37, 497)], fill=CYAN, outline=NAVY)

    # Left Front Door Waistline circuit (around Spider-Man, X ~ 176..184)
    # Spider-Man is in X in [49, 180], Y in [310, 469].
    # Waistline at X=183:
    d.line([(183, 330), (183, 380)], fill=NAVY, width=1)
    d.line([(183, 410), (183, 455)], fill=NAVY, width=1)
    d.ellipse([(181, 385), (185, 389)], fill=ELEC)
    d.ellipse([(181, 405), (185, 409)], fill=RED)
    # Front corner tick (Y in [285, 298], X in [90, 130])
    d.line([(95, 292), (130, 292)], fill=ELEC, width=2)
    d.line([(110, 288), (110, 296)], fill=RED, width=1)
    d.ellipse([(93, 290), (97, 294)], fill=CYAN)

    # --- 2. Left Rear Door (Region 6: X in [22, 209], Y in [516, 736]) ---
    # Rocker lines at X=33, 37, Y in [535, 715] (starts after Y=516, stops before Y=736!)
    # Segment 1: Y=535..580
    d.line([(33, 535), (33, 580)], fill=ELEC, width=2)
    d.line([(37, 545), (37, 580)], fill=NAVY, width=1)
    d.ellipse([(31, 533), (35, 537)], fill=CYAN, outline=NAVY)
    # Segment 2: Y=595..655
    d.line([(33, 595), (33, 655)], fill=ELEC, width=2)
    d.line([(37, 595), (37, 655)], fill=NAVY, width=1)
    d.line([(31, 625), (39, 625)], fill=RED, width=2)
    # Segment 3: Y=670..715
    d.line([(33, 670), (33, 715)], fill=ELEC, width=2)
    d.line([(37, 670), (37, 710)], fill=NAVY, width=1)
    d.ellipse([(31, 713), (35, 717)], fill=RED, outline=NAVY)

    # Left Rear Door Waistline circuit (around Cap, X ~ 190..196)
    d.line([(192, 565), (192, 615)], fill=NAVY, width=1)
    d.line([(192, 635), (192, 675)], fill=NAVY, width=1)
    d.ellipse([(190, 622), (194, 626)], fill=ELEC)
    # Rear corner tick (Y in [705, 720], X in [90, 140])
    d.line([(95, 715), (135, 715)], fill=ELEC, width=2)
    d.line([(115, 711), (115, 719)], fill=RED, width=1)
    d.ellipse([(133, 713), (137, 717)], fill=CYAN)

    # --- 3. Right Front Door (Region 4: X in [841, 1003], Y in [277, 521]) ---
    # Rocker lines at X=989, 985, Y in [305, 495]
    d.line([(989, 305), (989, 355)], fill=ELEC, width=2)
    d.line([(985, 315), (985, 355)], fill=NAVY, width=1)
    d.line([(989, 370), (989, 435)], fill=ELEC, width=2)
    d.line([(985, 370), (985, 435)], fill=NAVY, width=1)
    d.line([(983, 400), (991, 400)], fill=RED, width=2)
    d.line([(989, 450), (989, 495)], fill=ELEC, width=2)
    d.line([(985, 450), (985, 490)], fill=NAVY, width=1)
    d.ellipse([(987, 493), (991, 497)], fill=CYAN, outline=NAVY)

    # Right Front Door Waistline circuit (around Strange, X ~ 846..854)
    d.line([(850, 330), (850, 380)], fill=NAVY, width=1)
    d.line([(850, 410), (850, 455)], fill=NAVY, width=1)
    d.ellipse([(848, 385), (852, 389)], fill=ELEC)
    d.ellipse([(848, 405), (852, 409)], fill=RED)
    # Front corner tick (mirrored)
    d.line([(1024 - 130, 292), (1024 - 95, 292)], fill=ELEC, width=2)
    d.line([(1024 - 110, 288), (1024 - 110, 296)], fill=RED, width=1)
    d.ellipse([(1024 - 97, 290), (1024 - 93, 294)], fill=CYAN)

    # --- 4. Right Rear Door (Region 5: X in [823, 1007], Y in [516, 738]) ---
    # Rocker lines at X=991, 987, Y in [535, 715]
    d.line([(991, 535), (991, 580)], fill=ELEC, width=2)
    d.line([(987, 545), (987, 580)], fill=NAVY, width=1)
    d.ellipse([(989, 533), (993, 537)], fill=CYAN, outline=NAVY)
    d.line([(991, 595), (991, 655)], fill=ELEC, width=2)
    d.line([(987, 595), (987, 655)], fill=NAVY, width=1)
    d.line([(985, 625), (993, 625)], fill=RED, width=2)
    d.line([(991, 670), (991, 715)], fill=ELEC, width=2)
    d.line([(987, 670), (987, 710)], fill=NAVY, width=1)
    d.ellipse([(989, 713), (993, 717)], fill=RED, outline=NAVY)

    # Right Rear Door Waistline circuit (around Thor, X ~ 836..844)
    d.line([(840, 565), (840, 615)], fill=NAVY, width=1)
    d.line([(840, 635), (840, 675)], fill=NAVY, width=1)
    d.ellipse([(838, 622), (842, 626)], fill=ELEC)
    # Rear corner tick (mirrored)
    d.line([(1024 - 135, 715), (1024 - 95, 715)], fill=ELEC, width=2)
    d.line([(1024 - 115, 711), (1024 - 115, 719)], fill=RED, width=1)
    d.ellipse([(1024 - 137, 713), (1024 - 133, 717)], fill=CYAN)

    # ----------------------------------------------------
    # E. A/B/C PILLARS & ROOF RAILS (Region 13 & Region 12)
    # Ultra-low-density micro ticks strictly inside spine
    # ----------------------------------------------------
    # Left pillar spine samples: (Y, X_center)
    # Region 13: X in [245, 364], Y in [157, 659]
    pillar_left_nodes = [
        (200, 290), (250, 310), (320, 330), (400, 338), (480, 338), (560, 325), (620, 295)
    ]
    for idx, (py, px) in enumerate(pillar_left_nodes):
        # Short horizontal/tilted tick (length 6px)
        col = RED if idx in [2, 5] else ELEC
        d.line([(px - 4, py), (px + 4, py)], fill=col, width=2)
        d.ellipse([(px - 1, py - 1), (px + 1, py + 1)], fill=CYAN)
        # Symmetrical right pillar (Region 12)
        rx = 1024 - px
        d.line([(rx - 4, py), (rx + 4, py)], fill=col, width=2)
        d.ellipse([(rx - 1, py - 1), (rx + 1, py + 1)], fill=CYAN)

    # ----------------------------------------------------
    # F. FRONT & REAR FENDERS (Region 10/11 & Region 8/7)
    # ----------------------------------------------------
    # Left Front Fender (Region 10: X in [30, 242], Y in [15, 276])
    d.line([(175, 170), (175, 230)], fill=NAVY, width=1)
    d.line([(175, 200), (168, 200)], fill=RED, width=2)
    d.ellipse([(173, 168), (177, 172)], fill=ELEC)
    d.ellipse([(173, 228), (177, 232)], fill=ELEC)
    # Right Front Fender (mirrored)
    d.line([(1024 - 175, 170), (1024 - 175, 230)], fill=NAVY, width=1)
    d.line([(1024 - 175, 200), (1024 - 168, 200)], fill=RED, width=2)
    d.ellipse([(1024 - 177, 168), (1024 - 173, 172)], fill=ELEC)
    d.ellipse([(1024 - 177, 228), (1024 - 173, 232)], fill=ELEC)

    # Left Rear Fender (Region 8: X in [117, 283], Y in [739, 939])
    d.line([(195, 770), (195, 830)], fill=NAVY, width=1)
    d.line([(195, 800), (188, 800)], fill=RED, width=2)
    d.ellipse([(193, 768), (197, 772)], fill=ELEC)
    d.ellipse([(193, 828), (197, 832)], fill=ELEC)
    # Right Rear Fender (mirrored)
    d.line([(1024 - 195, 770), (1024 - 195, 830)], fill=NAVY, width=1)
    d.line([(1024 - 195, 800), (1024 - 188, 800)], fill=RED, width=2)
    d.ellipse([(1024 - 197, 768), (1024 - 193, 772)], fill=ELEC)
    d.ellipse([(1024 - 197, 828), (1024 - 193, 832)], fill=ELEC)

    # ----------------------------------------------------
    # STRICT GEOMETRIC VALIDATION & COMPOSITING
    # ----------------------------------------------------
    circuit_arr = np.array(circuit_layer)
    circuit_pixels = circuit_arr[:, :, 3] > 0
    print(f"Total raw circuit pixels drawn: {np.sum(circuit_pixels)}")
    
    # Check violations:
    # 1. Must be inside template white area with distance >= 4 (or >= 6)
    # 2. Must NOT be inside dilated_hero
    valid_mask = (dist >= 5) & (~dilated_hero)
    
    invalid_pixels = circuit_pixels & (~valid_mask)
    print(f"Raw circuit invalid pixels (touching border or hero): {np.sum(invalid_pixels)}")
    
    # Enforce zero-tolerance clipping:
    # Erase any drawn pixel that violates safety margin or hero buffer
    circuit_arr[~valid_mask] = 0
    clean_circuit_layer = Image.fromarray(circuit_arr, 'RGBA')
    
    # Composite onto clean wrap:
    # Retain clean wrap characters and base white exactly
    final_wrap = clean_img.copy()
    final_wrap.alpha_composite(clean_circuit_layer)
    
    # Save wrap
    out_wrap_path = 'Marvel_YL_Circuit.png'
    final_wrap.save(out_wrap_path, format='PNG', optimize=True)
    print(f"Saved: {out_wrap_path}")

create_circuit_wrap()
