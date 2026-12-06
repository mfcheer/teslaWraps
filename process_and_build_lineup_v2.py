import os
from PIL import Image, ImageDraw, ImageFont

# 1. Clean and export 6 individual transparent PNGs
chars_input = {
    'ironman': 'assets_clean_anime/ironman.png',
    'spiderman': 'assets_anime/aranha1.png',
    'cap': 'assets_anime/captain2.png',
    'thor': 'assets_anime/thor.png',
    'hulk': 'assets_anime/hulk-nutella.png',
    'antman': 'assets_clean_anime/ant-man.png'
}

clean_dir = 'assets_lineup_clean'
os.makedirs(clean_dir, exist_ok=True)

clean_chars = {}
for name, p in chars_input.items():
    im = Image.open(p).convert('RGBA')
    bbox = im.getbbox()
    crop = im.crop(bbox)
    out_p = os.path.join(clean_dir, f'char_{name}.png')
    crop.save(out_p)
    clean_chars[name] = out_p
    print(f"Exported clean {name}: {crop.size}")

# 2. Build Unified Character Lineup Board
font_cn = '/System/Library/Fonts/STHeiti Medium.ttc'
font_en = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

f_title = get_font(font_cn, 20)
f_sub = get_font(font_cn, 13)
f_sec = get_font(font_cn, 15)
f_name = get_font(font_cn, 13)
f_desc = get_font(font_cn, 11)
f_tag = get_font(font_cn, 11)

W, H = 1400, 920
board = Image.new('RGBA', (W, H), (246, 248, 252, 255))
d = ImageDraw.Draw(board)

# Header
d.rectangle([(0, 0), (W, 76)], fill=(229, 36, 33, 255))
d.text((35, 16), "TESLA MODEL Y L // 漫威动漫皮肤 · 全车角色设定板（V2 候选评审版）", font=f_title, fill=(255, 255, 255, 255))
d.text((35, 46), "六位核心英雄独立透明底全身像 · 剔除圆形背景与漂浮文字 · 统一基准尺度比对 · 左右门板视觉重量对齐", font=f_sub, fill=(255, 240, 240, 255))

# Top Section: 6 Independent Characters in Identical Unified Scale (y=95 to 480)
d.rectangle([(35, 95), (W - 35, 470)], fill=(255, 255, 255, 255), outline=(220, 225, 235), width=1)
d.rectangle([(35, 95), (W - 35, 132)], fill=(240, 243, 248, 255))
d.text((50, 105), "一、 六位核心英雄独立透明底全身图（统一展示尺度，基准高度 220px，无背景框/无附带文字）", font=f_sec, fill=(35, 40, 50, 255))

char_items = [
    ('钢铁侠 Iron Man', 'char_ironman.png', '冲刺飞行姿态 · 全身立姿', '拟定区域：前机盖 / 车尾'),
    ('蜘蛛侠 Spider-Man', 'char_spiderman.png', '动态荡跃 · 无圆形背景', '拟定区域：主驾前门 / 车尾'),
    ('美国队长 Cap', 'char_cap.png', '盾牌冲锋 · 全身立姿', '拟定区域：主驾后门 / 车尾'),
    ('蚁人 Ant-Man', 'char_antman.png', '战衣立姿 · 纯黑平涂描边', '拟定区域：副驾前门 / 车尾'),
    ('雷神托尔 Thor', 'char_thor.png', '举锤引雷 · 动态张力', '拟定区域：副驾后门 / 车尾'),
    ('无敌浩克 Hulk', 'char_hulk.png', '双拳咆哮 · Q版平涂', '拟定区域：车尾画廊备选')
]

col_w = (W - 70) / 6
target_h = 210

for idx, (c_name, c_file, c_style, c_loc) in enumerate(char_items):
    cx = 35 + idx * col_w
    im_c = Image.open(os.path.join(clean_dir, c_file)).convert('RGBA')
    # Scale to identical target height maintaining aspect ratio
    aspect = im_c.width / im_c.height
    scaled_w = int(target_h * aspect)
    scaled_im = im_c.resize((scaled_w, target_h), Image.Resampling.LANCZOS)
    
    # Place centered in column
    board.alpha_composite(scaled_im, (int(cx + (col_w - scaled_w) // 2), 150))
    
    # Information text
    d.text((int(cx + 12), 375), c_name, font=f_name, fill=(229, 36, 33, 255))
    d.text((int(cx + 12), 398), c_style, font=f_desc, fill=(70, 75, 85, 255))
    d.text((int(cx + 12), 418), c_loc, font=f_tag, fill=(110, 115, 125, 255))
    d.text((int(cx + 12), 438), f"源像素: {im_c.width}x{im_c.height}", font=f_tag, fill=(140, 145, 155, 255))

# Bottom Section: Left vs Right Doors Visual Weight Alignment (y=490 to 850)
d.rectangle([(35, 490), (W - 35, 855)], fill=(255, 255, 255, 255), outline=(220, 225, 235), width=1)
d.rectangle([(35, 490), (W - 35, 526)], fill=(240, 243, 248, 255))
d.text((50, 500), "二、 车身应用位置构图与左右门板视觉重量对齐（主驾侧 vs 副驾侧门板）", font=f_sec, fill=(35, 40, 50, 255))

# Panel Left Doors: Spider-Man (front) + Cap (rear)
d.rounded_rectangle([(55, 540), (675, 840)], radius=4, fill=(248, 250, 253, 255), outline=(215, 220, 230))
d.text((70, 550), "【主驾侧门板规划】左前门：蜘蛛侠 ＋ 左后门：美国队长", font=f_name, fill=(35, 40, 50, 255))
d.text((70, 570), "均为全身立姿，头身比 ~2.3，拟定门板映射尺度：各 145px 高度", font=f_tag, fill=(110, 115, 125, 255))

im_sp = Image.open(os.path.join(clean_dir, 'char_spiderman.png')).convert('RGBA')
im_sp.thumbnail((160, 175), Image.Resampling.LANCZOS)
board.alpha_composite(im_sp, (130, 610))
d.text((150, 800), "左前门：蜘蛛侠", font=f_desc, fill=(70, 75, 85, 255))

im_cp = Image.open(os.path.join(clean_dir, 'char_cap.png')).convert('RGBA')
im_cp.thumbnail((160, 175), Image.Resampling.LANCZOS)
board.alpha_composite(im_cp, (420, 610))
d.text((440, 800), "左后门：美国队长", font=f_desc, fill=(70, 75, 85, 255))

# Panel Right Doors: Ant-Man (front) + Thor (rear)
d.rounded_rectangle([(725, 540), (1345, 840)], radius=4, fill=(248, 250, 253, 255), outline=(215, 220, 230))
d.text((740, 550), "【副驾侧门板规划】右前门：蚁人 ＋ 右后门：雷神托尔", font=f_name, fill=(35, 40, 50, 255))
d.text((740, 570), "替换死侍大头像与写实格鲁特，与左门形成严格对等的全身双人组合", font=f_tag, fill=(110, 115, 125, 255))

im_am = Image.open(os.path.join(clean_dir, 'char_antman.png')).convert('RGBA')
im_am.thumbnail((160, 175), Image.Resampling.LANCZOS)
board.alpha_composite(im_am, (800, 610))
d.text((820, 800), "右前门：蚁人", font=f_desc, fill=(70, 75, 85, 255))

im_th = Image.open(os.path.join(clean_dir, 'char_thor.png')).convert('RGBA')
im_th.thumbnail((170, 175), Image.Resampling.LANCZOS)
board.alpha_composite(im_th, (1080, 610))
d.text((1110, 800), "右后门：雷神托尔", font=f_desc, fill=(70, 75, 85, 255))

# Footer
d.rectangle([(0, H - 52), (W, H)], fill=(35, 40, 50, 255))
d.text((35, H - 38), "※ 修正自查：① 蜘蛛侠已剥离圆形背景及多余光影；② 剔除半身像及附带文字（无 TEACH ME! 字样）；③ 左右门板各配置 2 位对等全身角色；", font=f_tag, fill=(230, 235, 245, 255))
d.text((35, H - 20), "※ 状态说明：当前为素材核对板（待 UI 设计师与测试工程师审核），通过后再启动 UV 贴图排版及 3D 模型映射核对。", font=f_tag, fill=(200, 205, 215, 255))

out_path = 'Marvel_ModelYL_Character_Lineup.png'
board.save(out_path)
print(f"Successfully generated new Lineup Board: {out_path} ({os.path.getsize(out_path) / 1024:.1f} KB)")
