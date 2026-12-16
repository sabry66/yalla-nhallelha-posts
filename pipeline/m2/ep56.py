from ic3 import *

segs = load_segs(S + '/m2/tr56.json', 28)
TX = ['سكر في البول 4 زائد…', 'والسكر في الدم 110.', 'والدكتور الجديد اللي شافه أول مرة', 'قلق على الكلى.', 'المتهمين:', 'الشريط صالح،',
      'والكرياتينين طبيعي،', 'والاسم مظبوط.', 'كله براءة.', 'لحد ما بصيت على الأدوية…', 'دوا سكر جديد بدأه من شهر،', 'اسمه Dapagliflozin.',
      'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'الكلى عادةً بترجّع السكر للدم.', 'والدوا ده بيقفل الباب ده بالقصد،',
      'فالسكر الزيادة يخرج في البول.', 'يعني السكر في البول هنا', 'علامة إن الدوا شغال.', 'الحل:', 'أي سكر في البول،',
      'نسأل على أدوية السكر الجديدة.', 'والمتابعة بتكون بتحليل الدم،', 'مش البول.', 'الدكتور طمّنه…', 'وكمل على الدوا.',
      'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(56, segs, TX, auto_gi(TX)); ws = E.ws

L = valcard('سكر في البول', '++++', '', RED, 'عالي')
R = valcard('سكر الدم', '110', 'mg/dL', GRN, 'مقبول')
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('الكلى؟!'), 0.05, ws(1), ws(3)))
E.SC.append(ws(4)); E.SCN.append(scene(sus3([(ic_strip(110), 'الشريط صالح', ws(5), ws(5, 1) + 0.3),
                                            (ic_kidney(100), 'الكرياتينين طبيعي', ws(6), ws(6, 1) + 0.3),
                                            (ic_folder(100), 'الاسم مظبوط', ws(7), ws(7, 1) + 0.3)], ws(4), ws(8, 1))))
E.SC.append(ws(9)); E.SCN.append(scene([(headline('بصيت على الأدوية…', 88, MUTE), 540, 420, ws(9)),
                                        (shadow(ic_pills(340), 14, 170), 540, 740, ws(10)),
                                        (chip('دوا سكر جديد من شهر', YEL, 50), 540, 1010, ws(10), None, 'up'),
                                        (chip('Dapagliflozin', RED, 54), 540, 1120, ws(11, 1), None, 'up')]))
E.SC.append(ws(12)); E.SCN.append(E.sc_tag(ws(13)))
E.SC.append(ws(14)); E.SCN.append(scene([(headline('الكلى', 100), 540, 400, ws(14)),
                                         (shadow(ic_kidney(300), 14, 160), 540, 690, ws(14)),
                                         (chip('بترجّع السكر للدم', GRN, 48), 540, 940, ws(14, 2), None, 'up'),
                                         (chip('الدوا بيقفل الباب بالقصد', RED, 46), 540, 1050, ws(15, 2), None, 'up'),
                                         (chip('فالسكر يخرج في البول', YEL, 46), 540, 1160, ws(16), None, 'up')]))
E.SC.append(ws(17)); E.SCN.append(scene([(headline('يعني…', 100), 540, 420, ws(17)),
                                         (shadow(ic_pills(320), 14, 160), 540, 700, ws(17)),
                                         (ok_pill('الدوا شغال'), 540, 950, ws(18, 2)),
                                         (chip('السكر في البول هنا علامة كويسة', MINT, 46), 540, 1070, ws(18), None, 'up')]))
rows = [(sol_row(ic_pills(110), 'سكر في البول؟ اسأل على الدوا', YEL), ws(21)),
        (sol_row(ic_drop(100, RED), 'المتابعة بتحليل الدم', BLUE), ws(22))]
E.SC.append(ws(19)); E.SCN.append(E.sc_rows('الحل', rows, 680, 210))
E.SC.append(ws(24)); E.SCN.append(scene([(headline('الدكتور طمّنه…', 100), 540, 420, ws(24)),
                                         (shadow(ic_face(300, GRN), 14, 160), 540, 700, ws(24)),
                                         (ok_pill('وكمل على الدوا'), 540, 960, ws(25))]))
E.SC.append(ws(26)); E.SCN.append(E.sc_outro(ws(27)))

if __name__ == '__main__':
    E.main({'bt': [ws(5, 1) + 0.3, ws(6, 1) + 0.3, ws(7, 1) + 0.3], 'res': [ws(1), ws(11, 1), ws(18, 2), ws(25)], 'sol': ws(19),
            'tick': [ws(4), ws(9)], 'clue': ws(9), 'tag': ws(12)})
