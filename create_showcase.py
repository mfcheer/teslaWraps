import os
from PIL import Image, ImageDraw, ImageFont

# Re-run previews
os.system('python3 generate_previews.py')

wrap = Image.open('Marvel_White_ModelYL.png')
hood = Image.open('preview_hood.png')
left_doors = Image.open('preview_left_doors_upright.png')
right_doors = Image.open('preview_right_doors_upright.png')
trunk = Image.open('preview_trunk.png')
front_ws = Image.open('preview_front_windshield.png')
rear_ws = Image.open('preview_rear_windshield.png')

W, H = 1200, 960
card = Image.new('RGBA', (W, H), (245, 247, 250, 255))
draw = ImageDraw.Draw(card)

# Chinese font selection
font_cn_bold = '/System/Library/Fonts/Hiragino Sans GB.ttc'
if not os.path.exists(font_cn_bold):
    font_cn_bold = '/System/Library/Fonts/STHeiti Medium.ttc'

font_en_black = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

f_title = get_font(font_cn_bold, 20)
f_sub = get_font(font_cn_bold, 13)
f_lbl_title = get_font(font_cn_bold, 13)
f_note = get_font(font_cn_bold, 11)

# Header
draw.rectangle([(0, 0), (W, 72)], fill=(229, 36, 33, 255))
draw.text((30, 14), "TESLA MODEL Y L // MARVEL ANIME WRAP (V4 全量统一动漫重构)", font=f_title, fill=(255, 255, 255, 255))
draw.text((30, 44), "纯正二次元/Q版动漫黑描边 · 左右车门画风100%同源统一 · A/C柱流线贯通 · 6位核心英雄等高车尾画廊", font=f_sub, fill=(255, 240, 240, 255))

# Panel 1: Full UV Wrap (x=30, y=90, 420x420)
draw.rectangle([(25, 85), (455, 515)], fill=(255, 255, 255, 255), outline=(215, 220, 228), width=1)
wrap_thumb = wrap.copy()
wrap_thumb.thumbnail((420, 420))
card.alpha_composite(wrap_thumb, (30, 90))
draw.text((30, 522), "全车 1024x1024 官方 UV 贴图 (含 Alpha 遮罩)", font=f_lbl_title, fill=(35, 40, 50, 255))

# Panel 2: Front Windshield & A-Pillars (x=480, y=85, 695x205)
draw.rectangle([(475, 85), (1175, 295)], fill=(255, 255, 255, 255), outline=(215, 220, 228), width=1)
fws_thumb = front_ws.copy()
fws_thumb.thumbnail((680, 190))
card.alpha_composite(fws_thumb, (485, 95))
draw.text((485, 275), "前挡基座与 A 柱两侧：流线型双拼动感拉花 + ✦ 金色星芒 + 极简复联徽标", font=f_lbl_title, fill=(35, 40, 50, 255))

# Panel 3: Rear Trunk Livery (x=475, y=305, 695x210)
draw.rectangle([(475, 305), (1175, 515)], fill=(255, 255, 255, 255), outline=(215, 220, 228), width=1)
trunk_thumb = trunk.copy()
trunk_thumb.thumbnail((680, 190))
card.alpha_composite(trunk_thumb, (485, 315))
draw.text((485, 495), "车尾高质感画廊：6 位核心动漫英雄（同高度/同画风）+ 贯穿导轨 + 居中 MARVEL 铭牌", font=f_lbl_title, fill=(35, 40, 50, 255))

# Panel 4: Left Doors (x=25, y=550, 560x195)
draw.rectangle([(25, 550), (585, 745)], fill=(255, 255, 255, 255), outline=(215, 220, 228), width=1)
left_thumb = left_doors.copy()
left_thumb.thumbnail((545, 175))
card.alpha_composite(left_thumb, (32, 555))
draw.text((30, 725), "主驾侧（左车门立面正立）：荡跃蜘蛛侠 + 悬戒奇异博士 / 盾牌美队 + 引雷雷神", font=f_lbl_title, fill=(35, 40, 50, 255))

# Panel 5: Right Doors (x=610, y=550, 565x195)
draw.rectangle([(610, 550), (1175, 745)], fill=(255, 255, 255, 255), outline=(215, 220, 228), width=1)
right_thumb = right_doors.copy()
right_thumb.thumbnail((545, 175))
card.alpha_composite(right_thumb, (617, 555))
draw.text((615, 725), "副驾侧（右车门立面正立）：潜行黑豹 + 双枪火箭浣熊 / 咆哮浩克 + 萌系格鲁特", font=f_lbl_title, fill=(35, 40, 50, 255))

# Panel 6: Rear Windshield & C-Pillars (x=25, y=755, 1150x180)
draw.rectangle([(25, 755), (1175, 935)], fill=(255, 255, 255, 255), outline=(215, 220, 228), width=1)
rws_thumb = rear_ws.copy()
rws_thumb.thumbnail((1130, 160))
card.alpha_composite(rws_thumb, (35, 765))
draw.text((30, 915), "后挡基座与 C 柱两侧：顺应车身尾部收拢流线，串联车顶与尾部，消除留白空旷感", font=f_lbl_title, fill=(35, 40, 50, 255))

# Bottom footer acceptance spec note
draw.text((30, 940), "※ 验收指标：1024x1024 RGBA，体积严格≤1MB，左车门 PIL 顺时针90°(rotate -90)，右车门 PIL 逆时针90°(rotate 90)，车身立面绝对正立", font=f_note, fill=(110, 115, 125, 255))

card.save('Marvel_White_ModelYL_Showcase.png')
print("Showcase card generated successfully: Marvel_White_ModelYL_Showcase.png")
