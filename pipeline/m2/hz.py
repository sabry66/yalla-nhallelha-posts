from gen import *
import numpy as np

HW, HH = 1920, 1080

def hbg():
    y = np.linspace(0, 1, HH)[:, None]; x = np.linspace(0, 1, HW)[None, :]
    top = np.array([16, 30, 52]); bot = np.array([8, 14, 26])
    g = top * (1 - y[..., None]) + bot * y[..., None]
    r = np.sqrt((x - .5) ** 2 + ((y - .45) * .6) ** 2)[..., None]
    g = g * (1 - 0.45 * np.clip(r * 1.3, 0, 1)) + np.array([30, 60, 110]) * 0.10 * np.clip(1 - r * 2.2, 0, 1)
    im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im)
    for xx in range(0, HW, 120):
        for yy in range(0, HH, 120): d.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=(70, 95, 130, 255))
    return im

def hheader(tag):
    lay = Image.new('RGBA', (HW, 140), (0, 0, 0, 0))
    lg = shadow(channel_logo(100), 8, 140, (0, 4)); over(lay, lg, (90 - lg.width // 2, 70 - lg.height // 2))
    t = T(tag, 'D', 34, WHT); p = rrect(t.width + 60, 66, 20, fill=(17, 30, 50, 235), outline=(52, 72, 102), width=3)
    over(p, t, (30, 33 - t.height / 2)); over(lay, p, (HW - 50 - p.width, 37))
    return lay

class HCap(Captions):
    def layout(self, gi):
        if gi in self.cache: return self.cache[gi]
        g = self.groups[gi]; f = font('D', 56); sp = f.getlength(' ', direction='rtl') + 6
        ws = [(w[2], f.getlength(w[2], direction='rtl' if ar(w[2]) else 'ltr')) for w in g['words']]
        lines, cur, cw = [], [], 0
        for i, (s, wd) in enumerate(ws):
            if cur and cw + sp + wd > 1450: lines.append(cur); cur, cw = [], 0
            cur.append(i); cw += (sp if len(cur) > 1 else 0) + wd
        lines.append(cur)
        pos = {}; lh = 92; y0 = 965 - (len(lines) - 1) * lh / 2
        for li, ln in enumerate(lines):
            tot = sum(ws[i][1] for i in ln) + sp * (len(ln) - 1); x = HW / 2 + tot / 2
            for i in ln:
                x -= ws[i][1]; pos[i] = (x, y0 + li * lh, ws[i][1]); x -= sp
        self.cache[gi] = pos; return pos

def fix_tx(segs, rep):
    TX = []
    for s in segs:
        t = s['t'].strip()
        for a, b in rep: t = t.replace(a, b)
        TX.append(t)
    return TX

class HEp:
    def __init__(self, name, segs, TX, tag='اعرف تحليلك', extra_tail=4.6):
        self.name = name; self.segs = segs
        self.caps = HCap(build_groups(segs, [[i] for i in range(len(segs))], TX))
        self.DUR = segs[-1]['e'] + extra_tail
        self.BG = hbg(); self.HDR = hheader(tag)
        self.SC = []; self.SCN = []
        self.tm = Tm(segs)
        lg = channel_logo(420); self.oLogo = shadow(lg, 18, 190, (0, 10))
        self.oT = headline('انتظرنا في فيديو جديد', 96); self.oH = T('@yalla_nhallelha', 'M', 40, MUTE)

    def add(self, t, f): self.SC.append(t); self.SCN.append(f)

    def frame(self, t):
        fr = self.BG.copy(); SC = self.SC + [self.DUR]; i = 0
        for j in range(len(SC) - 1):
            if t >= SC[j] - 1e-6: i = j
        a = clamp((SC[i + 1] - t) / 0.25) if i < len(SC) - 2 else 1.0
        self.SCN[i](fr, t, a, SC[i])
        fr.alpha_composite(self.HDR, (0, 0)); self.caps.draw(fr, t)
        return fr.convert('RGB')

    # ---- scenes ----
    def chapter(self, n, title, items, tStart=None):
        """items: (img, cx, cy, t[, tout, kind]) ; chapter label at top"""
        lab = chip(n if ' ' in str(n) else f'الفصل {n}', YEL, 36) if n else None
        h = headline(title, 84)
        base = scene(items)
        def f(fr, t, a, t0):
            if lab: pop(fr, lab, 960, 150, t, t0, a=a)
            pop(fr, h, 960, 240, t, t0 + 0.15, a=a)
            base(fr, t, a, t0)
        return f

    def outro(self, tT):
        def f(fr, t, a, t0):
            pop(fr, self.oLogo, 960, 420, t, t0, dur=0.5, a=a)
            pop(fr, self.oT, 960, 700, t, tT, a=a); pop(fr, self.oH, 960, 790, t, tT + 0.2, a=a)
        return f

    def platform(self, tp, title, rows):
        _th = Image.open(S + '/th/icon-192.png').convert('RGBA').crop((8, 8, 184, 184)).resize((240, 240), Image.LANCZOS)
        _m = SS(lambda d, k: d.rounded_rectangle((0, 0, 240 * k - 1, 240 * k - 1), 54 * k, fill=(255, 255, 255, 255)), 240, 240).split()[3]
        _th.putalpha(_m); logo = shadow(_th, 14, 170, (0, 8))
        name = headline('تيك هيلث', 104, WHT); lat = T('TechHealth', 'M', 42, MINT)
        c = card(900, 420, TEAL); hh = T(title, 'K', 56, MINT); over(c, hh, (450 - hh.width / 2, 58 - hh.height / 2))
        for j, r in enumerate(rows):
            lay = rrect(820, 76, 16, fill=(22, 40, 58, 255), width=0)
            ck = check(46, MINT); over(lay, ck, (750, 15)); nt = T(r, 'D', 38, WHT); over(lay, nt, (730 - nt.width, 38 - nt.height / 2))
            over(c, lay, (40, 120 + j * 92))
        url = rrect(820, 104, 52, fill=(20, 60, 56, 255), outline=MINT, width=3)
        s = T('techhealth-eg.web.app', 'M', 48, WHT); over(url, s, (410 - s.width / 2, 52 - s.height / 2))
        self.add(tp, scene([(logo, 480, 380, tp), (name, 480, 600, tp + 0.2), (lat, 480, 690, tp + 0.35),
                            (c, 1360, 400, tp + 0.5), (url, 1360, 720, tp + 1.2, None, 'up')]))

    def main(self, tl):
        D = S + '/m2/'
        if sys.argv[1] == 'still':
            for tt in map(float, sys.argv[2:]): self.frame(tt).save(D + f'st{self.name}_{tt}.png')
        elif sys.argv[1] == 'render':
            part, nparts = int(sys.argv[2]), int(sys.argv[3])
            N = int(self.DUR * FPS); a = N * part // nparts; b = N * (part + 1) // nparts
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{HW}x{HH}', '-r', str(FPS), '-i', '-',
                                  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', D + f'p{self.name}_{part}.mkv'], stdin=subprocess.PIPE)
            for n in range(a, b): p.stdin.write(self.frame(n / FPS).tobytes())
            p.stdin.close(); p.wait(); print('done', part)
        elif sys.argv[1] == 'info':
            d = {'SC': self.SC + [self.DUR], 'DUR': self.DUR}; d.update(tl)
            json.dump(d, open(D + f'tl{self.name}.json', 'w')); print(self.DUR, [round(x, 2) for x in self.SC])

def tile(txt, col, w=560, h=130, icon=None, sz=44):
    r = rrect(w, h, 28, fill=(13, 23, 40, 240), outline=col, width=4)
    bar = rrect(10, h - 50, 5, fill=col + (255,), width=0); over(r, bar, (w - 34, 25))
    x1 = w - 60
    if icon is not None:
        c = circ_bg(icon, h - 30); over(r, c, (x1 - c.width, 15)); x1 -= c.width + 20
    t = T(txt, 'D', sz, WHT)
    if t.width > x1 - 30: t = T(txt, 'D', int(sz * (x1 - 30) / t.width), WHT)
    over(r, t, (x1 - t.width, h / 2 - t.height / 2)); return r

def grid(cells, cols=3, y0=420, dx=600, dy=160):
    """cells: [(img, t)] -> items laid out RTL"""
    it = []; n = len(cells)
    for k, (im, t) in enumerate(cells):
        r, c = divmod(k, cols); m = min(cols, n - r * cols)
        x = 960 + ((m - 1) / 2 - c) * dx
        it.append((im, int(x), y0 + r * dy, t, None, 'up'))
    return it

def ic_thyroid(sz=300, col=(240, 110, 70), glow=None):
    def f(d, k):
        s = sz * k
        if glow: d.ellipse((s * .02, s * .1, s * .98, s * .9), fill=glow)
        d.ellipse((s * .12, s * .2, s * .46, s * .82), fill=col); d.ellipse((s * .54, s * .2, s * .88, s * .82), fill=col)
        d.rounded_rectangle((s * .36, s * .48, s * .64, s * .66), int(s * .06), fill=col)
        d.rounded_rectangle((s * .45, s * .02, s * .55, s * .98), int(s * .04), fill=(150, 170, 200, 160))
    return SS(f, sz, sz)

def ic_brain(sz=260, col=(230, 150, 190)):
    def f(d, k):
        s = sz * k
        for (x, y, r) in ((.35, .4, .22), (.6, .38, .24), (.45, .6, .22), (.68, .6, .18)): d.ellipse((s * (x - r), s * (y - r), s * (x + r), s * (y + r)), fill=col)
        d.ellipse((s * .44, s * .7, s * .56, s * .82), fill=YEL)
        d.rectangle((s * .48, s * .78, s * .52, s * .95), fill=(200, 120, 160))
    return SS(f, sz, sz)

def ic_sun(sz=260):
    def f(d, k):
        s = sz * k; c = s / 2
        for i in range(12):
            an = i * math.pi / 6
            d.line((c + math.cos(an) * s * .3, c + math.sin(an) * s * .3, c + math.cos(an) * s * .46, c + math.sin(an) * s * .46), fill=(250, 200, 50), width=int(10 * k))
        d.ellipse((s * .24, s * .24, s * .76, s * .76), fill=(252, 210, 60))
    return SS(f, sz, sz)

def ic_bone(sz=260, col=(235, 230, 215)):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .25, s * .42, s * .75, s * .58), int(s * .06), fill=col)
        for x in (.22, .78):
            for y in (.36, .64): d.ellipse((s * (x - .1), s * (y - .1), s * (x + .1), s * (y + .1)), fill=col)
    return SS(f, sz, sz)

def ic_liver(sz=300, col=(190, 80, 70)):
    def f(d, k):
        s = sz * k
        d.pieslice((s * .05, s * .2, s * .95, s * 1.1), 180, 360, fill=col)
        d.polygon([(s * .05, s * .65), (s * .95, s * .65), (s * .7, s * .82), (s * .3, s * .85)], fill=col)
        d.ellipse((s * .55, s * .6, s * .72, s * .78), fill=(90, 160, 80))
        d.line((s * .5, s * .25, s * .45, s * .6), fill=tuple(int(c * .8) for c in col), width=int(6 * k))
    return SS(f, sz, sz)
