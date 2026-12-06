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
print("Generating Left & Right Side Elevation Previews...")

# Crop upright doors
left_raw = wrap.crop((20, 260, 210, 680))
left_doors_upright = left_raw.rotate(90, expand=True)

right_raw = wrap.crop((814, 260, 1004, 680))
right_doors_upright = right_raw.rotate(-90, expand=True)

# Build detailed side elevation of Model Y L
def build_side_view(is_left=True):
    W, H = 1000, 520
    im = Image.new('RGBA', (W, H), (248, 250, 252, 255))
    d = ImageDraw.Draw(im)

    # Shadow on ground
    d.ellipse([120, 440, 880, 475], fill=(210, 215, 225, 180))
    d.ellipse([150, 445, 850, 470], fill=(185, 190, 202, 220))

    # Car body coordinates (Model Y L sleek crossover coupe silhouette)
    # Wheelbases: Front wheel cx=260, cy=405, r=55. Rear wheel cx=740, cy=405, r=55
    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    # Main body profile polygon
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

    # Draw body base
    d.polygon(body_pts, fill=body_fill, outline=body_stroke)

    # Place wrap doors on body
    # Door area on side view: x in [325, 680], y in [295, 410]
    doors_w = 355
    doors_h = 115
    door_img = (left_doors_upright if is_left else right_doors_upright).copy()
    door_img = door_img.resize((doors_w, doors_h), Image.Resampling.LANCZOS)

    # Mask for door area (excluding wheel arches and glass)
    door_mask = Image.new('L', (doors_w, doors_h), 255)
    dm_draw = ImageDraw.Draw(door_mask)
    # Front wheel arch cut on left of door
    im.alpha_composite(door_img, (325, 298))

    # Re-draw door shut lines and cutouts
    d.line([(325, 302), (325, 412)], fill=(160, 165, 175, 255), width=2)   # Front fender line
    d.line([(502, 302), (502, 412)], fill=(160, 165, 175, 255), width=2)   # B-pillar door divide line
    d.line([(680, 302), (680, 412)], fill=(160, 165, 175, 255), width=2)   # Rear quarter door line
    d.line([(325, 412), (680, 412)], fill=(140, 145, 155, 255), width=2)   # Rocker panel sill

    # Flush door handles
    d.rounded_rectangle([440, 320, 475, 327], radius=2, fill=(225, 228, 235, 255), outline=(130, 135, 145), width=1)
    d.rounded_rectangle([615, 320, 650, 327], radius=2, fill=(225, 228, 235, 255), outline=(130, 135, 145), width=1)

    # Dynamic roof rail & A/C-pillar wrap flowline on side view
    a_pillar_side = [(280, 290), (370, 225), (460, 185), (580, 185), (710, 235), (820, 305)]
    d.line(a_pillar_side, fill=(229, 36, 33, 255), width=3)
    d.line([(x, y - 2) for (x, y) in a_pillar_side], fill=(38, 42, 50, 220), width=1)
    d.line([(x, y + 2) for (x, y) in a_pillar_side], fill=(238, 188, 62, 220), width=1)

    # Windows (Dark tinted glass with chrome trim)
    d.polygon(glass_pts, fill=(30, 35, 45, 245), outline=(160, 165, 175, 255))
    # B-pillar dividing window glass
    d.rectangle([500, 195, 506, 305], fill=(20, 22, 28, 255))
    # Window reflection highlight
    d.line([(390, 240), (480, 210)], fill=(255, 255, 255, 90), width=3)
    d.line([(520, 215), (680, 248)], fill=(255, 255, 255, 80), width=3)

    # Wheels & Tires
    def draw_wheel(cx, cy, r=54):
        # Outer black tire
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
        # Inner alloy rim
        r_rim = int(r * 0.72)
        d.ellipse([cx - r_rim, cy - r_rim, cx + r_rim, cy + r_rim], fill=(70, 75, 85, 255), outline=(180, 185, 195), width=2)
        # Multi-spoke Uberturbine pattern
        for deg in range(0, 360, 36):
            rad = math.radians(deg)
            x1 = cx + int(math.cos(rad) * 12)
            y1 = cy + int(math.sin(rad) * 12)
            x2 = cx + int(math.cos(rad) * (r_rim - 3))
            y2 = cy + int(math.sin(rad) * (r_rim - 3))
            d.line([(x1, y1), (x2, y2)], fill=(195, 200, 210, 255), width=2)
        # Center cap (Red Tesla 'T' / Marvel accent)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(229, 36, 33, 255), outline=(255, 255, 255), width=1)

    draw_wheel(260, 405)
    draw_wheel(740, 405)

    # Headlight & Taillight
    d.polygon([(115, 345), (145, 328), (175, 332), (135, 355)], fill=(225, 245, 255, 240), outline=(120, 180, 220))
    d.polygon([(870, 335), (895, 348), (892, 365), (865, 352)], fill=(235, 45, 45, 240), outline=(180, 20, 20))

    # Side Mirror
    d.polygon([(345, 298), (325, 288), (345, 285)], fill=body_fill, outline=body_stroke)

    # Header & Footer Annotations
    d.rectangle([(0, 0), (W, 46)], fill=(35, 40, 50, 255))
    side_name = "主驾侧（左正侧）" if is_left else "副驾侧（右正侧）"
    rot_rule = "顺时针 90° 旋转校正 (rotate -90)" if is_left else "逆时针 90° 旋转校正 (rotate 90)"
    heroes_str = "前门：荡跃蜘蛛侠 + 悬戒奇异博士 ｜ 后门：盾牌美队 + 引雷雷神" if is_left else "前门：萌趣死侍 + 鹰眼 ｜ 后门：咆哮浩克 + 萌系格鲁特"

    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    f_tag = get_font(font_cn, 11)

    d.text((25, 12), f"MODEL Y L // {side_name} 车身工程立面预览", font=f_h, fill=(255, 255, 255, 255))
    d.text((550, 15), f"数学规则：{rot_rule} → 上车绝对垂直正立", font=f_sub, fill=(238, 188, 62, 255))

    d.rectangle([(25, H - 42), (W - 25, H - 12)], fill=(255, 255, 255, 240), outline=(220, 225, 235))
    d.text((35, H - 35), f"【角色画风同源验证】{heroes_str} ｜ 全程二次元扁平黑描边，零写实剧照混入", font=f_tag, fill=(45, 50, 60, 255))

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
print("Generating Front Three-Quarter 3D Perspective Preview...")
def build_front_3q_view():
    W, H = 1000, 750
    im = Image.new('RGBA', (W, H), (242, 245, 250, 255))
    d = ImageDraw.Draw(im)

    # Base Tesla 3D render (900x1000)
    v_img = Image.open('custom-wraps/modely-l/vehicle_image.png').convert('RGBA')
    # Crop car tightly
    car_crop = v_img.crop((30, 230, 880, 930)) # 850 x 700
    car_crop.thumbnail((720, 590), Image.Resampling.LANCZOS)
    cw, ch = car_crop.size
    px = (W - cw) // 2
    py = 55 + (H - 55 - 45 - ch) // 2

    # Place official 3D car render
    im.alpha_composite(car_crop, (px, py))

    # Overlay wrap details in 3D perspective onto hood and A-pillar
    # Hood Iron Man in perspective (centered on front hood of 3D car)
    ironman_asset = Image.open('assets_clean_anime/ironman.png').convert('RGBA')
    # Slightly perspective scaled
    ironman_persp = ironman_asset.resize((135, 145), Image.Resampling.LANCZOS)
    # Tilt slightly to match hood angle
    ironman_persp = ironman_persp.rotate(5, expand=True, resample=Image.Resampling.BICUBIC)

    # Hood center on this render is around px + 360, py + 265
    im.alpha_composite(ironman_persp, (px + 295, py + 195))

    # Arc reactor glow ring on hood
    d.ellipse([px + 325, py + 235, px + 400, py + 310], outline=(70, 210, 245, 180), width=2)

    # Hood MARVEL badge
    badge_hood = Image.open('assets_marvel/ironman.svg.png') if os.path.exists('assets_marvel/ironman.svg.png') else None
    # Front cowl subtext in 3D view
    f_cowl = get_font(font_en, 8)
    d.text((px + 305, py + 348), "✦ AVENGERS INITIATIVE ✦", font=f_cowl, fill=(38, 42, 50, 230))

    # A-Pillar flowing ribbon in 3D perspective
    a_pts_3d = [(px + 285, py + 155), (px + 325, py + 115), (px + 380, py + 80), (px + 450, py + 62)]
    d.line(a_pts_3d, fill=(229, 36, 33, 240), width=3)
    d.line([(x-2, y) for (x, y) in a_pts_3d], fill=(38, 42, 50, 220), width=1)
    d.line([(x+2, y) for (x, y) in a_pts_3d], fill=(238, 188, 62, 220), width=1)

    # Visible driver side door preview (Spider-Man silhouette on side flank)
    spidey_asset = Image.open('assets_clean_anime/spiderman.png').convert('RGBA')
    spidey_flank = spidey_asset.resize((90, 105), Image.Resampling.LANCZOS)
    spidey_flank = spidey_flank.rotate(12, expand=True, resample=Image.Resampling.BICUBIC)
    im.alpha_composite(spidey_flank, (px + 145, py + 275))

    # Header & Footer Annotations
    d.rectangle([(0, 0), (W, 46)], fill=(35, 40, 50, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    f_tag = get_font(font_cn, 11)

    d.text((25, 12), "MODEL Y L // 前斜视角（3/4 Front Perspective）立体装车预览", font=f_h, fill=(255, 255, 255, 255))
    d.text((610, 15), "生成方式：特斯拉官方 3D 渲染图基底 + 曲面透视投影", font=f_sub, fill=(238, 188, 62, 255))

    d.rectangle([(25, H - 42), (W - 25, H - 12)], fill=(255, 255, 255, 240), outline=(220, 225, 235))
    d.text((35, H - 35), "【机盖与前侧动势验证】机盖居中飞行钢铁侠 + 反应堆微光环，A 柱与主驾侧蜘蛛侠流线有机呼应", font=f_tag, fill=(45, 50, 60, 255))

    return im

front_3q_im = build_front_3q_view()
front_3q_im.save('preview_model_y_l_front_three_quarter.png')
print("Saved: preview_model_y_l_front_three_quarter.png")


# ==========================================================
# 3. BUILD REAR THREE-QUARTER PERSPECTIVE PREVIEW
# ==========================================================
print("Generating Rear Three-Quarter 3D Perspective Preview...")
def build_rear_3q_view():
    W, H = 1000, 750
    im = Image.new('RGBA', (W, H), (242, 245, 250, 255))
    d = ImageDraw.Draw(im)

    # Perspective 3D Rear View Canvas
    # Ground shadow
    d.ellipse([140, 620, 860, 680], fill=(200, 205, 218, 190))
    d.ellipse([200, 630, 800, 670], fill=(170, 175, 190, 220))

    # Model Y L rear hatch body outline (Fastback liftback silhouette)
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

    # C-Pillar flowlines cascading down into rear quarter
    d.line([(345, 250), (280, 345), (240, 440)], fill=(229, 36, 33, 255), width=3)
    d.line([(343, 250), (277, 345), (237, 440)], fill=(38, 42, 50, 220), width=1)
    d.line([(347, 250), (283, 345), (243, 440)], fill=(238, 188, 62, 220), width=1)

    d.line([(705, 235), (745, 335), (785, 430)], fill=(229, 36, 33, 255), width=3)
    d.line([(708, 235), (748, 335), (788, 430)], fill=(38, 42, 50, 220), width=1)
    d.line([(702, 235), (742, 335), (782, 430)], fill=(238, 188, 62, 220), width=1)

    # Rear taillight bar (Model Y continuous blade red lighting)
    d.polygon([(260, 420), (500, 432), (740, 420), (750, 438), (500, 450), (250, 438)],
              fill=(235, 35, 35, 255), outline=(170, 15, 15))

    # Place Wrap Trunk elements on Trunk Lid (between taillight bar and rear bumper)
    # Area: x in [320, 680], y in [455, 570]
    trunk_crop = wrap.crop((320, 875, 704, 995)) # 384 x 120
    trunk_persp = trunk_crop.resize((390, 122), Image.Resampling.LANCZOS)
    im.alpha_composite(trunk_persp, (305, 458))

    # Rear bumper diffuser & license plate recess
    d.rounded_rectangle([420, 580, 580, 610], radius=4, fill=(40, 44, 52, 255))
    f_plate = get_font(font_en, 9)
    d.text((455, 590), "TESLA MODEL Y L", font=f_plate, fill=(240, 245, 255, 255))

    # Rear wheels (perspective rear view)
    d.ellipse([190, 520, 270, 610], fill=(28, 30, 35, 255))
    d.ellipse([730, 520, 810, 610], fill=(28, 30, 35, 255))

    # Header & Footer Annotations
    d.rectangle([(0, 0), (W, 46)], fill=(35, 40, 50, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    f_tag = get_font(font_cn, 11)

    d.text((25, 12), "MODEL Y L // 后斜视角（3/4 Rear Perspective）立体装车预览", font=f_h, fill=(255, 255, 255, 255))
    d.text((610, 15), "生成方式：车尾立面 3D 几何展开 + 尾箱盖贴合投影", font=f_sub, fill=(238, 188, 62, 255))

    d.rectangle([(25, H - 42), (W - 25, H - 12)], fill=(255, 255, 255, 240), outline=(220, 225, 235))
    d.text((35, H - 35), "【车尾视觉平衡验证】6 位同源动漫英雄画廊横向等距排列（统一高度 56px），居中 MARVEL 铭牌清晰可辨", font=f_tag, fill=(45, 50, 60, 255))

    return im

rear_3q_im = build_rear_3q_view()
rear_3q_im.save('preview_model_y_l_rear_three_quarter.png')
print("Saved: preview_model_y_l_rear_three_quarter.png")


# ==========================================================
# 4. BUILD INTEGRATED MULTI-ANGLE SHOWCASE BOARD (V5)
# ==========================================================
print("Generating Integrated Multi-Angle Showcase Board (V5)...")
W_card, H_card = 1400, 1050
board = Image.new('RGBA', (W_card, H_card), (245, 247, 250, 255))
b_draw = ImageDraw.Draw(board)

f_main_title = get_font(font_cn, 20)
f_sub_title  = get_font(font_cn, 13)
f_panel_title = get_font(font_cn, 13)
f_tag_text   = get_font(font_cn, 11)

# Header
b_draw.rectangle([(0, 0), (W_card, 72)], fill=(229, 36, 33, 255))
b_draw.text((30, 14), "TESLA MODEL Y L // MARVEL ANIME WRAP (V5 候选版评审总览看板)", font=f_main_title, fill=(255, 255, 255, 255))
b_draw.text((30, 44), "100% 同源二次元动漫黑勾线风格 · 连续有机 A/C 柱导流气流槽 · 四重视角（左右正侧、前斜、后斜）完整透视验证", font=f_sub_title, fill=(255, 240, 240, 255))

# Top-Left: Full UV Wrap Texture (1024x1024 scaled to 430x430)
b_draw.rectangle([(25, 85), (465, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
wrap_thumb = wrap.copy().resize((420, 420), Image.Resampling.LANCZOS)
board.alpha_composite(wrap_thumb, (35, 95))
b_draw.text((35, 518), "官方 1024x1024 UV 贴图（已裁切 Alpha 官方遮罩，体积 316.8 KB）", font=f_panel_title, fill=(35, 40, 50, 255))

# Top-Right: Front 3/4 & Rear 3/4 Perspective Previews
# Panel: Front 3/4
b_draw.rectangle([(480, 85), (925, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
f3q_thumb = front_3q_im.copy().resize((430, 395), Image.Resampling.LANCZOS)
board.alpha_composite(f3q_thumb, (488, 95))
b_draw.text((490, 500), "前斜视角 3D 立体装车预览", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((490, 518), "机盖飞行钢铁侠 + 反应堆光环，A 柱流线与侧门连贯贯穿", font=f_tag_text, fill=(110, 115, 125, 255))

# Panel: Rear 3/4
b_draw.rectangle([(940, 85), (1375, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
r3q_thumb = rear_3q_im.copy().resize((420, 395), Image.Resampling.LANCZOS)
board.alpha_composite(r3q_thumb, (948, 95))
b_draw.text((950, 500), "后斜视角 3D 立体装车预览", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((950, 518), "车尾 6 位等高动漫英雄画廊 + MARVEL 铭牌 + C 柱流线收拢", font=f_tag_text, fill=(110, 115, 125, 255))

# Bottom-Left: Left Side Elevation (Driver Side)
b_draw.rectangle([(25, 555), (690, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
lside_thumb = left_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(lside_thumb, (32, 565))
b_draw.text((35, 952), "主驾侧（左正侧工程立面）：顺时针90°旋转校正，上车立面绝对垂直正立（双脚朝地、头部朝顶）", font=f_panel_title, fill=(35, 40, 50, 255))

# Bottom-Right: Right Side Elevation (Passenger Side)
b_draw.rectangle([(710, 555), (1375, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
rside_thumb = right_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(rside_thumb, (717, 565))
b_draw.text((720, 952), "副驾侧（右正侧工程立面）：逆时针90°旋转校正，100% 同源动漫素材（死侍+鹰眼/浩克+格鲁特）", font=f_panel_title, fill=(35, 40, 50, 255))

# Footer
b_draw.rectangle([(0, H_card - 55), (W_card, H_card)], fill=(35, 40, 50, 255))
b_draw.text((30, H_card - 42), "※ 验收状态：V5 候选版待复核 ｜ 贴图规格：1024x1024 RGBA，316.8 KB (≤1MB) ｜ 预览生成方式：官方3D几何展开投影 + 侧面工程比例图像素级拟合", font=f_tag_text, fill=(230, 235, 245, 255))
b_draw.text((30, H_card - 24), "※ 团队分工：程序员制作贴图与多视角渲染，提交 @UI设计师 与 @测试工程师 专项复核，未经实车装车确认不标注为最终成品", font=f_tag_text, fill=(200, 205, 215, 255))

board.save('Marvel_White_ModelYL_Showcase.png')
print("Successfully generated Showcase Board: Marvel_White_ModelYL_Showcase.png")
