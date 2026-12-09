"""Turn raw Gemini art into game assets.

Backgrounds: 4:3 images -> 320x240, 256 colours, Gemini sparkle painted out.
Sprites: magenta (#FF00FF) background keyed out, trimmed, scaled (nearest neighbour)
to a target height in game pixels, optionally mirrored to face left.

Usage: python3 tools/prep.py SRC_DIR  (SRC_DIR holds the raw images named as below)
"""
import sys
from PIL import Image, ImageOps
import numpy as np

SRC = sys.argv[1] if len(sys.argv) > 1 else 'raw'
OUT = 'assets'

BG = {'shop': 'bg_shop', 'title': 'bg_title', 'dungeon': 'bg_dungeon', 'pits': 'bg_pits',
      'hall': 'bg_hall', 'room': 'bg_room', 'helpdesk': 'bg_helpdesk'}
# name: (target height in game px, mirror so the character faces left)
SPRITES = {'torque': (158, 0), 'observa': (128, 0), 'interrupta': (150, 0), 'gifts': (152, 0),
           'braxton': (146, 1), 'kevin': (136, 1), 'madison': (130, 0), 'jordan': (134, 0),
           'chad': (150, 0), 'boss': (150, 0)}
# all rookie poses share one scale (set by the neutral pose) so he stays the same size
HERO = ['nothanks', 'neutral', 'thinking', 'shocked', 'phone', 'heroic', 'itemget', 'caring']
HERO_H = 136


def key(path):
    h = np.asarray(Image.open(path).convert('RGB')).astype(int)
    r, g, b = h[..., 0], h[..., 1], h[..., 2]
    mag = ((r > 140) & (b > 140) & (g < 120)) | ((r - g > 60) & (b - g > 60) & (abs(r - b) < 70))
    H, W = mag.shape
    mag[int(H * .9):, int(W * .85):] = True  # Gemini sparkle watermark corner
    ys, xs = np.where(~mag)
    rgba = np.dstack([h, (~mag) * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(rgba, 'RGBA')


def scale(sp, k, mirror=0):
    sp = sp.resize((max(1, round(sp.width * k)), max(1, round(sp.height * k))), Image.NEAREST)
    a = np.asarray(sp).copy()
    rr, gg, bb = [a[..., i].astype(int) for i in range(3)]
    a[(rr - gg > 60) & (bb - gg > 60) & (abs(rr - bb) < 70), 3] = 0
    sp = Image.fromarray(a)
    return ImageOps.mirror(sp) if mirror else sp


for src, out in BG.items():
    im = Image.open(f'{SRC}/bg_{src}.png').convert('RGB').resize((320, 240), Image.NEAREST)
    im.paste(im.crop((276, 212, 296, 236)), (298, 212))
    im.quantize(256, dither=Image.NONE).save(f'{OUT}/{out}.png', optimize=True)

for n, (th, mir) in SPRITES.items():
    sp = key(f'{SRC}/{n}.png')
    scale(sp, th / sp.height, mir).save(f'{OUT}/{n}.png', optimize=True)

base = key(f'{SRC}/hero_neutral.png')
k = HERO_H / base.height
for p in HERO:
    # the original "no thanks" pose is the game's default rookie sprite, hero.png
    name = 'hero' if p == 'nothanks' else f'hero_{p}'
    scale(key(f'{SRC}/hero_{p}.png'), k).save(f'{OUT}/{name}.png', optimize=True)
print('done')
