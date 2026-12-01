from icons2 import *
import random

segs = load_segs(S + '/m2/tr31.json', 34)
TX = ['الكرياتينين نط من 1 لـ 1.3 في أسبوع.', 'والست عندها 62 سنة،', 'والدكتور قلقان على الكِلى.', 'أول متهم: الجفاف.',
      'بتشرب كويس، واليوريا طبيعية.', 'براءة.', 'تاني متهم: المسكنات.', 'ما بتاخدش. براءة.', 'تالت متهم: انسداد في مجرى البول.',
      'السونار نضيف. براءة.', 'لحد ما سألتها على الأدوية…', 'سبترين، من 5 أيام، عشان التهاب في البول.', 'الأرقام ما بتكدبش…',
      'بس ساعات بتتلخبط.', 'السبترين فيه مادة اسمها Trimethoprim.', 'الكِلى بتخرج جزء من الكرياتينين',
      'من باب صغير في الأنابيب بتاعتها،', 'والمادة دي بتقفل الباب ده،', 'فالكرياتينين يتجمع في الدم شوية…', 'والكِلى نفسها سليمة.',
      'عشان نتأكد، عملنا تحليل اسمه Cystatin C،', 'وده ما بيتأثرش بالدوا ده…', 'وطلع طبيعي.', 'الحل: أي دوا جديد قبل تحليل الكِلى،',
      'قوله للدكتور.', 'وما توقفش المضاد الحيوي من نفسك.', 'خلصت الكورس…', 'وبعد أسبوع الكرياتينين رجع 1.',
      'وفيه أدوية وحاجات كتير بتلخبط التحاليل…', 'وتحضير المريض قبل كل تحليل', 'لقيته مكتوب على منصتنا تيك هيلث.',
      'اللينك في البايو.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
GI = [[0], [1, 2], [3], [4, 5], [6], [7], [8], [9], [10], [11], [12, 13], [14], [15], [16], [17], [18], [19], [20], [21, 22], [23],
      [24, 25], [26, 27], [28], [29], [30], [31], [32], [33]]
E = Ep(31, segs, TX, GI); ws = E.ws

L, R = hook_cards('Creatinine', '1.3', 'mg/dL', 'كان 1.0 من أسبوع', 'الكِلى؟', ic_kidney(200), '62 سنة', vsz=150)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('الكِلى بتتعب؟'), 0.05, ws(1), ws(2)))
E.SC.append(ws(3)); E.SCN.append(E.sc_sus(1, ic_drop(240), 'الجفاف', 'بتشرب كويس · اليوريا طبيعية', ws(4), ws(5)))
E.SC.append(ws(6)); E.SCN.append(E.sc_sus(2, ic_pills(260), 'المسكنات', 'ما بتاخدش', ws(7), ws(7, 2)))
E.SC.append(ws(8)); E.SCN.append(E.sc_sus(3, ic_us(270), 'انسداد', 'السونار نضيف', ws(9), ws(9, 2)))

pills = shadow(circ_bg(ic_pills(300), 400, (26, 40, 62)), 14, 160); sep = headline('سبترين', 120, WHT)
c1 = chip('من 5 أيام', YEL, 46); c2 = chip('عشان التهاب في البول', MUTE, 42); q = headline('سألتها على الأدوية…', 80, MUTE)
def clue(fr, t, a, t0):
    pop(fr, q, 540, 420, t, t0, a=a)
    pop(fr, pills, 540, 760, t, ws(11), a=a); pop(fr, sep, 540, 1030, t, ws(11) + 0.15, a=a)
    pop(fr, c1, 540, 1160, t, ws(11, 1), a=a, kind='up'); pop(fr, c2, 540, 1250, t, ws(11, 4), a=a, kind='up')
E.SC.append(ws(10)); E.SCN.append(clue)
E.SC.append(ws(12)); E.SCN.append(E.sc_tag(ws(13)))

# tubule diagram
tmp = chip('Trimethoprim', RED, 50); bloodT = T('الدم', 'K', 54, (255, 150, 160)); tubT = T('الأنابيب (البول)', 'K', 50, YEL)
doorT = T('باب صغير', 'D', 38, WHT); filtT = T('فلترة', 'D', 38, WHT); bx = big_x(110)
accT = chip('الكرياتينين بيتجمع في الدم', RED, 42); okK = chip('والكِلى نفسها سليمة ✓', GRN, 44)
okK = chip('والكِلى نفسها سليمة', GRN, 46)
rnd = random.Random(5); DOTS = [(rnd.uniform(140, 940), rnd.uniform(640, 760), rnd.uniform(0, 6)) for _ in range(26)]
def explain(fr, t, a, t0):
    pop(fr, tmp, 540, 430, t, ws(14, 4), a=a)
    if t < t0 + 0.1: return
    aa = a * clamp((t - t0 - 0.1) / 0.3)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((90, 600, 990, 800), 40, fill=(120, 25, 40, int(200 * aa)), outline=(200, 60, 75, int(255 * aa)), width=4)
    d.rounded_rectangle((90, 1000, 990, 1160), 40, fill=(90, 70, 15, int(200 * aa)), outline=(220, 180, 40, int(255 * aa)), width=4)
    over(lay, fade(bloodT, aa), (950 - bloodT.width, 560 - bloodT.height / 2 - 10))
    over(lay, fade(tubT, aa), (950 - tubT.width, 1205 - tubT.height / 2))
    # two channels
    blocked = t >= ws(17, 2)
    for cx, lbl, ta in ((330, filtT, t0 + 0.3), (750, doorT, ws(16, 1))):
        if t < ta: continue
        p = clamp((t - ta) / 0.4)
        wch = 120 if cx == 330 else 60
        d.rectangle((cx - wch / 2, 800, cx + wch / 2, 800 + 200 * p), fill=(60, 80, 110, int(255 * aa)))
        over(lay, fade(lbl, aa * p), (cx + wch / 2 + 16, 900 - lbl.height / 2))
    # moving dots
    n_acc = 0 if t < ws(18) else int(clamp((t - ws(18)) / 1.5) * 14)
    for j, (x, y, ph) in enumerate(DOTS):
        cyc = ((t * 0.5 + ph / 6) % 1)
        if j % 3 == 0 and t > t0 + 0.6:
            ch = 330 if j % 2 == 0 else 750
            if ch == 750 and (t < ws(16, 1) or blocked): ch = None
            if ch:
                yy = 700 + 380 * cyc; xx = ch
                if yy > 800 and yy < 1000: x2 = xx
                d.ellipse((xx - 14, yy - 14, xx + 14, yy + 14), fill=(255, 235, 140, int(255 * aa)))
                continue
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 235, 140, int(255 * aa)))
    for j in range(n_acc):
        x = 160 + (j * 61) % 780; y = 650 + (j * 37) % 120
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 235, 140, int(255 * aa)))
    fr.alpha_composite(lay)
    if blocked: pop(fr, bx, 750, 900, t, ws(17, 2), dur=0.3, a=a)
    if t >= ws(18) and t < ws(19): pop(fr, accT, 540, 1300, t, ws(18), a=a, kind='up')
    if t >= ws(19): pop(fr, okK, 540, 1300, t, ws(19), a=a, kind='up')
E.SC.append(ws(14)); E.SCN.append(explain)

cyC = card(860, 380, GRN); _l = T('Cystatin C', 'M', 64, WHT); over(cyC, _l, (430 - _l.width / 2, 90 - _l.height / 2))
cyV = T('طبيعي', 'K', 100, GRN); cyK = check(90); cyS = T('ما بيتأثرش بالدوا ده', 'D', 48, WHT); cyH = headline('عشان نتأكد…', 96)
def cyst(fr, t, a, t0):
    pop(fr, cyH, 540, 430, t, t0, a=a)
    pop(fr, cyC, 540, 800, t, ws(20, 5), a=a)
    pop(fr, cyV, 590, 860, t, ws(22, 1), a=a); pop(fr, cyK, 400, 860, t, ws(22, 1) + 0.1, a=a)
    pop(fr, cyS, 540, 1100, t, ws(21), a=a, kind='up')
E.SC.append(ws(20)); E.SCN.append(cyst)

rows = [(sol_row(ic_pills(100), 'أي دوا جديد؟ قوله للدكتور', YEL), ws(23, 1)),
        (sol_row(big_x(70), 'ما توقفش المضاد الحيوي من نفسك', RED), ws(25))]
E.SC.append(ws(23)); E.SCN.append(E.sc_rows('الحل', rows, 680, 220))

chC = card(940, 640, (60, 80, 110)); rH = headline('خلصت الكورس…', 96)
def result(fr, t, a, t0):
    pop(fr, rH, 540, 420, t, t0, a=a)
    if t < t0 + 0.2: return
    aa = a * clamp((t - t0 - 0.2) / 0.3)
    over(fr, fade(chC, aa), (70, 580))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    y0 = 1080; Y = lambda v: y0 - (v - 0.6) * 420
    d.line((150, y0, 940, y0), fill=(80, 96, 122, int(255 * aa)), width=3)
    tt = T('Creatinine (mg/dL)', 'M', 34, MUTE); over(lay, fade(tt, aa), (540 - tt.width / 2, 610))
    pts = [(260, 1.0, 'قبل', t0 + 0.3, YEL), (540, 1.3, 'مع السبترين', t0 + 0.6, RED), (820, 1.0, 'بعد أسبوع', ws(27, 1), GRN)]
    sh = [p for p in pts if t >= p[3]]
    if len(sh) > 1: d.line([(x, Y(v)) for x, v, *_ in sh], fill=(200, 210, 225, int(255 * aa)), width=6)
    for x, v, l, ta, col in sh:
        p = ease_out_back(clamp((t - ta) / 0.4)); r = 20 * p
        d.ellipse((x - r, Y(v) - r, x + r, Y(v) + r), fill=col + (int(255 * aa),))
        vt = T(f'{v:.1f}', 'M', 60, col); over(lay, fade(vt, aa * clamp((t - ta) / .3)), (x - vt.width / 2, Y(v) - 100))
        lt = T(l, 'D', 36, MUTE); over(lay, fade(lt, aa * clamp((t - ta) / .3)), (x - lt.width / 2, y0 + 20))
    fr.alpha_composite(lay)
E.SC.append(ws(26)); E.SCN.append(result)

E.SC.append(ws(28)); E.SCN.append(E.sc_platform(ws(28), ws(30, 3), ws(29), 'تحضير المريض',
                                               ['الأدوية اللي بتاخدها', 'الصيام قبل السكر والدهون', 'ميعاد السحب المناسب'], ws(30), ws(31)))
E.SC.append(ws(32)); E.SCN.append(E.sc_outro(ws(33)))

if __name__ == '__main__':
    E.main({'bt': [ws(5), ws(7, 2), ws(9, 2)], 'res': [ws(11), ws(22, 1), ws(27, 1), ws(28) + 0.1], 'sol': ws(23), 'tick': [ws(3), ws(10)],
            'clue': ws(10), 'tag': ws(12)})
