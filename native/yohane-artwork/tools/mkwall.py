#!/usr/bin/python3
"""mkwall.py MASCOT.webp OUT.jpg [W H]: desktop wallpaper. A drawn pink stage (the GRUB art's colours, soft bokeh,
spotlights and sparkles, fixed seed so builds are reproducible) with the mascot on the right."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter

mascot, out = sys.argv[1:3]
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1920, 1080)
rnd = random.Random(20261215)
S = W / 1920

# Diagonal gradient: deep rose top-left to warm peach-pink bottom-right (sampled from the GRUB art).
c0, c1 = (224, 78, 106), (248, 158, 150)
g = Image.new('RGB', (256, 1))
for i in range(256):
    t = i / 255
    g.putpixel((i, 0), tuple(int(a + (b - a) * t) for a, b in zip(c0, c1)))
v = Image.linear_gradient('L')                      # black top, white bottom
diag = Image.blend(v, v.rotate(90), 0.5).resize((W, H), Image.BICUBIC)  # plus black left, white right
b = Image.merge('RGB', [Image.eval(diag, lambda v, k=k: g.getpixel((v, 0))[k]) for k in range(3)]).convert('RGBA')

# Spotlight beams from the top right.
beams = Image.new('L', (W, H), 0)
d = ImageDraw.Draw(beams)
for x0, spread in ((1450, 260), (1800, 200)):
    x0 *= S
    d.polygon([(x0 - 40 * S, 0), (x0 + 40 * S, 0), (x0 + spread * S - 300 * S, H), (x0 - spread * S - 500 * S, H)],
              fill=70)
beams = beams.filter(ImageFilter.GaussianBlur(60 * S))
light = Image.new('RGBA', (W, H), (255, 236, 240, 255))
light.putalpha(beams)
b.alpha_composite(light)

# Bokeh.
bok = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(bok)
for _ in range(38):
    r = rnd.uniform(18, 70) * S
    x, y = rnd.uniform(0, W), rnd.uniform(0, H)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 225, 235, rnd.randint(28, 60)))
b.alpha_composite(bok.filter(ImageFilter.GaussianBlur(6 * S)))


def sparkle(dr, x, y, r, col):
    pts = []
    for k in range(8):
        a = k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.22
        pts.append((x + rr * math.sin(a), y - rr * math.cos(a)))
    dr.polygon(pts, fill=col)


sp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sp)
for _ in range(34):
    x, y = rnd.uniform(0, W * 0.62), rnd.uniform(0, H)
    col = rnd.choice([(255, 226, 140, 230), (255, 255, 255, 220), (255, 240, 200, 210)])
    sparkle(d, x, y, rnd.uniform(6, 22) * S, col)
for _ in range(90):
    x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 3.5) * S
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 248, 230, rnd.randint(120, 220)))
glowsp = sp.filter(ImageFilter.GaussianBlur(4 * S))
b.alpha_composite(glowsp)
b.alpha_composite(sp)

# Mascot with a soft light halo.
m = Image.open(mascot).convert('RGBA')
mh = int(H * 0.96)
m = m.resize((int(m.width * mh / m.height), mh), Image.LANCZOS)
a = m.getchannel('A').filter(ImageFilter.GaussianBlur(24 * S)).point(lambda v: int(v * 0.6))
halo = Image.new('RGBA', m.size, (255, 244, 248, 255))
halo.putalpha(a)
x, y = W - m.width - int(W * 0.04), H - mh
b.alpha_composite(halo, (x, y))
b.alpha_composite(m, (x, y))
b.convert('RGB').save(out, quality=90, optimize=True)
print('ok', W, H)
