from icons2 import *

segs = load_segs(S + '/m2/tr30.json', 40)
TX = ['الـ D-dimer طالع واحد وتمانية من عشرة…', 'والطبيعي أقل من نص.', 'والست حامل في الشهر التامن،', 'ورجليها وارمة.',
      'والكل خايف يكون فيه جلطة في الرجل.', 'أول متهم: الجهاز.', 'الكنترول مظبوط.', 'براءة.', 'تاني متهم: التهاب.',
      'مفيش سخونية، والـCRP طبيعي.', 'براءة.', 'تالت متهم: الجلطة نفسها.', 'عملنا دوبلر على الرجلين…', 'العروق مفتوحة ونضيفة.',
      'براءة.', 'لحد ما بصيت في الملف تاني…', 'الشهر التامن.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.',
      'الـ D-dimer ده بقايا الجلطات الصغيرة', 'اللي الجسم بيكسرها.', 'وفي الحمل الجسم بيجهز نفسه للولادة،',
      'فبيعمل جلطات صغيرة ويكسرها أكتر.', 'فالرقم بيعلى بشكل طبيعي،', 'وكل ما الحمل يكبر', 'يعلى أكتر.',
      'وورم الرجلين في آخر الحمل', 'بيحصل كتير من ضغط الرحم.', 'عشان كده في الحمل،', 'الـ D-dimer العالي لوحده مش معناه جلطة.',
      'والدكتور بيعتمد على الكشف والدوبلر.', 'الحل:', 'مع أي ورم في رجل واحدة،', 'أو ألم، أو نهجان،', 'الدكتور فورًا.',
      'والـ D-dimer يتشاف حسب شهر الحمل.', 'الدكتور طمنها…', 'والولادة عدت على خير.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
GI = [[0, 1], [2, 3], [4], [5, 6, 7], [8], [9, 10], [11], [12], [13, 14], [15, 16], [17, 18], [19, 20], [21], [22], [23], [24, 25],
      [26], [27], [28], [29], [30], [31, 32], [33, 34], [35], [36, 37], [38], [39]]
E = Ep(30, segs, TX, GI); ws = E.ws

L, R = hook_cards('D-dimer', '1.8', 'µg/mL', 'الطبيعي أقل من 0.5', 'حامل', ic_preg(210), 'الشهر التامن', vsz=140)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('جلطة في الرجل؟'), 0.05, ws(2), ws(4)))
E.SC.append(ws(5)); E.SCN.append(E.sc_sus(1, ic_analyzer(260), 'الجهاز', 'Control OK', ws(6), ws(7)))
E.SC.append(ws(8)); E.SCN.append(E.sc_sus(2, ic_thermo(260), 'التهاب', 'مفيش سخونية · CRP طبيعي', ws(9), ws(10)))
E.SC.append(ws(11)); E.SCN.append(E.sc_sus(3, ic_leg(270), 'الجلطة نفسها', 'الدوبلر: العروق مفتوحة', ws(13), ws(14)))

cal = shadow(ic_calendar(380, '8'), 14, 170); calT = headline('الشهر التامن', 100, WHT); fold = headline('ملف المريضة', 70, MUTE)
def clue(fr, t, a, t0):
    pop(fr, fold, 540, 430, t, t0, a=a)
    pop(fr, cal, 540, 760, t, ws(16), a=a)
    pop(fr, calT, 540, 1070, t, ws(16) + 0.2, a=a)
E.SC.append(ws(15)); E.SCN.append(clue)
E.SC.append(ws(17)); E.SCN.append(E.sc_tag(ws(18)))

# explain: clots breaking into D-dimer, pregnancy makes more
dd_t = T('D-dimer', 'M', 46, YEL); fib = T('جلطة صغيرة', 'D', 40, RED)
pregC = circ_bg(ic_preg(200), 280, (40, 28, 48)); pregT = T('الجسم بيجهز للولادة', 'D', 44, WHT)
moreT = chip('جلطات صغيرة أكتر = D-dimer أعلى', YEL, 42)
def explain(fr, t, a, t0):
    t1 = ws(20, 2)  # بيكسرها
    for j, (cx, cy) in enumerate([(300, 700), (780, 700)] if t < ws(21) else [(250, 1030), (540, 1030), (830, 1030)]):
        st = t0 if t < ws(21) else ws(22)
        if t < st: continue
        tb = (t1 if t < ws(21) else ws(22, 3)) + j * 0.25
        fr_ = clamp((t - tb) / 0.8)
        im = clot(260 if t < ws(21) else 220, seed=j + 3, frag=fr_)
        pop(fr, im, cx, cy, t, st + j * 0.15, a=a)
    if t < ws(21):
        pop(fr, fib, 300, 880, t, t0 + 0.2, a=a); pop(fr, fib, 780, 880, t, t0 + 0.35, a=a)
        if t >= t1 + 0.4:
            pop(fr, dd_t, 300, 960, t, t1 + 0.4, a=a); pop(fr, dd_t, 780, 960, t, t1 + 0.65, a=a)
    else:
        aa = a * clamp((t - ws(21)) / 0.3)
        pop(fr, pregC, 540, 560, t, ws(21), a=a); pop(fr, pregT, 540, 760, t, ws(21, 3), a=a, kind='up')
        pop(fr, moreT, 540, 1230, t, ws(22, 4), a=a, kind='up')
E.SC.append(ws(19)); E.SCN.append(explain)

# chart: D-dimer rises with pregnancy month
chartC = card(940, 700, (60, 80, 110)); qH = headline('بيعلى مع الحمل', 92)
legC = chip('ورم الرجلين = ضغط الرحم', MINT, 42)
neqB = chip('D-dimer عالي في الحمل ≠ جلطة', YEL, 44)
neqB = chip('في الحمل: D-dimer العالي لوحده مش جلطة', YEL, 40)
docB = chip('الكشف + الدوبلر', GRN, 44)
def chart(fr, t, a, t0):
    pop(fr, qH, 540, 400, t, t0, a=a)
    if t < t0 + 0.2: return
    aa = a * clamp((t - t0 - 0.2) / 0.3)
    over(fr, fade(chartC, aa), (70, 540))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0 = 170, 1130; sc = 260  # px per 1.0
    d.line((x0, y0, 960, y0), fill=(80, 96, 122, int(255 * aa)), width=3)
    yr = y0 - 0.5 * sc
    for xx in range(x0, 950, 28): d.line((xx, yr, xx + 14, yr), fill=GRN + (int(220 * aa),), width=4)
    lg = T('الطبيعي أقل من 0.5', 'D', 34, GRN); over(lay, fade(lg, aa), (930 - lg.width, 575))
    for xx in range(930 - lg.width - 90, 930 - lg.width - 10, 28): d.line((xx, 600, xx + 14, 600), fill=GRN + (int(220 * aa),), width=4)
    bars = [('الشهر 3', 0.6, ws(23)), ('الشهر 6', 1.0, ws(24, 2)), ('الشهر 8', 1.8, ws(25))]
    for j, (lb, v, ta) in enumerate(bars):
        if t < ta: continue
        p = ease_out(clamp((t - ta) / 0.6)); cx = 300 + j * 250
        col = RED if j == 2 else YEL
        hgt = v * sc * p
        d.rounded_rectangle((cx - 60, y0 - hgt, cx + 60, y0), 14, fill=col + (int(235 * aa),))
        vt = T(f'{v:.1f}', 'M', 48, WHT); over(lay, fade(vt, aa * p), (cx - vt.width / 2, y0 - hgt - 70))
        lt = T(lb, 'D', 36, MUTE); over(lay, fade(lt, aa), (cx - lt.width / 2, y0 + 14))
    fr.alpha_composite(lay)
    pop(fr, legC, 540, 1290, t, ws(26), a=a * (1 if t < ws(28) else clamp((ws(28) + 0.2 - t) / 0.2)), kind='up')
    if t >= ws(28): pop(fr, neqB, 540, 1290, t, ws(28) + 0.2, a=a, kind='up')
E.SC.append(ws(23)); E.SCN.append(chart)
docH = headline('والدكتور بيعتمد على…', 84)
dopp = circ_bg(ic_leg(220), 300, (26, 40, 62)); exam = circ_bg(ic_doctor(190), 300, (26, 40, 62))
dT = T('الدوبلر', 'K', 60, WHT); eT = T('الكشف', 'K', 60, WHT)
def docs(fr, t, a, t0):
    pop(fr, docH, 540, 450, t, t0, a=a)
    pop(fr, exam, 760, 800, t, ws(30, 3), a=a); pop(fr, eT, 760, 1010, t, ws(30, 3) + .1, a=a)
    pop(fr, dopp, 320, 800, t, ws(30, 4), a=a); pop(fr, dT, 320, 1010, t, ws(30, 4) + .1, a=a)
E.SC.append(ws(30)); E.SCN.append(docs)

rows = [(sol_row(ic_leg(100), 'ورم في رجل واحدة', RED), ws(32)), (sol_row(ic_er(84), 'ألم أو نهجان', RED), ws(33)),
        (sol_row(ic_doctor(96), 'الدكتور فورًا', YEL), ws(34)), (sol_row(ic_calendar(90, '8', TEAL), 'D-dimer حسب شهر الحمل', GRN), ws(35))]
E.SC.append(ws(31)); E.SCN.append(E.sc_rows('الحل', rows, 600, 180))

okC = card(860, 230, GRN); _c = check(90); over(okC, _c, (690, 70)); _t = T('الدوبلر سليم', 'K', 76, GRN); over(okC, _t, (650 - _t.width, 115 - _t.height / 2))
hrt = circ_bg(ic_heart(170), 240, (26, 40, 62)); bT = headline('والولادة عدت على خير', 80, WHT); rH = headline('الدكتور طمنها', 96)
def result(fr, t, a, t0):
    pop(fr, rH, 540, 430, t, t0, a=a)
    pop(fr, okC, 540, 700, t, t0 + 0.3, a=a)
    pop(fr, hrt, 540, 990, t, ws(37), a=a); pop(fr, bT, 540, 1190, t, ws(37) + 0.2, a=a)
E.SC.append(ws(36)); E.SCN.append(result)
E.SC.append(ws(38)); E.SCN.append(E.sc_outro(ws(39)))

if __name__ == '__main__':
    E.main({'bt': [ws(7), ws(10), ws(14)], 'res': [ws(16), ws(36) + 0.3, ws(37)], 'sol': ws(31), 'tick': [ws(5), ws(15)],
            'clue': ws(15), 'tag': ws(17)})
