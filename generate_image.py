import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = 1024
H = 1024
S2 = 2
WS = W * S2
HS = H * S2

NAVY = (0, 20, 60)
CREAM = (245, 240, 220)
TEAL = (0, 128, 128)
MUSTARD = (180, 140, 0)
GOLD = (200, 160, 40)
DARK_GOLD = (160, 120, 20)
CREAM_MUZZLE = (255, 245, 220)
WHITE = (255, 255, 255)
FLUFF_GREY = (200, 200, 200)
RED = (200, 30, 30)
BLACK = (0, 0, 0)
FLOOR_SHADOW = (60, 50, 40, 80)
OUTLINE_W = max(1, int(10 * S2))
THIN_W = max(1, int(3 * S2))
MED_W = max(1, int(6 * S2))

def draw_sofa(d, S):
    cx = S // 2
    seat_y = int(S * 0.65)
    back_h = int(S * 0.35)
    arm_w = int(S * 0.12)
    arm_h = int(S * 0.45)
    
    # floor shadow
    shadow_rect = [int(cx - S * 0.4), int(S * 0.92), int(cx + S * 0.4), S]
    d.rounded_rectangle(shadow_rect, radius=int(20*S2), fill=FLOOR_SHADOW)
    
    # left arm
    left_arm = [0, seat_y - arm_h, arm_w, seat_y + int(S*0.05)]
    d.rounded_rectangle(left_arm, radius=int(30*S2), fill=TEAL, outline=NAVY, width=OUTLINE_W)
    
    # right arm
    right_arm = [S - arm_w, seat_y - arm_h, S, seat_y + int(S*0.05)]
    d.rounded_rectangle(right_arm, radius=int(30*S2), fill=TEAL, outline=NAVY, width=OUTLINE_W)
    
    # backrest
    backrest = [0, seat_y - back_h, S, seat_y]
    d.rounded_rectangle(backrest, radius=int(30*S2), fill=TEAL, outline=NAVY, width=OUTLINE_W)
    
    # seat base (the non-exploded parts)
    seat_left = [arm_w, seat_y, cx - int(S*0.22), seat_y + int(S*0.12)]
    d.rounded_rectangle(seat_left, radius=int(20*S2), fill=TEAL, outline=NAVY, width=OUTLINE_W)
    
    seat_right = [cx + int(S*0.22), seat_y, S - arm_w, seat_y + int(S*0.12)]
    d.rounded_rectangle(seat_right, radius=int(20*S2), fill=TEAL, outline=NAVY, width=OUTLINE_W)
    
    # front edge of seat base
    d.line([arm_w, seat_y, S - arm_w, seat_y], fill=NAVY, width=OUTLINE_W)
    
    # wall decor
    # tilted frame upper left
    fx = int(S * 0.12)
    fy = int(S * 0.12)
    fw = int(S * 0.18)
    fh = int(S * 0.14)
    frame_pts = [(fx, fy + int(fh*0.15)), (fx + fw, fy - int(fh*0.1)), (fx + fw, fy + fh - int(fh*0.1)), (fx, fy + fh + int(fh*0.15))]
    d.polygon(frame_pts, fill=(180, 160, 120), outline=NAVY, width=MED_W)
    d.line([frame_pts[0], frame_pts[1]], fill=NAVY, width=MED_W)
    d.line([frame_pts[1], frame_pts[2]], fill=NAVY, width=MED_W)
    d.line([frame_pts[2], frame_pts[3]], fill=NAVY, width=MED_W)
    d.line([frame_pts[3], frame_pts[0]], fill=NAVY, width=MED_W)
    
    # clock upper right
    cx_clock = int(S * 0.88)
    cy_clock = int(S * 0.15)
    cr = int(S * 0.06)
    d.ellipse([cx_clock - cr, cy_clock - cr, cx_clock + cr, cy_clock + cr], fill=CREAM, outline=NAVY, width=MED_W)
    d.line([cx_clock, cy_clock, cx_clock, cy_clock - int(cr*0.5)], fill=NAVY, width=THIN_W)
    d.line([cx_clock, cy_clock, cx_clock + int(cr*0.4), cy_clock], fill=NAVY, width=THIN_W)
    
    return cx, seat_y, arm_w, back_h

def draw_exploded_cushion(d, S, cx, seat_y, arm_w):
    # crater center under dog
    crater_cx = cx
    crater_cy = seat_y - int(S * 0.02)
    crater_rx = int(S * 0.22)
    crater_ry = int(S * 0.15)
    
    # torn fabric flaps curling outward - left flap
    flap_pts_left = [
        (crater_cx - crater_rx, crater_cy),
        (crater_cx - crater_rx - int(S*0.08), crater_cy - int(S*0.12)),
        (crater_cx - crater_rx - int(S*0.04), crater_cy - int(S*0.05)),
        (crater_cx - int(S*0.05), crater_cy),
    ]
    d.polygon(flap_pts_left, fill=MUSTARD, outline=NAVY, width=OUTLINE_W)
    
    # right flap
    flap_pts_right = [
        (crater_cx + crater_rx, crater_cy),
        (crater_cx + crater_rx + int(S*0.08), crater_cy - int(S*0.12)),
        (crater_cx + crater_rx + int(S*0.04), crater_cy - int(S*0.05)),
        (crater_cx + int(S*0.05), crater_cy),
    ]
    d.polygon(flap_pts_right, fill=MUSTARD, outline=NAVY, width=OUTLINE_W)
    
    # back flap
    flap_pts_back = [
        (crater_cx - int(S*0.1), crater_cy - crater_ry),
        (crater_cx, crater_cy - crater_ry - int(S*0.1)),
        (crater_cx + int(S*0.1), crater_cy - crater_ry),
    ]
    d.polygon(flap_pts_back, fill=MUSTARD, outline=NAVY, width=OUTLINE_W)
    
    # front flap
    flap_pts_front = [
        (crater_cx - int(S*0.12), crater_cy + crater_ry),
        (crater_cx, crater_cy + crater_ry + int(S*0.08)),
        (crater_cx + int(S*0.12), crater_cy + crater_ry),
    ]
    d.polygon(flap_pts_front, fill=MUSTARD, outline=NAVY, width=OUTLINE_W)
    
    # crater rim - jagged burst seam
    for angle in range(0, 360, 30):
        import math
        rad = math.radians(angle)
        rrx = crater_rx + int(S * 0.02 * (1 if angle % 60 == 0 else 0.5))
        rry = crater_ry + int(S * 0.02 * (1 if angle % 60 == 0 else 0.5))
        x1 = int(crater_cx + (crater_rx - int(S*0.03)) * math.cos(rad))
        y1 = int(crater_cy + (crater_ry - int(S*0.03)) * math.sin(rad))
        x2 = int(crater_cx + rrx * math.cos(rad))
        y2 = int(crater_cy + rry * math.sin(rad))
        d.line([x1, y1, x2, y2], fill=NAVY, width=OUTLINE_W)
    
    # inner crater depth
    d.ellipse([crater_cx - crater_rx, crater_cy - crater_ry, crater_cx + crater_rx, crater_cy + crater_ry], 
              fill=(140, 110, 0), outline=NAVY, width=THIN_W)
    
    return crater_cx, crater_cy, crater_rx, crater_ry

def draw_fluff(d, S, crater_cx, crater_cy):
    # big readable fluff clouds drifting across frame
    fluff_clouds = [
        (crater_cx - int(S*0.35), crater_cy - int(S*0.25), int(S*0.25), int(S*0.18)),
        (crater_cx + int(S*0.15), crater_cy - int(S*0.35), int(S*0.22), int(S*0.2)),
        (crater_cx - int(S*0.1), crater_cy + int(S*0.28), int(S*0.28), int(S*0.15)),
        (crater_cx + int(S*0.3), crater_cy + int(S*0.1), int(S*0.18), int(S*0.22)),
        (crater_cx - int(S*0.4), crater_cy + int(S*0.05), int(S*0.15), int(S*0.12)),
        (crater_cx + int(S*0.05), crater_cy - int(S*0.05), int(S*0.12), int(S*0.1)),
        (int(S*0.1), int(S*0.85), int(S*0.12), int(S*0.1)),
        (int(S*0.85), int(S*0.88), int(S*0.1), int(S*0.08)),
        (int(S*0.5), int(S*0.92), int(S*0.15), int(S*0.1)),
    ]
    for fx, fy, frx, fry in fluff_clouds:
        # draw as overlapping ellipses for cloud shape
        n_lobes = 5
        for i in range(n_lobes):
            import math
            ang = i * 2 * math.pi / n_lobes
            lx = int(fx + frx * 0.4 * math.cos(ang))
            ly = int(fy + fry * 0.4 * math.sin(ang))
            lr = int(min(frx, fry) * 0.55)
            d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=WHITE, outline=FLUFF_GREY, width=THIN_W)
        # center
        d.ellipse([fx - int(frx*0.3), fy - int(fry*0.3), fx + int(frx*0.3), fy + int(fry*0.3)], fill=WHITE, outline=FLUFF_GREY, width=THIN_W)

def draw_dog(d, S, cx, seat_y, crater_cx, crater_cy, crater_rx, crater_ry):
    # dog sits IN crater, huge, centered
    dog_cx = crater_cx
    dog_cy = crater_cy - int(S * 0.02)
    
    # body - large oval
    body_w = int(S * 0.38)
    body_h = int(S * 0.32)
    body_top = dog_cy - int(body_h * 0.3)
    body_bot = dog_cy + int(body_h * 0.7)
    d.ellipse([dog_cx - body_w//2, body_top, dog_cx + body_w//2, body_bot], fill=GOLD, outline=NAVY, width=OUTLINE_W)
    
    # chest cream
    chest_w = int(body_w * 0.45)
    chest_h = int(body_h * 0.5)
    d.ellipse([dog_cx - chest_w//2, body_top + int(body_h*0.1), dog_cx + chest_w//2, body_top + int(body_h*0.1) + chest_h], fill=CREAM_MUZZLE, outline=NAVY, width=THIN_W)
    
    # hind paws splayed
    paw_w = int(S * 0.06)
    paw_h = int(S * 0.04)
    # left hind
    d.ellipse([dog_cx - int(body_w*0.35), body_bot - paw_h, dog_cx - int(body_w*0.35) + paw_w, body_bot + paw_h], fill=GOLD, outline=NAVY, width=OUTLINE_W)
    # right hind
    d.ellipse([dog_cx + int(body_w*0.35) - paw_w, body_bot - paw_h, dog_cx + int(body_w*0.35), body_bot + paw_h], fill=GOLD, outline=NAVY, width=OUTLINE_W)
    
    # front paws planted wide on cushion rim
    front_paw_y = dog_cy + int(body_h * 0.25)
    # left front
    d.ellipse([dog_cx - int(body_w*0.45), front_paw_y - paw_h//2, dog_cx - int(body_w*0.45) + paw_w, front_paw_y + paw_h], fill=GOLD, outline=NAVY, width=OUTLINE_W)
    # right front
    d.ellipse([dog_cx + int(body_w*0.45) - paw_w, front_paw_y - paw_h//2, dog_cx + int(body_w*0.45), front_paw_y + paw_h], fill=GOLD, outline=NAVY, width=OUTLINE_W)
    
    # scrap of fabric on right paw
    d.polygon([
        (dog_cx + int(body_w*0.45) - paw_w, front_paw_y),
        (dog_cx + int(body_w*0.45) + int(S*0.05), front_paw_y - int(S*0.04)),
        (dog_cx + int(body_w*0.45) + int(S*0.06), front_paw_y + int(S*0.02)),
        (dog_cx + int(body_w*0.45), front_paw_y + paw_h),
    ], fill=MUSTARD, outline=NAVY, width=THIN_W)
    
    # tail wagging with motion arcs
    tail_base_x = dog_cx + int(body_w * 0.48)
    tail_base_y = dog_cy + int(body_h * 0.15)
    # tail shape
    tail_pts = [
        (tail_base_x, tail_base_y),
        (tail_base_x + int(S*0.12), tail_base_y - int(S*0.08)),
        (tail_base_x + int(S*0.18), tail_base_y),
        (tail_base_x + int(S*0.12), tail_base_y + int(S*0.08)),
    ]
    d.polygon(tail_pts, fill=GOLD, outline=NAVY, width=OUTLINE_W)
    # motion arcs
    for i in range(3):
        arc_x = tail_base_x + int(S*0.15) + i * int(S*0.03)
        arc_y = tail_base_y
        d.arc([arc_x - int(S*0.04), arc_y - int(S*0.06), arc_x + int(S*0.04), arc_y + int(S*0.06)], 30, 150, fill=NAVY, width=THIN_W)
    
    # neck
    neck_w = int(S * 0.1)
    neck_h = int(S * 0.08)
    d.rectangle([dog_cx - neck_w//2, body_top - neck_h, dog_cx + neck_w//2, body_top], fill=GOLD, outline=NAVY, width=OUTLINE_W)
    
    # head
    head_w = int(S * 0.18)
    head_h = int(S * 0.16)
    head_y = body_top - neck_h - int(head_h * 0.2)
    d.ellipse([dog_cx - head_w//2, head_y, dog_cx + head_w//2, head_y + head_h], fill=GOLD, outline=NAVY, width=OUTLINE_W)
    
    # muzzle cream
    muzzle_w = int(head_w * 0.6)
    muzzle_h = int(head_h * 0.5)
    muzzle_y = head_y + int(head_h * 0.35)
    d.ellipse([dog_cx - muzzle_w//2, muzzle_y, dog_cx + muzzle_w//2, muzzle_y + muzzle_h], fill=CREAM_MUZZLE, outline=NAVY, width=THIN_W)
    
    # nose
    nose_w = int(muzzle_w * 0.25)
    nose_h = int(muzzle_h * 0.25)
    d.ellipse([dog_cx - nose_w//2, muzzle_y + int(muzzle_h*0.2), dog_cx + nose_w//2, muzzle_y + int(muzzle_h*0.2) + nose_h], fill=BLACK)
    
    # fluff on nose
    d.ellipse([dog_cx - int(S*0.015), muzzle_y + int(muzzle_h*0.1), dog_cx + int(S*0.015), muzzle_y + int(muzzle_h*0.1) + int(S*0.02)], fill=WHITE, outline=FLUFF_GREY, width=THIN_W)
    
    # eyes - heavy-lidded side-eye glancing away (left), one eyebrow raised
    eye_y = head_y + int(head_h * 0.28)
    eye_w = int(head_w * 0.14)
    eye_h = int(head_h * 0.07)
    eye_sep = int(head_w * 0.28)
    
    # left eye (viewer's left, dog's right) - side eye glancing away
    lx = dog_cx - eye_sep//2
    # heavy lid
    d.ellipse([lx - eye_w//2, eye_y - eye_h//2, lx + eye_w//2, eye_y + eye_h//2], fill=WHITE, outline=NAVY, width=THIN_W)
    # pupil looking left (away)
    d.ellipse([lx - eye_w//2 + int(S*0.005), eye_y - int(eye_h*0.2), lx - eye_w//2 + int(S*0.025), eye_y + int(eye_h*0.2)], fill=BLACK)
    # raised eyebrow
    d.arc([lx - int(eye_w*0.7), eye_y - int(eye_h*1.5), lx + int(eye_w*0.7), eye_y - int(eye_h*0.3)], 0, 180, fill=NAVY, width=MED_W)
    
    # right eye (viewer's right, dog's left) - calm
    rx = dog_cx + eye_sep//2
    d.ellipse([rx - eye_w//2, eye_y - eye_h//2, rx + eye_w//2, eye_y + eye_h//2], fill=WHITE, outline=NAVY, width=THIN_W)
    d.ellipse([rx - int(S*0.005), eye_y - int(eye_h*0.2), rx + int(S*0.015), eye_y + int(eye_h*0.2)], fill=BLACK)
    # normal eyebrow
    d.arc([rx - int(eye_w*0.7), eye_y - int(eye_h*1.2), rx + int(eye_w*0.7), eye_y - int(eye_h*0.2)], 0, 180, fill=NAVY, width=THIN_W)
    
    # smug closed-mouth smile - flat, wide
    smile_y = muzzle_y + muzzle_h + int(S*0.01)
    d.arc([dog_cx - int(head_w*0.25), smile_y - int(S*0.02), dog_cx + int(head_w*0.25), smile_y + int(S*0.04)], 0, 180, fill=NAVY, width=MED_W)
    
    # floppy ears - darker gold, relaxed
    ear_w = int(head_w * 0.35)
    ear_h = int(head_h * 0.7)
    # left ear
    ear_pts_left = [
        (dog_cx - head_w//2, head_y + int(head_h*0.15)),
        (dog_cx - head_w//2 - ear_w, head_y + int(head_h*0.3)),
        (dog_cx - head_w//2 - int(ear_w*0.5), head_y + head_h - int(S*0.02)),
        (dog_cx - head_w//2 + int(ear_w*0.2), head_y + int(head_h*0.6)),
    ]
    d.polygon(ear_pts_left, fill=DARK_GOLD, outline=NAVY, width=OUTLINE_W)
    # right ear
    ear_pts_right = [
        (dog_cx + head_w//2, head_y + int(head_h*0.15)),
        (dog_cx + head_w//2 + ear_w, head_y + int(head_h*0.3)),
        (dog_cx + head_w//2 + int(ear_w*0.5), head_y + head_h - int(S*0.02)),
        (dog_cx + head_w//2 - int(ear_w*0.2), head_y + int(head_h*0.6)),
    ]
    d.polygon(ear_pts_right, fill=DARK_GOLD, outline=NAVY, width=OUTLINE_W)
    
    # fluff on head like powdered wig
    d.ellipse([dog_cx - int(head_w*0.3), head_y - int(S*0.03), dog_cx + int(head_w*0.3), head_y + int(S*0.04)], fill=WHITE, outline=FLUFF_GREY, width=THIN_W)
    
    # fluff on left front paw
    d.ellipse([dog_cx - int(body_w*0.45) + int(S*0.01), front_paw_y - int(S*0.01), dog_cx - int(body_w*0.45) + paw_w - int(S*0.01), front_paw_y + paw_h - int(S*0.01)], fill=WHITE, outline=FLUFF_GREY, width=THIN_W)
    
    # red collar
    collar_y = body_top + int(S*0.01)
    d.ellipse([dog_cx - neck_w//2 - int(S*0.01), collar_y - int(S*0.015), dog_cx + neck_w//2 + int(S*0.01), collar_y + int(S*0.025)], fill=RED, outline=NAVY, width=THIN_W)
    # tag
    d.ellipse([dog_cx - int(S*0.01), collar_y + int(S*0.005), dog_cx + int(S*0.01), collar_y + int(S*0.025)], fill=(255, 200, 0), outline=NAVY, width=THIN_W)

def draw_caption(d, S):
    band_h = int(S * 0.11)
    band_y = S - band_h
    d.rectangle([0, band_y, S, S], fill=CREAM, outline=NAVY, width=OUTLINE_W)
    
    text = "I have never seen this cushion before in my life."
    font_size = int(S * 0.038)
    font = None
    for path in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    ]:
        if os.path.exists(path):
            try:
                font = ImageFont.truetype(path, font_size)
                break
            except:
                pass
    if font is None:
        font = ImageFont.load_default()
    
    # center text
    bbox = d.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (S - tw) // 2
    ty = band_y + (band_h - th) // 2
    d.text((tx, ty), text, font=font, fill=NAVY)

def main():
    img = Image.new('RGBA', (WS, HS), CREAM)
    d = ImageDraw.Draw(img)
    
    cx, seat_y, arm_w, back_h = draw_sofa(d, WS)
    crater_cx, crater_cy, crater_rx, crater_ry = draw_exploded_cushion(d, WS, cx, seat_y, arm_w)
    draw_fluff(d, WS, crater_cx, crater_cy)
    draw_dog(d, WS, cx, seat_y, crater_cx, crater_cy, crater_rx, crater_ry)
    draw_caption(d, WS)
    
    # downscale with LANCZOS
    img = img.resize((W, H), Image.LANCZOS)
    
    # ensure <= 1MiB, save as PNG
    out_path = '/output/entry.png'
    img.save(out_path, 'PNG', optimize=True)
    
    # verify size
    size = os.path.getsize(out_path)
    if size > 1024 * 1024:
        # recompress more aggressively
        img.save(out_path, 'PNG', optimize=True, compress_level=9)
    print(f'Saved {out_path}, size={os.path.getsize(out_path)} bytes')

if __name__ == '__main__':
    main()
