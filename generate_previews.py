from PIL import Image

wrap = Image.open('Marvel_White_ModelYL.png')

# 1. Hood preview
hood = wrap.crop((340, 130, 684, 380))
hood.save('preview_hood.png')

# 2. Left doors preview
left_raw = wrap.crop((20, 270, 210, 670))
# rotate 90 degrees counter-clockwise so upright on car
left_upright = left_raw.rotate(90, expand=True)
left_upright.save('preview_left_doors_upright.png')

# 3. Right doors preview
right_raw = wrap.crop((814, 270, 1004, 670))
# rotate 90 degrees clockwise so upright on car
right_upright = right_raw.rotate(-90, expand=True)
right_upright.save('preview_right_doors_upright.png')

# 4. Trunk preview
trunk = wrap.crop((300, 860, 724, 1010))
trunk.save('preview_trunk.png')

# 5. Front windshield & A-pillars preview
front_windshield = wrap.crop((220, 150, 804, 380))
front_windshield.save('preview_front_windshield.png')

# 6. Rear windshield & C-pillars preview
rear_windshield = wrap.crop((220, 670, 804, 870))
rear_windshield.save('preview_rear_windshield.png')

print("Previews generated successfully.")
