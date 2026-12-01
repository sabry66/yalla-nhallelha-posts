from core import *

def ic_kidney(sz=220, col=(232, 110, 120)):
    def f(d, k):
        s = sz * k
        for cx in (0.3, 0.7):
            x0 = s * cx
            d.ellipse((x0 - s * .2, s * .12, x0 + s * .2, s * .88), fill=col)
        # hilum notches
        d.ellipse((s * .38, s * .38, s * .5, s * .62), fill=(0, 0, 0, 0))
        d.ellipse((s * .5, s * .38, s * .62, s * .62), fill=(0, 0, 0, 0))
        d.line((s * .44, s * .5, s * .5, s * .96), fill=(200, 210, 225), width=int(10 * k))
        d.line((s * .56, s * .5, s * .5, s * .96), fill=(200, 210, 225), width=int(10 * k))
    return SS(f, sz, sz)

def ic_heart(sz=220, col=RED):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .1, s * .15, s * .52, s * .55), fill=col)
        d.ellipse((s * .48, s * .15, s * .9, s * .55), fill=col)
        d.polygon([(s * .12, s * .42), (s * .88, s * .42), (s * .5, s * .9)], fill=col)
        # ecg line
        pts = [(s * .18, s * .45), (s * .36, s * .45), (s * .43, s * .32), (s * .5, s * .62), (s * .57, s * .4), (s * .62, s * .45), (s * .82, s * .45)]
        d.line(pts, fill=(255, 235, 238), width=int(9 * k), joint='curve')
    return SS(f, sz, sz)

def ic_analyzer(sz=230):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .08, s * .18, s * .92, s * .86), int(22 * k), fill=(226, 232, 240), outline=(150, 162, 180), width=int(4 * k))
        d.rounded_rectangle((s * .16, s * .27, s * .6, s * .58), int(10 * k), fill=(20, 40, 62))
        d.line([(s * .2, s * .48), (s * .3, s * .48), (s * .35, s * .36), (s * .41, s * .52), (s * .46, s * .44), (s * .56, s * .44)], fill=GRN, width=int(6 * k))
        for i in range(3):
            d.rounded_rectangle((s * (.66 + i * .08), s * .27, s * (.71 + i * .08), s * .45), int(4 * k), fill=[RED, YEL, BLUE][i])
        d.rounded_rectangle((s * .16, s * .66, s * .84, s * .76), int(8 * k), fill=(180, 190, 205))
        d.ellipse((s * .7, s * .52, s * .82, s * .6), fill=GRN)
    return SS(f, sz, sz)

def ic_tube(sz=240, cap=(220, 60, 70), fillc=None, serum=None, barcode=False):
    def f(d, k):
        s = sz * k; x0, x1 = s * .38, s * .62
        d.rounded_rectangle((x0 - s * .03, s * .04, x1 + s * .03, s * .2), int(10 * k), fill=cap)
        d.rounded_rectangle((x0, s * .16, x1, s * .96), int((x1 - x0) / 2), fill=(232, 238, 245, 235), outline=(170, 182, 200), width=int(4 * k))
        if serum:
            d.rounded_rectangle((x0 + 5 * k, s * .62, x1 - 5 * k, s * .94), int((x1 - x0) / 2) - 5 * k, fill=(150, 25, 40))
            d.rectangle((x0 + 5 * k, s * .4, x1 - 5 * k, s * .64), fill=serum)
        elif fillc:
            d.rounded_rectangle((x0 + 5 * k, s * .4, x1 - 5 * k, s * .94), int((x1 - x0) / 2) - 5 * k, fill=fillc)
        if barcode:
            d.rectangle((x0 + 2 * k, s * .3, x1 - 2 * k, s * .62), fill=(255, 255, 255))
            import random; r = random.Random(4); xx = x0 + 10 * k
            while xx < x1 - 12 * k:
                wv = r.choice([2, 3, 5]) * k; d.rectangle((xx, s * .34, xx + wv, s * .54), fill=(25, 25, 30)); xx += wv + r.choice([3, 4, 6]) * k
            d.text(((x0 + x1) / 2, s * .585), '29-0417', fill=(40, 40, 50), font=font('M', int(15 * k)), anchor='mm')
    return SS(f, sz, sz)

def ic_clock(sz=120, col=GRN):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .1, s * .1, s * .9, s * .9), fill=(235, 240, 246), outline=col, width=int(7 * k))
        d.line((s * .5, s * .5, s * .5, s * .25), fill=(30, 40, 55), width=int(7 * k))
        d.line((s * .5, s * .5, s * .68, s * .58), fill=(30, 40, 55), width=int(7 * k))
        d.ellipse((s * .46, s * .46, s * .54, s * .54), fill=col)
    return SS(f, sz, sz)

def ic_er(sz=120):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .12, s * .12, s * .88, s * .88), int(18 * k), fill=(245, 245, 248))
        d.rectangle((s * .42, s * .24, s * .58, s * .76), fill=RED)
        d.rectangle((s * .24, s * .42, s * .76, s * .58), fill=RED)
    return SS(f, sz, sz)

def ic_doctor(sz=120):
    def f(d, k):
        s = sz * k
        d.arc((s * .2, s * .1, s * .7, s * .62), 200, 340, fill=YEL, width=int(8 * k))
        d.line((s * .25, s * .3, s * .3, s * .55), fill=YEL, width=int(8 * k))
        d.line((s * .65, s * .3, s * .6, s * .55), fill=YEL, width=int(8 * k))
        d.arc((s * .3, s * .35, s * .78, s * .85), 90, 180, fill=YEL, width=int(8 * k))
        d.arc((s * .45, s * .35, s * .9, s * .85), 0, 90, fill=YEL, width=int(8 * k))
        d.ellipse((s * .66, s * .44, s * .86, s * .64), outline=YEL, width=int(8 * k))
    return SS(f, sz, sz)

def ic_folder(sz=200):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .08, s * .18, s * .5, s * .34), int(10 * k), fill=(220, 170, 30))
        d.rounded_rectangle((s * .08, s * .26, s * .92, s * .84), int(14 * k), fill=YEL)
        for i in range(3):
            d.rounded_rectangle((s * .2, s * (.42 + i * .12), s * (.8 - i * .1), s * (.47 + i * .12)), int(4 * k), fill=(150, 110, 10))
    return SS(f, sz, sz)

def stamp(txt='براءة', col=GRN):
    t = T(txt, 'K', 64, col)
    w, h = t.width + 50, t.height + 10
    im = rrect(w, h, 18, fill=(12, 22, 38, 230), outline=col, width=6)
    over(im, t, ((w - t.width) / 2, (h - t.height) / 2 + 2))
    return im.rotate(-10, resample=Image.BICUBIC, expand=True)

def neq(sz=150):
    def f(d, k):
        s = sz * k
        d.rectangle((s * .12, s * .34, s * .88, s * .44), fill=RED)
        d.rectangle((s * .12, s * .58, s * .88, s * .68), fill=RED)
        d.line((s * .66, s * .14, s * .34, s * .88), fill=RED, width=int(14 * k))
    return SS(f, sz, sz)

def check(sz=70, col=GRN):
    return SS(lambda d, k: d.line([(sz * k * .15, sz * k * .55), (sz * k * .4, sz * k * .8), (sz * k * .88, sz * k * .22)], fill=col, width=int(10 * k), joint='curve'), sz, sz)

def tri_left(sz=40, col=MUTE):
    return SS(lambda d, k: d.polygon([(sz * k * .9, sz * k * .1), (sz * k * .9, sz * k * .9), (sz * k * .15, sz * k * .5)], fill=col), sz, sz)

def circ_bg(im, d=130, fill=(30, 44, 66)):
    c = SS(lambda dr, k: dr.ellipse((0, 0, d * k - 1, d * k - 1), fill=fill), d, d)
    over(c, im, ((d - im.width) / 2, (d - im.height) / 2)); return c
