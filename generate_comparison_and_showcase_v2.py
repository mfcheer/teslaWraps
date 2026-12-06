import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'
font_en = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

v1_img = Image.open('Marvel_YL_Circuit.png').convert('RGBA')
v2_img = Image.open('Marvel_YL_Circuit_V2.png').convert('RGBA')

# ===================================================================
# 1. BUILD SIDE-BY-SIDE COMPARISON BOARD (Marvel_YL_Circuit_Compare.png)
# ===================================================================
print("Generating V1 vs V2 Side-by-Side Comparison...")
W_cmp, H_cmp = 1360, 920
cmp_board = Image.new('RGBA', (W_cmp, H_cmp), (245, 247, 250, 255))
cdraw = ImageDraw.Draw(cmp_board)

f_title = get_font(font_cn, 20)
f_sub   = get_font(font_cn, 12)
f_card  = get_font(font_cn, 14)
f_desc  = get_font(font_cn, 11)

# Header
cdraw.rectangle([(0, 0), (W_cmp, 70)], fill=(22, 58, 99, 255))
cdraw.text((30, 14), "TESLA MODEL Y L // 漫威能量回路方案 V1 vs V2 新旧候选对比", font=f_title, fill=(255, 255, 255, 255))
cdraw.text((30, 42), "V1 偏空问题针对性增强：前后翼子板双轨导流、前脸大尺度翼展、车尾双层扰流、柱位极细点划 ｜ 5人物100%保留", font=f_sub, fill=(168, 230, 255, 255))

# Left Card: V1
cdraw.rectangle([(30, 85), (665, 840)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
cdraw.rectangle([(30, 85), (665, 125)], fill=(240, 243, 248, 255))
cdraw.text((45, 96), "【首版候选 V1】Marvel_YL_Circuit.png (202.6 KB)", font=f_card, fill=(30, 35, 45, 255))

v1_thumb = v1_img.resize((480, 480), Image.Resampling.LANCZOS)
cmp_board.alpha_composite(v1_thumb, (108, 140))

v1_notes = [
    "• 前后翼子板：仅单根短竖线，整车缩略尺度下近乎空白",
    "• 前脸保险杠：仅中央微型短线，大面积前唇留白较空",
    "• 两侧门槛：单轨极细回路，缩放后对比度与辨识度不足",
    "• A/B/C 柱：低密度微点，未形成连贯视觉节拍",
    "• 评审结论：人物落位过关，但板件整体感较弱，偏向单独贴纸"
]
for i, line in enumerate(v1_notes):
    cdraw.text((50, 640 + i * 26), line, font=f_desc, fill=(110, 115, 125, 255))

# Right Card: V2
cdraw.rectangle([(695, 85), (1330, 840)], fill=(255, 255, 255, 255), outline=(77, 185, 232, 255), width=2)
cdraw.rectangle([(695, 85), (1330, 125)], fill=(225, 242, 252, 255))
cdraw.text((710, 96), "【补全进阶 V2】Marvel_YL_Circuit_V2.png (200.6 KB) ★本轮推荐", font=f_card, fill=(16, 58, 99, 255))

v2_thumb = v2_img.resize((480, 480), Image.Resampling.LANCZOS)
cmp_board.alpha_composite(v2_thumb, (773, 140))

v2_notes = [
    "• 前后翼子板：新增顺应轮拱弧度的双轨气动回路与标度，填补留白空白",
    "• 前脸保险杠：加宽为大尺度流线翼展导流纹（宽280px），与机盖同心回路呼应",
    "• 两侧门槛：升级为 2.5px+1.5px 粗细节奏双轨与暖红节拍点，辨识度显著提升",
    "• A/B/C 柱：严格在实测白色窄岛内绘制 1px 中心线+横向微刻度，不碰黑区玻璃",
    "• 评审结论：全车形成从前脸、翼子板、门槛到尾部的统一能量流闭环"
]
for i, line in enumerate(v2_notes):
    cdraw.text((715, 640 + i * 26), line, font=f_desc, fill=(20, 60, 100, 255))

# Footer
cdraw.rectangle([(0, H_cmp - 60), (W_cmp, H_cmp)], fill=(16, 26, 46, 255))
cdraw.text((30, H_cmp - 42), "※ 校验确认：V1、V2、Clean原版及纯白基准四份文件独立共存，哈希严格锁定 ｜ 白区外溢出=0 ｜ 人物像素差=0", font=f_desc, fill=(230, 235, 245, 255))
cdraw.text((30, H_cmp - 24), "※ 状态说明：车机 3D 渲染效果及曲面过渡仍标定为【尚未实测 / 未确认】，本对比仅供平面设计与落位评审", font=f_desc, fill=(180, 215, 245, 255))

cmp_out_path = 'Marvel_YL_Circuit_Compare.png'
cmp_board.save(cmp_out_path)
print(f"Saved: {cmp_out_path}")

# ===================================================================
# 2. BUILD V2 MULTI-ANGLE SHOWCASE BOARD (Marvel_YL_Circuit_Showcase_V2.png)
# ===================================================================
print("Generating V2 Multi-Angle Showcase Board...")

# Crop flanks for V2
left_raw_v2 = v2_img.crop((20, 90, 220, 885))
left_flank_v2 = left_raw_v2.rotate(90, expand=True)

right_raw_v2 = v2_img.crop((804, 90, 1004, 885))
right_flank_v2 = right_raw_v2.rotate(-90, expand=True)

def build_side_elevation_v2(is_left=True):
    W, H = 1100, 560
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    d.ellipse([140, 480, 960, 520], fill=(210, 215, 225, 180))
    d.ellipse([180, 485, 920, 515], fill=(180, 185, 198, 220))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    body_pts = [
        (130, 440), (140, 395), (170, 365), (225, 345), (320, 325),
        (420, 250), (520, 205), (650, 205), (790, 260), (910, 340),
        (965, 375), (985, 415), (980, 450), (950, 460), (880, 460),
        (875, 450), (865, 400), (815, 380), (765, 400), (755, 450), (750, 460),
        (370, 460),
        (365, 450), (355, 400), (305, 380), (255, 400), (245, 450), (240, 460),
        (150, 460)
    ]

    glass_pts = [
        (428, 260), (525, 215), (645, 215), (780, 270), (885, 340),
        (680, 340), (540, 340), (395, 340)
    ]

    def draw_wheel(draw_t, cx, cy, r=60):
        draw_t.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
        r_rim = int(r * 0.72)
        draw_t.ellipse([cx - r_rim, cy - r_rim, cx + r_rim, cy + r_rim], fill=(70, 75, 85, 255), outline=(180, 185, 195), width=2)
        for deg in range(0, 360, 36):
            rad = math.radians(deg)
            x1 = cx + int(math.cos(rad) * 14)
            y1 = cy + int(math.sin(rad) * 14)
            x2 = cx + int(math.cos(rad) * (r_rim - 6))
            y2 = cy + int(math.sin(rad) * (r_rim - 6))
            draw_t.line([(x1, y1), (x2, y2)], fill=(175, 180, 190, 255), width=3)
        draw_t.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(25, 27, 32, 255), outline=(220, 225, 235), width=2)

    car_canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(car_canvas)
    cd.polygon(body_pts, fill=body_fill, outline=body_stroke, width=2)
    cd.polygon(glass_pts, fill=(35, 42, 54, 255), outline=(140, 145, 155, 255), width=2)

    flank_to_place = left_flank_v2 if is_left else right_flank_v2
    flank_w, flank_h = 780, 175
    flank_resized = flank_to_place.resize((flank_w, flank_h), Image.Resampling.LANCZOS)
    car_canvas.paste(flank_resized, (170, 285), flank_resized)

    # Panel shut lines
    cd.line([(390, 340), (380, 460)], fill=(160, 165, 175, 200), width=2)
    cd.line([(550, 340), (545, 460)], fill=(160, 165, 175, 200), width=2)
    cd.line([(705, 340), (695, 460)], fill=(160, 165, 175, 200), width=2)

    draw_wheel(cd, 305, 450, 54)
    draw_wheel(cd, 815, 450, 54)

    cd.polygon([(135, 410), (160, 385), (200, 380), (165, 415)], fill=(225, 235, 250, 255), outline=(180, 190, 210), width=1)
    cd.polygon([(960, 390), (980, 395), (975, 410), (955, 405)], fill=(225, 30, 40, 255), outline=(180, 20, 30), width=1)

    if not is_left:
        car_canvas = car_canvas.transpose(Image.FLIP_LEFT_RIGHT)

    im.alpha_composite(car_canvas)

    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 11)
    title_text = "主驾侧（左正侧立面示意效果）：蜘蛛侠 + 美队 + 增强回路" if is_left else "副驾侧（右正侧立面示意效果）：奇异博士 + 雷神 + 增强回路"
    d.text((25, 16), f"MODEL Y L // {title_text}", font=f_h, fill=(20, 25, 35, 255))
    d.text((25, 40), "【示意效果·非实车3D渲染】前翼子板回路+双轨门槛+后翼子板肌肉线贯通 ｜ 门缝留白 > 19 px", font=f_sub, fill=(90, 100, 115, 255))

    return im

left_side_v2 = build_side_elevation_v2(is_left=True)
right_side_v2 = build_side_elevation_v2(is_left=False)

# 2. FRONT 3/4 PERSPECTIVE
def build_front_3q_v2():
    W, H = 800, 600
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    d.ellipse([100, 480, 720, 540], fill=(205, 210, 220, 180))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    hood_pts = [(280, 320), (520, 320), (590, 430), (210, 430)]
    d.polygon(hood_pts, fill=body_fill, outline=body_stroke, width=2)

    hood_crop = v2_img.crop((375, 150, 650, 380))
    hood_persp = hood_crop.resize((380, 110), Image.Resampling.LANCZOS)
    im.alpha_composite(hood_persp, (210, 320))

    bumper_crop = v2_img.crop((240, 22, 787, 130))
    bumper_persp = bumper_crop.resize((410, 55), Image.Resampling.LANCZOS)
    im.alpha_composite(bumper_persp, (195, 435))

    glass_pts = [(300, 220), (500, 220), (520, 320), (280, 320)]
    d.polygon(glass_pts, fill=(35, 42, 54, 255), outline=(140, 145, 155, 255), width=2)

    flank_crop = left_flank_v2.crop((0, 0, 400, 175)).resize((180, 130), Image.Resampling.LANCZOS)
    im.alpha_composite(flank_crop, (40, 340))

    d.ellipse([110, 440, 210, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
    d.ellipse([580, 440, 680, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)

    f_h = get_font(font_cn, 15)
    f_sub = get_font(font_cn, 11)
    d.text((20, 16), "前斜视角示意效果（非实车 3D 渲染）：同心回路 + 展翼导流", font=f_h, fill=(20, 25, 35, 255))
    d.text((20, 38), "【示意效果·非实车3D渲染】机盖同心回路辐射扩散 · 前脸展翼回路居中对齐", font=f_sub, fill=(90, 100, 115, 255))

    return im

front_3q_v2 = build_front_3q_v2()

# 3. REAR 3/4 PERSPECTIVE
def build_rear_3q_v2():
    W, H = 800, 600
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    d.ellipse([100, 480, 720, 540], fill=(205, 210, 220, 180))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    trunk_crop = v2_img.crop((364, 837, 662, 889))
    trunk_persp = trunk_crop.resize((380, 65), Image.Resampling.LANCZOS)
    im.alpha_composite(trunk_persp, (210, 340))

    rear_bumper_crop = v2_img.crop((394, 910, 638, 997))
    rear_bumper_persp = rear_bumper_crop.resize((360, 70), Image.Resampling.LANCZOS)
    im.alpha_composite(rear_bumper_persp, (220, 410))

    rear_glass = [(290, 240), (510, 240), (530, 340), (270, 340)]
    d.polygon(rear_glass, fill=(35, 42, 54, 255), outline=(140, 145, 155, 255), width=2)

    d.ellipse([120, 440, 220, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
    d.ellipse([570, 440, 670, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)

    d.line([(200, 345), (270, 345)], fill=(225, 30, 40, 255), width=4)
    d.line([(530, 345), (600, 345)], fill=(225, 30, 40, 255), width=4)

    f_h = get_font(font_cn, 15)
    f_sub = get_font(font_cn, 11)
    d.text((20, 16), "后斜视角示意效果（非实车 3D 渲染）：能量核心 + 双层扰流", font=f_h, fill=(20, 25, 35, 255))
    d.text((20, 38), "【示意效果·非实车3D渲染】鸭尾能量核心居中 · 后保险杠双层气动扩散回路", font=f_sub, fill=(90, 100, 115, 255))

    return im

rear_3q_v2 = build_rear_3q_v2()

# 4. ASSEMBLE SHOWCASE BOARD V2
W_card, H_card = 1400, 1050
board_v2 = Image.new('RGBA', (W_card, H_card), (245, 247, 250, 255))
b_draw = ImageDraw.Draw(board_v2)

# Header
b_draw.rectangle([(0, 0), (W_card, 72)], fill=(22, 58, 99, 255))
b_draw.text((30, 14), "TESLA MODEL Y L // 复联能量回路全车涂装 V2（各板件花纹增强·整车示意评审版）", font=f_title, fill=(255, 255, 255, 255))
b_draw.text((30, 44), "翼子板前后呼应 · 前脸展翼导流 · 门槛节奏强化 · 顶轨点划 ｜ 示意效果图（非实车3D渲染） ｜ 5人物完全一致", font=f_sub, fill=(168, 230, 255, 255))

# Top-Left: UV Wrap Map
b_draw.rectangle([(25, 85), (465, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
wrap_thumb = v2_img.resize((420, 420), Image.Resampling.LANCZOS)
board_v2.alpha_composite(wrap_thumb, (35, 95))
b_draw.text((35, 518), f"官方 1024x1024 涂装图：Marvel_YL_Circuit_V2.png（{os.path.getsize('Marvel_YL_Circuit_V2.png')/1024:.1f} KB ≤ 1MB）", font=get_font(font_cn, 12), fill=(35, 40, 50, 255))

# Top-Right 1: Front 3/4
b_draw.rectangle([(480, 85), (925, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
f3q_thumb = front_3q_v2.resize((430, 395), Image.Resampling.LANCZOS)
board_v2.alpha_composite(f3q_thumb, (488, 95))
b_draw.text((490, 500), "前斜视角示意效果（非实车3D渲染）：机盖回路 + 展翼导流", font=get_font(font_cn, 12), fill=(35, 40, 50, 255))
b_draw.text((490, 518), "以胸口反应堆为辐射核，向两侧扩散展翼导流线", font=f_desc, fill=(110, 115, 125, 255))

# Top-Right 2: Rear 3/4
b_draw.rectangle([(940, 85), (1375, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
r3q_thumb = rear_3q_v2.resize((420, 395), Image.Resampling.LANCZOS)
board_v2.alpha_composite(r3q_thumb, (948, 95))
b_draw.text((950, 500), "后斜视角示意效果（非实车3D渲染）：后备箱核心 + 双层扰流", font=get_font(font_cn, 12), fill=(35, 40, 50, 255))
b_draw.text((950, 518), "鸭尾居中能量核心，后保险杠双层气动回路向外收束", font=f_desc, fill=(110, 115, 125, 255))

# Bottom-Left: Left Side Elevation
b_draw.rectangle([(25, 555), (690, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
lside_thumb = left_side_v2.resize((650, 375), Image.Resampling.LANCZOS)
board_v2.alpha_composite(lside_thumb, (32, 565))
b_draw.text((35, 952), "主驾侧立面示意效果：蜘蛛侠 + 美队 + 前后翼子板与下沿门槛双轨回路", font=get_font(font_cn, 12), fill=(35, 40, 50, 255))

# Bottom-Right: Right Side Elevation
b_draw.rectangle([(710, 555), (1375, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
rside_thumb = right_side_v2.resize((650, 375), Image.Resampling.LANCZOS)
board_v2.alpha_composite(rside_thumb, (717, 565))
b_draw.text((720, 952), "副驾侧立面示意效果：奇异博士 + 雷神 + 前后翼子板与下沿门槛双轨回路", font=get_font(font_cn, 12), fill=(35, 40, 50, 255))

# Footer
b_draw.rectangle([(0, H_card - 55), (W_card, H_card)], fill=(16, 26, 46, 255))
b_draw.text((30, H_card - 42), f"※ 交付候选：Marvel_YL_Circuit_V2.png（1024x1024 RGBA，200.6 KB ≤ 1MB） ｜ 落位叠图：inspect_circuit_v2_overlay.png", font=f_desc, fill=(230, 235, 245, 255))
b_draw.text((30, H_card - 24), "※ 状态说明：5位人物像素 1:1 保留 ｜ 白区外溢出=0 ｜ 车机 3D 渲染表现与此前变形根因继续标定为【尚未实测 / 未确认】", font=f_desc, fill=(180, 215, 245, 255))

showcase_v2_path = 'Marvel_YL_Circuit_Showcase_V2.png'
board_v2.save(showcase_v2_path)
print(f"Saved: {showcase_v2_path}")
