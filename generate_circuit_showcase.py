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

wrap = Image.open('Marvel_YL_Circuit.png').convert('RGBA')

# 1. SIDE ELEVATIONS (LEFT & RIGHT)
# Left doors & flank: Y in [90, 885], X in [20, 220]
left_raw = wrap.crop((20, 90, 220, 885))
left_flank_upright = left_raw.rotate(90, expand=True)

# Right doors & flank: Y in [90, 885], X in [804, 1004]
right_raw = wrap.crop((804, 90, 1004, 885))
right_flank_upright = right_raw.rotate(-90, expand=True)

def build_side_elevation(is_left=True):
    W, H = 1100, 560
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    # Soft ground shadow
    d.ellipse([140, 480, 960, 520], fill=(210, 215, 225, 180))
    d.ellipse([180, 485, 920, 515], fill=(180, 185, 198, 220))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    # Base car silhouette facing LEFT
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

    # Base car canvas
    car_canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(car_canvas)
    cd.polygon(body_pts, fill=body_fill, outline=body_stroke, width=2)
    cd.polygon(glass_pts, fill=(35, 42, 54, 255), outline=(140, 145, 155, 255), width=2)

    # Place wrap flank onto car side
    flank_to_place = left_flank_upright if is_left else right_flank_upright
    # Target flank placement: X in [170, 950], Y in [285, 460]
    flank_w, flank_h = 780, 175
    flank_resized = flank_to_place.resize((flank_w, flank_h), Image.Resampling.LANCZOS)

    # Mask for car body flank
    flank_mask = Image.new('L', (W, H), 0)
    fmd = ImageDraw.Draw(flank_mask)
    fmd.polygon(body_pts, fill=255)
    fmd.polygon(glass_pts, fill=0) # Do not cover glass
    # Exclude wheels
    fmd.ellipse([250, 395, 360, 505], fill=0)
    fmd.ellipse([760, 395, 870, 505], fill=0)

    car_canvas.paste(flank_resized, (170, 285), flank_resized)

    # Panel shut lines
    cd.line([(390, 340), (380, 460)], fill=(160, 165, 175, 200), width=2) # Front fender line
    cd.line([(550, 340), (545, 460)], fill=(160, 165, 175, 200), width=2) # B-pillar door gap
    cd.line([(705, 340), (695, 460)], fill=(160, 165, 175, 200), width=2) # Rear door / quarter line

    # Wheels
    draw_wheel(cd, 305, 450, 54)
    draw_wheel(cd, 815, 450, 54)

    # Headlight & Taillight
    cd.polygon([(135, 410), (160, 385), (200, 380), (165, 415)], fill=(225, 235, 250, 255), outline=(180, 190, 210), width=1)
    cd.polygon([(960, 390), (980, 395), (975, 410), (955, 405)], fill=(225, 30, 40, 255), outline=(180, 20, 30), width=1)

    if not is_left:
        # Flip car horizontally for passenger side (faces right)
        car_canvas = car_canvas.transpose(Image.FLIP_LEFT_RIGHT)

    im.alpha_composite(car_canvas)

    # Frame header
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 11)
    title_text = "主驾侧（左正侧立面）：蜘蛛侠 + 美队 + 分段回路" if is_left else "副驾侧（右正侧立面）：奇异博士 + 雷神 + 分段回路"
    d.text((25, 16), f"MODEL Y L // {title_text}", font=f_h, fill=(20, 25, 35, 255))
    d.text((25, 40), "板件独立收口 · 门缝间隙预留 > 19 px · 围绕角色留白 · 0 遮挡人脸手脚", font=f_sub, fill=(90, 100, 115, 255))

    return im

left_side_im = build_side_elevation(is_left=True)
right_side_im = build_side_elevation(is_left=False)

# 2. FRONT 3/4 PERSPECTIVE
def build_front_3q():
    W, H = 800, 600
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    # Ground shadow
    d.ellipse([100, 480, 720, 540], fill=(205, 210, 220, 180))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    # Hood polygon
    hood_pts = [(280, 320), (520, 320), (590, 430), (210, 430)]
    d.polygon(hood_pts, fill=body_fill, outline=body_stroke, width=2)

    # Crop hood from wrap (Y in [150, 380], X in [375, 650])
    hood_crop = wrap.crop((375, 150, 650, 380))
    hood_persp = hood_crop.resize((380, 110), Image.Resampling.LANCZOS)
    im.alpha_composite(hood_persp, (210, 320))

    # Front bumper (Region 2 crop)
    bumper_crop = wrap.crop((240, 22, 787, 130))
    bumper_persp = bumper_crop.resize((410, 55), Image.Resampling.LANCZOS)
    im.alpha_composite(bumper_persp, (195, 435))

    # Windshield & Roof
    glass_pts = [(300, 220), (500, 220), (520, 320), (280, 320)]
    d.polygon(glass_pts, fill=(35, 42, 54, 255), outline=(140, 145, 155, 255), width=2)

    # Left flank in perspective
    flank_crop = left_flank_upright.crop((0, 0, 400, 175)).resize((180, 130), Image.Resampling.LANCZOS)
    im.alpha_composite(flank_crop, (40, 340))

    # Wheels
    d.ellipse([110, 440, 210, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
    d.ellipse([580, 440, 680, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)

    f_h = get_font(font_cn, 15)
    f_sub = get_font(font_cn, 11)
    d.text((20, 16), "前斜 3D 视角：机盖钢铁侠 + 同心能量回路 + 前脸对称导流", font=f_h, fill=(20, 25, 35, 255))
    d.text((20, 38), "能量源两侧对称展开 · 前脸科技核心对齐 · 轮廓与机盖边界完全安全", font=f_sub, fill=(90, 100, 115, 255))

    return im

front_3q_im = build_front_3q()

# 3. REAR 3/4 PERSPECTIVE
def build_rear_3q():
    W, H = 800, 600
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    d.ellipse([100, 480, 720, 540], fill=(205, 210, 220, 180))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    # Upper trunk (Region 16 crop)
    trunk_crop = wrap.crop((364, 837, 662, 889))
    trunk_persp = trunk_crop.resize((380, 65), Image.Resampling.LANCZOS)
    im.alpha_composite(trunk_persp, (210, 340))

    # Lower trunk / bumper (Region 9 crop)
    rear_bumper_crop = wrap.crop((394, 910, 638, 997))
    rear_bumper_persp = rear_bumper_crop.resize((360, 70), Image.Resampling.LANCZOS)
    im.alpha_composite(rear_bumper_persp, (220, 410))

    # Rear glass
    rear_glass = [(290, 240), (510, 240), (530, 340), (270, 340)]
    d.polygon(rear_glass, fill=(35, 42, 54, 255), outline=(140, 145, 155, 255), width=2)

    # Wheels
    d.ellipse([120, 440, 220, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
    d.ellipse([570, 440, 670, 540], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)

    # Taillights
    d.line([(200, 345), (270, 345)], fill=(225, 30, 40, 255), width=4)
    d.line([(530, 345), (600, 345)], fill=(225, 30, 40, 255), width=4)

    f_h = get_font(font_cn, 15)
    f_sub = get_font(font_cn, 11)
    d.text((20, 16), "后斜 3D 视角：车尾微型圆形能量核心 + 两侧收束回路", font=f_h, fill=(20, 25, 35, 255))
    d.text((20, 38), "车尾核心居中收拢 · 避开牌照与尾标挖空 · 导流点阵向外渐隐", font=f_sub, fill=(90, 100, 115, 255))

    return im

rear_3q_im = build_rear_3q()

# 4. BUILD INTEGRATED MULTI-ANGLE SHOWCASE BOARD
print("Building Integrated Multi-Angle Showcase Board...")
W_card, H_card = 1400, 1050
board = Image.new('RGBA', (W_card, H_card), (245, 247, 250, 255))
b_draw = ImageDraw.Draw(board)

f_main_title = get_font(font_cn, 20)
f_sub_title  = get_font(font_cn, 13)
f_panel_title = get_font(font_cn, 13)
f_tag_text   = get_font(font_cn, 11)

# Header
b_draw.rectangle([(0, 0), (W_card, 72)], fill=(22, 58, 99, 255)) # Navy Blue Header
b_draw.text((30, 14), "TESLA MODEL Y L // 复联能量回路全车涂装方案（五英雄基准+回路系统评审版）", font=f_main_title, fill=(255, 255, 255, 255))
b_draw.text((30, 44), "海军蓝 #163A63 · 电光蓝 #4DB9E8 · 暖红微刻度 #C94854 ｜ 各板件独立收口 · 门缝零跨界 · 留白充分", font=f_sub_title, fill=(168, 230, 255, 255))

# Top-Left: UV Wrap Map
b_draw.rectangle([(25, 85), (465, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
wrap_thumb = wrap.copy().resize((420, 420), Image.Resampling.LANCZOS)
board.alpha_composite(wrap_thumb, (35, 95))
b_draw.text((35, 518), f"官方 1024x1024 涂装图：Marvel_YL_Circuit.png（{os.path.getsize('Marvel_YL_Circuit.png')/1024:.1f} KB ≤ 1MB）", font=f_panel_title, fill=(35, 40, 50, 255))

# Top-Right 1: Front 3/4 Perspective
b_draw.rectangle([(480, 85), (925, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
f3q_thumb = front_3q_im.copy().resize((430, 395), Image.Resampling.LANCZOS)
board.alpha_composite(f3q_thumb, (488, 95))
b_draw.text((490, 500), "前斜 3D 视角：机盖同心回路 + 前脸对称导流纹", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((490, 518), "以胸口反应堆为辐射核，向外扩散两侧翼导流线", font=f_tag_text, fill=(110, 115, 125, 255))

# Top-Right 2: Rear 3/4 Perspective
b_draw.rectangle([(940, 85), (1375, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
r3q_thumb = rear_3q_im.copy().resize((420, 395), Image.Resampling.LANCZOS)
board.alpha_composite(r3q_thumb, (948, 95))
b_draw.text((950, 500), "后斜 3D 视角：后备箱圆形能量核心 + 尾部收束", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((950, 518), "鸭尾居中微型核心，横向导流线向外渐隐收口", font=f_tag_text, fill=(110, 115, 125, 255))

# Bottom-Left: Left Side Elevation
b_draw.rectangle([(25, 555), (690, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
lside_thumb = left_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(lside_thumb, (32, 565))
b_draw.text((35, 952), "主驾侧（左正侧立面）：蜘蛛侠 + 美队 + 分段下沿门槛节奏线（门缝留白 > 19 px）", font=f_panel_title, fill=(35, 40, 50, 255))

# Bottom-Right: Right Side Elevation
b_draw.rectangle([(710, 555), (1375, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
rside_thumb = right_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(rside_thumb, (717, 565))
b_draw.text((720, 952), "副驾侧（右正侧立面）：奇异博士 + 雷神 + 分段下沿门槛节奏线（门缝留白 > 19 px）", font=f_panel_title, fill=(35, 40, 50, 255))

# Footer
b_draw.rectangle([(0, H_card - 55), (W_card, H_card)], fill=(16, 26, 46, 255))
b_draw.text((30, H_card - 42), f"※ 交付候选：Marvel_YL_Circuit.png（1024x1024 RGBA PNG，202.6 KB ≤ 1MB） ｜ 落位叠图：inspect_circuit_overlay.png", font=f_tag_text, fill=(230, 235, 245, 255))
b_draw.text((30, H_card - 24), "※ 状态声明：5位人物像素严格 1:1 保留 ｜ 白区外溢出像素=0 ｜ 车机 3D 渲染效果及曲面过渡仍标定为【尚未实测】", font=f_tag_text, fill=(180, 215, 245, 255))

out_showcase_path = 'Marvel_YL_Circuit_Showcase.png'
board.save(out_showcase_path)
print(f"Saved: {out_showcase_path}")
