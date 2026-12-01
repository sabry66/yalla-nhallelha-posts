from icons2 import *
import random

segs = load_segs(S + '/m2/tr33.json', 40)
TX = ['الليثيوم في الدم 4…', 'والرقم ده سام.', 'المفروض المريض يبقى عنده رعشة وترجيع ولخبطة.', 'والراجل قاعد بيتكلم عادي، وما فيش أي رعشة.',
      'أول متهم:', 'جرعة زيادة.', 'بياخد نفس الجرعة من سنة.', 'براءة.', 'تاني متهم:', 'الكِلى.', 'الكرياتينين طبيعي.', 'براءة.',
      'تالت متهم:', 'دوا تاني بيعلّي الليثيوم.', 'ما بياخدش أي دوا جديد.', 'براءة.', 'لحد ما بصيت على لون غطا الأنبوبة…', 'أخضر.',
      'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'الأنبوبة الخضرا فيها مادة اسمها', 'Lithium heparin،',
      'يعني هيبارين معمول من الليثيوم.', 'فلما نقيس ليثيوم في أنبوبة فيها ليثيوم…', 'الرقم لازم يطلع عالي.', 'الحل:',
      'تحليل الليثيوم يتسحب في أنبوبة سيرم عادية،', 'حمرا أو صفرا.', 'وبعد 12 ساعة من آخر جرعة.', 'سحبنا في الأنبوبة الصح…', '0.8',
      'في المعدل المظبوط.', 'ولو لسه بتتلخبط في ألوان الأنابيب…', 'كل لون فيه إيه،', 'وبيتسحب فيه إيه،', 'وبالترتيب،',
      'تلاقيه على موقع تيك هيلث.', 'اللينك في البايو.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
GI = [[0, 1], [2], [3], [4, 5], [6, 7], [8, 9], [10, 11], [12, 13], [14, 15], [16, 17], [18, 19], [20, 21], [22], [23], [24], [25, 26],
      [27, 28], [29, 30], [31], [32], [33, 34, 35], [36], [37], [38], [39]]
E = Ep(33, segs, TX, GI); ws = E.ws
GREENCAP = (40, 160, 80)

def ic_face(sz=210, col=GRN):
    def f(d, k):
        s = sz * k
        d.ellipse((s * .08, s * .08, s * .92, s * .92), fill=col)
        for x in (.36, .64): d.ellipse((s * (x - .05), s * .34, s * (x + .05), s * .46), fill=(15, 40, 25))
        d.arc((s * .28, s * .38, s * .72, s * .74), 20, 160, fill=(15, 40, 25), width=int(10 * k))
    return SS(f, sz, sz)

L, R = hook_cards('Lithium', '4.0', 'mmol/L', 'رقم سام!', 'المريض', ic_face(190), 'مفيش رعشة', vsz=150)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('سام… والمريض كويس؟', 88), 0.05, ws(3), ws(3, 4)))
E.SC.append(ws(4)); E.SCN.append(E.sc_sus(1, ic_pills(260), 'جرعة زيادة', 'نفس الجرعة من سنة', ws(6), ws(7)))
E.SC.append(ws(8)); E.SCN.append(E.sc_sus(2, ic_kidney(240), 'الكِلى', 'Creatinine طبيعي', ws(10), ws(11)))
E.SC.append(ws(12)); E.SCN.append(E.sc_sus(3, ic_pills(260), 'دوا تاني', 'مفيش أي دوا جديد', ws(14), ws(15)))

tubeG = shadow(ic_tube(560, cap=GREENCAP, fillc=(165, 25, 40)), 14, 170); q = headline('لون غطا الأنبوبة…', 84, MUTE)
gC = chip('أخضر!', GRN, 64)
def clue(fr, t, a, t0):
    pop(fr, q, 540, 420, t, t0, a=a)
    pop(fr, tubeG, 540, 800, t, ws(16, 5), a=a)
    pop(fr, gC, 540, 1180, t, ws(17), a=a)
E.SC.append(ws(16)); E.SCN.append(clue)
E.SC.append(ws(18)); E.SCN.append(E.sc_tag(ws(19)))

tubeS = ic_tube(520, cap=GREENCAP, fillc=None)
lhC = chip('Lithium heparin', GRN, 54); hepT = chip('هيبارين معمول من الليثيوم', MINT, 44)
eqC = chip('ليثيوم المريض + ليثيوم الأنبوبة = رقم عالي', RED, 40)
def explain(fr, t, a, t0):
    pop(fr, lhC, 540, 430, t, ws(21), a=a)
    pop(fr, tubeS, 540, 830, t, t0, a=a)
    if t >= t0 + 0.2:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        rng = random.Random(2)
        n_li = int(clamp((t - ws(22)) / 1.0) * 14) if t >= ws(22) else 0
        n_pt = int(clamp((t - ws(23, 2)) / 1.0) * 6) if t >= ws(23, 2) else 0
        for j in range(n_li + n_pt):
            x = 540 + rng.uniform(-38, 38); y = 830 - 100 + rng.uniform(0, 300)
            col = (120, 230, 150) if j < n_li else (255, 210, 90)
            d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=col + (int(255 * a),))
        fr.alpha_composite(lay)
        if n_li:
            li = T('Li', 'M', 44, (120, 230, 150)); over(fr, fade(li, a), (640, 760))
    pop(fr, hepT, 540, 1150, t, ws(22), a=a * (1 if t < ws(24) else clamp((ws(24) + 0.2 - t) / 0.2)), kind='up')
    if t >= ws(24): pop(fr, eqC, 540, 1150, t, ws(24) + 0.2, a=a, kind='up')
E.SC.append(ws(20)); E.SCN.append(explain)

tubes2 = Image.new('RGBA', (130, 130), (0, 0, 0, 0))
_r = ic_tube(130, cap=(210, 50, 60)); _y = ic_tube(130, cap=(235, 190, 40))
over(tubes2, _r, (-22, 0)); over(tubes2, _y, (22, 0))
rows = [(sol_row(tubes2, 'أنبوبة سيرم: حمرا أو صفرا', GRN), ws(26, 4)), (sol_row(ic_clock(90), 'بعد 12 ساعة من آخر جرعة', YEL), ws(28))]
E.SC.append(ws(25)); E.SCN.append(E.sc_rows('الحل', rows, 680, 220))

rH = headline('في الأنبوبة الصح…', 92); rC = card(900, 300, GRN); rL = T('Lithium (mmol/L)', 'M', 40, WHT)
v4 = T('4.0', 'M', 110, MUTE); v8 = T('0.8', 'M', 120, GRN); tri = tri_left(44)
okP = rrect(420, 100, 50, fill=GRN + (255,), width=0); _s = T('المعدل المظبوط', 'K', 56, (12, 30, 20)); over(okP, _s, (210 - _s.width / 2, 52 - _s.height / 2))
rng_c = chip('المعدل العلاجي: 0.6 – 1.2', MINT, 42)
def result(fr, t, a, t0):
    pop(fr, rH, 540, 450, t, t0, a=a)
    pop(fr, rC, 540, 760, t, t0 + 0.1, a=a)
    if t >= t0 + 0.3:
        aa = a * clamp((t - t0 - 0.3) / 0.3)
        over(fr, fade(rL, aa), (540 - rL.width / 2, 650 - rL.height / 2))
        over(fr, fade(v4, aa), (760 - v4.width / 2, 790 - v4.height / 2))
        d = ImageDraw.Draw(fr); d.line((680, 795, 840, 785), fill=MUTE + (int(255 * aa),), width=6)
        over(fr, fade(tri, aa), (540 - 22, 790 - 22))
    pop(fr, v8, 330, 790, t, ws(30), a=a)
    pop(fr, okP, 540, 1010, t, ws(31, 1), a=a)
    pop(fr, rng_c, 540, 1150, t, ws(31, 1) + 0.4, a=a, kind='up')
E.SC.append(ws(29)); E.SCN.append(result)

E.SC.append(ws(32)); E.SCN.append(E.sc_platform(ws(32), ws(36, 2), ws(33), 'ألوان الأنابيب بالترتيب',
    [('1. أزرق', 'Citrate · PT', (70, 150, 230)), ('2. أحمر / أصفر', 'Serum', (220, 60, 70)),
     ('3. أخضر', 'Heparin', GREENCAP), ('4. بنفسجي', 'EDTA · CBC', (150, 80, 200))], ws(36), ws(37)))
E.SC.append(ws(38)); E.SCN.append(E.sc_outro(ws(39)))

if __name__ == '__main__':
    E.main({'bt': [ws(7), ws(11), ws(15)], 'res': [ws(17), ws(30), ws(31, 1), ws(32) + 0.1], 'sol': ws(25), 'tick': [ws(4), ws(16)],
            'clue': ws(16), 'tag': ws(18)})
