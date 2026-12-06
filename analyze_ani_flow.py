from PIL import Image
import numpy as np

ani = Image.open('custom-wraps/modely-l/example/Ani.png')
arr = np.array(ani)

# Inspect left side of Ani
left_arr = arr[:, :360]
alpha = left_arr[:, :, 3]

print("=== Ani Left Side Non-White/Colored Pixels ===")
for y in range(100, 950, 50):
    row_pixels = left_arr[y, :, :]
    row_alpha = row_pixels[:, 3]
    row_rgb = row_pixels[:, :3]
    # Check colored (not pure white)
    colored_mask = (row_alpha > 50) & ~((row_rgb[:, 0] > 240) & (row_rgb[:, 1] > 240) & (row_rgb[:, 2] > 240))
    colored_xs = np.where(colored_mask)[0]
    if len(colored_xs) > 0:
        print(f"Y={y:3d}: colored X in [{colored_xs.min():3d}, {colored_xs.max():3d}], count={len(colored_xs)}")
    else:
        print(f"Y={y:3d}: no colored pixels")
