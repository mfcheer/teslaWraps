import numpy as np
from PIL import Image, ImageDraw

# Test the geometry and verify within template alpha mask
tpl = Image.open('custom-wraps/modely-l/template.png')
tpl_alpha = np.array(tpl.split()[-1])

# Check left door bounding box in template:
# Left side valid pixels
left_alpha = tpl_alpha[:, :360]
ys, xs = np.where(left_alpha > 50)
print(f"Left side non-transparent bounds: X in [{xs.min()}, {xs.max()}], Y in [{ys.min()}, {ys.max()}]")

# Let's inspect where the doors are specifically:
# Y ~ 320..500 (front door), Y ~ 515..720 (rear door)
for y_test in [200, 300, 400, 500, 600, 700, 800]:
    row_xs = np.where(left_alpha[y_test, :] > 50)[0]
    if len(row_xs) > 0:
        print(f"Y={y_test}: X ranges from {row_xs.min()} to {row_xs.max()}")
