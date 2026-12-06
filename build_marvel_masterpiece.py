import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# 1. Load official template
tpl_path = 'custom-wraps/modely-l/template.png'
tpl = Image.open(tpl_path).convert('RGBA')
tpl_w, tpl_h = tpl.size
tpl_arr = np.array(tpl)
tpl_alpha = tpl.split()[-1]

# Canvas setup
base_layer = Image.new('RGBA', (tpl_w, tpl_h), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Fonts
font_impact = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
font_narrow = '/System/Library/Fonts/Supplemental/Arial Narrow Bold.ttf'
font_marker = '/System/Library/Fonts/MarkerFelt.ttc'

# Colors
C_RED = (229, 37, 33, 255)       # Marvel Red #E52521
C_GOLD = (255, 215, 0, 255)      # Stark Gold #FFD700
C_CYAN = (0, 210, 255, 255)      # Arc Reactor Cyan
C_DARK = (20, 24, 33, 255)       # Tactical Dark Blue/Black
C_SLATE = (70, 80, 95, 255)
C_WHITE = (255, 255, 255, 255)

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def load_and_trim(path):
    if not os.path.exists(path):
        return None
    im = Image.open(path).convert('RGBA')
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    return im

def draw_halftone_cluster(target_draw, cx, cy, radius, dot_radius=2, spacing=7, color=(229, 37, 33, 45)):
    for x in range(cx - radius, cx + radius, spacing):
        for y in range(cy - radius, cy + radius, spacing):
            dist = math.hypot(x - cx, y - cy)
            if dist <= radius:
                # scale dot by distance
                r = max(1, int(dot_radius * (1 - dist / radius * 0.7)))
                target_draw.ellipse([x - r, y - r, x + r, y + r], fill=color)

def draw_speed_burst(target_draw, cx, cy, inner_r, outer_r, num_rays=28, color=(255, 215, 0, 70), angle_span=(0, 360)):
    min_a, max_a = angle_span
    step = (max_a - min_a) / num_rays
    for i in range(num_rays):
        a = math.radians(min_a + i * step)
        a_w = math.radians(min_a + i * step + step * 0.45)
        x1 = cx + inner_r * math.cos(a)
        y1 = cy + inner_r * math.sin(a)
        x2 = cx + outer_r * math.cos(a)
        y2 = cy + outer_r * math.sin(a)
        x3 = cx + outer_r * math.cos(a_w)
        y3 = cy + outer_r * math.sin(a_w)
        target_draw.polygon([(cx, cy), (x2, y2), (x3, y3)], fill=color)

def make_comic_burst(text, font_size=22, text_color=C_RED, bg_color=C_GOLD, border_color=C_DARK, num_points=12):
    font = get_font(font_impact, font_size)
    # estimate size
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    w = max(tw + 34, 70)
    h = max(th + 26, 45)
    
    img = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = (w + 20) // 2, (h + 20) // 2
    
    rx = w / 2
    ry = h / 2
    pts = []
    for i in range(num_points * 2):
        angle = i * math.pi / num_points
        r_scale = 1.0 if (i % 2 == 0) else 0.65
        px = cx + rx * r_scale * math.cos(angle)
        py = cy + ry * r_scale * math.sin(angle)
        pts.append((px, py))
    
    # Shadow
    shadow_pts = [(x + 2, y + 2) for (x, y) in pts]
    d.polygon(shadow_pts, fill=(0, 0, 0, 160))
    # Outer star
    d.polygon(pts, fill=bg_color, outline=border_color, width=2)
    # Text
    tx = cx - tw // 2
    ty = cy - th // 2 - 2
    # text outline
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            d.text((tx + dx, ty + dy), text, font=font, fill=border_color)
    d.text((tx, ty), text, font=font, fill=text_color)
    return img

def make_marvel_badge(w=110, h=40):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Drop shadow
    d.rectangle([2, 2, w - 1, h - 1], fill=(0, 0, 0, 120))
    # Red box
    d.rectangle([0, 0, w - 3, h - 3], fill=C_RED, outline=C_DARK, width=1)
    font = get_font(font_narrow, int(h * 0.72))
    text = "MARVEL"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((w - 3 - tw) // 2, (h - 3 - th) // 2 - 2), text, font=font, fill=C_WHITE)
    return img

def make_avengers_badge(size=44):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Drop shadow
    d.ellipse([2, 2, size - 1, size - 1], fill=(0, 0, 0, 100))
    # Circle
    d.ellipse([0, 0, size - 3, size - 3], fill=C_DARK, outline=C_GOLD, width=2)
    font = get_font(font_impact, int(size * 0.65))
    text = "A"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((size - 3 - tw) // 2 + 1, (size - 3 - th) // 2 - 2), text, font=font, fill=C_WHITE)
    # Arrow through A
    d.polygon([(size//2 - 6, size//2 + 2), (size - 7, size//2 - 4), (size//2 - 6, size//2 - 1)], fill=C_RED)
    return img

def place_image(target, img, cx, cy, max_w, max_h, rotate_angle=0, flip_lr=False, alpha=255):
    if img is None:
        return
    im = img.copy()
    if flip_lr:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    if rotate_angle != 0:
        im = im.rotate(rotate_angle, expand=True, resample=Image.Resampling.BICUBIC)
    if alpha < 255:
        r, g, b, a = im.split()
        a = a.point(lambda p: int(p * (alpha / 255.0)))
        im = Image.merge('RGBA', (r, g, b, a))
    w, h = im.size
    target.alpha_composite(im, (int(cx - w // 2), int(cy - h // 2)))

print("Helper functions initialized.")
