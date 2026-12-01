import math, json, functools, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

W, H, FPS = 1080, 1920, 30
import os
S = os.environ.get('YN_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = S + '/fonts/'
FONTS = {'K': FD + 'Lalezar.ttf', 'D': FD + 'static/Alexandria-Bold.ttf', 'DS': FD + 'static/Alexandria-SemiBold.ttf',
         'DM': FD + 'static/Alexandria-Medium.ttf', 'M': FD + 'PlexMono.ttf'}
YEL = (245, 197, 24); RED = (232, 72, 85); GRN = (64, 196, 120); WHT = (240, 243, 248)
MUTE = (150, 160, 178); NAVY = (12, 21, 37); CARD = (13, 23, 40); TEAL = (40, 160, 140); MINT = (120, 225, 195)
BLUE = (90, 150, 230)
AR = re.compile('[؀-ۿ]')
def ar(s): return bool(AR.search(s))

@functools.lru_cache(None)
def font(k, sz): return ImageFont.truetype(FONTS[k], sz)

@functools.lru_cache(4096)
def T(s, k, sz, col, a=255):
    f = font(k, sz); d = 'rtl' if ar(s) else 'ltr'
    bb = f.getbbox(s, direction=d)
    pad = 6
    w = bb[2] - bb[0] + pad * 2; h = sz * 1.6
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - bb[0], int(h / 2)), s, font=f, fill=col + (a,), anchor='lm', direction=d)
    return im

def shadow(im, r=10, a=150, off=(0, 6)):
    pad = r * 3
    big = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    al = im.split()[3].point(lambda v: v * a // 255)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 255)); sh.putalpha(al)
    big.alpha_composite(sh, (pad + off[0], pad + off[1]))
    big = big.filter(ImageFilter.GaussianBlur(r))
    big.alpha_composite(im, (pad, pad))
    return big

def SS(fn, w, h, k=2):
    im = Image.new('RGBA', (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fn(d, k)
    return im.resize((w, h), Image.LANCZOS)

def rrect(w, h, r, fill=None, outline=None, width=4):
    return SS(lambda d, k: d.rounded_rectangle((width * k // 2, width * k // 2, w * k - 1 - width * k // 2, h * k - 1 - width * k // 2),
                                               r * k, fill=fill, outline=outline, width=width * k), w, h)

def over(base, im, xy):  # xy = top-left
    x, y = int(round(xy[0])), int(round(xy[1]))
    base.alpha_composite(im, (x, y)) if 0 <= x and 0 <= y and x + im.width <= base.width and y + im.height <= base.height else _clip(base, im, x, y)

def _clip(base, im, x, y):
    l, t = max(0, -x), max(0, -y)
    r, b = min(im.width, base.width - x), min(im.height, base.height - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

def card(w, h, col, title=None, fill=CARD):
    im = rrect(w, h, 34, fill=fill + (235,), outline=col, width=5)
    return im

def ease_out_back(x, s=1.6):
    x -= 1; return 1 + x * x * ((s + 1) * x + s)
def ease_out(x): return 1 - (1 - x) ** 3
def ease_io(x): return 3 * x * x - 2 * x * x * x
def clamp(x, a=0., b=1.): return max(a, min(b, x))

# ---------- background ----------
def make_bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    top = np.array([22, 38, 62], np.float32); bot = np.array([10, 17, 30], np.float32)
    g = (y / H)[..., None]
    col = top * (1 - g) + bot * g
    # radial lighten upper-center
    r = np.sqrt(((x - W * 0.5) / W) ** 2 + ((y - H * 0.28) / H) ** 2)
    col *= (1.08 - 0.35 * np.clip(r, 0, 1))[..., None]
    # grid
    grid = ((x % 54) < 1.5) | ((y % 54) < 1.5)
    col[grid] += 5
    # vignette
    v = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    col *= (1 - 0.38 * np.clip(v - 0.55, 0, 1))[..., None]
    rng = np.random.default_rng(3)
    col += rng.normal(0, 2.2, col.shape[:2])[..., None]
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert('RGBA')

def red_vignette():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    a = np.clip((v - 0.5) * 0.9, 0, 0.55) * 255
    im = np.zeros((H, W, 4), np.uint8); im[..., 0] = 170; im[..., 1] = 20; im[..., 2] = 35; im[..., 3] = a.astype(np.uint8)
    return Image.fromarray(im, 'RGBA')

def channel_logo(size):
    src = Image.open(S + '/channel_logo.jpg').convert('RGB')
    a = np.asarray(src).astype(int)
    m = (a.sum(2) < 600)
    ys, xs = np.nonzero(m)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    r = min(xs.max() - xs.min(), ys.max() - ys.min()) / 2
    box = (int(cx - r), int(cy - r), int(cx + r), int(cy + r))
    im = src.crop(box).resize((size * 2, size * 2), Image.LANCZOS).convert('RGBA')
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).ellipse((2, 2, size * 2 - 3, size * 2 - 3), fill=255)
    im.putalpha(mask)
    return im.resize((size, size), Image.LANCZOS)

def header(ep):
    lay = Image.new('RGBA', (W, 200), (0, 0, 0, 0))
    lg = shadow(channel_logo(112), 8, 140, (0, 4))
    over(lay, lg, (96 - lg.width // 2, 107 - lg.height // 2))
    p = rrect(288, 68, 20, fill=(17, 30, 50, 235), outline=(52, 72, 102), width=3)
    over(lay, p, (741, 82))
    t = T(f'ألغاز المعمل #{ep}', 'D', 34, WHT)
    over(lay, t, (741 + 144 - t.width // 2, 116 - t.height // 2))
    return lay

# ---------- captions ----------
class Captions:
    def __init__(self, groups):
        self.groups = groups  # list of dict(start,end,words=[(t0,t1,text)])
        self.cache = {}

    def layout(self, gi):
        if gi in self.cache: return self.cache[gi]
        g = self.groups[gi]; f = font('D', 60); sp = f.getlength(' ', direction='rtl') + 6
        ws = [(w[2], f.getlength(w[2], direction='rtl' if ar(w[2]) else 'ltr')) for w in g['words']]
        lines, cur, cw = [], [], 0
        for i, (s, wd) in enumerate(ws):
            if cur and cw + sp + wd > 900: lines.append(cur); cur, cw = [], 0
            cur.append(i); cw += (sp if len(cur) > 1 else 0) + wd
        lines.append(cur)
        pos = {}
        lh = 96; y0 = 1500 - (len(lines) - 1) * lh / 2
        for li, ln in enumerate(lines):
            tot = sum(ws[i][1] for i in ln) + sp * (len(ln) - 1)
            x = W / 2 + tot / 2
            for i in ln:
                x -= ws[i][1]; pos[i] = (x, y0 + li * lh, ws[i][1]); x -= sp
        self.cache[gi] = pos; return pos

    def draw(self, fr, t):
        gi = None
        for i, g in enumerate(self.groups):
            if g['start'] - 0.05 <= t < g['end']: gi = i
        if gi is None: return
        g = self.groups[gi]; pos = self.layout(gi)
        a = clamp((t - g['start'] + 0.05) / 0.15) * clamp((g['end'] - t) / 0.12)
        ws = g['words']
        cur = None
        for i, w in enumerate(ws):
            if w[0] <= t: cur = i
        for i, w in enumerate(ws):
            x, y, wd = pos[i]
            if i == cur and t < w[1] + 0.25:
                bx = _hl(int(wd + 22))
                bx = _fade(bx, a); over(fr, bx, (x - 11, y - 43))
                im = T(w[2], 'D', 60, (18, 20, 28), int(255 * a))
            elif cur is not None and i <= cur:
                im = T(w[2], 'D', 60, WHT, int(255 * a))
            else:
                im = T(w[2], 'D', 60, (120, 130, 148), int(170 * a))
            over(fr, im, (x - 6 - (im.width - wd - 12) / 2, y - im.height / 2 + 2))

@functools.lru_cache(512)
def _hl(w): return rrect(w, 86, 14, fill=YEL + (255,), width=1, outline=YEL)
def _fade(im, a):
    if a >= 0.999: return im
    im = im.copy(); al = im.split()[3].point(lambda v: int(v * a)); im.putalpha(al); return im

def _fixp(x):
    if ar(x): return x
    m = re.match(r'^(.*?)([.,…،؛:؟!]+)$', x)
    return (m.group(2)[::-1] + m.group(1)) if m else x

def build_groups(segs, groups_idx, texts, shift=None):
    # segs: whisper segments; texts: corrected text per segment
    out = []
    for gidx in groups_idx:
        words = []
        for si in gidx:
            s = segs[si]; tw = [_fixp(x) for x in texts[si].split(' ') if x]
            ww = s['w']
            if len(ww) == len(tw):
                for w, x in zip(ww, tw): words.append([w[0], w[1], x])
            else:
                L = sum(len(x) for x in tw); t = s['s']; d = s['e'] - s['s']
                for x in tw:
                    dd = d * len(x) / L; words.append([t, t + dd, x]); t += dd
        out.append({'start': words[0][0], 'words': words})
    for i, g in enumerate(out):
        nxt = out[i + 1]['start'] if i + 1 < len(out) else g['words'][-1][1] + 0.8
        g['end'] = min(nxt, g['words'][-1][1] + 1.2)
    return out

def fade(im, a): return _fade(im, a)

def pop(fr, im, cx, cy, t, t0, dur=0.4, a=1.0, kind='pop'):
    if t < t0: return
    p = clamp((t - t0) / dur)
    if kind == 'pop':
        sc = 0.82 + 0.18 * ease_out_back(p) if p < 1 else 1
        al = clamp(p * 2.5) * a
    elif kind == 'up':
        sc = 1; al = ease_out(p) * a; cy += 40 * (1 - ease_out(p))
    else:
        sc = 1; al = ease_out(p) * a
    if sc != 1:
        im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if al < 0.999: im = _fade(im, al)
    over(fr, im, (cx - im.width / 2, cy - im.height / 2))
