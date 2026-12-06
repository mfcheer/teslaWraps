import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# 1. Load official template
tpl_path = 'custom-wraps/modely-l/template.png'
tpl = Image.open(tpl_path).convert('RGBA')
tpl_w, tpl_h = tpl.size
tpl_alpha = tpl.split()[-1]

# Canvas setup - Pure crisp pearl white base
base_layer = Image.new('RGBA', (tpl_w, tpl_h), (255, 255, 255, 255))
art_layer = Image.new('RGBA', (tpl_w, tpl_h), (0, 0, 0, 0))
draw = ImageDraw.Draw(art_layer)

# Palette - Clean, sophisticated anime colors
C_WHITE = (255, 255, 255, 255)
C_MARVEL_RED = (229, 36, 33, 255)     # #E52421
C_DARK_CHARCOAL = (35, 39, 46, 255)   # #23272E
C_SOFT_GOLD = (235, 185, 60, 255)     # #EBB93C
C_MUTED_LINE = (180, 185, 195, 160)   # Subtle fine line
C_ARC_CYAN = (80, 205, 240, 255)      # Arc glow
C_STAR_GOLD = (245, 195, 65, 220)

# Fonts
font_bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
font_arial_black = '/System/Library/Fonts/Supplemental/Arial Black.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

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

def draw_delicate_sparkle(d, cx, cy, radius=8, color=C_STAR_GOLD):
    # 4-point star (✦)
    r1 = radius
    r2 = radius * 0.28
    pts = [
        (cx, cy - r1),
        (cx + r2, cy - r2),
        (cx + r1, cy),
        (cx + r2, cy + r2),
        (cx, cy + r1),
        (cx - r2, cy + r2),
        (cx - r1, cy),
        (cx - r2, cy - r2)
    ]
    d.polygon(pts, fill=color)

def draw_round_bubble(d, cx, cy, r=3, color=C_SOFT_GOLD):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

def make_marvel_pill(w=74, h=26):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Clean rounded rectangle
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=4, fill=C_MARVEL_RED)
    font = get_font(font_arial_black, int(h * 0.65))
    text = "MARVEL"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((w - tw) // 2, (h - th) // 2 - 2), text, font=font, fill=C_WHITE)
    return img

def make_avengers_mini_icon(size=20):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Circle outline
    d.ellipse([0, 0, size - 1, size - 1], fill=(255, 255, 255, 230), outline=C_DARK_CHARCOAL, width=1)
    font = get_font(font_arial_black, int(size * 0.65))
    text = "A"
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text(((size - tw) // 2 + 1, (size - th) // 2 - 2), text, font=font, fill=C_MARVEL_RED)
    return img

print("Base setup completed.")
