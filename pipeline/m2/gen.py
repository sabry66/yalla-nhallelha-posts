from icons2 import *
import re as _re

# ---------- timing helpers ----------
_DIA = _re.compile('[ً-ْـ]')
def nrm(s):
    s = _DIA.sub('', s)
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ة', 'ه'), ('ى', 'ي'), ('…', ''), ('،', ''), ('.', ''), ('؟', ''), (',', ''), ('?', '')):
        s = s.replace(a, b)
    return s.strip().lower()

class Tm:
    def __init__(self, segs):
        self.W = [(w[0], w[1], nrm(w[2])) for s in segs for w in s['w']]
    def __call__(self, tok, after=0.0, end=False):
        tok = nrm(tok)
        for a, b, x in self.W:
            if a >= after - 1e-3 and tok in x: return b if end else a
        raise KeyError(tok)

def auto_gi(TX, minw=1):
    GI, cur = [], []
    for i, t in enumerate(TX):
        cur.append(i)
        if sum(len(TX[j].split()) for j in cur) >= minw: GI.append(cur); cur = []
    if cur:
        if GI: GI[-1] += cur
        else: GI.append(cur)
    return GI

# ---------- generic layout scene ----------
def scene(items):
    """items: (img, cx, cy, t_in[, t_out[, kind]])"""
    def f(fr, t, a, t0):
        for it in items:
            im, cx, cy, ti = it[:4]
            to = it[4] if len(it) > 4 else None
            kind = it[5] if len(it) > 5 else 'pop'
            aa = a
            if to is not None:
                if t >= to + 0.2: continue
                if t >= to: aa = a * clamp((to + 0.2 - t) / 0.2)
            pop(fr, im, cx, cy, t, ti, a=aa, kind=kind)
    return f

def scene_fn(items, extra):
    base_f = scene(items)
    def f(fr, t, a, t0):
        extra(fr, t, a, t0); base_f(fr, t, a, t0)
    return f

# ---------- building blocks ----------
def valcard(lbl, val, unit, col, note, vsz=140):
    c = card(450, 490, col)
    t = T(lbl, 'D' if ar(lbl) else 'M', 40, WHT); over(c, t, (225 - t.width / 2, 60 - t.height / 2))
    v = T(val, 'K' if ar(val) else 'M', vsz, col); over(c, v, (225 - v.width / 2, 225 - v.height / 2))
    if unit:
        u = T(unit, 'D' if ar(unit) else 'M', 34, MUTE); over(c, u, (225 - u.width / 2, 335 - u.height / 2))
    b = T(note, 'D', 38, col); over(c, b, (225 - b.width / 2, 420 - b.height / 2))
    return c

def iconcard(lbl, icon, note, col):
    c = card(450, 490, col)
    t = T(lbl, 'D', 44, WHT); over(c, t, (225 - t.width / 2, 60 - t.height / 2))
    over(c, icon, (225 - icon.width / 2, 225 - icon.height / 2))
    b = T(note, 'D', 40, col); over(c, b, (225 - b.width / 2, 405 - b.height / 2))
    return c

def sus_row(icon, txt, w=900):
    r = rrect(w, 170, 34, fill=(13, 23, 40, 240), outline=(70, 86, 112), width=3)
    c = circ_bg(icon, 130); over(r, c, (w - 160, 20))
    tt = T(txt, 'D', 46 if len(txt) < 24 else 40, WHT); over(r, tt, (w - 185 - tt.width, 85 - tt.height / 2))
    return r

def mini_stamp():
    s = rrect(200, 80, 16, fill=(20, 60, 40, 235), outline=GRN, width=4)
    t = T('براءة', 'K', 50, GRN); over(s, t, (100 - t.width / 2, 42 - t.height / 2))
    return s.rotate(-8, expand=True, resample=Image.BICUBIC)

_STAMP = None
def sus3(rows, tAll, tEnd=None):
    """rows: [(icon, txt, t_in, t_ok)] ; returns items"""
    global _STAMP
    if _STAMP is None: _STAMP = mini_stamp()
    h = headline('المتهمين', 104)
    it = [(h, 540, 400, tAll)]
    for k, (ic, tx, ti, tok) in enumerate(rows):
        y = 640 + k * 215
        it.append((sus_row(ic, tx), 540, y, ti, None, 'up'))
        it.append((_STAMP, 210, y, tok))
    if tEnd is not None:
        big = stamp(); it.append((big, 540, 1290, tEnd))
    return it

def result_card(lbl, old, new, unit, okTxt, col=GRN, w=900):
    c = card(w, 360, col)
    l = T(lbl, 'D' if ar(lbl) else 'M', 42, WHT); over(c, l, (w / 2 - l.width / 2, 60 - l.height / 2))
    return c

def big_val(txt, col, sz=130): return T(txt, 'K' if ar(txt) else 'M', sz, col)

def ok_pill(txt, col=GRN):
    f = T(txt, 'K', 60, (12, 30, 20))
    p = rrect(max(300, f.width + 90), 110, 55, fill=col + (255,), width=0)
    over(p, f, (p.width / 2 - f.width / 2, 57 - f.height / 2)); return p

def strike(im, col=MUTE):
    im = im.copy(); d = ImageDraw.Draw(im)
    d.line((0, im.height * .55, im.width, im.height * .45), fill=col + (255,), width=8); return im

def arrow_l(w=160, col=MUTE):
    return SS(lambda d, k: (d.line((40 * k, 30 * k, w * k, 30 * k), fill=col, width=8 * k),
                            d.polygon([(0, 30 * k), (48 * k, 6 * k), (48 * k, 54 * k)], fill=col)), w, 60)

# ---------- extra icons ----------
def ic_baby(sz=240, col=(245, 205, 175)):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .2, s * .14, s * .8, s * .74), fill=col)
        d.pieslice((s * .2, s * .1, s * .8, s * .6), 180, 360, fill=(140, 190, 240))
        for x in (.38, .62): d.ellipse((s * (x - .04), s * .42, s * (x + .04), s * .5), fill=(40, 40, 50))
        d.arc((s * .4, s * .5, s * .6, s * .64), 20, 160, fill=(190, 90, 100), width=int(6 * k))
        d.rounded_rectangle((s * .26, s * .74, s * .74, s * .96), int(s * .1), fill=(140, 190, 240))
    return SS(f, sz, sz)

def ic_mom(sz=240, col=(236, 190, 160)):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .22, s * .06, s * .78, s * .62), fill=(70, 45, 40))
        d.ellipse((s * .3, s * .14, s * .7, s * .56), fill=col)
        for x in (.42, .58): d.ellipse((s * (x - .03), s * .3, s * (x + .03), s * .37), fill=(40, 40, 50))
        d.arc((s * .42, s * .42, s * .58, s * .52), 200, 340, fill=(150, 70, 80), width=int(5 * k))
        d.pieslice((s * .14, s * .6, s * .86, s * 1.25), 180, 360, fill=(200, 110, 140))
    return SS(f, sz, sz)

def ic_face(sz=210, col=GRN):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .08, s * .08, s * .92, s * .92), fill=col)
        for x in (.36, .64): d.ellipse((s * (x - .05), s * .34, s * (x + .05), s * .46), fill=(15, 40, 25))
        d.arc((s * .28, s * .38, s * .72, s * .74), 20, 160, fill=(15, 40, 25), width=int(10 * k))
    return SS(f, sz, sz)

def ic_rbc(sz=160, col=(210, 50, 65), nucleus=None, glow=None):
    def f(d, k):
        s = sz * k
        if glow: d.ellipse((s * .02, s * .02, s * .98, s * .98), fill=glow)
        d.ellipse((s * .1, s * .1, s * .9, s * .9), fill=col)
        d.ellipse((s * .3, s * .3, s * .7, s * .7), fill=tuple(min(255, int(c * 1.25)) for c in col))
        if nucleus: d.ellipse((s * .32, s * .3, s * .7, s * .68), fill=nucleus)
    return SS(f, sz, sz)

def ic_wbc(sz=160):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .08, s * .08, s * .92, s * .92), fill=(225, 215, 240))
        for (x, y) in ((.38, .38), (.6, .42), (.48, .62)): d.ellipse((s * (x - .13), s * (y - .13), s * (x + .13), s * (y + .13)), fill=(120, 70, 170))
    return SS(f, sz, sz)

def ic_bottle(sz=260, lbl='Biotin', col=(240, 190, 60)):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .3, s * .06, s * .7, s * .2), int(10 * k), fill=(230, 235, 245))
        d.rounded_rectangle((s * .22, s * .18, s * .78, s * .94), int(30 * k), fill=col)
        d.rounded_rectangle((s * .26, s * .42, s * .74, s * .7), int(10 * k), fill=(250, 250, 252))
        d.text((s * .5, s * .56), lbl, font=font('M', int(s * .1)), fill=(30, 30, 40), anchor='mm')
    return SS(f, sz, sz)

def ic_slide(sz=300, nrbc=6, seed=3):
    import random
    r = random.Random(seed)
    def f(d, k):
        s = sz * k
        d.ellipse((s * .03, s * .03, s * .97, s * .97), fill=(250, 238, 238), outline=(60, 70, 90), width=int(10 * k))
        pts = []
        for i in range(26):
            for _ in range(30):
                x, y = r.uniform(.15, .85), r.uniform(.15, .85)
                if (x - .5) ** 2 + (y - .5) ** 2 < .12 and all((x - a) ** 2 + (y - b) ** 2 > .012 for a, b in pts): pts.append((x, y)); break
        for i, (x, y) in enumerate(pts):
            rr = .055
            d.ellipse((s * (x - rr), s * (y - rr), s * (x + rr), s * (y + rr)), fill=(225, 120, 130))
            if i < nrbc: d.ellipse((s * (x - .028), s * (y - .028), s * (x + .028), s * (y + .028)), fill=(90, 50, 140))
    return SS(f, sz, sz)

def ic_magnet(sz=200, col=RED):
    def f(d, k):
        s = sz * k
        d.arc((s * .15, s * .1, s * .85, s * .8), 180, 360, fill=col, width=int(s * .16))
        d.rectangle((s * .15, s * .45, s * .31, s * .8), fill=col); d.rectangle((s * .69, s * .45, s * .85, s * .8), fill=col)
        d.rectangle((s * .15, s * .72, s * .31, s * .9), fill=(220, 225, 235)); d.rectangle((s * .69, s * .72, s * .85, s * .9), fill=(220, 225, 235))
    return SS(f, sz, sz)

def ic_cycle(w=880, h=420, peak=14, mark=None, tmark=0):
    """FSH line over 28 days"""
    def f(d, k):
        X = lambda day: (60 + (day - 1) / 27 * (w - 120)) * k
        Y = lambda v: (h - 70 - v / 26 * (h - 120)) * k
        d.line((X(1), Y(0), X(28), Y(0)), fill=(80, 96, 122), width=int(3 * k))
        pts = []
        for i in range(0, 271):
            day = 1 + i / 10
            v = 6 + 16 * math.exp(-((day - peak) / 1.1) ** 2) - 2 * (day > 16) * min(1, (day - 16) / 4)
            pts.append((X(day), Y(v)))
        d.line(pts, fill=YEL, width=int(7 * k))
        for dd in (1, 7, 14, 21, 28):
            d.text((X(dd), Y(0) + 34 * k), str(dd), font=font('M', int(30 * k)), fill=MUTE, anchor='mm')
    return SS(f, w, h)

def res_scene(head, lbl, old, new, tCard, tNew, tOk, okTxt='طبيعي', okCol=GRN, newCol=GRN, notes=()):
    """notes: [(img, t)] stacked under the card"""
    h = headline(head, 88)
    c = card(900, 330, okCol); l = T(lbl, 'D' if ar(lbl) else 'M', 40, WHT); over(c, l, (450 - l.width / 2, 55 - l.height / 2))
    vo = strike(T(old, 'K' if ar(old) else 'M', 110, MUTE)); vn = T(new, 'K' if ar(new) else 'M', 120, newCol)
    ar_ = arrow_l(150); okp = ok_pill(okTxt, okCol)
    it = [(h, 540, 420, tCard), (c, 540, 770, tCard + 0.1), (vo, 760, 800, tCard + 0.3), (ar_, 540, 800, tNew - 0.15),
          (vn, 310, 800, tNew), (okp, 540, 1030, tOk)]
    for k, (im, t) in enumerate(notes): it.append((im, 540, 1160 + k * 100, t, None, 'up'))
    return scene(it)

def outro_at(E, t):
    E.SC.append(t); E.SCN.append(E.sc_outro(t + 0.35))

def platform_end(E, rows, title, tp):
    E.SC.append(tp); E.SCN.append(E.sc_platform(tp, tp + 0.25, tp + 0.55, title, rows, tp + 1.3, tp + 1.9))

PREP_ROWS = ['ميعاد السحب المناسب', 'الصيام والتحضير قبل التحليل', 'الأدوية اللي ممكن تلخبط النتيجة']
TUBE_ROWS = [('1. أزرق', 'Citrate · PT', (70, 150, 230)), ('2. أحمر / أصفر', 'Serum', (220, 60, 70)),
             ('3. أخضر', 'Heparin', (40, 160, 80)), ('4. بنفسجي', 'EDTA · CBC', (150, 80, 200))]
PUR = (150, 80, 200)

def tube_level(sz, cap, level, col=(165, 25, 40)):
    def f(d, k):
        s = sz * k; x0, x1 = s * .38, s * .62
        d.rounded_rectangle((x0 - s * .03, s * .04, x1 + s * .03, s * .2), int(10 * k), fill=cap)
        d.rounded_rectangle((x0, s * .16, x1, s * .96), int((x1 - x0) / 2), fill=(232, 238, 245, 235), outline=(170, 182, 200), width=int(4 * k))
        top = s * (.94 - .54 * level)
        d.rounded_rectangle((x0 + 5 * k, top, x1 - 5 * k, s * .94), int((x1 - x0) / 2) - 5 * k, fill=col)
        d.line((x0 - 10 * k, s * .4, x0 + 14 * k, s * .4), fill=YEL, width=int(5 * k))
    return SS(f, sz, sz)
