import os
from PIL import Image, ImageDraw, ImageFont

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'

f_title = get_font(font_cn, 20)
f_sub = get_font(font_cn, 13)
f_sec = get_font(font_cn, 15)
f_name = get_font(font_cn, 14)
f_desc = get_font(font_cn, 11)
f_tag = get_font(font_cn, 11)
f_badge = get_font(font_cn, 12)

# Source assets
assets = {
    'ironman': 'assets_anime/iron-flying.png',
    'spiderman': 'spiderman_clean_bio.png',
    'cap': 'assets_anime/captain2.png',
    'deadpool': 'deadpool_clean.png',
    'thor': 'assets_anime/thor.png',
    'hulk': 'assets_anime/hulk-nutella.png'
}

W, H = 1440, 960
board = Image.new('RGBA', (W, H), (247, 249, 252, 255))
d = ImageDraw.Draw(board)

# Top Banner
d.rectangle([(0, 0), (W, 80)], fill=(225, 36, 36, 255))
d.text((35, 16), "TESLA MODEL Y L // 漫威痛车皮肤 · 动态角色设定与门板配平板（个性张力·评审版）", font=f_title, fill=(255, 255, 255, 255))
d.text((35, 48), "回归生动二次元动势 · 释放英雄鲜明个性 · 纯透明底/零截断/零字幕 · 左右门板最终显示尺寸（145×150px）并排复核", font=f_sub, fill=(255, 235, 235, 255))

# Status Badge
d.rounded_rectangle([(W - 240, 22), (W - 35, 58)], radius=6, fill=(35, 40, 50, 255))
d.text((W - 225, 31), "【动态个性 · 评审版】", font=f_badge, fill=(255, 215, 0, 255))

# ==============================================================================
# Section 1: 6 Core Heroes Full Body Dynamic Stances (Top)
# ==============================================================================
d.rectangle([(35, 95), (W - 35, 495)], fill=(255, 255, 255, 255), outline=(215, 222, 232), width=1)
d.rectangle([(35, 95), (W - 35, 134)], fill=(240, 244, 250, 255))
d.text((50, 106), "一、 六位核心英雄战斗姿态与个性表达（基准高度 210px，纯透明底 / 零外框 / 零浮动文字）", font=f_sec, fill=(30, 35, 45, 255))

char_items = [
    ('钢铁侠 Iron Man', assets['ironman'], '全速冲刺 · 掌心炮蓄能', '机盖核心 / 车尾画廊', '高动势飞行姿态 · 方舟反应堆'),
    ('蜘蛛侠 Spider-Man', assets['spiderman'], '英雄着陆 · 蛛网发射姿', '主驾前门 / 车尾画廊', '经典红蓝战衣 · 彻底剔除背景圆框'),
    ('美国队长 Captain', assets['cap'], '振金飞盾 · 战术冲锋', '主驾后门 / 车尾画廊', '经典星条圆盾 · 稳健英雄立姿'),
    ('死侍 Deadpool', assets['deadpool'], '双刀跃动 · 诙谐战姿', '副驾前门 / 车尾画廊', '替换原半身截断像，与蜘蛛侠对位'),
    ('雷神托尔 Thor', assets['thor'], '举锤引雷 · 红色披风', '副驾后门 / 车尾画廊', '雷神之锤雷光 · 动感披风飞扬'),
    ('无敌浩克 Hulk', assets['hulk'], '双拳咆哮 · 霸气怒吼', '车尾核心 / 画廊阵列', '怒吼咆哮神态 · 重装力量感')
]

col_w = (W - 70) / 6
target_h = 210

for idx, (c_name, c_file, c_style, c_loc, c_note) in enumerate(char_items):
    cx = 35 + idx * col_w
    im_c = Image.open(c_file).convert('RGBA')
    bbox = im_c.getbbox()
    im_crop = im_c.crop(bbox)
    
    aspect = im_crop.width / im_crop.height
    scaled_w = int(target_h * aspect)
    scaled_im = im_crop.resize((scaled_w, target_h), Image.Resampling.LANCZOS)
    
    # Draw character card background
    card_x1 = int(cx + 8)
    card_x2 = int(cx + col_w - 8)
    d.rounded_rectangle([(card_x1, 145), (card_x2, 485)], radius=6, fill=(250, 251, 254, 255), outline=(230, 235, 242))
    
    # Place character centered
    char_x = int(cx + (col_w - scaled_w) // 2)
    board.alpha_composite(scaled_im, (char_x, 155))
    
    # Text annotations
    d.text((card_x1 + 10, 390), c_name, font=f_name, fill=(225, 36, 36, 255))
    d.text((card_x1 + 10, 414), c_style, font=f_desc, fill=(60, 65, 75, 255))
    d.text((card_x1 + 10, 436), c_loc, font=f_tag, fill=(100, 105, 115, 255))
    d.text((card_x1 + 10, 458), f"特质: {c_note}", font=f_tag, fill=(120, 125, 135, 255))

# ==============================================================================
# Section 2: Door Panels Final Display Scale (145x150px) Side-by-Side Comparison
# ==============================================================================
d.rectangle([(35, 510), (W - 35, 875)], fill=(255, 255, 255, 255), outline=(215, 222, 232), width=1)
d.rectangle([(35, 510), (W - 35, 549)], fill=(240, 244, 250, 255))
d.text((50, 521), "二、 左右门板最终显示尺寸（145×150px 限制框）1:1 并排展示与视觉重量复核", font=f_sec, fill=(30, 35, 45, 255))

# Helper to scale an asset into (max_w, max_h)
def get_door_thumbnail(path, max_w=145, max_h=150):
    im = Image.open(path).convert('RGBA')
    crop = im.crop(im.getbbox())
    crop.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    return crop

# Left Panel Card
d.rounded_rectangle([(55, 565), (695, 855)], radius=6, fill=(248, 250, 253, 255), outline=(220, 226, 236))
d.text((75, 578), "【主驾侧门板组合】左前门：蜘蛛侠 ＋ 左后门：美国队长", font=f_name, fill=(30, 35, 45, 255))
d.text((75, 602), "最终映射尺度：各限制在 145×150px 范围 · 红蓝经典色调 · 缩小后线条轮廓与面部辨识清晰", font=f_tag, fill=(100, 105, 115, 255))

# Door outline frame simulation (Front Door)
d.rectangle([(95, 630), (355, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(95, 630), (355, 655)], fill=(242, 245, 250, 255))
d.text((105, 636), "左前门区域 (Front Door)", font=f_tag, fill=(70, 75, 85, 255))

im_sp_door = get_door_thumbnail(assets['spiderman'], 145, 150)
sp_x = 95 + (260 - im_sp_door.width) // 2
sp_y = 665 + (145 - im_sp_door.height) // 2
board.alpha_composite(im_sp_door, (sp_x, sp_y))
d.text((105, 815), f"蜘蛛侠: {im_sp_door.width}×{im_sp_door.height}px (纯净镂空/着陆动势)", font=f_tag, fill=(100, 105, 115, 255))

# Door outline frame simulation (Rear Door)
d.rectangle([(395, 630), (655, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(395, 630), (655, 655)], fill=(242, 245, 250, 255))
d.text((405, 636), "左后门区域 (Rear Door)", font=f_tag, fill=(70, 75, 85, 255))

im_cp_door = get_door_thumbnail(assets['cap'], 145, 150)
cp_x = 395 + (260 - im_cp_door.width) // 2
cp_y = 665 + (145 - im_cp_door.height) // 2
board.alpha_composite(im_cp_door, (cp_x, cp_y))
d.text((405, 815), f"美国队长: {im_cp_door.width}×{im_cp_door.height}px (持盾冲锋/力量均衡)", font=f_tag, fill=(100, 105, 115, 255))

# Right Panel Card
d.rounded_rectangle([(745, 565), (1385, 855)], radius=6, fill=(248, 250, 253, 255), outline=(220, 226, 236))
d.text((765, 578), "【副驾侧门板组合】右前门：死侍 ＋ 右后门：雷神托尔", font=f_name, fill=(30, 35, 45, 255))
d.text((765, 602), "最终映射尺度：各限制在 145×150px 范围 · 替换半身像与写实素材 · 左右门板占空比与色块完全对等", font=f_tag, fill=(100, 105, 115, 255))

# Door outline frame simulation (Front Door)
d.rectangle([(785, 630), (1045, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(785, 630), (1045, 655)], fill=(242, 245, 250, 255))
d.text((795, 636), "右前门区域 (Front Door)", font=f_tag, fill=(70, 75, 85, 255))

im_dp_door = get_door_thumbnail(assets['deadpool'], 145, 150)
dp_x = 785 + (260 - im_dp_door.width) // 2
dp_y = 665 + (145 - im_dp_door.height) // 2
board.alpha_composite(im_dp_door, (dp_x, dp_y))
d.text((795, 815), f"死侍: {im_dp_door.width}×{im_dp_door.height}px (双刀动势/对位蜘蛛侠)", font=f_tag, fill=(100, 105, 115, 255))

# Door outline frame simulation (Rear Door)
d.rectangle([(1085, 630), (1345, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(1085, 630), (1345, 655)], fill=(242, 245, 250, 255))
d.text((1095, 636), "右后门区域 (Rear Door)", font=f_tag, fill=(70, 75, 85, 255))

im_th_door = get_door_thumbnail(assets['thor'], 145, 150)
th_x = 1085 + (260 - im_th_door.width) // 2
th_y = 665 + (145 - im_th_door.height) // 2
board.alpha_composite(im_th_door, (th_x, th_y))
d.text((1095, 815), f"雷神托尔: {im_th_door.width}×{im_th_door.height}px (收拢披风/对位美队)", font=f_tag, fill=(100, 105, 115, 255))

# Footer
d.rectangle([(0, H - 65), (W, H)], fill=(28, 32, 40, 255))
d.text((35, H - 48), "※ 本轮核心定调：① 彻底摒弃死板积木感，全面保留英雄鲜活个性与战斗动作张力；② 蜘蛛侠纯净抠图，无任何残余背景；③ 彻底剔除截断半身像与字幕；", font=f_tag, fill=(235, 240, 248, 255))
d.text((35, H - 26), "※ 评审说明：当前为动态角色设定与门板 145×150px 最终比例配平板（待 @UI设计师 与 @测试工程师 确认）。确认通过后，再行注入 UV 官方贴图并生成最新立体装车预览。", font=f_tag, fill=(200, 205, 218, 255))

out_p = 'Marvel_ModelYL_Character_Lineup.png'
board.save(out_p)
print(f"Successfully saved dynamic lineup board to {out_p} ({os.path.getsize(out_p)/1024:.1f} KB)")
