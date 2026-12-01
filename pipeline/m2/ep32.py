from icons2 import *

segs = load_segs(S + '/m2/tr32.json', 40)
TX = ['غازات الدم…', 'الأكسجين 140.', 'رقم أعلى من الطبيعي،', 'والمريض مش على أكسجين أصلًا.', 'وفي نفس الوقت بينهج،',
      'والجهاز اللي على صباعه بيقول 88 في 100.', 'أول متهم: جهاز الصباع بايظ.', 'جربنا جهاز تاني…', '88 برضه.', 'براءة.',
      'تاني متهم:', 'جهاز الغازات.', 'الكنترول مظبوط.', 'براءة.', 'تالت متهم:', 'عينة من الوريد بدل الشريان.',
      'لو كانت وريد، الأكسجين هيطلع واطي مش عالي.', 'براءة.', 'لحد ما مسكت السرنجة…', 'فيها فقاعة هوا كبيرة.',
      'ووصلت المعمل بعد نص ساعة.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'الهوا اللي حوالينا فيه أكسجين كتير.',
      'ولما فقاعة هوا تفضل مع الدم في السرنجة،', 'الأكسجين بيتنقل منها للدم…', 'والرقم يطلع أعلى من الحقيقة.', 'وده خطر،',
      'لأن الرقم بيقول إن المريض كويس،', 'فممكن ما يتعالجش.', 'الحل: أول ما نسحب،', 'نطلع أي فقاعة فورًا،',
      'ونقفل السرنجة، ونحللها', 'في خلال ربع ساعة.', 'سحبنا تاني صح…', 'الأكسجين 58.', 'واطي فعلًا.',
      'والمريض اتحط على أكسجين على طول.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
GI = [[0, 1], [2], [3], [4], [5], [6], [7, 8], [9], [10, 11], [12, 13], [14], [15], [16], [17], [18], [19], [20], [21, 22], [23], [24],
      [25], [26], [27, 28], [29], [30], [31], [32, 33], [34, 35], [36], [37], [38], [39]]
E = Ep(32, segs, TX, GI); ws = E.ws

def ic_oxi(sz=260, txt='88'):
    def f(d, k):
        s = sz * k; skin = (236, 190, 160)
        d.rounded_rectangle((s * .06, s * .5, s * .62, s * .7), int(s * .1), fill=skin)
        d.rounded_rectangle((s * .3, s * .3, s * .92, s * .62), int(s * .12), fill=(225, 232, 242), outline=(140, 155, 175), width=int(4 * k))
        d.rounded_rectangle((s * .38, s * .36, s * .84, s * .52), int(s * .04), fill=(15, 30, 48))
        d.text((s * .61, s * .44), txt + '%', font=font('M', int(s * .13)), fill=(255, 120, 130), anchor='mm')
        d.rounded_rectangle((s * .3, s * .62, s * .92, s * .74), int(s * .06), fill=(190, 200, 215))
    return SS(f, sz, sz)

def ic_syr(sz=300, bubble=True, blood=(165, 25, 40)):
    def f(d, k):
        s = sz * k
        d.rectangle((s * .06, s * .47, s * .16, s * .53), fill=(200, 205, 215))
        d.rounded_rectangle((s * .14, s * .36, s * .72, s * .64), int(10 * k), fill=(236, 241, 247, 230), outline=(160, 172, 190), width=int(4 * k))
        d.rounded_rectangle((s * .16, s * .39, s * .62, s * .61), int(8 * k), fill=blood)
        if bubble: d.ellipse((s * .3, s * .4, s * .44, s * .52), fill=(225, 240, 255), outline=(255, 255, 255), width=int(3 * k))
        d.rectangle((s * .62, s * .38, s * .66, s * .62), fill=(90, 100, 120))
        d.rectangle((s * .66, s * .47, s * .9, s * .53), fill=(160, 172, 190))
        d.rounded_rectangle((s * .88, s * .36, s * .94, s * .64), int(6 * k), fill=(160, 172, 190))
        d.polygon([(s * .06, s * .49), (s * .0, s * .5), (s * .06, s * .51)], fill=(200, 205, 215))
    return SS(f, sz, sz)

def ic_va(sz=270):
    def f(d, k):
        s = sz * k
        d.rounded_rectangle((s * .08, s * .22, s * .92, s * .4), int(s * .09), fill=(200, 40, 55))
        d.rounded_rectangle((s * .08, s * .6, s * .92, s * .78), int(s * .09), fill=(70, 90, 170))
    im = SS(f, sz, sz)
    a = T('شريان', 'D', 34, WHT); v = T('وريد', 'D', 34, WHT)
    over(im, a, (sz / 2 - a.width / 2, sz * .31 - a.height / 2)); over(im, v, (sz / 2 - v.width / 2, sz * .69 - v.height / 2))
    return im

L, R = hook_cards('pO2', '140', 'mmHg', 'أعلى من الطبيعي', 'جهاز الصباع', ic_oxi(230), 'والمريض بينهج', vsz=140)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('مين فيهم صح؟'), ws(1), ws(5), ws(5, 5)))
E.SC.append(ws(6)); E.SCN.append(E.sc_sus(1, ic_oxi(280), 'جهاز الصباع', 'جهاز تاني: 88 برضه', ws(7), ws(9)))
E.SC.append(ws(10)); E.SCN.append(E.sc_sus(2, ic_analyzer(260), 'جهاز الغازات', 'Control OK', ws(12), ws(13)))
E.SC.append(ws(14)); E.SCN.append(E.sc_sus(3, ic_va(270), 'وريد بدل شريان', 'الوريد بيوطّي الأكسجين… مش بيعليه', ws(16), ws(17)))

syr = shadow(ic_syr(620), 14, 170); q = headline('مسكت السرنجة…', 84, MUTE)
cb = chip('فقاعة هوا كبيرة', YEL, 48); ct = chip('وصلت بعد نص ساعة', RED, 46)
ring = SS(lambda d, k: d.ellipse((6 * k, 6 * k, 194 * k, 194 * k), outline=YEL, width=8 * k), 200, 200)
def clue(fr, t, a, t0):
    pop(fr, q, 540, 420, t, t0, a=a)
    pop(fr, syr, 540, 760, t, ws(18, 3), a=a)
    if t >= ws(19, 1):
        pul = 1 + 0.08 * math.sin((t - ws(19, 1)) * 6)
        r2 = ring.resize((int(200 * pul), int(200 * pul)), Image.BILINEAR)
        pop(fr, r2, 540 - 620 / 2 + 620 * .37, 760 - 620 / 2 + 620 * .46, t, ws(19, 1), a=a)
    pop(fr, cb, 540, 1060, t, ws(19, 1), a=a, kind='up')
    pop(fr, ct, 540, 1170, t, ws(20, 2), a=a, kind='up')
E.SC.append(ws(18)); E.SCN.append(clue)
E.SC.append(ws(21)); E.SCN.append(E.sc_tag(ws(22)))

airC = chip('الهوا ≈ 150 mmHg', MINT, 48); airC = chip('أكسجين الهوا ≈ 150', MINT, 46)
hiC = chip('أعلى من الحقيقة!', RED, 50)
def explain(fr, t, a, t0):
    pop(fr, airC, 540, 430, t, ws(23, 4), a=a)
    if t < t0 + 0.1: return
    aa = a * clamp((t - t0 - 0.1) / 0.3)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # big syringe barrel: blood region + bubble
    d.rounded_rectangle((110, 560, 970, 980), 60, fill=(236, 241, 247, int(60 * aa)), outline=(160, 172, 190, int(255 * aa)), width=5)
    d.rounded_rectangle((130, 580, 950, 960), 50, fill=(150, 22, 38, int(235 * aa)))
    bt = ws(24, 1)
    if t >= bt:
        p = ease_out_back(clamp((t - bt) / 0.5)); r = 120 * p
        d.ellipse((330 - r, 770 - r, 330 + r, 770 + r), fill=(215, 235, 255, int(240 * aa)), outline=(255, 255, 255, int(255 * aa)), width=5)
        if p > 0.8:
            o = T('O2', 'M', 60, (40, 90, 160)); over(lay, fade(o, aa), (330 - o.width / 2, 770 - o.height / 2))
    # O2 particles moving from bubble into blood
    mt = ws(25)
    if t >= mt:
        for j in range(16):
            ph = (t - mt) * 0.7 + j / 16
            u = ph % 1
            ang = j * 2.4
            x = 330 + math.cos(ang) * 110 + u * (300 + 120 * math.sin(j)); y = 770 + math.sin(ang) * 110 * (1 - u * .5)
            al = int(255 * aa * (1 - abs(u - .5) * 1.4) if u < 1 else 0)
            d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(150, 210, 255, max(0, al)))
    fr.alpha_composite(lay)
    # pO2 meter
    v = 58 if t < mt else 58 + (140 - 58) * ease_io(clamp((t - mt) / 2.6))
    vt = T(f'{int(v)}', 'M', 120, RED if v < 100 else YEL); lb = T('pO2 العينة', 'D', 40, MUTE)
    if t >= t0 + 0.4:
        over(fr, fade(lb, aa), (790 - lb.width / 2, 1050 - lb.height / 2))
        over(fr, fade(vt, aa), (790 - vt.width / 2, 1150 - vt.height / 2))
    pop(fr, hiC, 360, 1110, t, ws(26), a=a)
E.SC.append(ws(23)); E.SCN.append(explain)

Lp = card(450, 490, GRN); _t = T('الورقة', 'D', 44, WHT); over(Lp, _t, (225 - _t.width / 2, 60 - _t.height / 2))
_v = T('140', 'M', 140, GRN); over(Lp, _v, (225 - _v.width / 2, 225 - _v.height / 2)); _c = T('"المريض كويس"', 'D', 40, GRN); over(Lp, _c, (225 - _c.width / 2, 400 - _c.height / 2))
Rp = card(450, 490, RED); _t = T('الحقيقة', 'D', 44, WHT); over(Rp, _t, (225 - _t.width / 2, 60 - _t.height / 2))
_v = T('58', 'M', 140, RED); over(Rp, _v, (225 - _v.width / 2, 225 - _v.height / 2)); _c = T('محتاج أكسجين', 'D', 40, RED); over(Rp, _c, (225 - _c.width / 2, 400 - _c.height / 2))
dH = headline('وده خطر', 110, RED); dB = chip('ممكن ما يتعالجش!', RED, 52)
def danger(fr, t, a, t0):
    va = 0.6 + 0.4 * math.sin(t * 5)
    fr.alpha_composite(fade(E.RV, clamp(va) * a))
    pop(fr, dH, 540, 430, t, t0, a=a)
    pop(fr, Rp, 290, 790, t, ws(28), a=a); pop(fr, Lp, 790, 790, t, ws(28, 2), a=a)
    pop(fr, dB, 540, 1180, t, ws(29), a=a, kind='up')
E.SC.append(ws(27)); E.SCN.append(danger)

rows = [(sol_row(ic_syr(130), 'طلّع أي فقاعة فورًا', GRN), ws(31)), (sol_row(ic_syr(130, bubble=False), 'اقفل السرنجة', YEL), ws(32)),
        (sol_row(ic_clock(90), 'حللها خلال ربع ساعة', GRN), ws(33, 2))]
E.SC.append(ws(30)); E.SCN.append(E.sc_rows('الحل', rows, 640, 200))

rH = headline('سحبنا تاني صح…', 92); rC = card(900, 300, RED); rL = T('pO2 (mmHg)', 'M', 40, WHT)
v140 = T('140', 'M', 110, MUTE); v58 = T('58', 'M', 120, RED); tri = tri_left(44)
low = rrect(340, 100, 50, fill=RED + (255,), width=0); _s = T('واطي فعلًا', 'K', 60, WHT); over(low, _s, (170 - _s.width / 2, 52 - _s.height / 2))
oxC = chip('المريض اتحط على أكسجين', GRN, 48)
def result(fr, t, a, t0):
    pop(fr, rH, 540, 450, t, t0, a=a)
    pop(fr, rC, 540, 760, t, t0 + 0.1, a=a)
    if t >= t0 + 0.3:
        aa = a * clamp((t - t0 - 0.3) / 0.3)
        over(fr, fade(rL, aa), (540 - rL.width / 2, 650 - rL.height / 2))
        over(fr, fade(v140, aa), (760 - v140.width / 2, 790 - v140.height / 2))
        d = ImageDraw.Draw(fr); d.line((690, 795, 830, 785), fill=MUTE + (int(255 * aa),), width=6)
        over(fr, fade(tri, aa), (540 - 22, 790 - 22))
    pop(fr, v58, 330, 790, t, ws(35, 1), a=a)
    pop(fr, low, 540, 1010, t, ws(36), a=a)
    pop(fr, oxC, 540, 1150, t, ws(37, 2), a=a, kind='up')
E.SC.append(ws(34)); E.SCN.append(result)
E.SC.append(ws(38)); E.SCN.append(E.sc_outro(ws(39)))

if __name__ == '__main__':
    E.main({'bt': [ws(9), ws(13), ws(17)], 'res': [ws(19, 1), ws(35, 1), ws(37, 2)], 'sol': ws(30), 'tick': [ws(6), ws(18)],
            'clue': ws(18), 'tag': ws(21)})
