import math
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

# Load the clean upper body (344 x 372)
im_top = Image.open('assets_dynamic_heroes/drstrange_clean.png').convert('RGBA')
tw, th = im_top.size

# We want a full body canvas: width ~ 420, height ~ 480
# The upper body sits at the top (with margin for mandalas and cape)
W, H = 440, 500
canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))

# Offset for upper body on canvas:
# We want the waist (at Y=365 of im_top) to sit at Y ~ 340 on canvas.
ox = (W - tw) // 2 # 48
oy = 10

# 1. First, draw the back layer of the cape extending down behind the legs
cape_back = Image.new('RGBA', (W, H), (0, 0, 0, 0))
cbd = ImageDraw.Draw(cape_back)

# Cape color: vibrant Marvel red with dark shading and black contour
C_CAPE_RED   = (215, 30, 35, 255)
C_CAPE_DARK  = (165, 18, 22, 255)
C_CAPE_EDGE  = (30, 32, 40, 255)

# Outer billowing cape flowing behind legs
cape_pts = [
    (ox + 50, oy + 320),
    (ox + 20, oy + 410),
    (ox + 45, oy + 465),
    (ox + 85, oy + 475),
    (ox + 120, oy + 450),
    (ox + 170, oy + 420),
    (ox + 220, oy + 450),
    (ox + 260, oy + 475),
    (ox + 300, oy + 465),
    (ox + 325, oy + 410),
    (ox + 295, oy + 320)
]
cbd.polygon(cape_pts, fill=C_CAPE_DARK, outline=C_CAPE_EDGE)
cbd.line(cape_pts, fill=C_CAPE_EDGE, width=4)

# Cape inner fold highlights
cbd.polygon([(ox + 35, oy + 390), (ox + 55, oy + 455), (ox + 95, oy + 440), (ox + 75, oy + 360)], fill=C_CAPE_RED)
cbd.polygon([(ox + 270, oy + 360), (ox + 250, oy + 440), (ox + 290, oy + 455), (ox + 310, oy + 390)], fill=C_CAPE_RED)

canvas.alpha_composite(cape_back)

# 2. Draw Legs and Boots (Cel-shaded chibi proportions matching Cap and Thor)
legs_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ld = ImageDraw.Draw(legs_layer)

# Colors matching Doctor Strange's comic tunic and boots:
C_TUNIC_BLUE  = (28, 65, 135, 255)
C_TUNIC_DARK  = (18, 42, 90, 255)
C_PANTS_NAVY  = (22, 28, 45, 255)
C_BOOT_BROWN  = (55, 42, 38, 255)
C_BOOT_LIGHT  = (85, 65, 58, 255)
C_OUTLINE     = (25, 28, 35, 255)
C_GOLD_TRIM   = (235, 185, 55, 255)

# Center of character's waist is around ox + 150
cx = ox + 150
wy = oy + 355 # waist y

# Tunic lower skirt / flaps (hanging down from belt)
# Center flap
ld.polygon([(cx - 45, wy), (cx + 45, wy), (cx + 38, wy + 55), (cx - 38, wy + 55)], fill=C_TUNIC_BLUE, outline=C_OUTLINE)
ld.line([(cx - 45, wy), (cx - 38, wy + 55), (cx + 38, wy + 55), (cx + 45, wy)], fill=C_OUTLINE, width=4)
# Center split fold
ld.line([(cx, wy), (cx, wy + 55)], fill=C_TUNIC_DARK, width=3)
# Gold embroidery trim on tunic flap
ld.line([(cx - 32, wy + 48), (cx + 32, wy + 48)], fill=C_GOLD_TRIM, width=3)

# Left Leg & Boot (viewer's left: stance angled slightly out)
left_leg_pts = [
    (cx - 38, wy + 45), (cx - 15, wy + 45),
    (cx - 12, wy + 85), (cx - 5, wy + 115),
    (cx - 45, wy + 115), (cx - 48, wy + 85)
]
ld.polygon(left_leg_pts, fill=C_PANTS_NAVY, outline=C_OUTLINE)
ld.line(left_leg_pts, fill=C_OUTLINE, width=3)

# Left Boot (chibi stout boot with clean outline)
left_boot_pts = [
    (cx - 48, wy + 82), (cx - 12, wy + 82),
    (cx - 10, wy + 105), (cx - 4, wy + 120), (cx - 28, wy + 122),
    (cx - 58, wy + 122), (cx - 62, wy + 115), (cx - 50, wy + 98)
]
ld.polygon(left_boot_pts, fill=C_BOOT_BROWN, outline=C_OUTLINE)
ld.line(left_boot_pts, fill=C_OUTLINE, width=4)
# Boot cuff & strap
ld.polygon([(cx - 49, wy + 82), (cx - 11, wy + 82), (cx - 11, wy + 89), (cx - 49, wy + 89)], fill=C_BOOT_LIGHT, outline=C_OUTLINE)
ld.line([(cx - 49, wy + 89), (cx - 11, wy + 89)], fill=C_OUTLINE, width=3)

# Right Leg & Boot (viewer's right: stance angled slightly out)
right_leg_pts = [
    (cx + 15, wy + 45), (cx + 38, wy + 45),
    (cx + 48, wy + 85), (cx + 45, wy + 115),
    (cx + 5, wy + 115), (cx + 12, wy + 85)
]
ld.polygon(right_leg_pts, fill=C_PANTS_NAVY, outline=C_OUTLINE)
ld.line(right_leg_pts, fill=C_OUTLINE, width=3)

# Right Boot
right_boot_pts = [
    (cx + 12, wy + 82), (cx + 48, wy + 82),
    (cx + 50, wy + 98), (cx + 62, wy + 115), (cx + 58, wy + 122),
    (cx + 28, wy + 122), (cx + 4, wy + 120), (cx + 10, wy + 105)
]
ld.polygon(right_boot_pts, fill=C_BOOT_BROWN, outline=C_OUTLINE)
ld.line(right_boot_pts, fill=C_OUTLINE, width=4)
# Boot cuff & strap
ld.polygon([(cx + 11, wy + 82), (cx + 49, wy + 82), (cx + 49, wy + 89), (cx + 11, wy + 89)], fill=C_BOOT_LIGHT, outline=C_OUTLINE)
ld.line([(cx + 11, wy + 89), (cx + 49, wy + 89)], fill=C_OUTLINE, width=3)

canvas.alpha_composite(legs_layer)

# 3. Composite Upper Body
canvas.alpha_composite(im_top, (ox, oy))

# 4. Draw Eldritch Magic Mandalas (Tao Mandalas) on hands
# Left hand is around (ox + 94, oy + 228) -> (142, 238)
# Right hand is around (ox + 253, oy + 232) -> (301, 242)
mandala_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
md = ImageDraw.Draw(mandala_layer)

def draw_tao_mandala(draw_obj, mcx, mcy, r_outer=52):
    # Colors for sparkling Eldritch Tao Mandala
    c_glow = (255, 170, 20, 180)
    c_core = (255, 230, 80, 240)
    c_bright = (255, 255, 220, 255)
    
    # Outer rune ring
    draw_obj.ellipse([mcx - r_outer, mcy - r_outer, mcx + r_outer, mcy + r_outer], outline=c_glow, width=3)
    r_in1 = int(r_outer * 0.82)
    draw_obj.ellipse([mcx - r_in1, mcy - r_in1, mcx + r_in1, mcy + r_in1], outline=c_core, width=2)
    
    # Octagram / 8-pointed star in center
    num_points = 8
    poly_pts = []
    for i in range(num_points * 2):
        rad = math.radians(i * (360 / (num_points * 2)))
        r = r_in1 if i % 2 == 0 else int(r_in1 * 0.55)
        poly_pts.append((mcx + int(r * math.cos(rad)), mcy + int(r * math.sin(rad))))
    draw_obj.polygon(poly_pts, outline=c_core, width=2)
    
    # Inner circle and center energy point
    r_core = int(r_outer * 0.35)
    draw_obj.ellipse([mcx - r_core, mcy - r_core, mcx + r_core, mcy + r_core], fill=(255, 240, 120, 160), outline=c_bright, width=2)
    draw_obj.ellipse([mcx - 6, mcy - 6, mcx + 6, mcy + 6], fill=c_bright)
    
    # Radiating magic spark glyphs
    for deg in range(0, 360, 45):
        rad = math.radians(deg)
        x1 = mcx + int((r_in1 + 2) * math.cos(rad))
        y1 = mcy + int((r_in1 + 2) * math.sin(rad))
        x2 = mcx + int((r_outer + 8) * math.cos(rad))
        y2 = mcy + int((r_outer + 8) * math.sin(rad))
        draw_obj.line([(x1, y1), (x2, y2)], fill=c_core, width=2)

# Draw on left hand and right hand
draw_tao_mandala(md, ox + 94, oy + 230, r_outer=54)
draw_tao_mandala(md, ox + 253, oy + 234, r_outer=54)

canvas.alpha_composite(mandala_layer)

# Crop tight to content
bbox = canvas.getbbox()
print("Final synthesized bbox:", bbox)
final_im = canvas.crop(bbox)
print("Final synthesized size:", final_im.size)

out_path = 'assets_dynamic_heroes/drstrange_fullbody_chibi.png'
final_im.save(out_path)
final_im.save('assets_dynamic_heroes/drstrange.png') # overwrite drstrange.png!

print(f"✅ Successfully created full body chibi Doctor Strange with legs & magic mandalas at {out_path}!")
