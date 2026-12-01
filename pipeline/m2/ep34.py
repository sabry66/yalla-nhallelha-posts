from icons2 import *

segs = load_segs(S + '/m2/tr34.json', 40)
TX = ['سائل النخاع المفروض يبقى شفاف زي المية…', 'والعينة دي جاية حمرا.', 'شاب عنده صداع شديد،', 'والدكتور خايف يكون فيه نزيف في المخ.',
      'أول متهم:', 'عينة حد تاني.', 'الاسم والباركود مظبوطين.', 'براءة.', 'تاني متهم:', 'أنابيب متلوثة.', 'أنابيب معقمة جديدة.',
      'براءة.', 'تالت متهم:', 'اتسحب دم بدل السائل.', 'لأ،', 'الكرات الحمرا أقل بكتير من الدم.', 'براءة.',
      'لحد ما حطيت التلات أنابيب جنب بعض بالترتيب…', 'الأولانية حمرا،', 'والتانية فاتحة،', 'والتالتة تقريبًا شفافة.',
      'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'ده اسمه Traumatic tap.', 'الإبرة وهي داخلة جرحت عرق صغير،',
      'فأول نقط نزل معاها دم،', 'وبعدين السائل صفي.', 'إنما في نزيف المخ الحقيقي،', 'الأنابيب التلاتة بيبقوا حمر زي بعض.',
      'ولو لفينا العينة في السنتريفيوج،', 'السائل اللي فوق بيبان أصفر.', 'وهنا طلع شفاف.', 'الحل:',
      'السائل يتسحب في 3 أنابيب بالترتيب،', 'ونعد الكرات الحمرا في الأولانية والأخيرة ونقارن.',
      'الأنبوبة الأخيرة كان فيها كرات حمرا قليلة جدًا…', 'والأشعة على المخ سليمة.', 'والدكتور كمل يدور على سبب الصداع.',
      'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
GI = [[0], [1], [2], [3], [4, 5], [6, 7], [8, 9], [10, 11], [12, 13], [14, 15, 16], [17], [18], [19], [20], [21, 22], [23], [24], [25],
      [26], [27], [28], [29], [30], [31], [32, 33], [34], [35], [36], [37], [38], [39]]
E = Ep(34, segs, TX, GI); ws = E.ws
CAP = (225, 228, 235)
RED_F = (185, 30, 45); PINK_F = (230, 140, 140); CLR_F = (246, 240, 228); XAN = (240, 200, 90)
def tube(sz, fill, cap=CAP, serum=None):
    return ic_tube(sz, cap=cap, serum=serum) if serum else ic_tube(sz, cap=cap, fillc=fill)

def mk_card(col, lbl, icon, note):
    c = card(450, 490, col)
    t = T(lbl, 'D', 44, WHT); over(c, t, (225 - t.width / 2, 60 - t.height / 2))
    over(c, icon, (225 - icon.width / 2, 225 - icon.height / 2))
    b = T(note, 'D', 40, col); over(c, b, (225 - b.width / 2, 410 - b.height / 2)); return c
L = mk_card(RED, 'العينة', tube(240, RED_F), 'جاية حمرا')
R = mk_card(GRN, 'المفروض', tube(240, CLR_F), 'شفاف زي المية')
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('نزيف في المخ؟'), ws(1), 0.05, ws(3, 4)))
E.SC.append(ws(4)); E.SCN.append(E.sc_sus(1, ic_tube(280, cap=CAP, fillc=PINK_F, barcode=True), 'عينة حد تاني', 'الاسم والباركود مظبوطين', ws(6), ws(7)))
E.SC.append(ws(8)); E.SCN.append(E.sc_sus(2, tube(280, CLR_F), 'أنابيب متلوثة', 'أنابيب معقمة جديدة', ws(10), ws(11)))
E.SC.append(ws(12)); E.SCN.append(E.sc_sus(3, ic_tube(280, cap=(210, 50, 60), fillc=RED_F), 'دم بدل السائل', 'الكرات الحمرا أقل بكتير من الدم', ws(15), ws(16)))

T3 = [tube(330, RED_F), tube(330, PINK_F), tube(330, CLR_F)]
NUM = [T(str(i + 1), 'M', 54, WHT) for i in range(3)]
def three(fr, t, a, times, labels=None, y=780, fills=None):
    for j in range(3):
        cx = 780 - j * 240  # RTL: tube 1 on the right
        im = T3[j] if fills is None else fills[j]
        pop(fr, im, cx, y, t, times[j], a=a)
        pop(fr, NUM[j], cx, y - 210, t, times[j], a=a)
        if labels and labels[j]: pop(fr, labels[j], cx, y + 200, t, times[j] + 0.15, a=a, kind='up')
lb = [T('حمرا', 'D', 42, RED), T('فاتحة', 'D', 42, PINK_F), T('شفافة', 'D', 42, MUTE)]
q = headline('بالترتيب…', 90, MUTE)
def clue(fr, t, a, t0):
    pop(fr, q, 540, 420, t, t0, a=a)
    three(fr, t, a, [ws(18), ws(19), ws(20)], lb)
E.SC.append(ws(17)); E.SCN.append(clue)
E.SC.append(ws(21)); E.SCN.append(E.sc_tag(ws(22)))

ttC = chip('Traumatic tap', YEL, 60)
c1 = chip('الإبرة جرحت عرق صغير', RED, 44); c2 = chip('أول نقط = دم… وبعدين السائل صفي', MINT, 42)
arrow = SS(lambda d, k: (d.line((40 * k, 30 * k, 520 * k, 30 * k), fill=MUTE, width=6 * k),
                         d.polygon([(0, 30 * k), (44 * k, 10 * k), (44 * k, 50 * k)], fill=MUTE)), 540, 60)
cl = T('بيصفى', 'D', 40, MUTE)
def explain(fr, t, a, t0):
    pop(fr, ttC, 540, 420, t, ws(23, 2), a=a)
    three(fr, t, a, [t0 + 0.1, t0 + 0.25, t0 + 0.4], y=760)
    pop(fr, arrow, 540, 1000, t, ws(25, 3), a=a); pop(fr, cl, 540, 1060, t, ws(25, 3) + 0.1, a=a)
    pop(fr, c1, 540, 1180, t, ws(24, 4), a=a * (1 if t < ws(25) else clamp((ws(25) + 0.2 - t) / 0.2)), kind='up')
    if t >= ws(25): pop(fr, c2, 540, 1180, t, ws(25) + 0.2, a=a, kind='up')
E.SC.append(ws(23)); E.SCN.append(explain)

# comparison: traumatic tap vs real bleed
small = lambda f, serum=None: ic_tube(200, cap=CAP, fillc=f) if not serum else ic_tube(200, cap=CAP, serum=serum)
TT = [small(RED_F), small(PINK_F), small(CLR_F)]
SAH = [small(RED_F), small(RED_F), small(RED_F)]
SAH_C = [ic_tube(200, cap=CAP, serum=XAN) for _ in range(3)]
TT_C = [ic_tube(200, cap=CAP, serum=CLR_F)] * 3
hR = T('نزيف حقيقي', 'K', 60, RED); hT = T('Traumatic tap', 'M', 44, YEL)
pR = card(470, 700, RED); pT = card(470, 700, YEL)
xanC = chip('السائل فوق: أصفر', XAN, 36); clrC = chip('السائل فوق: شفاف', GRN, 36)
cenT = headline('بعد السنتريفيوج…', 80, MUTE)
def compare(fr, t, a, t0):
    tc = ws(29, 4)
    pop(fr, cenT, 540, 410, t, tc, a=a)
    pop(fr, pT, 290, 850, t, t0, a=a); pop(fr, hT, 290, 560, t, t0 + 0.1, a=a)
    pop(fr, pR, 790, 850, t, t0 + 0.15, a=a); pop(fr, hR, 790, 560, t, t0 + 0.25, a=a)
    spun = t >= tc + 0.6
    for j in range(3):
        pop(fr, (TT_C if spun else TT)[j], 290 + (j - 1) * 130, 830, t, t0 + 0.3 + j * 0.1, a=a)
        im = (SAH_C if spun else SAH)[j]
        pop(fr, im, 790 + (j - 1) * 130, 830, t, ws(28, 2) + j * 0.12, a=a)
    if t >= ws(30): pop(fr, xanC, 790, 1100, t, ws(30, 4), a=a, kind='up')
    if t >= ws(31): pop(fr, clrC, 290, 1100, t, ws(31, 1), a=a, kind='up')
E.SC.append(ws(27)); E.SCN.append(compare)

tub3 = Image.new('RGBA', (130, 130), (0, 0, 0, 0))
for j, f in enumerate([RED_F, PINK_F, CLR_F]): over(tub3, ic_tube(110, cap=CAP, fillc=f), (-30 + j * 30, 10))
rows = [(sol_row(tub3, 'السائل في 3 أنابيب بالترتيب', GRN), ws(33)),
        (sol_row(ic_analyzer(100), 'نعد الكرات الحمرا في الأولى والأخيرة', YEL), ws(34)),
        (sol_row(check(70), 'ونقارن', GRN), ws(34, 6))]
E.SC.append(ws(32)); E.SCN.append(E.sc_rows('الحل', rows, 640, 200))

rH = headline('الأنبوبة الأخيرة…', 92)
lastT = shadow(ic_tube(380, cap=CAP, fillc=CLR_F), 14, 160)
rbc = chip('كرات حمرا قليلة جدًا', GRN, 48)
ctC = card(860, 150, GRN); _c = check(70); over(ctC, _c, (760, 40)); _t = T('الأشعة على المخ سليمة', 'K', 58, GRN); over(ctC, _t, (730 - _t.width, 75 - _t.height / 2))
docC = chip('والدكتور بيكمل يدور على سبب الصداع', MUTE, 40)
def result(fr, t, a, t0):
    pop(fr, rH, 540, 420, t, t0, a=a)
    pop(fr, lastT, 540, 700, t, t0 + 0.2, a=a)
    pop(fr, rbc, 540, 930, t, ws(35, 5), a=a, kind='up')
    pop(fr, ctC, 540, 1080, t, ws(36), a=a)
    pop(fr, docC, 540, 1220, t, ws(37), a=a, kind='up')
E.SC.append(ws(35)); E.SCN.append(result)
E.SC.append(ws(38)); E.SCN.append(E.sc_outro(ws(39)))

if __name__ == '__main__':
    E.main({'bt': [ws(7), ws(11), ws(16)], 'res': [ws(20), ws(30, 4), ws(31, 1), ws(36)], 'sol': ws(32), 'tick': [ws(4), ws(17)],
            'clue': ws(17), 'tag': ws(21)})
