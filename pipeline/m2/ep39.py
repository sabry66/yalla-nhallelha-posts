from gen import *

segs = load_segs(S + '/m2/tr39.json')
TX = ['الهيماتوكريت 31،', 'والهيموجلوبين 13…', 'والرقمين مش راكبين على بعض.', 'والراجل مفيش عنده أي أعراض أنيميا.', 'المتهمين:', 'الجهاز مظبوط،',
      'ومفيش نزيف، والبلازما صافية.', 'كله براءة.', 'لحد ما مسكت الأنبوبة البنفسجي…', 'فيها نص ملي دم بس.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.',
      'الأنبوبة البنفسجي فيها', 'EDTA محسوب لكمية دم معينة.', 'ولما الدم يبقى قليل،', 'المادة تبقى زيادة.', 'الـ EDTA الزيادة بيسحب مية من جوه',
      'الكرات الحمرا ويصغّرها.', 'والكرات الصغيرة بتطلّع', 'هيماتوكريت أقل من الحقيقة،', 'لكن الهيموجلوبين مبيتأثرش.', 'الحل:',
      'الأنبوبة تتملا لحد الخط،', 'ونقلبها بهدوء 8 مرات.', 'سحبنا تاني صح…', 'الهيماتوكريت 39.', 'راكب مع الهيموجلوبين.', 'اللغز اتحل.',
      'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(39, segs, TX, auto_gi(TX), extra_tail=4.6); ws = E.ws

L = valcard('HCT', '31', '%', RED, 'واطي')
R = valcard('Hb', '13', 'g/dL', GRN, 'طبيعي')
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('مش راكبين!'), 0.05, ws(1), ws(2)))
E.SC.append(ws(3)); E.SCN.append(scene([(shadow(ic_face(300), 14, 160), 540, 720, ws(3)),
                                        (chip('مفيش أي أعراض أنيميا', GRN, 48), 540, 1000, ws(3, 3), None, 'up')]))
E.SC.append(ws(4)); E.SCN.append(scene(sus3([(ic_analyzer(100), 'الجهاز', ws(5), ws(5, 1)), (ic_drop(100, RED), 'نزيف', ws(6), ws(6, 1)),
                                             (ic_tube(110, serum=(246, 220, 140)), 'البلازما', ws(6, 2), ws(6, 3))], ws(4), ws(7, 1))))
tl = shadow(tube_level(560, PUR, 0.25), 14, 170)
E.SC.append(ws(8)); E.SCN.append(scene([(headline('الأنبوبة البنفسجي…', 92, MUTE), 540, 420, ws(8)),
                                        (tl, 540, 780, ws(8, 3)), (chip('نص ملي دم بس!', RED, 54), 540, 1110, ws(9, 1), None, 'up')]))
E.SC.append(ws(10)); E.SCN.append(E.sc_tag(ws(11)))
E.SC.append(ws(12)); E.SCN.append(scene([(chip('EDTA', PUR, 64), 540, 420, ws(13)),
                                         (tube_level(420, PUR, 1.0), 760, 760, ws(12)), (chip('محسوب لكمية دم معينة', GRN, 40), 760, 1010, ws(13, 1), None, 'up'),
                                         (tube_level(420, PUR, 0.25), 320, 760, ws(14)), (chip('دم قليل = EDTA زيادة', RED, 40), 320, 1010, ws(15), None, 'up')]))
E.SC.append(ws(16)); E.SCN.append(scene([(chip('EDTA زيادة', RED, 56), 540, 420, ws(16)),
                                         (ic_rbc(300), 760, 700, ws(16, 2)), (arrow_l(160), 540, 700, ws(17)), (ic_rbc(170), 320, 700, ws(17, 1)),
                                         (chip('بيسحب مية ويصغّرها', YEL, 44), 540, 920, ws(16, 3), None, 'up'),
                                         (chip('الهيماتوكريت أقل من الحقيقة', RED, 44), 540, 1040, ws(19), None, 'up'),
                                         (chip('الهيموجلوبين مبيتأثرش', GRN, 44), 540, 1150, ws(20), None, 'up')]))
rows = [(sol_row(tube_level(120, PUR, 1.0), 'الأنبوبة تتملا لحد الخط', GRN), ws(22)),
        (sol_row(T('8', 'M', 80, YEL), 'نقلبها بهدوء 8 مرات', YEL), ws(23))]
E.SC.append(ws(21)); E.SCN.append(E.sc_rows('الحل', rows, 680, 220))
E.SC.append(ws(24)); E.SCN.append(res_scene('سحبنا تاني صح…', 'HCT (%)', '31', '39', ws(24), ws(25, 1), ws(26), okTxt='راكب مع الهيموجلوبين',
                                            notes=[(T('Hb 13 x 3 = 39', 'M', 48, MINT), ws(26) + 0.4)]))
E.SC.append(ws(27)); E.SCN.append(E.sc_outro(ws(28)))
platform_end(E, TUBE_ROWS, 'ألوان الأنابيب وترتيب السحب', segs[-1]['e'] + 0.7)

if __name__ == '__main__':
    E.main({'bt': [ws(5, 1), ws(6, 1), ws(6, 3)], 'res': [ws(9, 1), ws(25, 1), ws(26), segs[-1]['e'] + 0.8], 'sol': ws(21), 'tick': [ws(4), ws(8)],
            'clue': ws(8), 'tag': ws(10)})
