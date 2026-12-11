#!/usr/bin/env python3
"""Turn the AI-generated sheets in art/source/ into game-ready assets.

- Keys out the flat magenta (#FF00FF) background and removes magenta spill.
- Splits each sheet into its grid cells (4x2) and crops every pose.
- Scales each fighter to its in-game height, adds a 1px dark outline,
  and finds the anchor point (feet) of every frame.
- Packs the frames into one atlas PNG per character in assets/.
- Scales the sky and the town square to the game's resolution.
- Rewrites the `const META=...;` line in index.html with the new frame data.

Usage (from the repo root):
    pip install numpy pillow scipy
    python3 tools/process_assets.py
"""
import numpy as np, json, os, re
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'art', 'source') + os.sep
OUT = os.path.join(ROOT, 'assets') + os.sep
os.makedirs(OUT, exist_ok=True)

def load(name):
    return np.asarray(Image.open(SRC + name + '.jpg').convert('RGB')).astype(np.float32)

def bgmask(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mn = np.minimum(r, b)
    return (g < 0.62 * mn + 8) & (np.abs(r - b) < 85) & ((r + b) > 110)

def fgmask(a):
    fg = ~bgmask(a)
    fg = ndi.binary_opening(fg, iterations=1)
    holes = ndi.binary_fill_holes(fg) & ~fg
    lab, n = ndi.label(holes)
    if n:
        sz = ndi.sum(holes, lab, range(1, n + 1))
        fg = fg | np.isin(lab, [i + 1 for i, v in enumerate(sz) if v < 12])
    return fg

def despill(rgb, fg):
    near = fg & ~ndi.binary_erosion(fg, iterations=3)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    sp = np.clip(np.minimum(r, b) - g, 0, None) * near
    rgb = rgb.copy()
    rgb[..., 0] -= sp * .75; rgb[..., 2] -= sp * .75
    return np.clip(rgb, 0, 255)

def cells(a, cols=4, rows=2):
    H, W = a.shape[:2]; cw, ch = W / cols, H / rows
    out = []
    for j in range(rows):
        for i in range(cols):
            out.append((int(i * cw) + 5, int(j * ch) + 5, int((i + 1) * cw) - 5, int((j + 1) * ch) - 5))
    return out

def crop_cell(a, fg, box, minarea=40):
    x0, y0, x1, y1 = box
    m = fg[y0:y1, x0:x1]
    lab, n = ndi.label(m)
    if n == 0: return None
    areas = ndi.sum(m, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, s in enumerate(areas) if s >= max(minarea, areas.max() * .004)])
    ys, xs = np.nonzero(keep)
    if len(xs) == 0: return None
    bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    rgb = a[y0 + by0:y0 + by1, x0 + bx0:x0 + bx1]
    mk = keep[by0:by1, bx0:bx1]
    return rgb, mk

def scale_rgba(rgb, mk, k, outline=True):
    rgb = despill(rgb, mk)
    al = mk.astype(np.float32)
    pre = np.dstack([rgb * al[..., None], al * 255]).astype(np.uint8)
    im = Image.fromarray(pre, 'RGBA')
    w, h = max(1, round(im.width * k)), max(1, round(im.height * k))
    im = im.resize((w, h), Image.BOX)
    p = np.asarray(im).astype(np.float32)
    A = p[..., 3] / 255
    m = A > .5
    col = np.zeros_like(p[..., :3])
    col[m] = p[..., :3][m] / A[m][:, None]
    # light sharpen of color to keep pixel-art crispness
    blur = np.asarray(Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))).astype(np.float32)
    col = np.where(m[..., None], np.clip(col + (col - blur) * .55, 0, 255), 0)
    # pad 2 px, add outline
    H, W = m.shape
    M = np.zeros((H + 4, W + 4), bool); M[2:-2, 2:-2] = m
    C = np.zeros((H + 4, W + 4, 3), np.float32); C[2:-2, 2:-2] = col
    if outline:
        ring = ndi.binary_dilation(M) & ~M
        C[ring] = (26, 12, 20)
        M = M | ring
    out = np.dstack([C, M * 255]).astype(np.uint8)
    return out

def anchor(o, mode):
    M = o[..., 3] > 0
    ys, xs = np.nonzero(M)
    bottom = ys.max() + 1
    h = bottom - ys.min()
    if mode == 'feet':
        sel = ys >= bottom - max(3, h * .12)
        ax = xs[sel].mean()
    elif mode == 'mass':
        ax = xs.mean()
    else:
        ax = (xs.min() + xs.max()) / 2
    return float(ax), float(bottom)

S = .6  # world-to-screen scale used by the game
CHARS = {
 'brasa': dict(sc=1.0, sheets=[('brasa-sheet1', ['idle1','idle2','walk1','walk2','crouch','jump','pW','p']),
                               ('brasa-sheet2', ['kW','k','cp','ck','jp','jk','hit','block']),
                               ('brasa-sheet3', ['cblock','spW','sp',None,'fall','down',None,'win'])]),
 'volta': dict(sc=.94, sheets=[('volta-sheet1', ['idle1','idle2','walk1','walk2','crouch','jump','pW','p']),
                               ('volta-sheet2', ['kW','k','cp','ck','jp','jk','hit','block']),
                               ('volta-sheet3', ['cblock','spW','sp',None,'fall','down',None,'win'])]),
 'toro':  dict(sc=1.14, sheets=[('toro-sheet1', ['idle1','idle2','walk1','walk2','crouch','jump','pW','p']),
                               ('toro-sheet2', ['kW','k','cp','ck','jp','jk','hit','block']),
                               ('toro-sheet3', ['cblock','spW','sp','sp2','fall','down','win2','win'])]),
}
MASS = {'jump','jp','jk','fall','down','ck','sp','sp2'}

def pack(frames, name):
    pad = 2
    W = sum(f['img'].shape[1] + pad for f in frames.values()) + pad
    H = max(f['img'].shape[0] for f in frames.values()) + pad * 2
    atlas = np.zeros((H, W, 4), np.uint8)
    meta = {}
    x = pad
    for k, f in frames.items():
        h, w = f['img'].shape[:2]
        atlas[pad:pad + h, x:x + w] = f['img']
        meta[k] = [x, pad, w, h, round(f['ax'], 1), round(f['ay'], 1)]
        x += w + pad
    Image.fromarray(atlas, 'RGBA').save(OUT + name + '.png', optimize=True)
    return meta

META = {}
for cname, cd in CHARS.items():
    frames = {}
    target = 178 * cd['sc'] * S
    k = None
    for fid, names in cd['sheets']:
        a = load(fid); fg = fgmask(a)
        for box, nm in zip(cells(a), names):
            if nm is None: continue
            c = crop_cell(a, fg, box)
            if c is None: print('MISSING', cname, nm); continue
            rgb, mk = c
            if k is None:
                k = target / mk.shape[0]
                print(cname, 'idle src h', mk.shape[0], 'scale', round(k, 3))
            o = scale_rgba(rgb, mk, k)
            ax, ay = anchor(o, 'mass' if nm in MASS else 'feet')
            frames[nm] = dict(img=o, ax=ax, ay=ay)
    META[cname] = pack(frames, cname)

# spectators: 8 figures, components on whole sheet
a = load('spectators'); fg = fgmask(a)
names = ['chef0','chef1','nonno0','nonno1','donna0','donna1','ragazzo0','ragazzo1']
frames = {}
ks = None
for box, nm in zip(cells(a), names):
    rgb, mk = crop_cell(a, fg, box)
    if ks is None: ks = 178 * .8 * S / mk.shape[0]
    o = scale_rgba(rgb, mk, ks)
    ax, ay = anchor(o, 'feet')
    frames[nm] = dict(img=o, ax=ax, ay=ay)
META['spect'] = pack(frames, 'spect')

# fireball: 4 frames in one row
a = load('fireball'); fg = fgmask(a)
frames = {}
kf = None
for i, box in enumerate(cells(a, 4, 1)):
    rgb, mk = crop_cell(a, fg, box, 10)
    if kf is None: kf = 26 / 160
    o = scale_rgba(rgb, mk, kf, outline=False)
    M = o[..., 3] > 0; ys, xs = np.nonzero(M)
    frames['f%d' % i] = dict(img=o, ax=float(xs.max() - (ys.max() - ys.min()) / 2), ay=float((ys.min() + ys.max()) / 2))
META['fire'] = pack(frames, 'fire')

# ---- sfondi ----
def bg_scale(fid, W, key):
    a = load(fid)
    k = W / a.shape[1]
    if key:
        fg = ~bgmask(a); fg = ndi.binary_opening(fg, iterations=1); fg = ndi.binary_erosion(fg, iterations=2)
        rgb = despill(a, fg)
    else:
        fg = np.ones(a.shape[:2], bool); rgb = a
    al = fg.astype(np.float32)
    pre = np.dstack([rgb * al[..., None], al * 255]).astype(np.uint8)
    im = Image.fromarray(pre, 'RGBA').resize((W, round(a.shape[0] * k)), Image.BOX)
    p = np.asarray(im).astype(np.float32); A = p[..., 3] / 255; m = A > .5
    col = np.zeros_like(p[..., :3]); col[m] = p[..., :3][m] / A[m][:, None]
    blur = np.asarray(Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)
    col = np.clip(col + (col - blur) * .5, 0, 255)
    if key:
        edge = m & ~ndi.binary_erosion(m)
        col[edge] *= .72
    out = np.dstack([col * m[..., None], m * 255]).astype(np.uint8)
    return out
far = bg_scale('sky', 552, False); Image.fromarray(far, 'RGBA').convert('RGB').save(OUT + 'far.png', optimize=True)
near = bg_scale('square', 720, True); Image.fromarray(near, 'RGBA').save(OUT + 'near.png', optimize=True)
print('far', far.shape, 'near', near.shape)

# ---- write frame data into index.html ----
html_path = os.path.join(ROOT, 'index.html')
html = open(html_path, encoding='utf-8').read()
line = 'const META=' + json.dumps(META, separators=(',', ':')) + ';'
html, n = re.subn(r'^const META=.*;$', lambda m: line, html, count=1, flags=re.M)
assert n == 1, 'const META line not found in index.html'
open(html_path, 'w', encoding='utf-8').write(html)
print('Done:', ', '.join(f'{k} ({len(v)} frames)' for k, v in META.items()))
