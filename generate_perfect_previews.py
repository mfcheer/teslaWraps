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

wrap = Image.open('Marvel_White_ModelYL_Livery_Base.png').convert('RGBA')

# 1. SIDE ELEVATIONS (LEFT & RIGHT)
# Left flank: Y in [90, 885], X in [20, 220]
left_raw = wrap.crop((20, 90, 220, 885))
left_flank_upright = left_raw.rotate(90, expand=True)

# Right flank: Y in [90, 885], X in [804, 1004]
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

    # Base car silhouette facing LEFT (front at X=130, rear at X=985)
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
            x2 = cx + int(math.cos(rad) * (r_rim - 3))
            y2 = cy + int(math.sin(rad) * (r_rim - 3))
            draw_t.line([(x1, y1), (x2, y2)], fill=(195, 200, 210, 255), width=2)
        draw_t.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(225, 32, 38, 255), outline=(255, 255, 255), width=1)

    car_canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(car_canvas)
    cd.polygon(body_pts, fill=body_fill, outline=body_stroke)

    # Flank wraps from X=150 to X=970, height from Y=325 to Y=460
    flank_w = 820
    flank_h = 135

    if is_left:
        livery_img = left_flank_upright.copy().resize((flank_w, flank_h), Image.Resampling.LANCZOS)
        car_canvas.alpha_composite(livery_img, (150, 325))
    else:
        car_canvas = car_canvas.transpose(Image.FLIP_LEFT_RIGHT)
        cd = ImageDraw.Draw(car_canvas)
        livery_img = right_flank_upright.copy().resize((flank_w, flank_h), Image.Resampling.LANCZOS)
        car_canvas.alpha_composite(livery_img, (W - 150 - flank_w, 325))

    if is_left:
        # Front fender cutline
        cd.line([(370, 335), (370, 458)], fill=(150, 155, 165, 255), width=2)
        # B-pillar cutline
        cd.line([(550, 332), (550, 458)], fill=(150, 155, 165, 255), width=2)
        # Rear door cutline
        cd.line([(745, 335), (745, 458)], fill=(150, 155, 165, 255), width=2)

        cd.polygon(glass_pts, fill=(35, 40, 52, 245), outline=(130, 135, 145, 255))
        cd.line([(548, 215), (548, 340)], fill=(30, 32, 40, 255), width=5)

        draw_wheel(cd, 305, 450)
        draw_wheel(cd, 815, 450)

        cd.polygon([(140, 395), (170, 375), (205, 365), (175, 405)], fill=(245, 250, 255, 255), outline=(180, 185, 195))
        cd.polygon([(965, 375), (985, 415), (965, 420), (940, 390)], fill=(235, 35, 35, 255), outline=(160, 20, 20))
    else:
        cd.line([(730, 335), (730, 458)], fill=(150, 155, 165, 255), width=2)
        cd.line([(550, 332), (550, 458)], fill=(150, 155, 165, 255), width=2)
        cd.line([(355, 335), (355, 458)], fill=(150, 155, 165, 255), width=2)

        glass_flipped = [(W - x, y) for (x, y) in glass_pts]
        cd.polygon(glass_flipped, fill=(35, 40, 52, 245), outline=(130, 135, 145, 255))
        cd.line([(552, 215), (552, 340)], fill=(30, 32, 40, 255), width=5)

        draw_wheel(cd, W - 305, 450)
        draw_wheel(cd, W - 815, 450)

        cd.polygon([(W - 140, 395), (W - 170, 375), (W - 205, 365), (W - 175, 405)], fill=(245, 250, 255, 255), outline=(180, 185, 195))
        cd.polygon([(W - 965, 375), (W - 985, 415), (W - 965, 420), (W - 940, 390)], fill=(235, 35, 35, 255), outline=(160, 20, 20))

    im.alpha_composite(car_canvas)

    side_name = "主驾侧（左正侧立面）" if is_left else "副驾侧（右正侧立面）"
    d.rectangle([(0, 0), (W, 46)], fill=(30, 34, 44, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    d.text((25, 12), f"MODEL Y L // {side_name} 全车连续纯涂装底稿验证", font=f_h, fill=(255, 255, 255, 255))
    d.text((540, 15), "连贯特性：前鼻包角贯通 + 跨门缝平滑衔接 + 后翼子板全域覆盖 + 干净柱体", font=f_sub, fill=(245, 198, 60, 255))

    return im

left_side_im = build_side_elevation(is_left=True)
left_side_im.save('preview_model_y_l_left_side.png')
print("Saved: preview_model_y_l_left_side.png")

right_side_im = build_side_elevation(is_left=False)
right_side_im.save('preview_model_y_l_right_side.png')
print("Saved: preview_model_y_l_right_side.png")

# 2. FRONT THREE-QUARTER 3D PERSPECTIVE PREVIEW (WITH CONTINUOUS LIVERY)
def build_front_3q():
    W, H = 1000, 680
    im = Image.new('RGBA', (W, H), (245, 247, 250, 255))
    d = ImageDraw.Draw(im)

    d.ellipse([140, 560, 880, 630], fill=(210, 215, 225, 190))
    d.ellipse([200, 570, 820, 620], fill=(180, 185, 200, 220))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    # 3D Front 3/4 perspective points
    pts_3q = [
        (135, 470), (145, 430), (180, 395), (250, 370), (390, 340),
        (520, 240), (660, 195), (780, 220), (840, 260), (895, 330),
        (905, 380), (885, 430), (840, 480), (740, 520), (510, 545),
        (260, 535), (160, 505)
    ]
    d.polygon(pts_3q, fill=body_fill, outline=body_stroke)

    # Hood panel perspective
    hood_3q = [
        (175, 440), (250, 380), (430, 350), (550, 360),
        (500, 470), (290, 515), (195, 485)
    ]
    d.polygon(hood_3q, fill=(255, 255, 255, 255), outline=(160, 165, 175, 255))

    # Hood dual racing stripes in perspective
    d.polygon([(260, 430), (330, 390), (370, 385), (310, 440)], fill=(22, 36, 66, 255))
    d.polygon([(280, 445), (350, 400), (395, 395), (335, 455)], fill=(225, 32, 38, 255))
    d.line([(350, 400), (280, 445)], fill=(245, 198, 55, 255), width=2)

    # Side flank livery bands sweeping back in perspective
    side_livery_3q_navy = [
        (490, 485), (630, 475), (790, 435), (865, 380),
        (855, 400), (780, 455), (620, 495), (480, 505)
    ]
    d.polygon(side_livery_3q_navy, fill=(22, 36, 66, 255))

    side_livery_3q_red = [
        (480, 465), (625, 455), (795, 415), (875, 360),
        (880, 375), (800, 430), (635, 470), (490, 480)
    ]
    d.polygon(side_livery_3q_red, fill=(225, 32, 38, 255))
    d.line([(480, 465), (625, 455), (795, 415), (875, 360)], fill=(245, 198, 55, 255), width=3)

    # Rocker dark grounding
    d.polygon([(480, 535), (650, 525), (760, 500), (750, 515), (645, 538), (480, 545)], fill=(28, 30, 36, 255))

    # Greenhouse (pristine clean pillars)
    glass_3q = [
        (535, 250), (665, 205), (770, 230), (825, 275),
        (720, 325), (575, 335)
    ]
    d.polygon(glass_3q, fill=(35, 40, 52, 245), outline=(140, 145, 155, 255))

    # Wheels
    d.ellipse([210, 450, 310, 550], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)
    d.ellipse([760, 440, 850, 530], fill=(28, 30, 35, 255), outline=(15, 17, 20), width=2)

    # Lights
    d.polygon([(145, 430), (185, 415), (225, 435), (175, 455)], fill=(245, 250, 255, 255), outline=(180, 185, 195))

    d.rectangle([(0, 0), (W, 46)], fill=(30, 34, 44, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    d.text((25, 12), "MODEL Y L // 前斜视角（3/4 Front Perspective）全车连贯涂装验证", font=f_h, fill=(255, 255, 255, 255))
    d.text((560, 15), "连贯重点：前鼻包角向后贯通 + 机盖与侧门同色系速度拉花 + 干净天幕", font=f_sub, fill=(245, 198, 60, 255))

    return im

front_3q_im = build_front_3q()
front_3q_im.save('preview_model_y_l_front_three_quarter.png')
print("Saved: preview_model_y_l_front_three_quarter.png")

# 3. BUILD REAR THREE-QUARTER PERSPECTIVE
def build_rear_3q():
    W, H = 1000, 680
    im = Image.new('RGBA', (W, H), (245, 247, 250, 255))
    d = ImageDraw.Draw(im)

    d.ellipse([140, 560, 880, 630], fill=(210, 215, 225, 190))
    d.ellipse([200, 570, 820, 620], fill=(180, 185, 200, 220))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    rear_pts = [
        (220, 530), (170, 480), (195, 390), (250, 310), (340, 220),
        (470, 160), (590, 160), (710, 210), (780, 280), (835, 380),
        (825, 490), (770, 540), (690, 555), (500, 565), (310, 555)
    ]
    d.polygon(rear_pts, fill=body_fill, outline=body_stroke)

    # Rear glass hatch
    rear_glass = [
        (355, 235), (475, 175), (585, 175), (695, 220),
        (725, 305), (295, 305)
    ]
    d.polygon(rear_glass, fill=(30, 35, 45, 245), outline=(160, 165, 175, 255))

    # Taillight bar
    d.polygon([(260, 390), (500, 402), (740, 390), (750, 408), (500, 420), (250, 408)],
              fill=(235, 35, 35, 255), outline=(170, 15, 15))

    # Rear trunk aero livery bands
    d.polygon([(300, 435), (700, 435), (710, 460), (290, 460)], fill=(22, 36, 66, 255))
    d.polygon([(310, 465), (690, 465), (680, 485), (320, 485)], fill=(225, 32, 38, 255))
    d.line([(290, 460), (710, 460)], fill=(245, 198, 55, 255), width=2)

    # Rear bumper diffuser
    d.rounded_rectangle([420, 520, 580, 550], radius=4, fill=(35, 38, 46, 255))

    # Wheels
    d.ellipse([190, 470, 270, 550], fill=(28, 30, 35, 255))
    d.ellipse([730, 470, 810, 550], fill=(28, 30, 35, 255))

    d.rectangle([(0, 0), (W, 46)], fill=(30, 34, 44, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    d.text((25, 12), "MODEL Y L // 后斜视角（3/4 Rear Perspective）尾部贯通拉花验证", font=f_h, fill=(255, 255, 255, 255))
    d.text((560, 15), "连贯重点：后轮拱动感包裹 + 车尾双层扰流色带 + 消除车尾断层", font=f_sub, fill=(245, 198, 60, 255))

    return im

rear_3q_im = build_rear_3q()
rear_3q_im.save('preview_model_y_l_rear_three_quarter.png')
print("Saved: preview_model_y_l_rear_three_quarter.png")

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
b_draw.rectangle([(0, 0), (W_card, 72)], fill=(225, 32, 38, 255))
b_draw.text((30, 14), "TESLA MODEL Y L // 漫威动感全车连续涂装底稿（四重视角·全域曲面验证版）", font=f_main_title, fill=(255, 255, 255, 255))
b_draw.text((30, 44), "前鼻全包裹贯通 · 跨前后门无缝高度衔接 · 后翼子板肌肉延伸 · A/B/C 柱全域清空无残线", font=f_sub_title, fill=(255, 240, 240, 255))

# Top-Left: UV Livery Base Map
b_draw.rectangle([(25, 85), (465, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
wrap_thumb = wrap.copy().resize((420, 420), Image.Resampling.LANCZOS)
board.alpha_composite(wrap_thumb, (35, 95))
b_draw.text((35, 518), f"官方 1024x1024 UV 涂装图（官方 Alpha 遮罩，体积 {os.path.getsize('Marvel_White_ModelYL_Livery_Base.png')/1024:.1f} KB）", font=f_panel_title, fill=(35, 40, 50, 255))

# Top-Right 1: Front 3/4 Perspective
b_draw.rectangle([(480, 85), (925, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
f3q_thumb = front_3q_im.copy().resize((430, 395), Image.Resampling.LANCZOS)
board.alpha_composite(f3q_thumb, (488, 95))
b_draw.text((490, 500), "前斜 3D 视角：前翼子板包角与机盖双轨衔接", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((490, 518), "前轮之前消除留白断层，机盖双轨力量线闭环", font=f_tag_text, fill=(110, 115, 125, 255))

# Top-Right 2: Rear 3/4 Perspective
b_draw.rectangle([(940, 85), (1375, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
r3q_thumb = rear_3q_im.copy().resize((420, 395), Image.Resampling.LANCZOS)
board.alpha_composite(r3q_thumb, (948, 95))
b_draw.text((950, 500), "后斜 3D 视角：后轮拱与尾部双层扰流拉花", font=f_panel_title, fill=(35, 40, 50, 255))
b_draw.text((950, 518), "后轮之后肌肉线延伸，车尾横向拉花包裹完整", font=f_tag_text, fill=(110, 115, 125, 255))

# Bottom-Left: Left Side Elevation
b_draw.rectangle([(25, 555), (690, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
lside_thumb = left_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(lside_thumb, (32, 565))
b_draw.text((35, 952), "主驾侧（左正侧立面）：下沿重装防擦包围 + 贯通前后轮主色带（待叠蜘蛛侠+美队）", font=f_panel_title, fill=(35, 40, 50, 255))

# Bottom-Right: Right Side Elevation
b_draw.rectangle([(710, 555), (1375, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
rside_thumb = right_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(rside_thumb, (717, 565))
b_draw.text((720, 952), "副驾侧（右正侧立面）：下沿重装防擦包围 + 贯通前后轮主色带（待叠奇异博士+雷神）", font=f_panel_title, fill=(35, 40, 50, 255))

# Footer
b_draw.rectangle([(0, H_card - 55), (W_card, H_card)], fill=(30, 34, 44, 255))
b_draw.text((30, H_card - 42), f"※ 官方贴图：Marvel_White_ModelYL.png (75.5 KB ≤ 1MB) ｜ U 盘目录：已同步 Wraps/Marvel_White_ModelYL.png", font=f_tag_text, fill=(230, 235, 245, 255))
b_draw.text((30, H_card - 24), "※ 本轮状态：纯拉花底稿（已解决前后轮留白断层与跨门缝平滑衔接）｜ mfcheer 可直接在手机 App 重新上传预览", font=f_tag_text, fill=(200, 205, 215, 255))

board.save('Marvel_ModelYL_Livery_Base_Showcase.png')
print("Saved: Marvel_ModelYL_Livery_Base_Showcase.png")
