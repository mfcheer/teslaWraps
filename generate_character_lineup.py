import os
from PIL import Image, ImageDraw, ImageFont

# Chinese font selection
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
f_name = get_font(font_cn, 14)
f_desc = get_font(font_cn, 11)
f_tag = get_font(font_cn, 11)

# Assets from assets_anime (the 6 truly unified characters)
assets = {
    'ironman': 'assets_anime/iron-flying.png',
    'spiderman': 'assets_anime/spider1.png',
    'cap': 'assets_anime/captain2.png',
    'drstrange': 'assets_anime/drStrange_clean.png',
    'thor': 'assets_anime/thor.png',
    'hulk': 'assets_anime/hulk-nutella.png'
}

W, H = 1400, 880
board = Image.new('RGBA', (W, H), (246, 248, 252, 255))
d = ImageDraw.Draw(board)

# Header
d.rectangle([(0, 0), (W, 76)], fill=(229, 36, 33, 255))
d.text((35, 16), "TESLA MODEL Y L // 漫威动漫皮肤 · 全车角色设定板 (Character Lineup Specification)", font=f_title, fill=(255, 255, 255, 255))
d.text((35, 46), "统一二次元黑勾线Q版线稿 · 统一2.3头身比全身立姿 · 左右门板视觉重量严格对等 · 剔除混搭头像与写实素材", font=f_sub, fill=(255, 240, 240, 255))

# Card container helper
def draw_card(cx, cy, cw, ch, title, subtitle):
    d.rectangle([(cx, cy), (cx + cw, cy + ch)], fill=(255, 255, 255, 255), outline=(220, 225, 235), width=1)
    d.rectangle([(cx, cy), (cx + cw, cy + 36)], fill=(240, 243, 248, 255))
    d.text((cx + 15, cy + 9), title, font=f_sec, fill=(35, 40, 50, 255))
    d.text((cx + 15, cy + ch - 28), subtitle, font=f_tag, fill=(120, 125, 135, 255))

# 1. Front Hood (前机盖)
draw_card(35, 95, 300, 430, "1. 前机盖 (Front Hood)", "居中飞行姿态 · 175x195px")
im_iron = Image.open(assets['ironman']).convert('RGBA')
im_iron.thumbnail((220, 250), Image.Resampling.LANCZOS)
board.alpha_composite(im_iron, (35 + (300 - im_iron.width) // 2, 155))
d.text((35 + 20, 395), "【钢铁侠 Iron Man】", font=f_name, fill=(229, 36, 33, 255))
d.text((35 + 20, 420), "全速冲刺飞行 · 胸口弧形微光反应堆", font=f_desc, fill=(70, 75, 85, 255))

# 2. Left Doors (主驾侧门板)
draw_card(360, 95, 485, 430, "2. 主驾侧车门 (Driver Side: 蜘蛛侠 + 美国队长)", "左前门 + 左后门 · 左右对等视觉重量")

# Left Front: Spider-Man
im_spidey = Image.open(assets['spiderman']).convert('RGBA')
im_spidey.thumbnail((190, 220), Image.Resampling.LANCZOS)
board.alpha_composite(im_spidey, (380 + (220 - im_spidey.width) // 2, 160))
d.text((395, 395), "【左前门：蜘蛛侠 Spider-Man】", font=f_name, fill=(229, 36, 33, 255))
d.text((395, 420), "动态荡跃 · 纯黑描边 · 145px全身姿态", font=f_desc, fill=(70, 75, 85, 255))

# Left Rear: Captain America
im_cap = Image.open(assets['cap']).convert('RGBA')
im_cap.thumbnail((190, 220), Image.Resampling.LANCZOS)
board.alpha_composite(im_cap, (620 + (220 - im_cap.width) // 2, 160))
d.text((630, 395), "【左后门：美国队长 Cap】", font=f_name, fill=(35, 40, 50, 255))
d.text((630, 420), "振金盾牌前推 · 145px对等尺度", font=f_desc, fill=(70, 75, 85, 255))

# 3. Right Doors (副驾侧门板)
draw_card(870, 95, 495, 430, "3. 副驾侧车门 (Passenger Side: 奇异博士 + 雷神)", "右前门 + 右后门 · 彻底消除死侍大头像")

# Right Front: Dr. Strange
im_strange = Image.open(assets['drstrange']).convert('RGBA')
im_strange.thumbnail((190, 220), Image.Resampling.LANCZOS)
board.alpha_composite(im_strange, (890 + (220 - im_strange.width) // 2, 160))
d.text((905, 395), "【右前门：奇异博士 Strange】", font=f_name, fill=(229, 36, 33, 255))
d.text((905, 420), "施展悬戒法阵 · 145px全身对称尺度", font=f_desc, fill=(70, 75, 85, 255))

# Right Rear: Thor
im_thor = Image.open(assets['thor']).convert('RGBA')
im_thor.thumbnail((190, 220), Image.Resampling.LANCZOS)
board.alpha_composite(im_thor, (1130 + (220 - im_thor.width) // 2, 160))
d.text((1140, 395), "【右后门：雷神托尔 Thor】", font=f_name, fill=(35, 40, 50, 255))
d.text((1140, 420), "雷神之锤引雷 · 145px对等全身立姿", font=f_desc, fill=(70, 75, 85, 255))

# 4. Rear Trunk Gallery (车尾 6 英雄画廊)
draw_card(35, 545, 1330, 260, "4. 车尾微雕画廊角色阵容 (Rear Trunk 6 Heroes Gallery)", "横向等距排列 · 统一高度 56px · 居中 MARVEL 红色立体铭牌")

trunk_order = [
    ('钢铁侠 Iron Man', assets['ironman']),
    ('蜘蛛侠 Spider-Man', assets['spiderman']),
    ('美队 Cap America', assets['cap']),
    ('奇异博士 Dr. Strange', assets['drstrange']),
    ('雷神托尔 Thor', assets['thor']),
    ('无敌浩克 Hulk', assets['hulk'])
]

step_w = 1330 / 6
for idx, (name, a_path) in enumerate(trunk_order):
    bx = 35 + idx * step_w
    im_t = Image.open(a_path).convert('RGBA')
    im_t.thumbnail((110, 110), Image.Resampling.LANCZOS)
    board.alpha_composite(im_t, (int(bx + (step_w - im_t.width) // 2), 600))
    d.text((int(bx + (step_w - 110) // 2), 730), name, font=f_desc, fill=(45, 50, 60, 255))
    d.text((int(bx + (step_w - 110) // 2), 748), "等高 56px 映射", font=f_tag, fill=(120, 125, 135, 255))

# Footer SOP Note
d.rectangle([(0, H - 50), (W, H)], fill=(35, 40, 50, 255))
d.text((35, H - 36), "※ 验收准则：本设定板统一了全车 6 位角色的黑勾线宽（2-3px）、2.3 头身比及平涂色域。左右侧门板各配置 2 位对等全身角色，完全消除视觉失衡。", font=f_tag, fill=(230, 235, 245, 255))
d.text((35, H - 20), "※ 协作 SOP：经 @UI设计师 确认本角色设定板线条、比例与视觉平衡后，再执行 UV 贴图排版与真实 3D 模型映射核对。", font=f_tag, fill=(200, 205, 215, 255))

out_path = 'Marvel_ModelYL_Character_Lineup.png'
board.save(out_path)
print(f"Successfully generated Character Lineup Board: {out_path} ({os.path.getsize(out_path) / 1024:.1f} KB)")
