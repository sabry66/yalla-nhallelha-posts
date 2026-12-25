from ic3 import *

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



segs = load_segs(S + '/m2/tr64.json', 27)
TX = ['حامل فصيلتها O سالب،', 'وتحليل الكومبس الغير مباشر طالع موجب.', 'يعني جسمها عامل أجسام ضد دم الجنين؟', 'المتهمين:',
      'الكاشف مظبوط،', 'والاسم صح،', 'وعمرها ما اتنقلها دم.', 'كله براءة.', 'لحد ما سألتها…', 'أخدت حقنة Anti-D في الأسبوع 28،',
      'من 10 أيام.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'حقنة الـ Anti-D نفسها أجسام مضادة جاهزة،',
      'بتاخدها الأم عشان تحمي الحمل ده واللي بعده.', 'والتحليل بيلقطها في الدم كام أسبوع،', 'فيطلع موجب.',
      'وده مش معناه إن جسمها اتحسس.', 'الحل:', 'كومبس موجب في حامل سالب؟', 'نسأل على الحقنة وميعادها،', 'ونقيس الكمية،',
      'والدكتور يتابع.', 'الكمية قليلة زي المتوقع…', 'والحمل كمل طبيعي.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(64, segs, TX, auto_gi(TX)); ws = E.ws

L = iconcard('الحامل', ic_preg(200), 'فصيلتها O سالب', BLUE)
R = iconcard('الكومبس', ic_tube(200), 'موجب', RED)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('اتحسست ولا لأ؟'), ws(0, 1), ws(1), ws(2)))
E.SC.append(ws(3)); E.SCN.append(scene(sus3([(ic_tube(110), 'الكاشف مظبوط', ws(4), ws(4, 1) + 0.3),
                                            (ic_folder(100), 'الاسم صح', ws(5), ws(5, 1) + 0.3),
                                            (ic_drop(100, RED), 'ما اتنقلهاش دم', ws(6), ws(6, 3) + 0.3)], ws(3), ws(7, 1))))
E.SC.append(ws(8)); E.SCN.append(scene([(headline('سألتها…', 96, MUTE), 540, 400, ws(8)),
                                        (shadow(ic_syr(320, bubble=False, blood=(120, 160, 230)), 14, 170), 540, 700, ws(9)),
                                        (chip('حقنة Anti-D في الأسبوع 28', YEL, 50), 540, 960, ws(9, 2), None, 'up'),
                                        (chip('من 10 أيام بس', RED, 50), 540, 1070, ws(10), None, 'up')]))
E.SC.append(ws(11)); E.SCN.append(E.sc_tag(ws(12)))
E.SC.append(ws(13)); E.SCN.append(scene([(headline('حقنة Anti-D', 100), 540, 380, ws(13)),
                                         (chip('أجسام مضادة جاهزة', YEL, 50), 540, 510, ws(13, 3), None, 'up'),
                                         (chip('بتحمي الحمل ده واللي بعده', GRN, 48), 540, 620, ws(14, 4), None, 'up'),
                                         (shadow(ic_tube(230), 12, 150), 540, 830, ws(15)),
                                         (chip('التحليل بيلقطها كام أسبوع', YEL, 48), 540, 1030, ws(15, 1), None, 'up'),
                                         (chip('موجب… بس مش تحسس', RED, 48), 540, 1135, ws(17), None, 'up')]))
rows = [(sol_row(ic_tube(110), 'كومبس موجب في حامل سالب؟', YEL), ws(19)),
        (sol_row(ic_syr(110, bubble=False, blood=(120, 160, 230)), 'نسأل على الحقنة وميعادها', BLUE), ws(20)),
        (sol_row(ic_analyzer(100), 'نقيس الكمية والدكتور يتابع', GRN), ws(21))]
E.SC.append(ws(18)); E.SCN.append(E.sc_rows('الحل', rows, 640, 200))
E.SC.append(ws(23)); E.SCN.append(res_scene('النتيجة…', 'الأجسام المضادة', 'تحسس', 'حقنة', ws(23), ws(23, 2), ws(24, 1),
                                            okTxt='الحمل كمل طبيعي'))
E.SC.append(ws(25)); E.SCN.append(E.sc_outro(ws(26)))

if __name__ == '__main__':
    E.main({'bt': [ws(4, 1) + 0.3, ws(5, 1) + 0.3, ws(6, 3) + 0.3], 'res': [ws(1), ws(9, 2), ws(23, 2), ws(24, 1)], 'sol': ws(18),
            'tick': [ws(3), ws(8)], 'clue': ws(8), 'tag': ws(11)})
