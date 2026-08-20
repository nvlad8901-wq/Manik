import os
import glob
from PIL import Image, ImageEnhance

artifact_dir = r"C:\Users\Master\.gemini\antigravity-ide\brain\7d4f8ef2-48ce-4364-8c19-155d6d8a460b"
workspace_dir = r"c:\Users\Master\Desktop\сайт ногти софа"

left_files = glob.glob(os.path.join(artifact_dir, "hands_art_left_*.jpg"))
right_files = glob.glob(os.path.join(artifact_dir, "hands_art_right_*.jpg"))

def process_hand(img_path, out_path, flip_h=False, flip_v=False, rotate_deg=0, boost_lines=True):
    img = Image.open(img_path).convert("RGBA")
    if flip_h:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    if flip_v:
        img = img.transpose(Image.FLIP_TOP_BOTTOM)
    if rotate_deg != 0:
        img = img.rotate(rotate_deg, expand=True, resample=Image.BICUBIC)
    
    # Process transparency and tint lines so they pop vibrantly
    pixels = img.load()
    width, height = img.size
    
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            brightness = (r + g + b) / 3.0
            
            if brightness > 248:
                pixels[x, y] = (255, 255, 255, 0)
            elif brightness > 235:
                # Feather alpha
                alpha = int(255 * (1.0 - (brightness - 235) / 13.0))
                pixels[x, y] = (r, g, b, alpha)
            else:
                # Enhance line saturation/contrast so it matches pink aesthetic
                # Slightly tint darker lines to warm rose-gold / berry
                if brightness < 200:
                    nr = min(255, int(r * 0.95 + 40))
                    ng = int(g * 0.75)
                    nb = min(255, int(b * 0.8 + 20))
                    pixels[x, y] = (nr, ng, nb, 255)
                else:
                    pixels[x, y] = (r, g, b, a)
                    
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
    img.save(out_path, "PNG")
    print(f"Saved {out_path} ({img.size})")

if left_files:
    # 1. Top Left Hand (reaching down/right from top left corner)
    process_hand(left_files[-1], os.path.join(workspace_dir, "hand-top-left.png"), flip_h=False, rotate_deg=-20)
    # 2. Bottom Left Hand (reaching up/right from bottom left corner)
    process_hand(left_files[-1], os.path.join(workspace_dir, "hand-bottom-left.png"), flip_h=False, flip_v=False, rotate_deg=35)

if right_files:
    # 3. Top Right Hand (reaching down/left from top right corner)
    process_hand(right_files[-1], os.path.join(workspace_dir, "hand-top-right.png"), flip_h=True, rotate_deg=25)
    # 4. Middle/Bottom Right Hand (reaching in from right side)
    process_hand(right_files[-1], os.path.join(workspace_dir, "hand-bottom-right.png"), flip_h=True, rotate_deg=-55)

print("Hand images reprocessed with crisp aesthetic lines!")
