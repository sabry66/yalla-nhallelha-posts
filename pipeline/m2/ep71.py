from ic3 import *
from hz import ic_bone

segs = load_segs(S + '/m2/tr71.json', 29)
TX = ['ست عندها أنيميا،', 'والكرات الحمرا صغيرة وباهتة.', 'والفيريتين… 250.', 'يعني مخزون الحديد مليان!', 'طب الأنيميا جاية منين؟',
      'المتهمين:', 'الجهاز مظبوط،', 'والاسم صح،', 'ومفيش أنيميا البحر المتوسط.', 'كله براءة.', 'لحد ما بصيت في الملف…',
      'عندها روماتويد،', 'والمفاصل وارمة اليومين دول.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'الفيريتين مش مخزن حديد بس.',
      'ده كمان بروتين بيعلى مع أي التهاب،', 'زي الـ CRP بالظبط.', 'فلو في التهاب،', 'الفيريتين ممكن يطلع طبيعي أو عالي،',
      'والحديد ناقص فعلاً.', 'الحل:', 'نقيس الـ CRP ونسبة تشبع الترانسفيرين.', 'لو التشبع واطي،', 'يبقى الحديد ناقص.',
      'التشبع طلع 8%…', 'واتعالجت بالحديد.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(71, segs, TX, auto_gi(TX)); ws = E.ws

L = iconcard('الكرات الحمرا', ic_rbc(200), 'صغيرة وباهتة', RED)
R = valcard('Ferritin', '250', 'ng/mL', GRN, 'مخزون مليان؟', vsz=96)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('مين بيكدب؟'), ws(1), ws(2), ws(4)))
E.SC.append(ws(5)); E.SCN.append(scene(sus3([(ic_analyzer(100), 'الجهاز مظبوط', ws(6), ws(6, 1) + 0.3),
                                            (ic_folder(100), 'الاسم صح', ws(7), ws(7, 1) + 0.3),
                                            (ic_rbc(100), 'مش أنيميا البحر المتوسط', ws(8), ws(8, 3) + 0.3)], ws(5), ws(9, 1))))
E.SC.append(ws(10)); E.SCN.append(scene([(headline('الملف…', 96, MUTE), 540, 400, ws(10)),
                                         (shadow(ic_bone(300), 14, 170), 540, 690, ws(11)),
                                         (chip('روماتويد', RED, 60), 540, 950, ws(11, 1), None, 'up'),
                                         (chip('والمفاصل وارمة دلوقتي', YEL, 50), 540, 1070, ws(12), None, 'up')]))
E.SC.append(ws(13)); E.SCN.append(E.sc_tag(ws(14)))
E.SC.append(ws(15)); E.SCN.append(scene([(headline('الفيريتين', 104), 540, 380, ws(15)),
                                         (chip('مش مخزن حديد بس', YEL, 50), 540, 510, ws(15, 2), None, 'up'),
                                         (chip('بيعلى مع أي التهاب… زي الـ CRP', RED, 46), 540, 620, ws(16, 3), None, 'up'),
                                         (shadow(ic_rbc(220), 12, 150), 540, 830, ws(18)),
                                         (chip('الفيريتين طبيعي أو عالي', GRN, 48), 540, 1030, ws(19), None, 'up'),
                                         (chip('والحديد ناقص فعلاً', RED, 52), 540, 1140, ws(20), None, 'up')]))
rows = [(sol_row(ic_tube(110), 'نقيس الـ CRP', YEL), ws(22, 1)),
        (sol_row(ic_tube(110, cap=RED), 'ونسبة تشبع الترانسفيرين', BLUE), ws(22, 3)),
        (sol_row(ic_rbc(100), 'التشبع واطي؟ الحديد ناقص', GRN), ws(23))]
E.SC.append(ws(21)); E.SCN.append(E.sc_rows('الحل', rows, 640, 200))
E.SC.append(ws(25)); E.SCN.append(res_scene('تشبع الترانسفيرين…', 'TSAT', '؟', '8%', ws(25), ws(25, 2), ws(26),
                                            okTxt='اتعالجت بالحديد', okCol=YEL, newCol=RED))
E.SC.append(ws(27)); E.SCN.append(E.sc_outro(ws(28)))

if __name__ == '__main__':
    E.main({'bt': [ws(6, 1) + 0.3, ws(7, 1) + 0.3, ws(8, 3) + 0.3], 'res': [ws(2), ws(11, 1), ws(25, 2), ws(26)], 'sol': ws(21),
            'tick': [ws(5), ws(10)], 'clue': ws(10), 'tag': ws(13)})
