import math
import numpy as np
from PIL import Image, ImageDraw

tpl_img = Image.open('custom-wraps/modely-l/template.png').convert('RGBA')
tpl_arr = np.array(tpl_img)
tpl_white = (tpl_arr[:, :, 3] == 255) & (tpl_arr[:, :, 0] > 200)

dist = np.zeros((1024, 1024), dtype=int)
curr = tpl_white.copy()
for d in range(1, 40):
    curr[1:, :] &= tpl_white[:-1, :]
    curr[:-1, :] &= tpl_white[1:, :]
    curr[:, 1:] &= tpl_white[:, :-1]
    curr[:, :-1] &= tpl_white[:, 1:]
    dist[curr] = d
    tpl_white = curr.copy()
    if not np.any(curr):
        break

clean = np.array(Image.open('Marvel_YL_Clean.png'))
hero_mask = (clean[:, :, 3] > 0) & ~((clean[:, :, 0] >= 254) & (clean[:, :, 1] >= 254) & (clean[:, :, 2] >= 254))
dilated_hero = hero_mask.copy()
for _ in range(12):
    m = dilated_hero.copy()
    m[:-1, :] |= dilated_hero[1:, :]
    m[1:, :] |= dilated_hero[:-1, :]
    m[:, :-1] |= dilated_hero[:, 1:]
    m[:, 1:] |= dilated_hero[:, :-1]
    dilated_hero = m

print("dist and dilated_hero initialized successfully.")
