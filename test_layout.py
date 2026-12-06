import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

tpl = Image.open('custom-wraps/modely-l/template.png').convert('RGBA')
alpha = np.array(tpl.split()[-1])

print("Template loaded successfully.")
