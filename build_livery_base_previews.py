import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

print("=== Building Livery Base Previews & Showcase Board ===")

font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'
font_en = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
font_en_bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

wrap = Image.open('Marvel_White_ModelYL_Livery_Base.png').convert('RGBA')

# 1. Extract side textures
# Left side: X in [20, 185], Y in [200, 830]
# Rotate 90: Front is Left, Rear is Right, Rocker is Bottom, Beltline is Top
left_side_raw = wrap.crop((20, 200, 185, 830))
left_side_upright = left_side_raw.rotate(90, expand=True)

# Right side: X in [839, 1004], Y in [200, 830]
# Rotate -90: Front is Right, Rear is Left, Rocker is Bottom, Beltline is Top
right_side_raw = wrap.crop((839, 200, 1004, 830))
right_side_upright = right_side_raw.rotate(-90, expand=True)

def build_side_elevation(is_left=True):
    W, H = 1100, 560
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    # Soft ground shadow
    d.ellipse([140, 480, 960, 520], fill=(210, 215, 225, 180))
    d.ellipse([180, 485, 920, 515], fill=(180, 185, 198, 220))

    body_fill = (252, 253, 254, 255)
    body_stroke = (35, 40, 50, 255)

    # Base car silhouette facing LEFT (front at X=140, rear at X=950)
    body_pts = [
        (130, 440), (140, 395), (170, 365), (225, 345), (320, 325),
        (420, 250), (520, 205), (650, 205), (790, 260), (910, 340),
        (965, 375), (985, 415), (980, 450), (950, 460), (880, 460),
        # Rear wheelarch cutout
        (875, 450), (865, 400), (815, 380), (765, 400), (755, 450), (750, 460),
        (370, 460),
        # Front wheelarch cutout
        (365, 450), (355, 400), (305, 380), (255, 400), (245, 450), (240, 460),
        (150, 460)
    ]

    # Glass greenhouse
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

    # Place side livery texture across the entire body flank
    # Flank from X=250 to X=870, height from Y=330 to Y=460
    flank_w = 620
    flank_h = 130

    if is_left:
        livery_img = left_side_upright.copy().resize((flank_w, flank_h), Image.Resampling.LANCZOS)
        car_canvas.alpha_composite(livery_img, (250, 330))
    else:
        # Flip car body horizontally so front is at right
        car_canvas = car_canvas.transpose(Image.FLIP_LEFT_RIGHT)
        cd = ImageDraw.Draw(car_canvas)
        # For right side, front is at right, right_side_upright front is at right
        livery_img = right_side_upright.copy().resize((flank_w, flank_h), Image.Resampling.LANCZOS)
        car_canvas.alpha_composite(livery_img, (W - 250 - flank_w, 330))

    # Add door shutlines, window frame, and wheels
    if is_left:
        # Panel shutlines
        cd.line([(370, 338), (370, 458)], fill=(150, 155, 165, 255), width=2) # Front fender line
        cd.line([(550, 335), (550, 458)], fill=(150, 155, 165, 255), width=2) # B-pillar line
        cd.line([(745, 338), (745, 458)], fill=(150, 155, 165, 255), width=2) # Rear door / quarter line

        # Glass
        cd.polygon(glass_pts, fill=(35, 40, 52, 245), outline=(130, 135, 145, 255))
        cd.line([(548, 215), (548, 340)], fill=(30, 32, 40, 255), width=5) # B-pillar glass divider

        # Wheels
        draw_wheel(cd, 305, 450)
        draw_wheel(cd, 815, 450)

        # Headlight & Taillight
        cd.polygon([(140, 395), (170, 375), (205, 365), (175, 405)], fill=(245, 250, 255, 255), outline=(180, 185, 195))
        cd.polygon([(965, 375), (985, 415), (965, 420), (940, 390)], fill=(235, 35, 35, 255), outline=(160, 20, 20))
    else:
        # Flipped coords
        # Fender line at W - 370 = 730
        cd.line([(730, 338), (730, 458)], fill=(150, 155, 165, 255), width=2)
        # B-pillar line at W - 550 = 550
        cd.line([(550, 335), (550, 458)], fill=(150, 155, 165, 255), width=2)
        # Rear door line at W - 745 = 355
        cd.line([(355, 338), (355, 458)], fill=(150, 155, 165, 255), width=2)

        # Flipped glass
        glass_flipped = [(W - x, y) for (x, y) in glass_pts]
        cd.polygon(glass_flipped, fill=(35, 40, 52, 245), outline=(130, 135, 145, 255))
        cd.line([(552, 215), (552, 340)], fill=(30, 32, 40, 255), width=5)

        # Wheels
        draw_wheel(cd, W - 305, 450)
        draw_wheel(cd, W - 815, 450)

        # Lights
        cd.polygon([(W - 140, 395), (W - 170, 375), (W - 205, 365), (W - 175, 405)], fill=(245, 250, 255, 255), outline=(180, 185, 195))
        cd.polygon([(W - 965, 375), (W - 985, 415), (W - 965, 420), (W - 940, 390)], fill=(235, 35, 35, 255), outline=(160, 20, 20))

    im.alpha_composite(car_canvas)

    # Title header
    side_name = "主驾侧（左正侧立面）" if is_left else "副驾侧（右正侧立面）"
    d.rectangle([(0, 0), (W, 46)], fill=(30, 34, 44, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    d.text((25, 12), f"MODEL Y L // {side_name} 纯涂装底稿验证（无角色干扰）", font=f_h, fill=(255, 255, 255, 255))
    d.text((600, 15), "验证重点：车门下沿深色重装防擦包围 + 贯穿式红蓝金主色带 + 干净 A/B/C 柱", font=f_sub, fill=(245, 198, 60, 255))

    return im

left_side_im = build_side_elevation(is_left=True)
left_side_im.save('preview_model_y_l_left_side.png')
print("Saved: preview_model_y_l_left_side.png")

right_side_im = build_side_elevation(is_left=False)
right_side_im.save('preview_model_y_l_right_side.png')
print("Saved: preview_model_y_l_right_side.png")

# 2. Build Front Hood Elevation
def build_hood_view():
    W, H = 800, 600
    im = Image.new('RGBA', (W, H), (248, 250, 253, 255))
    d = ImageDraw.Draw(im)

    d.rectangle([(0, 0), (W, 46)], fill=(30, 34, 44, 255))
    f_h = get_font(font_cn, 16)
    f_sub = get_font(font_cn, 12)
    d.text((25, 12), "MODEL Y L // 前机盖赛车涂装底稿展开视图", font=f_h, fill=(255, 255, 255, 255))
    d.text((450, 15), "验证重点：双轨赛车动感拉花 + 科技导流箭头 + 弧度收口", font=f_sub, fill=(245, 198, 60, 255))

    # Crop hood from wrap: X in [370, 654], Y in [60, 345]
    hood_crop = wrap.crop((370, 60, 654, 345))
    # Resize and place in center
    hood_disp = hood_crop.resize((480, 480), Image.Resampling.LANCZOS)
    im.alpha_composite(hood_disp, (160, 75))

    # Outer border
    d.rectangle([(160, 75), (640, 555)], outline=(200, 205, 215), width=1)
    return im

hood_im = build_hood_view()
hood_im.save('preview_model_y_l_hood.png')
print("Saved: preview_model_y_l_hood.png")

# 3. Build Integrated Multi-Angle Review Board
print("Generating Livery Base Showcase Board...")
W_card, H_card = 1400, 1050
board = Image.new('RGBA', (W_card, H_card), (245, 247, 250, 255))
b_draw = ImageDraw.Draw(board)

f_main_title = get_font(font_cn, 20)
f_sub_title  = get_font(font_cn, 13)
f_panel_title = get_font(font_cn, 13)
f_tag_text   = get_font(font_cn, 11)

# Header
b_draw.rectangle([(0, 0), (W_card, 72)], fill=(225, 32, 38, 255))
b_draw.text((30, 14), "TESLA MODEL Y L // 漫威动感全车涂装底稿看板（纯拉花·无角色验证版）", font=f_main_title, fill=(255, 255, 255, 255))
b_draw.text((30, 44), "贯穿式红蓝金主色带 · 车门下沿重装防擦包围 · A/B/C 柱全域清空无杂线 · 机盖对称双轨赛道动感拉花", font=f_sub_title, fill=(255, 240, 240, 255))

# Top-Left: UV Livery Base Map
b_draw.rectangle([(25, 85), (465, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
wrap_thumb = wrap.copy().resize((420, 420), Image.Resampling.LANCZOS)
board.alpha_composite(wrap_thumb, (35, 95))
b_draw.text((35, 518), f"官方 1024x1024 UV 涂装底图（Alpha 官方遮罩，体积 {os.path.getsize('Marvel_White_ModelYL_Livery_Base.png')/1024:.1f} KB）", font=f_panel_title, fill=(35, 40, 50, 255))

# Top-Right: Front Hood Base View
b_draw.rectangle([(480, 85), (1375, 535)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
hood_thumb = hood_im.copy().resize((865, 415), Image.Resampling.LANCZOS)
board.alpha_composite(hood_thumb, (495, 95))
b_draw.text((505, 518), "前机盖赛车拉花底稿（对称双轨红蓝金色带 + 车头导流箭头，与侧身主色系完全呼应）", font=f_panel_title, fill=(35, 40, 50, 255))

# Bottom-Left: Left Side Elevation
b_draw.rectangle([(25, 555), (690, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
lside_thumb = left_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(lside_thumb, (32, 565))
b_draw.text((35, 952), "主驾侧（左正侧立面）：下沿重装深色包围 + 前后贯穿式战术主色带（待叠加蜘蛛侠与美队）", font=f_panel_title, fill=(35, 40, 50, 255))

# Bottom-Right: Right Side Elevation
b_draw.rectangle([(710, 555), (1375, 975)], fill=(255, 255, 255, 255), outline=(215, 220, 230), width=1)
rside_thumb = right_side_im.copy().resize((650, 375), Image.Resampling.LANCZOS)
board.alpha_composite(rside_thumb, (717, 565))
b_draw.text((720, 952), "副驾侧（右正侧立面）：完全对称呼应的动感气流色带（待叠加奇异博士与雷神）", font=f_panel_title, fill=(35, 40, 50, 255))

# Footer
b_draw.rectangle([(0, H_card - 55), (W_card, H_card)], fill=(30, 34, 44, 255))
b_draw.text((30, H_card - 42), f"※ 贴图文件：Marvel_White_ModelYL.png / Wraps/ (73.8 KB ≤ 1MB) ｜ 柱体状态：A/B/C 柱及玻璃边梁已彻底清空无杂线", font=f_tag_text, fill=(230, 235, 245, 255))
b_draw.text((30, H_card - 24), "※ 评审步骤：当前为【纯拉花底稿】评审阶段，请 @UI设计师 和 @测试工程师 确认分缝与曲面贯通性，确认后立即回叠全角色！", font=f_tag_text, fill=(200, 205, 215, 255))

board.save('Marvel_ModelYL_Livery_Base_Showcase.png')
print("Saved: Marvel_ModelYL_Livery_Base_Showcase.png")
