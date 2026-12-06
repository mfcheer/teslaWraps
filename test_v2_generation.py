import os
import math
import hashlib
import numpy as np
from PIL import Image, ImageDraw

print("=== Prototyping V2 Enhanced Circuit Wrap ===")

# Base files
clean_path = 'Marvel_YL_Clean.png'
tpl_path = 'custom-wraps/modely-l/template.png'

clean_img = Image.open(clean_path).convert('RGBA')
tpl_img = Image.open(tpl_path).convert('RGBA')

W, H = 1024, 1024
tpl_arr = np.array(tpl_img)
true_tpl_white = (tpl_arr[:, :, 3] == 255) & (tpl_arr[:, :, 0] > 200)

# Distance transform
dist = np.zeros((H, W), dtype=int)
curr = true_tpl_white.copy()
for d in range(1, 40):
    curr[1:, :] &= true_tpl_white[:-1, :]
    curr[:-1, :] &= true_tpl_white[1:, :]
    curr[:, 1:] &= true_tpl_white[:, :-1]
    curr[:, :-1] &= true_tpl_white[:, 1:]
    dist[curr] = d
    true_tpl_white = curr.copy()
    if not np.any(curr):
        break

true_tpl_white = (tpl_arr[:, :, 3] == 255) & (tpl_arr[:, :, 0] > 200)

clean_arr = np.array(clean_img)
hero_mask = (clean_arr[:, :, 3] > 0) & ~((clean_arr[:, :, 0] >= 254) & (clean_arr[:, :, 1] >= 254) & (clean_arr[:, :, 2] >= 254))

# Dilate hero mask by 14px safety buffer
dilated_hero = hero_mask.copy()
for _ in range(14):
    m = dilated_hero.copy()
    m[:-1, :] |= dilated_hero[1:, :]
    m[1:, :] |= dilated_hero[:-1, :]
    m[:, :-1] |= dilated_hero[:, 1:]
    m[:, 1:] |= dilated_hero[:, :-1]
    dilated_hero = m

safe_mask = (dist >= 6) & (~dilated_hero)
print(f"Safe pixels: {np.sum(safe_mask)}")
