import math
import os
from PIL import Image, ImageDraw, ImageFont

# Scale factor for supersampled antialiasing (render at 800x800, scale down to 400x400)
SCALE = 2
W, H = 400 * SCALE, 400 * SCALE

INK = (24, 28, 36, 255)       # Unified comic black outline
LINE_W = 4 * SCALE            # Outer contour stroke width
LINE_IN = 2 * SCALE           # Inner feature stroke width

def make_canvas():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))

# -------------------------------------------------------------
# 1. IRON MAN (钢铁侠 - Q版二次元平涂全身立姿)
# -------------------------------------------------------------
def draw_ironman():
    im = make_canvas()
    d = ImageDraw.Draw(im)
    
    C_RED = (225, 36, 36, 255)
    C_RED_SHADOW = (175, 20, 20, 255)
    C_GOLD = (255, 204, 51, 255)
    C_GOLD_SHADOW = (215, 160, 25, 255)
    C_ARC = (120, 230, 255, 255)
    C_WHITE = (255, 255, 255, 255)

    # Legs (y: 280-370)
    # Left leg
    d.rounded_rectangle([130*SCALE, 280*SCALE, 175*SCALE, 365*SCALE], radius=10*SCALE, fill=C_RED, outline=INK, width=LINE_W)
    d.rounded_rectangle([125*SCALE, 350*SCALE, 180*SCALE, 375*SCALE], radius=8*SCALE, fill=C_GOLD, outline=INK, width=LINE_W)
    # Right leg
    d.rounded_rectangle([225*SCALE, 280*SCALE, 270*SCALE, 365*SCALE], radius=10*SCALE, fill=C_RED, outline=INK, width=LINE_W)
    d.rounded_rectangle([220*SCALE, 350*SCALE, 275*SCALE, 375*SCALE], radius=8*SCALE, fill=C_GOLD, outline=INK, width=LINE_W)

    # Torso (y: 180-290)
    torso_pts = [(140*SCALE, 185*SCALE), (260*SCALE, 185*SCALE), (245*SCALE, 290*SCALE), (155*SCALE, 290*SCALE)]
    d.polygon(torso_pts, fill=C_RED, outline=INK)
    d.line([(140*SCALE, 185*SCALE), (260*SCALE, 185*SCALE)], fill=INK, width=LINE_W)
    d.line([(260*SCALE, 185*SCALE), (245*SCALE, 290*SCALE)], fill=INK, width=LINE_W)
    d.line([(245*SCALE, 290*SCALE), (155*SCALE, 290*SCALE)], fill=INK, width=LINE_W)
    d.line([(155*SCALE, 290*SCALE), (140*SCALE, 185*SCALE)], fill=INK, width=LINE_W)

    # Gold midriff
    d.polygon([(160*SCALE, 240*SCALE), (240*SCALE, 240*SCALE), (235*SCALE, 280*SCALE), (165*SCALE, 280*SCALE)], fill=C_GOLD, outline=INK)

    # Arc Reactor
    d.ellipse([180*SCALE, 200*SCALE, 220*SCALE, 240*SCALE], fill=C_ARC, outline=INK, width=LINE_IN)
    d.ellipse([190*SCALE, 210*SCALE, 210*SCALE, 230*SCALE], fill=C_WHITE)

    # Arms (Left & Right)
    # Left arm (fist down)
    d.rounded_rectangle([95*SCALE, 190*SCALE, 140*SCALE, 270*SCALE], radius=12*SCALE, fill=C_RED, outline=INK, width=LINE_W)
    d.ellipse([90*SCALE, 260*SCALE, 135*SCALE, 295*SCALE], fill=C_GOLD, outline=INK, width=LINE_W)
    # Right arm (fist down)
    d.rounded_rectangle([260*SCALE, 190*SCALE, 305*SCALE, 270*SCALE], radius=12*SCALE, fill=C_RED, outline=INK, width=LINE_W)
    d.ellipse([265*SCALE, 260*SCALE, 310*SCALE, 295*SCALE], fill=C_GOLD, outline=INK, width=LINE_W)

    # Head (y: 35-195) - Classic Cute Chibi Helmet
    # Outer red helmet
    d.ellipse([105*SCALE, 35*SCALE, 295*SCALE, 195*SCALE], fill=C_RED, outline=INK, width=LINE_W)
    # Gold faceplate
    face_pts = [
        (135*SCALE, 80*SCALE), (265*SCALE, 80*SCALE),
        (255*SCALE, 175*SCALE), (200*SCALE, 190*SCALE), (145*SCALE, 175*SCALE)
    ]
    d.polygon(face_pts, fill=C_GOLD, outline=INK)
    d.line([(135*SCALE, 80*SCALE), (265*SCALE, 80*SCALE)], fill=INK, width=LINE_W)
    d.line([(265*SCALE, 80*SCALE), (255*SCALE, 175*SCALE)], fill=INK, width=LINE_W)
    d.line([(255*SCALE, 175*SCALE), (200*SCALE, 190*SCALE)], fill=INK, width=LINE_W)
    d.line([(200*SCALE, 190*SCALE), (145*SCALE, 175*SCALE)], fill=INK, width=LINE_W)
    d.line([(145*SCALE, 175*SCALE), (135*SCALE, 80*SCALE)], fill=INK, width=LINE_W)

    # Eyes (glowing cyan slits)
    d.polygon([(150*SCALE, 120*SCALE), (185*SCALE, 125*SCALE), (180*SCALE, 135*SCALE), (150*SCALE, 130*SCALE)], fill=C_ARC, outline=INK, width=LINE_IN)
    d.polygon([(250*SCALE, 120*SCALE), (215*SCALE, 125*SCALE), (220*SCALE, 135*SCALE), (250*SCALE, 130*SCALE)], fill=C_ARC, outline=INK, width=LINE_IN)

    # Mouth line slit
    d.line([(185*SCALE, 165*SCALE), (215*SCALE, 165*SCALE)], fill=INK, width=LINE_IN)

    return im.resize((400, 400), Image.Resampling.LANCZOS)

# -------------------------------------------------------------
# 2. CAPTAIN AMERICA (美国队长 - 盾牌立姿)
# -------------------------------------------------------------
def draw_captain():
    im = make_canvas()
    d = ImageDraw.Draw(im)

    C_BLUE = (32, 95, 205, 255)
    C_RED = (225, 36, 36, 255)
    C_WHITE = (255, 255, 255, 255)
    C_BROWN = (140, 75, 40, 255)
    C_FLESH = (255, 218, 185, 255)

    # Legs (y: 280-370)
    d.rounded_rectangle([130*SCALE, 280*SCALE, 175*SCALE, 355*SCALE], radius=10*SCALE, fill=C_BLUE, outline=INK, width=LINE_W)
    d.rounded_rectangle([125*SCALE, 345*SCALE, 180*SCALE, 375*SCALE], radius=8*SCALE, fill=C_RED, outline=INK, width=LINE_W)
    d.rounded_rectangle([225*SCALE, 280*SCALE, 270*SCALE, 355*SCALE], radius=10*SCALE, fill=C_BLUE, outline=INK, width=LINE_W)
    d.rounded_rectangle([220*SCALE, 345*SCALE, 275*SCALE, 375*SCALE], radius=8*SCALE, fill=C_RED, outline=INK, width=LINE_W)

    # Torso (y: 185-290)
    d.polygon([(140*SCALE, 185*SCALE), (260*SCALE, 185*SCALE), (245*SCALE, 290*SCALE), (155*SCALE, 290*SCALE)], fill=C_BLUE, outline=INK)
    # Red & white torso stripes
    d.rectangle([165*SCALE, 235*SCALE, 235*SCALE, 275*SCALE], fill=C_WHITE, outline=INK, width=LINE_IN)
    d.rectangle([175*SCALE, 235*SCALE, 190*SCALE, 275*SCALE], fill=C_RED, outline=INK, width=LINE_IN)
    d.rectangle([210*SCALE, 235*SCALE, 225*SCALE, 275*SCALE], fill=C_RED, outline=INK, width=LINE_IN)
    # Brown belt
    d.rectangle([155*SCALE, 275*SCALE, 245*SCALE, 290*SCALE], fill=C_BROWN, outline=INK, width=LINE_IN)

    # Star on chest
    d.text((190*SCALE, 195*SCALE), "★", font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc', 28*SCALE), fill=C_WHITE)

    # Left Arm & Shield (in front)
    # Shield (cx=110, cy=245, r=55)
    def draw_shield(cx, cy, r):
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=C_RED, outline=INK, width=LINE_W)
        d.ellipse([cx-int(r*0.78), cy-int(r*0.78), cx+int(r*0.78), cy+int(r*0.78)], fill=C_WHITE, outline=INK, width=LINE_IN)
        d.ellipse([cx-int(r*0.56), cy-int(r*0.56), cx+int(r*0.56), cy+int(r*0.56)], fill=C_RED, outline=INK, width=LINE_IN)
        d.ellipse([cx-int(r*0.35), cy-int(r*0.35), cx+int(r*0.35), cy+int(r*0.35)], fill=C_BLUE, outline=INK, width=LINE_IN)
        d.text((cx - 11*SCALE, cy - 14*SCALE), "★", font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc', 22*SCALE), fill=C_WHITE)

    draw_shield(115*SCALE, 245*SCALE, 55*SCALE)

    # Right Arm
    d.rounded_rectangle([255*SCALE, 190*SCALE, 300*SCALE, 260*SCALE], radius=12*SCALE, fill=C_BLUE, outline=INK, width=LINE_W)
    d.ellipse([255*SCALE, 250*SCALE, 305*SCALE, 285*SCALE], fill=C_RED, outline=INK, width=LINE_W)

    # Head (Cowl + Face)
    d.ellipse([110*SCALE, 35*SCALE, 290*SCALE, 195*SCALE], fill=C_BLUE, outline=INK, width=LINE_W)
    # Lower face cutout
    d.chord([130*SCALE, 95*SCALE, 270*SCALE, 185*SCALE], start=0, end=180, fill=C_FLESH, outline=INK, width=LINE_W)
    # Cute anime eyes & smile
    d.ellipse([155*SCALE, 125*SCALE, 175*SCALE, 145*SCALE], fill=INK)
    d.ellipse([225*SCALE, 125*SCALE, 245*SCALE, 145*SCALE], fill=INK)
    d.ellipse([160*SCALE, 128*SCALE, 168*SCALE, 136*SCALE], fill=C_WHITE)
    d.ellipse([230*SCALE, 128*SCALE, 238*SCALE, 136*SCALE], fill=C_WHITE)
    d.arc([185*SCALE, 148*SCALE, 215*SCALE, 168*SCALE], start=20, end=160, fill=INK, width=LINE_IN)

    # "A" on forehead
    d.text((188*SCALE, 55*SCALE), "A", font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Black.ttf', 28*SCALE), fill=C_WHITE)

    return im.resize((400, 400), Image.Resampling.LANCZOS)

# -------------------------------------------------------------
# 3. SPIDER-MAN (蜘蛛侠 - 纯净透明底无圆框全身立姿)
# -------------------------------------------------------------
def draw_spiderman():
    im = make_canvas()
    d = ImageDraw.Draw(im)

    C_RED = (225, 36, 36, 255)
    C_BLUE = (30, 85, 190, 255)
    C_WHITE = (255, 255, 255, 255)

    # Legs (dynamic athletic crouch)
    d.rounded_rectangle([125*SCALE, 275*SCALE, 175*SCALE, 350*SCALE], radius=10*SCALE, fill=C_BLUE, outline=INK, width=LINE_W)
    d.rounded_rectangle([120*SCALE, 340*SCALE, 178*SCALE, 375*SCALE], radius=8*SCALE, fill=C_RED, outline=INK, width=LINE_W)
    d.rounded_rectangle([225*SCALE, 275*SCALE, 275*SCALE, 350*SCALE], radius=10*SCALE, fill=C_BLUE, outline=INK, width=LINE_W)
    d.rounded_rectangle([222*SCALE, 340*SCALE, 280*SCALE, 375*SCALE], radius=8*SCALE, fill=C_RED, outline=INK, width=LINE_W)

    # Torso
    d.polygon([(140*SCALE, 185*SCALE), (260*SCALE, 185*SCALE), (245*SCALE, 290*SCALE), (155*SCALE, 290*SCALE)], fill=C_RED, outline=INK)
    d.polygon([(140*SCALE, 205*SCALE), (170*SCALE, 205*SCALE), (165*SCALE, 285*SCALE), (150*SCALE, 285*SCALE)], fill=C_BLUE, outline=INK)
    d.polygon([(260*SCALE, 205*SCALE), (230*SCALE, 205*SCALE), (235*SCALE, 285*SCALE), (250*SCALE, 285*SCALE)], fill=C_BLUE, outline=INK)

    # Spider chest icon
    d.ellipse([193*SCALE, 220*SCALE, 207*SCALE, 245*SCALE], fill=INK)
    for ang in [-45, -25, 25, 45, 135, 155, -135, -155]:
        rad = math.radians(ang)
        x2 = 200*SCALE + int(math.cos(rad) * 18 * SCALE)
        y2 = 232*SCALE + int(math.sin(rad) * 18 * SCALE)
        d.line([(200*SCALE, 232*SCALE), (x2, y2)], fill=INK, width=LINE_IN)

    # Arms (Thwip web gesture)
    d.rounded_rectangle([90*SCALE, 190*SCALE, 135*SCALE, 260*SCALE], radius=12*SCALE, fill=C_BLUE, outline=INK, width=LINE_W)
    d.ellipse([85*SCALE, 250*SCALE, 130*SCALE, 285*SCALE], fill=C_RED, outline=INK, width=LINE_W)
    d.rounded_rectangle([265*SCALE, 190*SCALE, 310*SCALE, 260*SCALE], radius=12*SCALE, fill=C_BLUE, outline=INK, width=LINE_W)
    d.ellipse([270*SCALE, 250*SCALE, 315*SCALE, 285*SCALE], fill=C_RED, outline=INK, width=LINE_W)

    # Head (y: 35-195)
    d.ellipse([110*SCALE, 35*SCALE, 290*SCALE, 195*SCALE], fill=C_RED, outline=INK, width=LINE_W)
    # Web lines on mask
    d.line([(200*SCALE, 35*SCALE), (200*SCALE, 195*SCALE)], fill=INK, width=LINE_IN)
    d.line([(110*SCALE, 115*SCALE), (290*SCALE, 115*SCALE)], fill=INK, width=LINE_IN)
    d.arc([130*SCALE, 55*SCALE, 270*SCALE, 175*SCALE], start=0, end=360, fill=INK, width=LINE_IN)

    # Large iconic white eyes with thick black frame
    eye_l = [(140*SCALE, 95*SCALE), (185*SCALE, 125*SCALE), (145*SCALE, 140*SCALE)]
    eye_r = [(260*SCALE, 95*SCALE), (215*SCALE, 125*SCALE), (255*SCALE, 140*SCALE)]
    d.polygon(eye_l, fill=C_WHITE, outline=INK)
    d.line([(140*SCALE, 95*SCALE), (185*SCALE, 125*SCALE)], fill=INK, width=LINE_W)
    d.line([(185*SCALE, 125*SCALE), (145*SCALE, 140*SCALE)], fill=INK, width=LINE_W)
    d.line([(145*SCALE, 140*SCALE), (140*SCALE, 95*SCALE)], fill=INK, width=LINE_W)

    d.polygon(eye_r, fill=C_WHITE, outline=INK)
    d.line([(260*SCALE, 95*SCALE), (215*SCALE, 125*SCALE)], fill=INK, width=LINE_W)
    d.line([(215*SCALE, 125*SCALE), (255*SCALE, 140*SCALE)], fill=INK, width=LINE_W)
    d.line([(255*SCALE, 140*SCALE), (260*SCALE, 95*SCALE)], fill=INK, width=LINE_W)

    return im.resize((400, 400), Image.Resampling.LANCZOS)

# -------------------------------------------------------------
# 4. THOR (雷神托尔 - 战锤立姿全身像)
# -------------------------------------------------------------
def draw_thor():
    im = make_canvas()
    d = ImageDraw.Draw(im)

    C_SILVER = (205, 215, 225, 255)
    C_RED_CAPE = (205, 30, 35, 255)
    C_DARK = (40, 45, 55, 255)
    C_GOLD_HAIR = (250, 205, 60, 255)
    C_FLESH = (255, 218, 185, 255)
    C_BLUE = (35, 95, 180, 255)

    # Red Cape flowing behind
    d.polygon([(90*SCALE, 185*SCALE), (310*SCALE, 185*SCALE), (330*SCALE, 370*SCALE), (70*SCALE, 370*SCALE)], fill=C_RED_CAPE, outline=INK)

    # Legs
    d.rounded_rectangle([130*SCALE, 280*SCALE, 175*SCALE, 355*SCALE], radius=10*SCALE, fill=C_DARK, outline=INK, width=LINE_W)
    d.rounded_rectangle([125*SCALE, 345*SCALE, 180*SCALE, 375*SCALE], radius=8*SCALE, fill=C_GOLD_HAIR, outline=INK, width=LINE_W)
    d.rounded_rectangle([225*SCALE, 280*SCALE, 270*SCALE, 355*SCALE], radius=10*SCALE, fill=C_DARK, outline=INK, width=LINE_W)
    d.rounded_rectangle([220*SCALE, 345*SCALE, 275*SCALE, 375*SCALE], radius=8*SCALE, fill=C_GOLD_HAIR, outline=INK, width=LINE_W)

    # Torso (Armored cuirass with 6 silver circles)
    d.polygon([(140*SCALE, 185*SCALE), (260*SCALE, 185*SCALE), (245*SCALE, 290*SCALE), (155*SCALE, 290*SCALE)], fill=C_DARK, outline=INK)
    # 6 circular plates
    for (cx, cy) in [(170, 210), (230, 210), (168, 245), (232, 245), (175, 275), (225, 275)]:
        d.ellipse([(cx-12)*SCALE, (cy-12)*SCALE, (cx+12)*SCALE, (cy+12)*SCALE], fill=C_SILVER, outline=INK, width=LINE_IN)

    # Arms & Mjolnir
    # Left arm
    d.rounded_rectangle([95*SCALE, 190*SCALE, 140*SCALE, 260*SCALE], radius=12*SCALE, fill=C_FLESH, outline=INK, width=LINE_W)
    # Right arm raising Mjolnir
    d.rounded_rectangle([260*SCALE, 180*SCALE, 305*SCALE, 250*SCALE], radius=12*SCALE, fill=C_FLESH, outline=INK, width=LINE_W)
    # Mjolnir hammer (rect + handle)
    d.rectangle([295*SCALE, 160*SCALE, 350*SCALE, 210*SCALE], fill=C_SILVER, outline=INK, width=LINE_W)
    d.rectangle([315*SCALE, 210*SCALE, 330*SCALE, 255*SCALE], fill=(130, 75, 45, 255), outline=INK, width=LINE_IN)

    # Hair (golden flowing mane)
    d.ellipse([95*SCALE, 45*SCALE, 305*SCALE, 205*SCALE], fill=C_GOLD_HAIR, outline=INK, width=LINE_W)

    # Head & Helmet
    d.ellipse([115*SCALE, 45*SCALE, 285*SCALE, 185*SCALE], fill=C_FLESH, outline=INK, width=LINE_W)
    # Helmet cap
    d.arc([115*SCALE, 40*SCALE, 285*SCALE, 145*SCALE], start=180, end=360, fill=C_SILVER, width=LINE_W)
    d.chord([115*SCALE, 40*SCALE, 285*SCALE, 145*SCALE], start=180, end=360, fill=C_SILVER, outline=INK, width=LINE_W)
    # Winged ears
    d.polygon([(90*SCALE, 50*SCALE), (120*SCALE, 80*SCALE), (110*SCALE, 110*SCALE)], fill=C_SILVER, outline=INK)
    d.polygon([(310*SCALE, 50*SCALE), (280*SCALE, 80*SCALE), (290*SCALE, 110*SCALE)], fill=C_SILVER, outline=INK)

    # Eyes & smile
    d.ellipse([160*SCALE, 120*SCALE, 178*SCALE, 138*SCALE], fill=C_BLUE, outline=INK, width=LINE_IN)
    d.ellipse([222*SCALE, 120*SCALE, 240*SCALE, 138*SCALE], fill=C_BLUE, outline=INK, width=LINE_IN)
    d.arc([185*SCALE, 145*SCALE, 215*SCALE, 165*SCALE], start=20, end=160, fill=INK, width=LINE_IN)

    return im.resize((400, 400), Image.Resampling.LANCZOS)

# -------------------------------------------------------------
# 5. HULK (浩克 - 纯平涂萌趣全身像)
# -------------------------------------------------------------
def draw_hulk():
    im = make_canvas()
    d = ImageDraw.Draw(im)

    C_GREEN = (76, 175, 80, 255)
    C_PURPLE = (123, 61, 162, 255)
    C_BLACK_HAIR = (30, 35, 42, 255)
    C_WHITE = (255, 255, 255, 255)

    # Broad powerful legs
    d.rounded_rectangle([120*SCALE, 280*SCALE, 175*SCALE, 365*SCALE], radius=12*SCALE, fill=C_GREEN, outline=INK, width=LINE_W)
    d.rounded_rectangle([225*SCALE, 280*SCALE, 280*SCALE, 365*SCALE], radius=12*SCALE, fill=C_GREEN, outline=INK, width=LINE_W)

    # Ripped purple shorts
    d.rectangle([115*SCALE, 260*SCALE, 285*SCALE, 315*SCALE], fill=C_PURPLE, outline=INK, width=LINE_W)

    # Muscular broad Torso
    d.polygon([(125*SCALE, 170*SCALE), (275*SCALE, 170*SCALE), (260*SCALE, 275*SCALE), (140*SCALE, 275*SCALE)], fill=C_GREEN, outline=INK)
    d.line([(125*SCALE, 170*SCALE), (275*SCALE, 170*SCALE)], fill=INK, width=LINE_W)
    d.line([(275*SCALE, 170*SCALE), (260*SCALE, 275*SCALE)], fill=INK, width=LINE_W)
    d.line([(260*SCALE, 275*SCALE), (140*SCALE, 275*SCALE)], fill=INK, width=LINE_W)
    d.line([(140*SCALE, 275*SCALE), (125*SCALE, 170*SCALE)], fill=INK, width=LINE_W)

    # Pectoral line
    d.arc([145*SCALE, 185*SCALE, 200*SCALE, 225*SCALE], start=0, end=180, fill=INK, width=LINE_IN)
    d.arc([200*SCALE, 185*SCALE, 255*SCALE, 225*SCALE], start=0, end=180, fill=INK, width=LINE_IN)

    # Big fists
    d.ellipse([70*SCALE, 210*SCALE, 135*SCALE, 285*SCALE], fill=C_GREEN, outline=INK, width=LINE_W)
    d.ellipse([265*SCALE, 210*SCALE, 330*SCALE, 285*SCALE], fill=C_GREEN, outline=INK, width=LINE_W)

    # Head (large green jaw)
    d.ellipse([100*SCALE, 35*SCALE, 300*SCALE, 195*SCALE], fill=C_GREEN, outline=INK, width=LINE_W)
    # Messy black hair
    hair_pts = [
        (100*SCALE, 85*SCALE), (120*SCALE, 35*SCALE), (150*SCALE, 55*SCALE),
        (180*SCALE, 30*SCALE), (210*SCALE, 50*SCALE), (240*SCALE, 30*SCALE),
        (270*SCALE, 50*SCALE), (300*SCALE, 85*SCALE), (260*SCALE, 95*SCALE),
        (200*SCALE, 90*SCALE), (140*SCALE, 95*SCALE)
    ]
    d.polygon(hair_pts, fill=C_BLACK_HAIR, outline=INK)

    # Determined brow & teeth
    d.line([(135*SCALE, 115*SCALE), (185*SCALE, 130*SCALE)], fill=INK, width=LINE_W)
    d.line([(265*SCALE, 115*SCALE), (215*SCALE, 130*SCALE)], fill=INK, width=LINE_W)
    d.ellipse([150*SCALE, 128*SCALE, 175*SCALE, 145*SCALE], fill=C_WHITE, outline=INK, width=LINE_IN)
    d.ellipse([225*SCALE, 128*SCALE, 250*SCALE, 145*SCALE], fill=C_WHITE, outline=INK, width=LINE_IN)
    d.ellipse([160*SCALE, 132*SCALE, 170*SCALE, 142*SCALE], fill=INK)
    d.ellipse([230*SCALE, 132*SCALE, 240*SCALE, 142*SCALE], fill=INK)

    # Roaring toothy mouth
    d.rounded_rectangle([175*SCALE, 155*SCALE, 225*SCALE, 180*SCALE], radius=4*SCALE, fill=C_WHITE, outline=INK, width=LINE_IN)
    d.line([(175*SCALE, 167*SCALE), (225*SCALE, 167*SCALE)], fill=INK, width=LINE_IN)

    return im.resize((400, 400), Image.Resampling.LANCZOS)

# -------------------------------------------------------------
# 6. BLACK PANTHER (黑豹 - 纯平涂二次元全身立姿)
# -------------------------------------------------------------
def draw_blackpanther():
    im = make_canvas()
    d = ImageDraw.Draw(im)

    C_PANTHER_BLACK = (32, 36, 44, 255)
    C_PANTHER_MID = (48, 54, 66, 255)
    C_SILVER = (215, 225, 235, 255)
    C_EYES = (245, 250, 255, 255)

    # Athletic sleek legs
    d.rounded_rectangle([130*SCALE, 280*SCALE, 175*SCALE, 365*SCALE], radius=10*SCALE, fill=C_PANTHER_BLACK, outline=INK, width=LINE_W)
    d.rounded_rectangle([125*SCALE, 350*SCALE, 180*SCALE, 375*SCALE], radius=8*SCALE, fill=C_PANTHER_MID, outline=INK, width=LINE_W)
    d.rounded_rectangle([225*SCALE, 280*SCALE, 270*SCALE, 365*SCALE], radius=10*SCALE, fill=C_PANTHER_BLACK, outline=INK, width=LINE_W)
    d.rounded_rectangle([220*SCALE, 350*SCALE, 275*SCALE, 375*SCALE], radius=8*SCALE, fill=C_PANTHER_MID, outline=INK, width=LINE_W)

    # Torso
    d.polygon([(140*SCALE, 185*SCALE), (260*SCALE, 185*SCALE), (245*SCALE, 290*SCALE), (155*SCALE, 290*SCALE)], fill=C_PANTHER_BLACK, outline=INK)
    # Vibranium chest collar (Silver claw necklace)
    d.arc([160*SCALE, 185*SCALE, 240*SCALE, 235*SCALE], start=0, end=180, fill=C_SILVER, width=LINE_IN)
    # Silver claw teeth
    for deg in range(20, 170, 25):
        rad = math.radians(deg)
        cx = 200*SCALE + int(math.cos(rad) * 36 * SCALE)
        cy = 190*SCALE + int(math.sin(rad) * 32 * SCALE)
        d.polygon([(cx, cy), (cx-3*SCALE, cy+8*SCALE), (cx+3*SCALE, cy+8*SCALE)], fill=C_SILVER)

    # Arms (Claws ready)
    d.rounded_rectangle([95*SCALE, 190*SCALE, 140*SCALE, 265*SCALE], radius=12*SCALE, fill=C_PANTHER_BLACK, outline=INK, width=LINE_W)
    d.ellipse([90*SCALE, 255*SCALE, 135*SCALE, 290*SCALE], fill=C_PANTHER_MID, outline=INK, width=LINE_W)
    d.rounded_rectangle([260*SCALE, 190*SCALE, 305*SCALE, 265*SCALE], radius=12*SCALE, fill=C_PANTHER_BLACK, outline=INK, width=LINE_W)
    d.ellipse([265*SCALE, 255*SCALE, 310*SCALE, 290*SCALE], fill=C_PANTHER_MID, outline=INK, width=LINE_W)

    # Head (Cowl with cat ears)
    # Cat ears
    d.polygon([(120*SCALE, 30*SCALE), (150*SCALE, 65*SCALE), (115*SCALE, 80*SCALE)], fill=C_PANTHER_BLACK, outline=INK)
    d.polygon([(280*SCALE, 30*SCALE), (250*SCALE, 65*SCALE), (285*SCALE, 80*SCALE)], fill=C_PANTHER_BLACK, outline=INK)
    # Head dome
    d.ellipse([110*SCALE, 45*SCALE, 290*SCALE, 195*SCALE], fill=C_PANTHER_BLACK, outline=INK, width=LINE_W)

    # Silver cowl forehead highlights
    d.line([(175*SCALE, 65*SCALE), (200*SCALE, 80*SCALE), (225*SCALE, 65*SCALE)], fill=C_SILVER, width=LINE_IN)
    d.line([(155*SCALE, 95*SCALE), (170*SCALE, 105*SCALE)], fill=C_SILVER, width=LINE_IN)
    d.line([(245*SCALE, 95*SCALE), (230*SCALE, 105*SCALE)], fill=C_SILVER, width=LINE_IN)

    # Slitted white feline eyeplates
    eye_l = [(150*SCALE, 115*SCALE), (185*SCALE, 128*SCALE), (160*SCALE, 135*SCALE)]
    eye_r = [(250*SCALE, 115*SCALE), (215*SCALE, 128*SCALE), (240*SCALE, 135*SCALE)]
    d.polygon(eye_l, fill=C_EYES, outline=INK)
    d.polygon(eye_r, fill=C_EYES, outline=INK)

    return im.resize((400, 400), Image.Resampling.LANCZOS)

# -------------------------------------------------------------
# GENERATE ALL 6 ICONS AND SAVE INDEPENDENT TRANSPARENT PNGS
# -------------------------------------------------------------
out_dir = 'assets_vector_chibi'
os.makedirs(out_dir, exist_ok=True)

im_iron   = draw_ironman()
im_cap    = draw_captain()
im_spider = draw_spiderman()
im_thor   = draw_thor()
im_hulk   = draw_hulk()
im_bp     = draw_blackpanther()

im_iron.save(os.path.join(out_dir, 'chibi_ironman.png'))
im_cap.save(os.path.join(out_dir, 'chibi_captain.png'))
im_spider.save(os.path.join(out_dir, 'chibi_spiderman.png'))
im_thor.save(os.path.join(out_dir, 'chibi_thor.png'))
im_hulk.save(os.path.join(out_dir, 'chibi_hulk.png'))
im_bp.save(os.path.join(out_dir, 'chibi_blackpanther.png'))

print("All 6 unified vector chibi characters rendered and saved successfully.")
