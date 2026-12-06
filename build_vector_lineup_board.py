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

W, H = 1440, 960
board = Image.new('RGBA', (W, H), (247, 249, 252, 255))
d = ImageDraw.Draw(board)

# Top Banner
d.rectangle([(0, 0), (W, 80)], fill=(225, 36, 36, 255))
d.text((35, 16), "TESLA MODEL Y L // 漫威二次元车机皮肤 · 全车角色设定板（矢量自研·评审版）", font=f_title, fill=(255, 255, 255, 255))
d.text((35, 48), "同源代码矢量生成 · 统一墨线描边与 2.3 头身比 · 100% 纯透明底 · 剔除真人剧照/浮文字/框景 · 左右门板对称平衡", font=f_sub, fill=(255, 235, 235, 255))

# Status Badge
d.rounded_rectangle([(W - 240, 22), (W - 35, 58)], radius=6, fill=(35, 40, 50, 255))
d.text((W - 225, 31), "【待评审 · 视觉定型中】", font=f_badge, fill=(255, 215, 0, 255))

# Section 1: 6 Core Heroes side-by-side
d.rectangle([(35, 95), (W - 35, 500)], fill=(255, 255, 255, 255), outline=(215, 222, 232), width=1)
d.rectangle([(35, 95), (W - 35, 134)], fill=(240, 244, 250, 255))
d.text((50, 106), "一、 六位核心英雄同源矢量全身体（基准高度 220px，统一 4px 墨线描边与二次元平涂）", font=f_sec, fill=(30, 35, 45, 255))

char_items = [
    ('钢铁侠 Iron Man', 'assets_vector_chibi/chibi_ironman.png', '战甲悬浮 · 掌心炮蓄能', '拟定区域：机盖核心 / 车尾', '红金配色 · 高对比描边'),
    ('蜘蛛侠 Spider-Man', 'assets_vector_chibi/chibi_spiderman.png', '蛛丝跃动 · 动势蹲姿', '拟定区域：主驾前门 / 车尾', '经典红蓝 · 纯透明背景'),
    ('美国队长 Captain', 'assets_vector_chibi/chibi_captain.png', '振金圆盾 · 稳健立姿', '拟定区域：主驾后门 / 车尾', '星条战服 · 经典双足立姿'),
    ('黑豹 Black Panther', 'assets_vector_chibi/chibi_blackpanther.png', '振金利爪 · 敏捷突进', '拟定区域：副驾前门 / 车尾', '暗夜战衣 · 彻底剔除真人剧照'),
    ('雷神托尔 Thor', 'assets_vector_chibi/chibi_thor.png', '雷神之锤 · 红色披风', '拟定区域：副驾后门 / 车尾', '飞翼头盔 · 动态披风'),
    ('无敌浩克 Hulk', 'assets_vector_chibi/chibi_hulk.png', '双拳咆哮 · 重装怒吼', '拟定区域：车尾画廊备选', '草绿肌理 · 肌肉轮廓')
]

col_w = (W - 70) / 6
target_h = 220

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
    d.rounded_rectangle([(card_x1, 145), (card_x2, 488)], radius=6, fill=(250, 251, 254, 255), outline=(230, 235, 242))
    
    # Place character
    char_x = int(cx + (col_w - scaled_w) // 2)
    board.alpha_composite(scaled_im, (char_x, 160))
    
    # Text
    d.text((card_x1 + 10, 395), c_name, font=f_name, fill=(225, 36, 36, 255))
    d.text((card_x1 + 10, 420), c_style, font=f_desc, fill=(60, 65, 75, 255))
    d.text((card_x1 + 10, 442), c_loc, font=f_tag, fill=(100, 105, 115, 255))
    d.text((card_x1 + 10, 464), f"特性: {c_note}", font=f_tag, fill=(120, 125, 135, 255))

# Section 2: Left vs Right Doors Visual Weight Balance
d.rectangle([(35, 515), (W - 35, 875)], fill=(255, 255, 255, 255), outline=(215, 222, 232), width=1)
d.rectangle([(35, 515), (W - 35, 554)], fill=(240, 244, 250, 255))
d.text((50, 526), "二、 左右门板角色配置与视觉重量对称平衡对齐", font=f_sec, fill=(30, 35, 45, 255))

# Left Panel Card
d.rounded_rectangle([(55, 570), (695, 855)], radius=6, fill=(248, 250, 253, 255), outline=(220, 226, 236))
d.text((75, 582), "【主驾侧门板规划】左前门：蜘蛛侠 ＋ 左后门：美国队长", font=f_name, fill=(30, 35, 45, 255))
d.text((75, 606), "配色：经典红蓝主基调 · 姿态：跃动蹲姿 + 稳健立姿 · 比例高度对齐", font=f_tag, fill=(100, 105, 115, 255))

im_sp = Image.open('assets_vector_chibi/chibi_spiderman.png').convert('RGBA').crop(Image.open('assets_vector_chibi/chibi_spiderman.png').getbbox())
im_sp.thumbnail((160, 170), Image.Resampling.LANCZOS)
board.alpha_composite(im_sp, (150, 640))
d.text((180, 822), "左前门：蜘蛛侠", font=f_desc, fill=(50, 55, 65, 255))

im_cp = Image.open('assets_vector_chibi/chibi_captain.png').convert('RGBA').crop(Image.open('assets_vector_chibi/chibi_captain.png').getbbox())
im_cp.thumbnail((160, 170), Image.Resampling.LANCZOS)
board.alpha_composite(im_cp, (450, 640))
d.text((475, 822), "左后门：美国队长", font=f_desc, fill=(50, 55, 65, 255))

# Right Panel Card
d.rounded_rectangle([(745, 570), (1385, 855)], radius=6, fill=(248, 250, 253, 255), outline=(220, 226, 236))
d.text((765, 582), "【副驾侧门板规划】右前门：黑豹 ＋ 右后门：雷神托尔", font=f_name, fill=(30, 35, 45, 255))
d.text((765, 606), "配色：黑银+红金披风 · 姿态：利爪突进 + 飞锤引雷 · 彻底移除写实剧照与死侍", font=f_tag, fill=(100, 105, 115, 255))

im_bp = Image.open('assets_vector_chibi/chibi_blackpanther.png').convert('RGBA').crop(Image.open('assets_vector_chibi/chibi_blackpanther.png').getbbox())
im_bp.thumbnail((160, 170), Image.Resampling.LANCZOS)
board.alpha_composite(im_bp, (840, 640))
d.text((875, 822), "右前门：黑豹", font=f_desc, fill=(50, 55, 65, 255))

im_th = Image.open('assets_vector_chibi/chibi_thor.png').convert('RGBA').crop(Image.open('assets_vector_chibi/chibi_thor.png').getbbox())
im_th.thumbnail((160, 170), Image.Resampling.LANCZOS)
board.alpha_composite(im_th, (1140, 640))
d.text((1170, 822), "右后门：雷神托尔", font=f_desc, fill=(50, 55, 65, 255))

# Footer
d.rectangle([(0, H - 65), (W, H)], fill=(28, 32, 40, 255))
d.text((35, H - 48), "※ 核心整改确认项：① 彻底剔除真人剧照、3D渲染与死侍圆形大徽章；② 6位角色100%纯透明底，无残留背景框景；③ 统一4px墨线描边与平涂阴影；", font=f_tag, fill=(235, 240, 248, 255))
d.text((35, H - 26), "※ 评审说明：当前为全车角色设定与门板配平评审稿（待 @UI设计师 与 @测试工程师 确认）。确认通过后，再行注入 UV 官方贴图与 3D 装车映射验证。", font=f_tag, fill=(200, 205, 218, 255))

out_p = 'Marvel_ModelYL_Character_Lineup.png'
board.save(out_p)
print(f"Successfully saved lineup board to {out_p} ({os.path.getsize(out_p)/1024:.1f} KB)")
