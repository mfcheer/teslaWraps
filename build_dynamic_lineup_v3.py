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
    'spiderman': 'spiderman_cel_shaded.png',
    'cap': 'assets_anime/captain2.png',
    'hawkeye': 'hawkeye_bright.png',
    'thor': 'assets_anime/thor.png',
    'hulk': 'assets_anime/hulk-nutella.png'
}

W, H = 1440, 960
board = Image.new('RGBA', (W, H), (247, 249, 252, 255))
d = ImageDraw.Draw(board)

# Top Banner
d.rectangle([(0, 0), (W, 80)], fill=(225, 36, 36, 255))
d.text((35, 16), "TESLA MODEL Y L // 漫威痛车皮肤 · 动态角色设定与门板配平板（画风统一·候选评审版）", font=f_title, fill=(255, 255, 255, 255))
d.text((35, 48), "平涂赛璐璐画风对齐 · 鹰眼增亮与低姿校正 · 放大雷神轮廓配平重量 · 门板拟定映射规划对比（配平待验证）", font=f_sub, fill=(255, 235, 235, 255))

# Status Badge
d.rounded_rectangle([(W - 240, 22), (W - 35, 58)], radius=6, fill=(35, 40, 50, 255))
d.text((W - 225, 31), "【待复核 · 配平验证版】", font=f_badge, fill=(255, 215, 0, 255))

# ==============================================================================
# Section 1: 6 Core Heroes Full Body Dynamic Stances (Top)
# ==============================================================================
d.rectangle([(35, 95), (W - 35, 495)], fill=(255, 255, 255, 255), outline=(215, 222, 232), width=1)
d.rectangle([(35, 95), (W - 35, 134)], fill=(240, 244, 250, 255))
d.text((50, 106), "一、 六位核心英雄战斗全身体与同源平涂画风（基准展示高度 210px，纯透明通道 / 零残余背景）", font=f_sec, fill=(30, 35, 45, 255))

char_items = [
    ('钢铁侠 Iron Man', assets['ironman'], '全速冲刺 · 掌心炮蓄能', '机盖核心 / 车尾画廊', '高动势飞行姿态 · 方舟反应堆'),
    ('蜘蛛侠 Spider-Man', assets['spiderman'], '英雄落地 · 动态战姿', '主驾前门 / 车尾画廊', '赛璐璐平涂对齐 · 战衣腿部完整'),
    ('美国队长 Captain', assets['cap'], '振金飞盾 · 战术冲锋', '主驾后门 / 车尾画廊', '经典星条圆盾 · 稳健英勇立姿'),
    ('鹰眼 Hawkeye', assets['hawkeye'], '持弓敏捷低姿 · 箭矢蓄势', '副驾前门 / 车尾画廊', '增亮对比度 · 完整战斗全身立姿'),
    ('雷神托尔 Thor', assets['thor'], '举锤引雷 · 红色披风', '副驾后门 / 车尾画廊', '雷神战锤雷光 · 动感披风飞扬'),
    ('无敌浩克 Hulk', assets['hulk'], '双拳咆哮 · 霸气怒吼', '车尾核心 / 画廊阵列', '怒吼咆哮神态 · 重装力量担当')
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
# Section 2: Door Panels Planning Scale & Weight Balance (Bottom)
# ==============================================================================
d.rectangle([(35, 510), (W - 35, 875)], fill=(255, 255, 255, 255), outline=(215, 222, 232), width=1)
d.rectangle([(35, 510), (W - 35, 549)], fill=(240, 244, 250, 255))
d.text((50, 521), "二、 门板拟定映射规划与四角色视觉重量对比（雷神轮廓放大 / 鹰眼增亮 / 配平待验证）", font=f_sec, fill=(30, 35, 45, 255))

# Left Panel Card (Driver Side)
d.rounded_rectangle([(55, 565), (695, 855)], radius=6, fill=(248, 250, 253, 255), outline=(220, 226, 236))
d.text((75, 578), "【主驾侧门板组合】左前门：蜘蛛侠 ＋ 左后门：美国队长", font=f_name, fill=(30, 35, 45, 255))
d.text((75, 602), "平涂色域统一 · 蜘蛛侠战衣结构完整 · 敏捷落地型(前)＋盾牌稳重型(后)", font=f_tag, fill=(100, 105, 115, 255))

# Left Front Door Box
d.rectangle([(95, 630), (355, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(95, 630), (355, 655)], fill=(242, 245, 250, 255))
d.text((105, 636), "左前门区域 (Front Door)", font=f_tag, fill=(70, 75, 85, 255))

im_sp = Image.open(assets['spiderman']).convert('RGBA')
crop_sp = im_sp.crop(im_sp.getbbox())
crop_sp.thumbnail((145, 150), Image.Resampling.LANCZOS)
sp_x = 95 + (260 - crop_sp.width) // 2
sp_y = 665 + (145 - crop_sp.height) // 2
board.alpha_composite(crop_sp, (sp_x, sp_y))
d.text((105, 815), f"蜘蛛侠: {crop_sp.width}×{crop_sp.height}px (赛璐璐平涂/无杂色)", font=f_tag, fill=(100, 105, 115, 255))

# Left Rear Door Box
d.rectangle([(395, 630), (655, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(395, 630), (655, 655)], fill=(242, 245, 250, 255))
d.text((405, 636), "左后门区域 (Rear Door)", font=f_tag, fill=(70, 75, 85, 255))

im_cp = Image.open(assets['cap']).convert('RGBA')
crop_cp = im_cp.crop(im_cp.getbbox())
crop_cp.thumbnail((145, 145), Image.Resampling.LANCZOS)
cp_x = 395 + (260 - crop_cp.width) // 2
cp_y = 665 + (145 - crop_cp.height) // 2
board.alpha_composite(crop_cp, (cp_x, cp_y))
d.text((405, 815), f"美国队长: {crop_cp.width}×{crop_cp.height}px (持盾冲锋/重心稳健)", font=f_tag, fill=(100, 105, 115, 255))

# Right Panel Card (Passenger Side)
d.rounded_rectangle([(745, 565), (1385, 855)], radius=6, fill=(248, 250, 253, 255), outline=(220, 226, 236))
d.text((765, 578), "【副驾侧门板组合】右前门：鹰眼 ＋ 右后门：雷神托尔", font=f_name, fill=(30, 35, 45, 255))
d.text((765, 602), "鹰眼增亮不糊暗部 · 放大雷神轮廓(177×135px) · 消除右侧偏小失衡问题", font=f_tag, fill=(100, 105, 115, 255))

# Right Front Door Box
d.rectangle([(785, 630), (1045, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(785, 630), (1045, 655)], fill=(242, 245, 250, 255))
d.text((795, 636), "右前门区域 (Front Door)", font=f_tag, fill=(70, 75, 85, 255))

im_hk = Image.open(assets['hawkeye']).convert('RGBA')
crop_hk = im_hk.crop(im_hk.getbbox())
crop_hk.thumbnail((150, 130), Image.Resampling.LANCZOS)
hk_x = 785 + (260 - crop_hk.width) // 2
hk_y = 665 + (145 - crop_hk.height) // 2
board.alpha_composite(crop_hk, (hk_x, hk_y))
d.text((795, 815), f"鹰眼: {crop_hk.width}×{crop_hk.height}px (增亮持弓/敏捷对位蜘蛛侠)", font=f_tag, fill=(100, 105, 115, 255))

# Right Rear Door Box
d.rectangle([(1085, 630), (1345, 835)], fill=(255, 255, 255, 255), outline=(210, 218, 230), width=1)
d.rectangle([(1085, 630), (1345, 655)], fill=(242, 245, 250, 255))
d.text((1095, 636), "右后门区域 (Rear Door)", font=f_tag, fill=(70, 75, 85, 255))

# Scale Thor by matching height 135px so his visual weight matches Cap!
im_th = Image.open(assets['thor']).convert('RGBA')
crop_th = im_th.crop(im_th.getbbox())
th_aspect = crop_th.width / crop_th.height
th_target_h = 135
th_target_w = int(th_target_h * th_aspect)
crop_th_scaled = crop_th.resize((th_target_w, th_target_h), Image.Resampling.LANCZOS)
th_x = 1085 + (260 - crop_th_scaled.width) // 2
th_y = 665 + (145 - crop_th_scaled.height) // 2
board.alpha_composite(crop_th_scaled, (th_x, th_y))
d.text((1095, 815), f"雷神托尔: {crop_th_scaled.width}×{crop_th_scaled.height}px (放大轮廓/气势对位美队)", font=f_tag, fill=(100, 105, 115, 255))

# Footer
d.rectangle([(0, H - 65), (W, H)], fill=(28, 32, 40, 255))
d.text((35, H - 48), "※ 本轮关键修正：① 蜘蛛侠完成平涂赛璐璐色域统一，消除精细渲染与平涂的割裂；② 鹰眼提升明暗对比度，修正姿态标注；③ 雷神轮廓放大至177×135px；", font=f_tag, fill=(235, 240, 248, 255))
d.text((35, H - 26), "※ 状态声明：当前为四门板拟定映射规划图，实际门缝避让、把手避让与立体配平效果待实车 3D 模型贴合验证（结论保持待验证状态）。", font=f_tag, fill=(200, 205, 218, 255))

out_p = 'Marvel_ModelYL_Character_Lineup.png'
board.save(out_p)
print(f"Successfully saved updated dynamic lineup board to {out_p} ({os.path.getsize(out_p)/1024:.1f} KB)")
