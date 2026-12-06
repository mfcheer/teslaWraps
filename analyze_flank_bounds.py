from PIL import Image
import numpy as np

tpl = Image.open('custom-wraps/modely-l/template.png')
tpl_alpha = np.array(tpl.split()[-1])

# Left side is X < 360
left_alpha = tpl_alpha[:, :360]

print("=== Analyzing Left Side Flank Y Bounds ===")
# Ahead of front wheel: Y ~ 80..220
# Front wheel arch: Y ~ 220..320
# Front door: Y ~ 320..505
# Rear door: Y ~ 515..720
# Rear wheel arch: Y ~ 720..830
# Behind rear wheel / Rear quarter & bumper: Y ~ 830..980

for y in range(50, 1000, 50):
    row_xs = np.where(left_alpha[y, :] > 50)[0]
    if len(row_xs) > 0:
        print(f"Y={y:3d}: X in [{row_xs.min():3d}, {row_xs.max():3d}], width={row_xs.max()-row_xs.min()+1}")
    else:
        print(f"Y={y:3d}: EMPTY")
