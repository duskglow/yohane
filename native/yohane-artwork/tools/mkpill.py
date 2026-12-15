#!/usr/bin/python3
"""mkpill.py OUTDIR [PREVIEW_BG PREVIEW_FONT PREVIEW_OUT]: the GRUB theme's selection highlight, a rounded pill
with a gold edge, as the 9-slice pieces select_w.png, select_c.png and select_e.png (GRUB stretches the centre
piece). With the optional arguments it also draws a mock of the menu over the background, for review only."""
import sys
from PIL import Image, ImageDraw, ImageFont

H = 48                       # theme.txt item_height
R = H // 2
FILL = (255, 247, 250, 245)  # near-white with a touch of pink
EDGE = (246, 196, 92, 255)   # gold, like the title's outline


def pill(w):
    # Drawn at 4x and scaled down, for smooth edges.
    im = Image.new('RGBA', (w * 4, H * 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((2, 2, w * 4 - 3, H * 4 - 3), radius=R * 4 - 2, fill=FILL, outline=EDGE,
                                         width=8)
    return im.resize((w, H), Image.LANCZOS)


out = sys.argv[1]
p = pill(4 * R)
p.crop((0, 0, R, H)).save(f'{out}/select_w.png', optimize=True)
p.crop((R * 2, 0, R * 2 + 1, H)).save(f'{out}/select_c.png', optimize=True)
p.crop((3 * R, 0, 4 * R, H)).save(f'{out}/select_e.png', optimize=True)

if len(sys.argv) > 4:
    bg = Image.open(sys.argv[2]).convert('RGBA')
    W, HH = bg.size
    L, T, MW = int(W * 0.125), int(HH * 0.395), int(W * 0.425)
    d = ImageDraw.Draw(bg)
    f = ImageFont.truetype(sys.argv[3], 26)
    y = T
    for i, s in enumerate(['Yohane Linux', 'Advanced options for Yohane Linux', 'UEFI Firmware Settings']):
        if i == 0:
            bg.alpha_composite(pill(MW), (L, y))
        d.text((L + 22, y + H // 2), s, font=f, fill=(92, 30, 70) if i == 0 else (255, 255, 255), anchor='lm')
        y += H + 8
    bg.convert('RGB').save(sys.argv[4])
