import sys, subprocess, json
from icons import *

EP = 29
segs = json.load(open(S + '/m2/tr29.json'))[:36]
CUT0, CUT1 = 79.86, 80.58
for s in segs:  # apply audio cut
    s['w'] = [w for w in s['w'] if not (w[0] >= CUT0 - 0.01 and w[1] <= CUT1 + 0.1)]
    for w in s['w']:
        for j in (0, 1):
            if w[j] >= CUT1: w[j] -= (CUT1 - CUT0)
    s['s'] = s['w'][0][0]; s['e'] = s['w'][-1][1]
TX = ['التروبونين 40… والطبيعي أقل من 14.', 'وده التحليل اللي بنعرف بيه جلطة القلب.', 'والمريض بيعمل غسيل كِلى، وجاي بتعب بسيط في صدره.',
      'أول متهم: الجهاز.', 'الكنترول مظبوط. براءة.', 'تاني متهم: العينة اتلخبطت.', 'الاسم والباركود مظبوطين. براءة.',
      'تالت متهم: تكسير في العينة.', 'السيرم أصفر وصافي. براءة.', 'لحد ما فتحت ملفه… من 3 شهور', 'التروبونين كان 38.',
      'ومن 6 شهور كان 41.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'مرضى الكِلى، خصوصًا اللي بيعملوا غسيل،',
      'التروبونين عندهم بيبقى عالي شوية على طول.', 'لأن الكِلى ما بتخرجوش كويس،', 'والقلب عندهم بيتعب أكتر.',
      'عشان كده الرقم لوحده مش كفاية.', 'المهم: الرقم بيتغير ولا ثابت؟', 'الجلطة بتخلي التروبونين يطلع بسرعة في ساعات.',
      'الحل: نعيد التروبونين بعد 3 ساعات ونقارن.', 'ومع أي ألم في الصدر،', 'الطوارئ الأول،', 'والدكتور هو اللي يحكم.',
      'عِدناه بعد 3 ساعات…', '41.', 'ثابت.', 'والدكتور كمل الفحص واطمن.', 'وعشان تعرف المعدل الطبيعي للتروبونين',
      'وأي تحليل تاني في ثانية…', 'ادخل على منصتنا تيك هيلث.', 'جداول المعمل كلها هناك.', 'اللينك في البايو.', 'اللغز اتحل.',
      'انتظرنا في فيديو جديد.']
GI = [[0], [1], [2], [3, 4], [5], [6], [7], [8], [9], [10, 11], [12, 13], [14], [15], [16, 17], [18], [19], [20], [21], [22, 23, 24],
      [25, 26, 27], [28], [29, 30], [31], [32, 33], [34], [35]]
groups = build_groups(segs, GI, TX)
caps = Captions(groups)
def ws(si, wi=0): return segs[si]['w'][wi][0]
DUR = segs[35]['e'] + 1.0
SC = [ws(0), ws(3), ws(5), ws(7), ws(9), ws(12), ws(14), ws(18), ws(21), ws(25), ws(29), ws(34), DUR]

BG = make_bg(); HDR = header(EP); RV = red_vignette()

# ---------- prebuilt elements ----------
def hook_cards():
    L = card(450, 490, RED); R = card(450, 490, GRN)
    t = T('hs-Troponin', 'M', 40, WHT); over(L, t, (225 - t.width / 2, 60 - t.height / 2))
    v = T('40', 'M', 150, RED); over(L, v, (225 - v.width / 2, 225 - v.height / 2))
    u = T('ng/L', 'M', 34, MUTE); over(L, u, (225 - u.width / 2, 330 - u.height / 2))
    b = T('الطبيعي أقل من 14', 'D', 38, RED); over(L, b, (225 - b.width / 2, 420 - b.height / 2))
    t = T('المريض', 'D', 44, WHT); over(R, t, (225 - t.width / 2, 60 - t.height / 2))
    k = ic_kidney(200); over(R, k, (125, 115))
    b = T('غسيل كِلى', 'D', 42, GRN); over(R, b, (225 - b.width / 2, 400 - b.height / 2))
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

def sol_row(icon, txt, col):
    r = rrect(920, 160, 30, fill=(13, 23, 40, 235), outline=col, width=4)
    bar = rrect(12, 108, 6, fill=col + (255,), width=0); over(r, bar, (900 - 30, 26))
    c = circ_bg(icon, 124); over(r, c, (24, 18))
    t = T(txt, 'D', 46, WHT); over(r, t, (850 - t.width, 80 - t.height / 2))
    return r

E = {}
E['hookL'], E['hookR'] = hook_cards()
E['neq'] = neq(150)
E['hookQ'] = shadow(T('جلطة في القلب؟', 'K', 92, YEL), 8, 160)
E['s1'] = sus_card(1, ic_analyzer(260), 'الجهاز')
E['s2'] = sus_card(2, ic_tube(300, cap=(150, 40, 200), fillc=(150, 25, 40), barcode=True), 'العينة اتلخبطت')
E['s3'] = sus_card(3, ic_tube(300, cap=(220, 60, 70), serum=(240, 205, 90)), 'تكسير في العينة')
E['stamp'] = stamp()
E['ctl'] = T('Control OK', 'M', 40, GRN)
E['bc'] = T('الاسم + الباركود مظبوطين', 'D', 40, GRN)
E['ser'] = T('سيرم أصفر وصافي', 'D', 40, GRN)
# history chart
E['folder'] = ic_folder(150)
E['histT'] = T('ملف المريض', 'K', 70, WHT)
E['chart'] = card(940, 640, (60, 80, 110))
E['tag1'] = shadow(T('الأرقام ما بتكدبش…', 'K', 104, YEL), 8, 160)
E['tag2'] = shadow(T('بس ساعات بتتلخبط', 'K', 90, WHT), 8, 160)
E['kid'] = circ_bg(ic_kidney(220), 300, (26, 40, 62))
E['hrt'] = circ_bg(ic_heart(200), 300, (26, 40, 62))
E['pillD'] = rrect(560, 90, 45, fill=(26, 40, 62, 255), outline=YEL, width=3)
E['pillDt'] = T('مرضى الغسيل', 'K', 56, YEL)
E['expl1'] = T('التروبونين عالي شوية… على طول', 'D', 50, WHT)
E['kidT'] = T('مبتخرجوش كويس', 'D', 40, MUTE)
E['hrtT'] = T('بيتعب أكتر', 'D', 40, MUTE)
E['gQ'] = shadow(T('بيتغير ولا ثابت؟', 'K', 92, YEL), 8, 160)
E['solH'] = shadow(T('الحل', 'K', 110, YEL), 8, 160)
E['r1'] = sol_row(ic_clock(90), 'نعيد التروبونين بعد 3 ساعات', GRN)
E['r2'] = sol_row(ic_er(84), 'ألم في الصدر؟ الطوارئ الأول', RED)
E['r3'] = sol_row(ic_doctor(96), 'والدكتور هو اللي يحكم', YEL)
E['resH'] = shadow(T('بعد 3 ساعات', 'K', 92, YEL), 8, 160)
E['resC'] = card(900, 300, GRN)
E['resL'] = T('hs-Troponin (ng/L)', 'M', 38, WHT)
E['v40'] = T('40', 'M', 120, MUTE); E['v41'] = T('41', 'M', 120, GRN)
E['tri'] = tri_left(44); E['chk'] = check(80)
E['stable'] = rrect(300, 100, 50, fill=GRN + (255,), width=0)
_s = T('ثابت', 'K', 64, (12, 30, 20)); _c = check(54, (12, 30, 20)); over(E['stable'], _s, (175 - _s.width / 2, 52 - _s.height / 2)); over(E['stable'], _c, (52, 23))
E['resS'] = T('مش جلطة… والدكتور اطمن', 'D', 46, WHT)
# platform
_th = Image.open(S + '/th/icon-192.png').convert('RGBA').crop((8, 8, 184, 184)).resize((240, 240), Image.LANCZOS)
_m = SS(lambda d, k: d.rounded_rectangle((0, 0, 240 * k - 1, 240 * k - 1), 54 * k, fill=(255, 255, 255, 255)), 240, 240).split()[3]
_th.putalpha(_m); E['thlogo'] = shadow(_th, 14, 170, (0, 8))
E['thName'] = shadow(T('تيك هيلث', 'K', 104, WHT), 8, 160)
E['thLat'] = T('TechHealth', 'M', 42, MINT)
E['thPill'] = rrect(300, 70, 35, fill=TEAL + (60,), outline=TEAL, width=3)
_s = T('منصتنا', 'D', 38, MINT); over(E['thPill'], _s, (150 - _s.width / 2, 35 - _s.height / 2))
def tab_card():
    c = card(940, 470, TEAL)
    h = T('جداول المعمل', 'K', 60, MINT); over(c, h, (470 - h.width / 2, 62 - h.height / 2))
    rows = [('hs-Troponin', '< 14 ng/L'), ('Creatinine', '0.6–1.2 mg/dL'), ('Glucose (F)', '70–99 mg/dL')]
    return c, rows
E['tab'], ROWS = tab_card()
E['url'] = rrect(820, 104, 52, fill=(20, 60, 56, 255), outline=MINT, width=3)
_s = T('techhealth-eg.web.app', 'M', 48, WHT); over(E['url'], _s, (410 - _s.width / 2, 52 - _s.height / 2))
E['bio'] = shadow(T('اللينك في البايو ⬆', 'K', 70, YEL), 8, 160)
E['bio'] = shadow(T('اللينك في البايو', 'K', 72, YEL), 8, 160)
# outro
_lg = channel_logo(520); E['oLogo'] = shadow(_lg, 18, 190, (0, 10))
E['oT'] = shadow(T('انتظرنا في فيديو جديد', 'K', 96, YEL), 8, 160)
E['oH'] = T('@yalla_nhallelha', 'M', 40, MUTE)

def scene_alpha(t, i):
    a, b = SC[i], SC[i + 1]
    return clamp((b - t) / 0.25) if i < len(SC) - 2 else 1.0

def chart(fr, t, a, t0):
    over(fr, fade(E['chart'], a), (70, 600))
    x0, x1, y0, y1 = 190, 900, 1120, 720  # value axis 0..50
    def Y(v): return y0 + (y1 - y0) * v / 50
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line((x0, y0, x1 + 40, y0), fill=(80, 96, 122, int(255 * a)), width=3)
    # ref line 14
    yy = Y(14)
    for xx in range(x0, x1 + 40, 28): d.line((xx, yy, xx + 14, yy), fill=GRN + (int(220 * a),), width=4)
    over(lay, fade(T('الطبيعي أقل من 14', 'D', 34, GRN), a), (x1 - 250, yy + 10))
    pts = [(x0 + 60, 41, 'من 6 شهور', ws(11, 1)), (x0 + 330, 38, 'من 3 شهور', ws(10, 2)), (x0 + 600, 40, 'النهارده', t0 + 0.4)]
    shown = [(x, v, l, ta) for x, v, l, ta in pts if t >= ta]
    if len(shown) > 1:
        ss = sorted(shown)
        d.line([(x, Y(v)) for x, v, _, _ in ss], fill=YEL + (int(255 * a),), width=6)
    for x, v, l, ta in shown:
        p = ease_out_back(clamp((t - ta) / 0.4))
        r = 18 * p
        d.ellipse((x - r, Y(v) - r, x + r, Y(v) + r), fill=(RED if l == 'النهارده' else YEL) + (int(255 * a),))
        vt = T(str(v), 'M', 60, WHT); over(lay, fade(vt, a * clamp((t - ta) / 0.3)), (x - vt.width / 2, Y(v) - 95))
        lt = T(l, 'D', 36, MUTE); over(lay, fade(lt, a * clamp((t - ta) / 0.3)), (x - lt.width / 2, y0 + 20))
    fr.alpha_composite(lay)

def graph(fr, t, a):
    over(fr, fade(E['chart'], a), (70, 600))
    x0, x1, y0, y1 = 170, 930, 1140, 700
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line((x0, y0, x1, y0), fill=(80, 96, 122, int(255 * a)), width=3)
    d.line((x0, y0, x0, y1), fill=(80, 96, 122, int(255 * a)), width=3)
    for i, h in enumerate(['0', '3', '6']):
        xx = x0 + 40 + i * 340
        tt = T(h, 'M', 36, MUTE); over(lay, fade(tt, a), (xx - tt.width / 2, y0 + 12))
    tt = T('ساعات', 'D', 32, MUTE); over(lay, fade(tt, a), (x1 - tt.width, y0 + 56))
    def line(fn, col, ta, lbl, ly, lx=None):
        p = clamp((t - ta) / 1.6)
        if p <= 0: return
        n = 60; pts = []
        for i in range(int(n * ease_io(p)) + 1):
            u = i / n; pts.append((x0 + 40 + u * 680, fn(u)))
        if len(pts) > 1: d.line(pts, fill=col + (int(255 * a),), width=9, joint='curve')
        if p > 0.6:
            lt = T(lbl, 'D', 40, col); over(lay, fade(lt, a * clamp((p - .6) / .3)), (x1 - lt.width - 10 if lx is None else lx, ly))
    line(lambda u: y0 - 260, GRN, ws(19, 1), 'غسيل: ثابت', y0 - 330)
    line(lambda u: y0 - 230 - 190 * (1 - math.exp(-3.5 * u)) * min(1, u * 2.2) - 40 * u, RED, ws(20, 0), 'جلطة: بيطلع بسرعة', y1 - 20, x0 + 30)
    fr.alpha_composite(lay)

def frame(t):
    fr = BG.copy()
    i = max(j for j in range(len(SC) - 1) if t >= SC[j] - 1e-6) if t >= SC[0] else 0
    i = min(i, len(SC) - 2)
    a = scene_alpha(t, i); t0 = SC[i]
    if i == 0:
        va = 0.6 + 0.4 * math.sin(t * 5)
        fr.alpha_composite(fade(RV, clamp(va) * a))
        pop(fr, E['hookL'], 290, 700, t, t0 + 0.05, a=a)
        pop(fr, E['hookR'], 790, 700, t, ws(2), a=a)
        pop(fr, E['neq'], 540, 700, t, ws(2, 4), a=a)
        pop(fr, E['hookQ'], 540, 1090, t, ws(1, 5), a=a)
    elif i in (1, 2, 3):
        c, tab = E['s%d' % i]
        pop(fr, c, 540, 760, t, t0, a=a)
        pop(fr, tab, 540, 400, t, t0 + 0.1, a=a)
        if t >= t0: dots(fr, i, 540, 1060) if a > 0.5 else None
        ev = {1: (E['ctl'], ws(4, 0)), 2: (E['bc'], ws(6, 0)), 3: (E['ser'], ws(8, 0))}[i]
        pop(fr, ev[0], 540, 1210, t, ev[1], a=a, kind='up')
        bt = ws({1: 4, 2: 6, 3: 8}[i], -1)
        pop(fr, E['stamp'], 760, 520, t, bt, dur=0.3, a=a)
    elif i == 4:
        pop(fr, E['folder'], 760, 460, t, t0, a=a)
        pop(fr, E['histT'], 430, 470, t, t0 + 0.1, a=a)
        if t >= t0 + 0.2:
            chart(fr, t, a * clamp((t - t0 - 0.2) / 0.3), t0)
    elif i == 5:
        pop(fr, E['tag1'], 540, 820, t, t0, a=a)
        pop(fr, E['tag2'], 540, 1000, t, ws(13), a=a)
    elif i == 6:
        pop(fr, E['pillD'], 540, 450, t, t0, a=a); pop(fr, E['pillDt'], 540, 450, t, t0 + 0.05, a=a)
        pop(fr, E['kid'], 760, 790, t, t0 + 0.3, a=a)
        pop(fr, E['hrt'], 320, 790, t, ws(17), a=a)
        pop(fr, E['expl1'], 540, 1080, t, ws(15), a=a, kind='up')
        pop(fr, E['kidT'], 760, 980, t, ws(16, 1), a=a, kind='up')
        pop(fr, E['hrtT'], 320, 980, t, ws(17, 2), a=a, kind='up')
    elif i == 7:
        pop(fr, E['gQ'], 540, 450, t, ws(19), a=a)
        if t >= t0: graph(fr, t, a * clamp((t - t0) / 0.3))
    elif i == 8:
        pop(fr, E['solH'], 540, 400, t, t0, a=a)
        pop(fr, E['r1'], 540, 640, t, ws(21, 1), a=a, kind='up')
        pop(fr, E['r2'], 540, 840, t, ws(22), a=a, kind='up')
        pop(fr, E['r3'], 540, 1040, t, ws(24), a=a, kind='up')
    elif i == 9:
        pop(fr, E['resH'], 540, 450, t, t0, a=a)
        pop(fr, E['resC'], 540, 760, t, t0 + 0.1, a=a)
        if t >= t0 + 0.3:
            aa = a * clamp((t - t0 - 0.3) / 0.3)
            over(fr, fade(E['resL'], aa), (540 - E['resL'].width / 2, 650 - E['resL'].height / 2))
            over(fr, fade(E['v40'], aa), (760 - E['v40'].width / 2, 790 - E['v40'].height / 2))
            over(fr, fade(E['tri'], aa), (540 - 22, 790 - 22))
        pop(fr, E['v41'], 330, 790, t, ws(26), a=a)
        pop(fr, E['stable'], 540, 1010, t, ws(27), a=a)
        pop(fr, E['resS'], 540, 1150, t, ws(28), a=a, kind='up')
    elif i == 10:
        pop(fr, E['thlogo'], 540, 400, t, t0, a=a)
        pop(fr, E['thName'], 540, 590, t, ws(31, 2), a=a)
        pop(fr, E['thLat'], 540, 672, t, ws(31, 2) + 0.15, a=a)
        tt = ws(29, 2)
        if t >= tt:
            pop(fr, E['tab'], 540, 960, t, tt, a=a)
            for j, (n, v) in enumerate(ROWS):
                ta = tt + 0.3 + j * 0.35
                if t >= ta:
                    aa = a * clamp((t - ta) / 0.3); y = 880 + j * 92
                    lay = rrect(860, 76, 16, fill=(22, 40, 58, 255), width=0)
                    nt = T(n, 'M', 38, WHT); vt = T(v, 'M', 38, MINT if j else YEL)
                    over(lay, nt, (24, 38 - nt.height / 2)); over(lay, vt, (836 - vt.width, 38 - vt.height / 2))
                    over(fr, fade(lay, aa), (110, y - 38 + 30 * (1 - ease_out(clamp((t - ta) / 0.3)))))
        if t >= ws(31, 2): pass
        tu = ws(31, 0)
        if t >= tu:
            tb = ws(33, 0); pul = 1 + 0.06 * math.sin(clamp((t - tb) / 0.5) * math.pi) if t >= tb else 1
            u = E['url'] if pul == 1 else E['url'].resize((int(820 * pul), int(104 * pul)), Image.BILINEAR)
            pop(fr, u, 540, 1275, t, tu, a=a, kind='up')
    elif i == 11:
        pop(fr, E['oLogo'], 540, 720, t, t0, dur=0.5, a=a)
        pop(fr, E['oT'], 540, 1060, t, ws(35), a=a)
        pop(fr, E['oH'], 540, 1160, t, ws(35) + 0.2, a=a)
    fr.alpha_composite(HDR, (0, 0))
    caps.draw(fr, t)
    return fr.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for tt in map(float, sys.argv[2:]):
            frame(tt).save(S + f'/m2/st_{tt}.png')
    elif sys.argv[1] == 'render':
        part, nparts = int(sys.argv[2]), int(sys.argv[3])
        N = int(DUR * FPS); a = N * part // nparts; b = N * (part + 1) // nparts
        out = S + f'/m2/part{part}.mkv'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for n in range(a, b):
            p.stdin.write(frame(n / FPS).tobytes())
            if n % 150 == 0: print(part, n, flush=True)
        p.stdin.close(); p.wait(); print('done', part)
    elif sys.argv[1] == 'info':
        print('DUR', DUR, 'SC', [round(x, 2) for x in SC])
        json.dump({'SC': SC, 'DUR': DUR, 'bt': [ws(4, -1), ws(6, -1), ws(8, -1)], 'res': [ws(26), ws(27)]}, open(S + '/m2/tl29.json', 'w'))
