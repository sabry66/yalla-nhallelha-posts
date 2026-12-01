from base import *

def ic_thermo(sz=260):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .42, s * .06, s * .58, s * .72), int(s * .08), fill=(235, 240, 246), outline=(160, 172, 190), width=int(4 * k))
        d.ellipse((s * .32, s * .62, s * .68, s * .96), fill=RED)
        d.rectangle((s * .47, s * .4, s * .53, s * .7), fill=RED)
        for i in range(5): d.line((s * .58, s * (.14 + i * .1), s * .64, s * (.14 + i * .1)), fill=(160, 172, 190), width=int(4 * k))
    return SS(f, sz, sz)

def ic_calendar(sz=240, n='8', col=RED):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .1, s * .16, s * .9, s * .9), int(24 * k), fill=(245, 246, 250))
        d.rounded_rectangle((s * .1, s * .16, s * .9, s * .38), int(24 * k), fill=col)
        d.rectangle((s * .1, s * .3, s * .9, s * .38), fill=col)
        for x in (.3, .7): d.rounded_rectangle((s * (x - .03), s * .08, s * (x + .03), s * .24), int(6 * k), fill=(90, 100, 120))
        d.text((s * .5, s * .64), n, font=font('M', int(s * .38)), fill=(25, 30, 40), anchor='mm')
    return SS(f, sz, sz)

def ic_leg(sz=260, vein=BLUE):
    def f(d, k):
        s = sz * k; skin = (236, 190, 160)
        d.rounded_rectangle((s * .36, s * .04, s * .6, s * .8), int(s * .1), fill=skin)
        d.rounded_rectangle((s * .36, s * .7, s * .82, s * .92), int(s * .1), fill=skin)
        d.line([(s * .5, s * .08), (s * .47, s * .3), (s * .52, s * .5), (s * .48, s * .72), (s * .62, s * .82)], fill=vein, width=int(10 * k), joint='curve')
    return SS(f, sz, sz)

def ic_preg(sz=260, col=(240, 140, 170)):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .38, s * .04, s * .6, s * .26), fill=col)
        d.rounded_rectangle((s * .36, s * .28, s * .58, s * .62), int(s * .08), fill=col)
        d.ellipse((s * .42, s * .36, s * .76, s * .68), fill=col)
        d.polygon([(s * .34, s * .6), (s * .64, s * .6), (s * .7, s * .92), (s * .3, s * .92)], fill=col)
        d.ellipse((s * .55, s * .46, s * .66, s * .57), fill=(255, 220, 230))
    return SS(f, sz, sz)

def clot(sz=300, seed=1, frag=0.0):
    import random
    r = random.Random(seed)
    def f(d, k):
        s = sz * k; cx = cy = s / 2
        pts = []
        for i in range(14):
            ang = r.random() * 6.28; rad = (0.25 + 0.75 * r.random()) * s * .3
            sp = 1 + frag * 0.9
            pts.append((cx + math.cos(ang) * rad * sp, cy + math.sin(ang) * rad * sp))
        if frag < 0.5:
            for i in range(10):
                a_, b_ = r.choice(pts), r.choice(pts)
                d.line((a_, b_), fill=(240, 220, 150, int(220 * (1 - frag * 2))), width=int(6 * k))
        for (x, y) in pts:
            rr = s * .075 * (1 - 0.35 * frag)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(200, 40, 55) if frag < 0.5 else (240, 200, 90))
    return SS(f, sz, sz)

def ic_pills(sz=260):
    def f(d, k):
        s = sz * k
        def cap(x, y, ang, c1, c2):
            L, R = s * .2, s * .07
            dx, dy = math.cos(ang) * L, math.sin(ang) * L
            d.line((x - dx, y - dy, x, y), fill=c1, width=int(R * 2)); d.line((x, y, x + dx, y + dy), fill=c2, width=int(R * 2))
            for (px, py, c) in ((x - dx, y - dy, c1), (x + dx, y + dy, c2)): d.ellipse((px - R, py - R, px + R, py + R), fill=c)
        cap(s * .33, s * .32, -0.5, RED, (245, 245, 250)); cap(s * .68, s * .38, 0.5, YEL, (245, 245, 250)); cap(s * .5, s * .7, -1.2, (245, 245, 250), BLUE)
    return SS(f, sz, sz)

def ic_drop(sz=240, col=BLUE):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .22, s * .36, s * .78, s * .92), fill=col)
        d.polygon([(s * .5, s * .06), (s * .25, s * .55), (s * .75, s * .55)], fill=col)
        d.ellipse((s * .34, s * .55, s * .44, s * .7), fill=(220, 235, 255))
    return SS(f, sz, sz)

def ic_us(sz=260):  # ultrasound probe over kidney
    k_ = ic_kidney(int(sz * .7))
    def f(d, k):
        s = sz * k
        d.pieslice((s * .05, s * .05, s * .95, s * .95), 220, 320, fill=(40, 60, 90))
        d.rounded_rectangle((s * .4, s * .0, s * .6, s * .14), int(8 * k), fill=(220, 226, 236))
    im = SS(f, sz, sz); over(im, k_, ((sz - k_.width) / 2, sz * .28)); return im

def big_x(sz=120, col=RED):
    return SS(lambda d, k: (d.line((sz * k * .15, sz * k * .15, sz * k * .85, sz * k * .85), fill=col, width=int(16 * k)),
                            d.line((sz * k * .85, sz * k * .15, sz * k * .15, sz * k * .85), fill=col, width=int(16 * k))), sz, sz)

def chip(txt, col, sz=44, fill=None):
    t = T(txt, 'D' if ar(txt) else 'M', sz, col)
    im = rrect(t.width + 50, t.height + 10, (t.height + 10) // 2, fill=(fill or (20, 32, 50)) + (240,), outline=col, width=3)
    over(im, t, (25, 5)); return im
