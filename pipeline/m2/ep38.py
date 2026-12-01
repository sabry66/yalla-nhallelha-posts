from gen import *

segs = load_segs(S + '/m2/tr38.json')
TX = ['مولود عمره يوم، والكرات البيضا 38 ألف.', 'والدكتور خايف يكون فيه عدوى في الدم.', 'المتهمين:', 'الجهاز مظبوط، والعينة مفيهاش جلطات،',
      'ومفيش سخونية، والـ CRP طبيعي.', 'كله براءة.', 'لحد ما عملنا شريحة…', 'كرات حمرا لسه فيها نواة،', 'وكتير.', 'الأرقام ما بتكدبش…',
      'بس ساعات بتتلخبط.', 'في أول أيام المولود،', 'بيبقى في دمه كرات حمرا صغيرة لسه فيها نواة،', 'اسمها NRBCs.', 'أجهزة كتير بتشوف النواة دي',
      'وتعدّ الكرة على إنها كرة بيضا،', 'فالرقم يعلى بالغلط.', 'الحل:', 'أي رقم غريب في مولود،', 'نبص على الشريحة ونصحح العدد.',
      'بعد التصحيح…', '21 ألف.', 'طبيعي لمولود عمره يوم.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(38, segs, TX, auto_gi(TX)); ws = E.ws
NUC = (90, 50, 140)

L = valcard('WBC', '38', 'ألف', RED, 'عالية جدًا')
R = iconcard('مولود', ic_baby(230), 'عمره يوم', GRN)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('عدوى في الدم؟'), ws(0, 3), 0.05, ws(1)))
E.SC.append(ws(2)); E.SCN.append(scene(sus3([(ic_analyzer(100), 'الجهاز', ws(3), ws(3, 1)), (clot(110), 'جلطات في العينة', ws(3, 2), ws(3, 4) + 0.3),
                                             (ic_thermo(110), 'سخونية و CRP', ws(4, 1), ws(4, 3))], ws(2), ws(5, 1))))
E.SC.append(ws(6)); E.SCN.append(scene([(headline('عملنا شريحة…', 96, MUTE), 540, 420, ws(6)),
                                        (shadow(ic_slide(520, 8), 14, 170), 540, 780, ws(6, 3)),
                                        (chip('كرات حمرا فيها نواة', PUR, 50), 540, 1100, ws(7), None, 'up'),
                                        (chip('وكتير!', RED, 50), 540, 1205, ws(8), None, 'up')]))
E.SC.append(ws(9)); E.SCN.append(E.sc_tag(ws(10)))
nr = shadow(ic_rbc(300, nucleus=NUC), 12, 150)
E.SC.append(ws(11)); E.SCN.append(scene([(headline('أول أيام المولود', 96), 540, 420, ws(11)),
                                         (nr, 540, 760, ws(12, 3)), (chip('كرة حمرا لسه فيها نواة', PUR, 46), 540, 1010, ws(12, 6), None, 'up'),
                                         (chip('NRBCs', YEL, 60), 540, 1120, ws(13, 1), None, 'up')]))
E.SC.append(ws(14)); E.SCN.append(scene([(ic_rbc(220, nucleus=NUC), 790, 640, ws(14)), (arrow_l(200), 540, 640, ws(14, 2)),
                                         (shadow(ic_analyzer(240), 10, 140), 290, 640, ws(14, 1)),
                                         (chip('الجهاز شاف النواة…', YEL, 44), 540, 860, ws(14, 3), None, 'up'),
                                         (ic_wbc(200), 540, 1040, ws(15, 3)), (chip('وعدّها كرة بيضا', RED, 46), 540, 1210, ws(15, 3), None, 'up')]))
rows = [(sol_row(ic_slide(110), 'بص على الشريحة', YEL), ws(18)),
        (sol_row(check(70), 'ونصحح العدد', GRN), ws(19, 3))]
E.SC.append(ws(17)); E.SCN.append(E.sc_rows('الحل', rows, 680, 220))
E.SC.append(ws(20)); E.SCN.append(res_scene('بعد التصحيح…', 'كرات بيضا (ألف)', '38', '21', ws(20), ws(21), ws(22),
                                            notes=[(chip('طبيعي لمولود عمره يوم', MINT, 42), ws(22, 1))]))
E.SC.append(ws(23)); E.SCN.append(E.sc_outro(ws(24)))

if __name__ == '__main__':
    E.main({'bt': [ws(3, 1), ws(3, 4) + 0.3, ws(4, 3)], 'res': [ws(7), ws(8), ws(21), ws(22)], 'sol': ws(17), 'tick': [ws(2), ws(6)],
            'clue': ws(6), 'tag': ws(9)})
