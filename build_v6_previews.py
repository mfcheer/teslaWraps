import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'
font_en = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
font_en_bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

wrap = Image.open('Marvel_White_ModelYL.png').convert('RGBA')

# ==========================================================
# 1. BUILD SIDE ELEVATION PREVIEWS (LEFT & RIGHT)
# ==========================================================
print("Generating Left & Right Side Elevation Previews (V6)...")

# Left doors: placed with rotate(-90) on wrap.
# To preview upright: rotate(90, expand=True).
# Top of wrap (Y=260, Front Door) goes to Left (-X).
# Bottom of wrap (Y=680, Rear Door) goes to Right (+X).
# Left of wrap (X=20, sill) goes to Bottom (+Y).
# Right of wrap (X=210, window) goes to Top (-Y).
# So in left_doors_upright: Front is Left, Rear is Right, Heads point Up.
left_raw = wrap.crop((20, 260, 210, 680))
left_doors_upright = left_raw.rotate(90, expand=True)

# Right doors: placed with rotate(90) on wrap.
# To preview upright: rotate(-90, expand=True).
# Top of wrap (Y=260, Front Door) goes to Right (+X).
# Bottom of wrap (Y=680, Rear Door) goes to Left (-X).
# Left of wrap (X=814, window) goes to Top (-Y).
# Right of wrap (X=1004, sill) goes to Bottom (+Y).
# So in right_doors_upright: Front is Right, Rear is Left, Heads point Up.
right_raw = wrap.crop((814, 260, 1004, 680))
right_doors_upright = right_raw.rotate(-90, expand=True)

def build_side_view(is_left=True):
    W, H = 1000, 520
    im = Image.new('RGBA', (W, H), (248, 250, 252, 255))
    d = ImageDraw.Draw(im)

    # Shadow on ground
    d.ellipse([120, 440, 880, 475], fill=(210, 215, 225, 180))
    d.ellipse([150, 445, 850, 470], fill=(185, 190, 202, 220))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    # Main body profile polygon (front at left)
    body_pts = [
        (110, 395), (120, 350), (145, 325), (195, 305), (280, 290),
        (370, 225), (460, 185), (580, 185), (710, 235), (820, 305),
        (875, 335), (895, 370), (890, 405), (860, 415), (800, 415),
        # Rear wheelarch cutout
        (795, 405), (785, 360), (740, 345), (695, 360), (685, 405), (680, 415),
        (320, 415),
        # Front wheelarch cutout
        (315, 405), (305, 360), (260, 345), (215, 360), (205, 405), (200, 415),
        (130, 415)
    ]

    # Glass greenhouse (A-pillar, roof, C-pillar, windows)
    glass_pts = [
        (378, 235), (465, 195), (575, 195), (700, 242), (795, 305),
        (610, 305), (480, 305), (350, 305)
    ]

    # Wheels & Tires drawer
    def draw_wheels_on_canvas(draw_target):
        def draw_wheel(cx, cy, r=54):
            draw_target.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
            r_rim = int(r * 0.72)
            draw_target.ellipse([cx - r_rim, cy - r_rim, cx + r_rim, cy + r_rim], fill=(70, 75, 85, 255), outline=(180, 185, 195), width=2)
            for deg in range(0, 360, 36):
                rad = math.radians(deg)
                x1 = cx + int(math.cos(rad) * 12)
                y1 = cy + int(math.sin(rad) * 12)
                x2 = cx + int(math.cos(rad) * (r_rim - 3))
                y2 = cy + int(math.sin(rad) * (r_rim - 3))
                draw_target.line([(x1, y1), (x2, y2)], fill=(195, 200, 210, 255), width=2)
            draw_target.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(229, 36, 33, 255), outline=(255, 255, 255), width=1)

        draw_wheel(260, 405)
        draw_wheel(740, 405)

    # If is_left, car faces Left (front is at X=260, rear at X=740)
    # If not is_left (passenger side), car faces Right!
    # So we draw base car facing Left, place left_doors_upright.
    # For right side, we can flip the car horizontally so front is at Right, rear is at Left, and place right_doors_upright!
    car_canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(car_canvas)

    cd.polygon(body_pts, fill=body_fill, outline=body_stroke)

    doors_w = 355
    doors_h = 115

    if is_left:
        door_img = left_doors_upright.copy().resize((doors_w, doors_h), Image.Resampling.LANCZOS)
        car_canvas.alpha_composite(door_img, (325, 298))
    else:
        # For right side, since car faces Right, door area is mirrored:
        # X in [W - 680, W - 325] = [320, 675]
        # In right_doors_upright: Front Door is at Right, Rear Door is at Left!
        # So right_doors_upright placed at (320, 298) naturally has Rear Door at Left, Front Door at Right!
        door_img = right_doors_upright.copy().resize((doors_w, doors_h), Image.Resampling.LANCZOS)
        # Flip car body horizontally first!
        car_canvas = car_canvas.transpose(Image.FLIP_LEFT_RIGHT)
        cd = ImageDraw.Draw(car_canvas)
        car_canvas.alpha_composite(door_img, (320, 298))

    # Door cut lines
    if is_left:
        cd.line([(325, 302), (325, 412)], fill=(160, 165, 175, 255), width=2)   # Front fender line
        cd.line([(502, 302), (502, 412)], fill=(160, 165, 175, 255), width=2)   # B-pillar line
        cd.line([(680, 302), (680, 412)], fill=(160, 165, 175, 255), width=2)   # Rear quarter line
        cd.line([(325, 412), (680, 412)], fill=(140, 145, 155, 255), width=2)   # Rocker panel sill
        # Flush door handles
        cd.rounded_rectangle([440, 320, 475, 327], radius=2, fill=(225, 228, 235, 255), outline=(130, 135, 145), width=1)
        cd.rounded_rectangle([615, 320, 650, 327], radius=2, fill=(225, 228, 235, 255), outline=(130, 135, 145), width=1)

        # Flowline on roof
        a_pillar_side = [(280, 290), (370, 225), (460, 185), (580, 185), (710, 235), (820, 305)]
        cd.line(a_pillar_side, fill=(229, 36, 33, 255), width=3)
        cd.line([(x, y - 2) for (x, y) in a_pillar_side], fill=(38, 42, 50, 220), width=1)
        cd.line([(x, y + 2) for (x, y) in a_pillar_side], fill=(238, 188, 62, 220), width=1)

        # Windows
        cd.polygon(glass_pts, fill=(30, 35, 45, 245), outline=(160, 165, 175, 255))
        cd.rectangle([500, 195, 506, 305], fill=(20, 22, 28, 255))
        cd.line([(390, 240), (480, 210)], fill=(255, 255, 255, 90), width=3)
        cd.line([(520, 215), (680, 248)], fill=(255, 255, 255, 80), width=3)

        # Headlight & Taillight
        cd.polygon([(115, 345), (145, 328), (175, 332), (135, 355)], fill=(225, 245, 255, 240), outline=(120, 180, 220))
        cd.polygon([(870, 335), (895, 348), (892, 365), (865, 352)], fill=(235, 45, 45, 240), outline=(180, 20, 20))
        # Side Mirror
        cd.polygon([(345, 298), (325, 288), (345, 285)], fill=body_fill, outline=body_stroke)
        draw_wheels_on_canvas(cd)
    else:
        # Mirrored lines for passenger side (front is at right)
        cd.line([(W - 325, 302), (W - 325, 412)], fill=(160, 165, 175, 255), width=2)
        cd.line([(W - 502, 302), (W - 502, 412)], fill=(160, 165, 175, 255), width=2)
        cd.line([(W - 680, 302), (W - 680, 412)], fill=(160, 165, 175, 255), width=2)
        cd.line([(W - 680, 412), (W - 325, 412)], fill=(140, 145, 155, 255), width=2)
        cd.rounded_rectangle([W - 475, 320, W - 440, 327], radius=2, fill=(225, 228, 235, 255), outline=(130, 135, 145), width=1)
        cd.rounded_rectangle([W - 650, 320, W - 615, 327], radius=2, fill=(225, 228, 235, 255), outline=(130, 135, 145), width=1)

        # Mirrored roof line
        a_pillar_mirrored = [(W - x, y) for (x, y) in [(280, 290), (370, 225), (460, 185), (580, 185), (710, 235), (820, 305)]]
        cd.line(a_pillar_mirrored, fill=(229, 36, 33, 255), width=3)
        cd.line([(x, y - 2) for (x, y) in a_pillar_mirrored], fill=(38, 42, 50, 220), width=1)
        cd.line([(x, y + 2) for (x, y) in a_pillar_mirrored], fill=(238, 188, 62, 220), width=1)

        glass_mirrored = [(W - x, y) for (x, y) in glass_pts]
        cd.polygon(glass_mirrored, fill=(30, 35, 45, 245), outline=(160, 165, 175, 255))
        cd.rectangle([W - 506, 195, W - 500, 305], fill=(20, 22, 28, 255))
        cd.line([(W - 390, 240), (W - 480, 210)], fill=(255, 255, 255, 90), width=3)
        cd.line([(W - 520, 215), (W - 680, 248)], fill=(255, 255, 255, 80), width=3)

        cd.polygon([(W - 115, 345), (W - 145, 328), (W - 175, 332), (W - 135, 355)], fill=(225, 245, 255, 240), outline=(120, 180, 220))
        cd.polygon([(W - 870, 335), (W - 895, 348), (W - 892, 365), (W - 865, 352)], fill=(235, 45, 45, 240), outline=(180, 20, 20))
        cd.polygon([(W - 345, 298), (W - 325, 288), (W - 345, 285)], fill=body_fill, outline=body_stroke)

        def draw_wheels_mirrored(draw_target):
            def draw_wheel(cx, cy, r=54):
                draw_target.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
                r_rim = int(r * 0.72)
                draw_target.ellipse([cx - r_rim, cy - r_rim, cx + r_rim, cy + r_rim], fill=(70, 75, 85, 255), outline=(180, 185, 195), width=2)
                for deg in range(0, 360, 36):
                    rad = math.radians(deg)
                    x1 = cx + int(math.cos(rad) * 12)
                    y1 = cy + int(math.sin(rad) * 12)
                    x2 = cx + int(math.cos(rad) * (r_rim - 3))
                    y2 = cy + int(math.sin(rad) * (r_rim - 3))
                    draw_target.line([(x1, y1), (x2, y2)], fill=(195, 200, 210, 255), width=2)
                draw_target.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(229, 36, 33, 255), outline=(255, 255, 255), width=1)

            draw_wheel(W - 260, 405)
            draw_wheel(W - 740, 405)

        draw_wheels_mirrored(cd)

    im.alpha_composite(car_canvas)

    # Header & Footer Annotations
    d.rectangle([(0, 0), (W, 46)], fill=(35, 40, 50, 255))
    side_name = "主驾侧（左正侧工程立面）" if is_left else "副驾侧（右正侧工程立面）"
    rot_rule = "贴图逆向旋转90°还原 (rotate 90) · 车头朝左" if is_left else "贴图逆向旋转-90°还原 (rotate -90) · 车头朝右"
    heroes_str = "前门：蜘蛛侠（英雄落地姿） ｜ 后门：美国队长（持盾战术冲锋）" if is_left else "前门：奇异博士（大头Q版透明净底） ｜ 后门：雷神托尔（引雷红披风）"

    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    f_tag = get_font(font_cn, 11)

    d.text((25, 12), f"MODEL Y L // {side_name}", font=f_h, fill=(255, 255, 255, 255))
    d.text((580, 15), f"生成方式：{rot_rule}", font=f_sub, fill=(238, 188, 62, 255))

    d.rectangle([(25, H - 42), (W - 25, H - 12)], fill=(255, 255, 255, 240), outline=(220, 225, 235))
    d.text((35, H - 35), f"【门板布局与角色配平】{heroes_str}（概念合成示意，实车映射待验证）", font=f_tag, fill=(45, 50, 60, 255))

    return im

left_side_im = build_side_view(is_left=True)
left_side_im.save('preview_model_y_l_left_side.png')
print("Saved: preview_model_y_l_left_side.png")

right_side_im = build_side_view(is_left=False)
right_side_im.save('preview_model_y_l_right_side.png')
print("Saved: preview_model_y_l_right_side.png")

# ==========================================================
# 2. BUILD FRONT THREE-QUARTER PERSPECTIVE PREVIEW
# ==========================================================
print("Generating Front Three-Quarter 3D Perspective Preview (V6)...")
def build_front_3q_view():
    W, H = 1000, 750
    im = Image.new('RGBA', (W, H), (242, 245, 250, 255))
    d = ImageDraw.Draw(im)

    v_img = Image.open('custom-wraps/modely-l/vehicle_image.png').convert('RGBA')
    car_crop = v_img.crop((30, 230, 880, 930)) # 850 x 700
    car_crop.thumbnail((720, 590), Image.Resampling.LANCZOS)
    cw, ch = car_crop.size
    px = (W - cw) // 2
    py = 55 + (H - 55 - 45 - ch) // 2
    im.alpha_composite(car_crop, (px, py))

    # Hood Iron Man overlay in 3D perspective
    ironman_asset = Image.open('assets_dynamic_heroes/ironman.png').convert('RGBA')
    ironman_persp = ironman_asset.resize((135, 155), Image.Resampling.LANCZOS)
    ironman_persp = ironman_persp.rotate(5, expand=True, resample=Image.Resampling.BICUBIC)
    im.alpha_composite(ironman_persp, (px + 295, py + 190))

    # Arc reactor glow ring on hood
    d.ellipse([px + 325, py + 235, px + 400, py + 310], outline=(70, 210, 245, 180), width=2)

    # Front cowl subtext
    f_cowl = get_font(font_en, 8)
    d.text((px + 305, py + 348), "✦ AVENGERS INITIATIVE ✦", font=f_cowl, fill=(38, 42, 50, 230))

    # A-Pillar ribbon in 3D perspective
    a_pts_3d = [(px + 285, py + 155), (px + 325, py + 115), (px + 380, py + 80), (px + 450, py + 62)]
    d.line(a_pts_3d, fill=(229, 36, 33, 240), width=3)
    d.line([(x-2, y) for (x, y) in a_pts_3d], fill=(38, 42, 50, 220), width=1)
    d.line([(x+2, y) for (x, y) in a_pts_3d], fill=(238, 188, 62, 220), width=1)

    # Visible driver side door preview (Spider-Man silhouette on side flank)
    spidey_asset = Image.open('assets_dynamic_heroes/spiderman.png').convert('RGBA')
    spidey_flank = spidey_asset.resize((90, 80), Image.Resampling.LANCZOS)
    spidey_flank = spidey_flank.rotate(12, expand=True, resample=Image.Resampling.BICUBIC)
    im.alpha_composite(spidey_flank, (px + 145, py + 290))

    # Header & Footer Annotations
    d.rectangle([(0, 0), (W, 46)], fill=(35, 40, 50, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    f_tag = get_font(font_cn, 11)

    d.text((25, 12), "MODEL Y L // 前斜视角（3/4 Front Perspective）装车预览", font=f_h, fill=(255, 255, 255, 255))
    d.text((580, 15), "生成方式：官方 3D 渲染基底 + 概念合成透视投影", font=f_sub, fill=(238, 188, 62, 255))

    d.rectangle([(25, H - 42), (W - 25, H - 12)], fill=(255, 255, 255, 240), outline=(220, 225, 235))
    d.text((35, H - 35), "【机盖动势验证】机盖居中飞行钢铁侠 + 反应堆光环，A 柱流线与主驾门板蜘蛛侠呼应（实车映射待验证）", font=f_tag, fill=(45, 50, 60, 255))

    return im

front_3q_im = build_front_3q_view()
front_3q_im.save('preview_model_y_l_front_three_quarter.png')
print("Saved: preview_model_y_l_front_three_quarter.png")

# ==========================================================
# 3. BUILD REAR THREE-QUARTER PERSPECTIVE PREVIEW
# ==========================================================
print("Generating Rear Three-Quarter 3D Perspective Preview (V6)...")
def build_rear_3q_view():
    W, H = 1000, 750
    im = Image.new('RGBA', (W, H), (242, 245, 250, 255))
    d = ImageDraw.Draw(im)

    # Ground shadow
    d.ellipse([140, 620, 860, 680], fill=(200, 205, 218, 190))
    d.ellipse([200, 630, 800, 670], fill=(170, 175, 190, 220))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    rear_body_pts = [
        (220, 580), (170, 530), (195, 440), (250, 360), (340, 250),
        (470, 170), (590, 170), (710, 230), (780, 310), (835, 420),
        (825, 540), (770, 600), (690, 615), (500, 625), (310, 615)
    ]
    d.polygon(rear_body_pts, fill=body_fill, outline=body_stroke)

    # Rear glass hatch
    rear_glass_pts = [
        (355, 255), (475, 185), (585, 185), (695, 240),
        (725, 335), (295, 335)
    ]
    d.polygon(rear_glass_pts, fill=(30, 35, 45, 245), outline=(160, 165, 175, 255))

    # C-Pillar flowlines
    d.line([(345, 250), (280, 345), (240, 440)], fill=(229, 36, 33, 255), width=3)
    d.line([(343, 250), (277, 345), (237, 440)], fill=(38, 42, 50, 220), width=1)
    d.line([(347, 250), (283, 345), (243, 440)], fill=(238, 188, 62, 220), width=1)

    d.line([(705, 235), (745, 335), (785, 430)], fill=(229, 36, 33, 255), width=3)
    d.line([(708, 235), (748, 335), (788, 430)], fill=(38, 42, 50, 220), width=1)
    d.line([(702, 235), (742, 335), (782, 430)], fill=(238, 188, 62, 220), width=1)

    # Taillight bar
    d.polygon([(260, 420), (500, 432), (740, 420), (750, 438), (500, 450), (250, 438)],
              fill=(235, 35, 35, 255), outline=(170, 15, 15))

    # Crop trunk elements directly from the generated wrap!
    trunk_crop = wrap.crop((320, 875, 704, 995))
    trunk_persp = trunk_crop.resize((390, 122), Image.Resampling.LANCZOS)
    im.alpha_composite(trunk_persp, (305, 458))

    # Rear diffuser
    d.rounded_rectangle([420, 580, 580, 610], radius=4, fill=(40, 44, 52, 255))
    f_plate = get_font(font_en, 9)
    d.text((455, 590), "TESLA MODEL Y L", font=f_plate, fill=(240, 245, 255, 255))

    # Wheels
    d.ellipse([190, 520, 270, 610], fill=(28, 30, 35, 255))
    d.ellipse([730, 520, 810, 610], fill=(28, 30, 35, 255))

    # Header & Footer
    d.rectangle([(0, 0), (W, 46)], fill=(35, 40, 50, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    f_tag = get_font(font_cn, 11)

    d.text((25, 12), "MODEL Y L // 后斜视角（3/4 Rear Perspective）装车预览", font=f_h, fill=(255, 255, 255, 255))
    d.text((580, 15), "生成方式：车尾几何展开 + 概念合成透视投影", font=f_sub, fill=(238, 188, 62, 255))

    d.rectangle([(25, H - 42), (W - 25, H - 12)], fill=(255, 255, 255, 240), outline=(220, 225, 235))
    d.text((35, H - 35), "【车尾视觉平衡验证】6 位全员动漫英雄画廊横向等距排列（统一高56px），MARVEL 居中铭牌清晰（实车映射待验证）", font=f_tag, fill=(45, 50, 60, 255))

    return im

rear_3q_im = build_rear_3q_view()
rear_3q_im.save('preview_model_y_l_rear_three_quarter.png')
print("Saved: preview_model_y_l_rear_three_quarter.png")

# ==========================================================
# 4. BUILD INTEGRATED MULTI-ANGLE SHOWCASE BOARD (V6)
# ==========================================================
print("Generating Integrated Multi-Angle Showcase Board (V6 Final Release)...")
W_card, H_card = 1400, 1050
board = Image.new('RGBA', (W_card, H_card), (245, 247, 250, 255))
b_draw = ImageDraw.Draw(board)

f_main_title = get_font(font_cn, 20)
f_sub_title  = get_font(font_cn, 13)
f_panel_title = get_font(font_cn, 13)
f_tag_text   = get_font(font_cn, 11)

# Header
b_draw.rectangle([(0, 0), (W_card, 72)], fill=(229, 36, 33, 255))
b_draw.text((30, 14), "TESLA MODEL Y L // MARVEL ANIME WRAP (V6 漫威动画全景车机总览看板)", font=f_main_title, fill=(255, 255, 255, 255))
b_draw.text((30, 44), "动态角色张力 · 纯净透明通道 · 连续有机 A/C 柱导流线 · 四重视角（左右正侧、前斜、后斜）概念装车验证", font=f_sub_title, fill=(255, 240, 240, 255))

# Top-Left: Full UV Wrap Texture
b_draw.rectangle([(25, 85), (465, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
wrap_thumb = wrap.copy().resize((420, 420), Image.Resampling.LANCZOS)
board.alpha_composite(wrap_thumb, (35, 95))
b_draw.text((35, 518), f"官方 1024x1024 UV 贴图（Alpha 官方遮罩，体积 {os.path.getsize('Marvel_White_ModelYL.png')/1024:.1f} KB）", font=f_panel_title, fill=(35, 40, 50, 255))

# Top-Right 1: Front 3/4
b_draw.rectangle([(480, 85), (925, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
f3q_thumb = front_3q_im.copy().resize((430, 395), Image.Resampling.LANCZOS)
board.alpha_composite(f3q_thumb, (488, 95))
b_draw.text((490, 500), "前斜视角装车预览（概念透视合成）", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((490, 518), "机盖飞行钢铁侠 + 反应堆光环，A 柱流线与侧门连贯贯穿", font=f_tag_text, fill=(110, 115, 125, 255))

# Top-Right 2: Rear 3/4
b_draw.rectangle([(940, 85), (1375, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
r3q_thumb = rear_3q_im.copy().resize((420, 395), Image.Resampling.LANCZOS)
board.alpha_composite(r3q_thumb, (948, 95))
b_draw.text((950, 500), "后斜视角装车预览（概念透视合成）", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((950, 518), "车尾 6 位全员动漫英雄画廊 + MARVEL 铭牌 + C 柱流线收拢", font=f_tag_text, fill=(110, 115, 125, 255))

# Bottom-Left: Left Side Elevation
b_draw.rectangle([(25, 555), (690, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
lside_thumb = left_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(lside_thumb, (32, 565))
b_draw.text((35, 952), "主驾侧（左正侧立面）：从贴图 rotate(90) 逆向还原，前门蜘蛛侠 + 后门美国队长", font=f_panel_title, fill=(35, 40, 50, 255))

# Bottom-Right: Right Side Elevation
b_draw.rectangle([(710, 555), (1375, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
rside_thumb = right_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(rside_thumb, (717, 565))
b_draw.text((720, 952), "副驾侧（右正侧立面）：从贴图 rotate(-90) 逆向还原，前门奇异博士 + 后门雷神托尔", font=f_panel_title, fill=(35, 40, 50, 255))

# Footer
b_draw.rectangle([(0, H_card - 55), (W_card, H_card)], fill=(35, 40, 50, 255))
b_draw.text((30, H_card - 42), f"※ 贴图规格：1024x1024 RGBA，{os.path.getsize('Marvel_White_ModelYL.png')/1024:.1f} KB (≤1MB) ｜ 预览说明：左右正侧为工程立面还原，前斜/后斜为概念透视合成", font=f_tag_text, fill=(230, 235, 245, 255))
b_draw.text((30, H_card - 24), "※ 验收状态：基于 mfcheer 确认指令生成正式 V6 版 ｜ U 盘就绪目录已同步更新 Wraps/Marvel_White_ModelYL.png", font=f_tag_text, fill=(200, 205, 215, 255))

board.save('Marvel_White_ModelYL_Showcase.png')
print("Successfully generated Showcase Board: Marvel_White_ModelYL_Showcase.png")
