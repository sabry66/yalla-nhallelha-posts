import sys, subprocess, json
from icons import *

def load_segs(path, n=None, cut=None):
    segs = json.load(open(path))
    segs = [s for s in segs if s['t'].strip() not in ('موسيقى', '')]
    if n: segs = segs[:n]
    if cut:
        c0, c1 = cut
        for s in segs:
            s['w'] = [w for w in s['w'] if not (w[0] >= c0 - 0.01 and w[1] <= c1 + 0.1)]
            for w in s['w']:
                for j in (0, 1):
                    if w[j] >= c1: w[j] -= (c1 - c0)
            s['s'] = s['w'][0][0]; s['e'] = s['w'][-1][1]
    return segs

def hook_cards(lbl, val, unit, note, rlbl, ricon, rnote, vsz=150):
    L = card(450, 490, RED); R = card(450, 490, GRN)
    t = T(lbl, 'M' if not ar(lbl) else 'D', 40, WHT); over(L, t, (225 - t.width / 2, 60 - t.height / 2))
    v = T(val, 'M', vsz, RED); over(L, v, (225 - v.width / 2, 225 - v.height / 2))
    u = T(unit, 'M' if not ar(unit) else 'D', 34, MUTE); over(L, u, (225 - u.width / 2, 330 - u.height / 2))
    b = T(note, 'D', 38, RED); over(L, b, (225 - b.width / 2, 420 - b.height / 2))
    t = T(rlbl, 'D', 44, WHT); over(R, t, (225 - t.width / 2, 60 - t.height / 2))
    over(R, ricon, (225 - ricon.width / 2, 225 - ricon.height / 2))
    b = T(rnote, 'D', 42, GRN); over(R, b, (225 - b.width / 2, 400 - b.height / 2))
    return L, R

def sus_card(n, icon, title):
    c = card(760, 740, YEL)
    tab = rrect(320, 72, 18, fill=YEL + (255,), width=0)
    tt = T(f'المشتبه فيه {n}', 'D', 36, (20, 22, 30)); over(tab, tt, (160 - tt.width / 2, 36 - tt.height / 2))
    over(c, icon, (380 - icon.width / 2, 300 - icon.height / 2))
    ti = T(title, 'K', 66, WHT); over(c, ti, (380 - ti.width / 2, 600 - ti.height / 2))
    return c, tab

def dots(fr, n, cx, cy):
    for i in range(3):
        col = YEL if i < n else (60, 72, 92)
        d = SS(lambda dr, k: dr.ellipse((0, 0, 20 * k - 1, 20 * k - 1), fill=col), 20, 20)
        over(fr, d, (cx + (1 - i) * 40 - 10, cy - 10))

def sol_row(icon, txt, col, w=920):
    r = rrect(w, 160, 30, fill=(13, 23, 40, 235), outline=col, width=4)
    bar = rrect(12, 108, 6, fill=col + (255,), width=0); over(r, bar, (w - 50, 26))
    c = circ_bg(icon, 124); over(r, c, (24, 18))
    t = T(txt, 'D', 46 if len(txt) < 30 else 40, WHT); over(r, t, (w - 70 - t.width, 80 - t.height / 2))
    return r

def headline(s, sz=92, col=YEL): return shadow(T(s, 'K', sz, col), 8, 160)

class Ep:
    def __init__(self, ep, segs, TX, GI, extra_tail=1.0):
        self.ep = ep; self.segs = segs
        self.groups = build_groups(segs, GI, TX); self.caps = Captions(self.groups)
        self.DUR = segs[-1]['e'] + extra_tail
        self.BG = make_bg(); self.HDR = header(ep); self.RV = red_vignette()
        self.SC = []; self.SCN = []
        self.stamp = stamp()
        lg = channel_logo(520); self.oLogo = shadow(lg, 18, 190, (0, 10))
        self.oT = headline('انتظرنا في فيديو جديد', 96); self.oH = T('@yalla_nhallelha', 'M', 40, MUTE)

    def ws(self, si, wi=0): return self.segs[si]['w'][wi][0]

    def frame(self, t):
        fr = self.BG.copy(); SC = self.SC + [self.DUR]
        i = 0
        for j in range(len(SC) - 1):
            if t >= SC[j] - 1e-6: i = j
        a = clamp((SC[i + 1] - t) / 0.25) if i < len(SC) - 2 else 1.0
        self.SCN[i](fr, t, a, SC[i])
        fr.alpha_composite(self.HDR, (0, 0))
        self.caps.draw(fr, t)
        return fr.convert('RGB')

    # ---- standard scenes ----
    def sc_hook(self, L, R, q, tL, tR, tQ):
        neqi = neq(150)
        def f(fr, t, a, t0):
            va = 0.6 + 0.4 * math.sin(t * 5)
            fr.alpha_composite(fade(self.RV, clamp(va) * a))
            pop(fr, L, 290, 700, t, tL, a=a)
            pop(fr, R, 790, 700, t, tR, a=a)
            pop(fr, neqi, 540, 700, t, tR + 0.2, a=a)
            pop(fr, q, 540, 1090, t, tQ, a=a)
        return f

    def sc_sus(self, n, icon, title, ev, tev, tb):
        c, tab = sus_card(n, icon, title)
        evi = T(ev, 'D' if ar(ev) else 'M', 40, GRN)
        def f(fr, t, a, t0):
            pop(fr, c, 540, 760, t, t0, a=a)
            pop(fr, tab, 540, 400, t, t0 + 0.1, a=a)
            if a > 0.5: dots(fr, n, 540, 1060)
            pop(fr, evi, 540, 1210, t, tev, a=a, kind='up')
            pop(fr, self.stamp, 760, 520, t, tb, dur=0.3, a=a)
        return f

    def sc_tag(self, t2):
        a1 = headline('الأرقام ما بتكدبش…', 104); a2 = headline('بس ساعات بتتلخبط', 90, WHT)
        def f(fr, t, a, t0):
            pop(fr, a1, 540, 820, t, t0, a=a); pop(fr, a2, 540, 1000, t, t2, a=a)
        return f

    def sc_rows(self, head, rows, y0=640, dy=200):
        h = headline(head, 110)
        def f(fr, t, a, t0):
            pop(fr, h, 540, 400, t, t0, a=a)
            for k, (im, ta) in enumerate(rows):
                pop(fr, im, 540, y0 + k * dy, t, ta, a=a, kind='up')
        return f

    def sc_outro(self, tT):
        def f(fr, t, a, t0):
            pop(fr, self.oLogo, 540, 720, t, t0, dur=0.5, a=a)
            pop(fr, self.oT, 540, 1060, t, tT, a=a)
            pop(fr, self.oH, 540, 1160, t, tT + 0.2, a=a)
        return f

    def sc_platform(self, tLogo, tName, tCard, cardTitle, rows, tUrl, tBio):
        _th = Image.open(S + '/th/icon-192.png').convert('RGBA').crop((8, 8, 184, 184)).resize((240, 240), Image.LANCZOS)
        _m = SS(lambda d, k: d.rounded_rectangle((0, 0, 240 * k - 1, 240 * k - 1), 54 * k, fill=(255, 255, 255, 255)), 240, 240).split()[3]
        _th.putalpha(_m); logo = shadow(_th, 14, 170, (0, 8))
        name = headline('تيك هيلث', 104, WHT); lat = T('TechHealth', 'M', 42, MINT)
        c = card(940, 470, TEAL); h = T(cardTitle, 'K', 60, MINT); over(c, h, (470 - h.width / 2, 62 - h.height / 2))
        url = rrect(820, 104, 52, fill=(20, 60, 56, 255), outline=MINT, width=3)
        s = T('techhealth-eg.web.app', 'M', 48, WHT); over(url, s, (410 - s.width / 2, 52 - s.height / 2))
        rimg = []
        for j, r in enumerate(rows):
            lay = rrect(860, 76, 16, fill=(22, 40, 58, 255), width=0)
            if isinstance(r, tuple) and len(r) == 3:
                dot = SS(lambda dr, k, c=r[2]: dr.ellipse((0, 0, 44 * k - 1, 44 * k - 1), fill=c, outline=(240, 240, 245), width=3 * k), 44, 44)
                over(lay, dot, (800, 16))
                nt = T(r[0], 'D', 38, WHT); over(lay, nt, (780 - nt.width, 38 - nt.height / 2))
                vt = T(r[1], 'M', 36, MINT); over(lay, vt, (24, 38 - vt.height / 2))
            elif isinstance(r, tuple):
                nt = T(r[0], 'M', 38, WHT); vt = T(r[1], 'M', 38, YEL if j == 0 else MINT)
                over(lay, nt, (24, 38 - nt.height / 2)); over(lay, vt, (836 - vt.width, 38 - vt.height / 2))
            else:
                ck = check(46, MINT); over(lay, ck, (790, 15))
                nt = T(r, 'D', 38, WHT); over(lay, nt, (770 - nt.width, 38 - nt.height / 2))
            rimg.append(lay)
        def f(fr, t, a, t0):
            pop(fr, logo, 540, 400, t, tLogo, a=a)
            pop(fr, name, 540, 590, t, tName, a=a)
            pop(fr, lat, 540, 672, t, tName + 0.15, a=a)
            if t >= tCard:
                pop(fr, c, 540, 960, t, tCard, a=a)
                for j, lay in enumerate(rimg):
                    ta = tCard + 0.3 + j * 0.35
                    if t >= ta:
                        p = clamp((t - ta) / 0.3)
                        over(fr, fade(lay, a * p), (110, 880 + j * (92 if len(rimg) < 4 else 82) - 38 + 30 * (1 - ease_out(p))))
            if t >= tUrl:
                pul = 1 + 0.06 * math.sin(clamp((t - tBio) / 0.5) * math.pi) if t >= tBio else 1
                u = url if pul == 1 else url.resize((int(820 * pul), int(104 * pul)), Image.BILINEAR)
                pop(fr, u, 540, 1275, t, tUrl, a=a, kind='up')
        return f

    def main(self, extra_tl=None):
        D = S + '/m2/'
        if sys.argv[1] == 'still':
            for tt in map(float, sys.argv[2:]):
                self.frame(tt).save(D + f'st{self.ep}_{tt}.png')
        elif sys.argv[1] == 'render':
            part, nparts = int(sys.argv[2]), int(sys.argv[3])
            N = int(self.DUR * FPS); a = N * part // nparts; b = N * (part + 1) // nparts
            out = D + f'p{self.ep}_{part}.mkv'
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
            for n in range(a, b):
                p.stdin.write(self.frame(n / FPS).tobytes())
            p.stdin.close(); p.wait(); print('done', part)
        elif sys.argv[1] == 'info':
            tl = {'SC': self.SC + [self.DUR], 'DUR': self.DUR}
            tl.update(extra_tl or {})
            json.dump(tl, open(D + f'tl{self.ep}.json', 'w'))
            print(self.DUR, [round(x, 2) for x in self.SC])
