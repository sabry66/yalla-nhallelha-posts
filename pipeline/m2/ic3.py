from gen import *
from hz import ic_liver, ic_brain


def ic_lungs(sz=260, col=(235, 130, 140)):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .46, s * .04, s * .54, s * .42), int(6 * k), fill=(220, 220, 230))
        d.line((s * .5, s * .38, s * .36, s * .5), fill=(220, 220, 230), width=int(10 * k))
        d.line((s * .5, s * .38, s * .64, s * .5), fill=(220, 220, 230), width=int(10 * k))
        d.ellipse((s * .08, s * .26, s * .44, s * .96), fill=col)
        d.ellipse((s * .56, s * .26, s * .92, s * .96), fill=col)
    return SS(f, sz, sz)


def ic_cup(sz=260, liq=(250, 220, 90), bubbles=False):
    def f(d, k):
        s = sz * k
        d.polygon([(s * .2, s * .2), (s * .8, s * .2), (s * .72, s * .94), (s * .28, s * .94)], fill=(230, 238, 248, 230), outline=(170, 182, 200))
        d.polygon([(s * .25, s * .5), (s * .75, s * .5), (s * .71, s * .9), (s * .29, s * .9)], fill=liq)
        d.rounded_rectangle((s * .14, s * .1, s * .86, s * .22), int(10 * k), fill=(240, 90, 90))
        if bubbles:
            for x, y, r in ((.38, .6, .04), (.55, .68, .05), (.46, .78, .03), (.62, .56, .03)):
                d.ellipse((s * (x - r), s * (y - r), s * (x + r), s * (y + r)), outline=(255, 255, 255), width=int(4 * k))
    return SS(f, sz, sz)


def ic_ice(sz=240):
    def f(d, k):
        s = sz * k
        for x, y in ((.12, .4), (.5, .4), (.3, .1)):
            d.rounded_rectangle((s * x, s * y, s * (x + .38), s * (y + .38)), int(16 * k), fill=(190, 225, 250), outline=(255, 255, 255), width=int(4 * k))
    return SS(f, sz, sz)


def ic_worm(sz=260, col=(240, 235, 220)):
    def f(d, k):
        s = sz * k
        pts = [(s * (.1 + .8 * i / 30), s * (.5 + .22 * math.sin(i / 30 * 2 * math.pi * 1.5))) for i in range(31)]
        d.line(pts, fill=col, width=int(22 * k), joint='curve')
        d.ellipse((pts[-1][0] - 10 * k, pts[-1][1] - 10 * k, pts[-1][0] + 10 * k, pts[-1][1] + 10 * k), fill=col)
    return SS(f, sz, sz)


def ic_tape(sz=260):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .05, s * .38, s * .95, s * .62), int(8 * k), fill=(225, 240, 255, 170), outline=(200, 220, 240), width=int(4 * k))
        for x in (.3, .5, .7):
            d.ellipse((s * (x - .03), s * .47, s * (x + .03), s * .53), fill=(250, 250, 200))
    return SS(f, sz, sz)


def ic_cbottle(sz=260, col=(80, 140, 230), pos=False):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .36, s * .04, s * .64, s * .18), int(8 * k), fill=col)
        d.rounded_rectangle((s * .24, s * .16, s * .76, s * .94), int(40 * k), fill=(235, 240, 248, 235), outline=(170, 182, 200), width=int(4 * k))
        d.rounded_rectangle((s * .28, s * .5, s * .72, s * .9), int(30 * k), fill=(200, 170, 80) if pos else (240, 200, 110))
        if pos:
            for x, y in ((.4, .7), (.55, .62), (.5, .8), (.62, .74)):
                d.ellipse((s * (x - .03), s * (y - .03), s * (x + .03), s * (y + .03)), fill=(120, 90, 40))
    return SS(f, sz, sz)


def ic_scale(sz=260, txt='140'):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .08, s * .3, s * .92, s * .92), int(30 * k), fill=(200, 210, 225))
        d.rounded_rectangle((s * .2, s * .4, s * .8, s * .62), int(14 * k), fill=(30, 40, 55))
        d.text((s * .5, s * .51), txt, font=font('M', int(s * .16)), fill=YEL, anchor='mm')
    return SS(f, sz, sz)


def ic_rdt(sz=260, pos=False):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .3, s * .04, s * .7, s * .96), int(24 * k), fill=(245, 245, 248), outline=(170, 182, 200), width=int(4 * k))
        d.rounded_rectangle((s * .4, s * .3, s * .6, s * .62), int(8 * k), fill=(235, 225, 230))
        d.line((s * .42, s * .4, s * .58, s * .4), fill=(200, 40, 80), width=int(7 * k))
        if pos:
            d.line((s * .42, s * .52, s * .58, s * .52), fill=(200, 40, 80), width=int(7 * k))
        d.ellipse((s * .43, s * .74, s * .57, s * .88), fill=(220, 220, 228), outline=(170, 182, 200), width=int(3 * k))
    return SS(f, sz, sz)


def ic_dish(sz=260, colonies=False):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .04, s * .14, s * .96, s * .9), fill=(205, 215, 230, 200), outline=(170, 182, 200), width=int(5 * k))
        d.ellipse((s * .1, s * .2, s * .9, s * .84), fill=(200, 60, 80))
        if colonies:
            import random
            r = random.Random(3)
            for _ in range(22):
                x, y = r.uniform(.22, .78), r.uniform(.3, .74)
                rr = r.uniform(.018, .04)
                d.ellipse((s * (x - rr), s * (y - rr), s * (x + rr), s * (y + rr)), fill=(245, 225, 160))
    return SS(f, sz, sz)


def ic_radish(sz=260):
    def f(d, k):
        s = sz * k
        for dx in (-.12, 0, .12):
            d.ellipse((s * (.42 + dx), s * .04, s * (.58 + dx), s * .4), fill=(60, 170, 80))
        d.ellipse((s * .22, s * .3, s * .78, s * .86), fill=(220, 50, 90))
        d.polygon([(s * .46, s * .82), (s * .54, s * .82), (s * .5, s * .98)], fill=(240, 220, 230))
    return SS(f, sz, sz)


def ic_steak(sz=260):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .06, s * .2, s * .94, s * .82), fill=(150, 45, 40))
        d.ellipse((s * .14, s * .28, s * .86, s * .74), fill=(185, 60, 55))
        d.arc((s * .2, s * .32, s * .8, s * .7), 200, 330, fill=(245, 225, 215), width=int(10 * k))
        for x in (.32, .5, .68):
            d.line((s * (x - .08), s * .36, s * (x + .08), s * .66), fill=(110, 35, 30), width=int(8 * k))
    return SS(f, sz, sz)


def ic_oxi(sz=260, val='99'):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .3, s * .02, s * .7, s * .4), int(30 * k), fill=(240, 205, 180))
        d.rounded_rectangle((s * .12, s * .3, s * .88, s * .92), int(40 * k), fill=(230, 236, 245), outline=(170, 182, 200), width=int(4 * k))
        d.rounded_rectangle((s * .22, s * .44, s * .78, s * .8), int(16 * k), fill=(20, 30, 45))
        d.text((s * .5, s * .62), val, font=font('M', int(s * .24)), fill=(90, 230, 160), anchor='mm')
    return SS(f, sz, sz)


def ic_heater(sz=260):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .14, s * .1, s * .86, s * .9), int(24 * k), fill=(200, 205, 215), outline=(150, 160, 175), width=int(4 * k))
        d.rounded_rectangle((s * .24, s * .2, s * .76, s * .62), int(14 * k), fill=(60, 30, 30))
        for x in (.36, .5, .64):
            d.polygon([(s * (x - .06), s * .58), (s * x, s * .3), (s * (x + .06), s * .58)], fill=(255, 140, 50))
            d.polygon([(s * (x - .03), s * .58), (s * x, s * .42), (s * (x + .03), s * .58)], fill=(255, 220, 90))
        d.ellipse((s * .44, s * .7, s * .56, s * .82), fill=(120, 130, 145))
    return SS(f, sz, sz)


def ic_window(sz=260):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .1, s * .08, s * .9, s * .92), int(14 * k), fill=(120, 90, 60))
        d.rectangle((s * .18, s * .16, s * .82, s * .84), fill=(150, 200, 235))
        d.line((s * .5, s * .16, s * .5, s * .84), fill=(120, 90, 60), width=int(12 * k))
        d.line((s * .18, s * .5, s * .82, s * .5), fill=(120, 90, 60), width=int(12 * k))
        d.rounded_rectangle((s * .4, s * .44, s * .6, s * .56), int(6 * k), fill=(220, 60, 70))
    return SS(f, sz, sz)


def ic_strip(sz=260):
    cols = [(240, 230, 120), (120, 200, 120), (230, 170, 80), (200, 120, 160), (150, 200, 230), (240, 200, 150)]
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .4, s * .02, s * .6, s * .98), int(8 * k), fill=(245, 245, 248), outline=(170, 182, 200), width=int(3 * k))
        for i, c in enumerate(cols):
            y = .1 + i * .13
            d.rectangle((s * .43, s * y, s * .57, s * (y + .09)), fill=c)
    return SS(f, sz, sz)


def ic_sedcup(sz=260):
    def f(d, k):
        s = sz * k
        d.polygon([(s * .2, s * .2), (s * .8, s * .2), (s * .72, s * .94), (s * .28, s * .94)], fill=(230, 238, 248, 230), outline=(170, 182, 200))
        d.polygon([(s * .25, s * .45), (s * .75, s * .45), (s * .71, s * .9), (s * .29, s * .9)], fill=(250, 220, 110))
        d.polygon([(s * .28, s * .76), (s * .72, s * .76), (s * .71, s * .9), (s * .29, s * .9)], fill=(235, 130, 120))
        d.rounded_rectangle((s * .14, s * .1, s * .86, s * .22), int(10 * k), fill=(240, 90, 90))
    return SS(f, sz, sz)


def ic_fridge(sz=260):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .22, s * .04, s * .78, s * .96), int(24 * k), fill=(225, 235, 245), outline=(160, 175, 195), width=int(4 * k))
        d.line((s * .22, s * .4, s * .78, s * .4), fill=(160, 175, 195), width=int(5 * k))
        d.rounded_rectangle((s * .66, s * .14, s * .71, s * .32), int(4 * k), fill=(140, 150, 165))
        d.rounded_rectangle((s * .66, s * .48, s * .71, s * .7), int(4 * k), fill=(140, 150, 165))
        for x, y in ((.4, .22), (.5, .28)):
            d.text((s * x, s * y), '*', font=font('M', int(s * .14)), fill=(120, 190, 240), anchor='mm')
    return SS(f, sz, sz)


def resplit(segs, chunks):
    """chunks: list of (start_word_index, text). Rebuild segments from global word indices."""
    W = [w for s in segs for w in s['w']]
    starts = [c[0] for c in chunks] + [len(W)]
    out, tx = [], []
    for i, (a, t) in enumerate(chunks):
        ww = W[a:starts[i + 1]]
        out.append({'s': ww[0][0], 'e': ww[-1][1], 'w': ww, 't': ' '.join(x[2].strip() for x in ww)})
        tx.append(t)
    return out, tx
