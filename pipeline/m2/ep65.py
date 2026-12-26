from ic3 import *

segs = load_segs(S + '/m2/tr65.json', 34)
TX = ['تحليل فيروس الكبد A', 'طلع موجب…', 'وصاحبه اتخض:', 'عندي التهاب كبدي؟', 'وده تحليل عمله ضمن تحاليل السفر لشغل بره.',
      'المتهمين:', 'الجهاز مظبوط،', 'والاسم صح،', 'والكبد سليم ومفيش صفار.', 'كله براءة.', 'لحد ما بصيت تاني على الورقة…',
      'مكتوب IgG،', 'مش IgM.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'الـ IgM بيظهر في العدوى الجديدة،', 'وبيختفي بعد شهور.',
      'أما الـ IgG', 'فبيفضل طول العمر', 'بعد عدوى قديمة أو تطعيم.', 'وفي مصر', 'أغلب الناس اتعرضوا للفيروس ده', 'وهم صغيرين.',
      'فالـ IgG الموجب', 'معناه مناعة،', 'مش مرض.', 'الحل:', 'نقرا نوع الجسم المضاد قبل النتيجة.', 'IgM يعني عدوى دلوقتي،',
      'وIgG يعني مناعة.', 'هو محمي من الفيروس ده…', 'واطمن وسافر.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(65, segs, TX, auto_gi(TX), extra_tail=4.6); ws = E.ws

L = iconcard('Anti-HAV', ic_tube(200), 'موجب', RED)
R = iconcard('الكبد', ic_liver(200), 'التهاب كبدي؟', YEL)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('مين بيكدب؟'), ws(1), ws(3), ws(4)))
E.SC.append(ws(5)); E.SCN.append(scene(sus3([(ic_analyzer(100), 'الجهاز مظبوط', ws(6), ws(6, 1) + 0.3),
                                            (ic_folder(100), 'الاسم صح', ws(7), ws(7, 1) + 0.3),
                                            (ic_liver(110), 'الكبد سليم', ws(8), ws(8, 3) + 0.3)], ws(5), ws(9, 1))))
E.SC.append(ws(10)); E.SCN.append(scene([(headline('الورقة…', 96, MUTE), 540, 400, ws(10)),
                                         (shadow(ic_tube(280), 14, 170), 540, 680, ws(10, 3)),
                                         (chip('مكتوب: IgG', GRN, 72), 540, 940, ws(11), None, 'up'),
                                         (chip('مش IgM', RED, 72), 540, 1080, ws(12), None, 'up')]))
E.SC.append(ws(13)); E.SCN.append(E.sc_tag(ws(14)))
E.SC.append(ws(15)); E.SCN.append(scene([(headline('نوع الجسم المضاد', 92), 540, 380, ws(15)),
                                         (chip('IgM: عدوى جديدة', RED, 50), 540, 510, ws(15, 1), None, 'up'),
                                         (chip('وبيختفي بعد شهور', MUTE, 46), 540, 615, ws(16), None, 'up'),
                                         (chip('IgG: طول العمر', GRN, 50), 540, 740, ws(18), None, 'up'),
                                         (chip('بعد عدوى قديمة أو تطعيم', MUTE, 46), 540, 845, ws(19), None, 'up'),
                                         (chip('في مصر: أغلب الناس اتعرضوا وهم صغيرين', YEL, 44), 540, 980, ws(21), None, 'up'),
                                         (chip('يعني مناعة… مش مرض', GRN, 52), 540, 1100, ws(24), None, 'up')]))
rows = [(sol_row(ic_tube(110), 'اقرا نوع الجسم المضاد', YEL), ws(27)),
        (sol_row(ic_tube(110, cap=RED), 'IgM يعني عدوى دلوقتي', RED), ws(28)),
        (sol_row(ic_tube(110, cap=GRN), 'IgG يعني مناعة', GRN), ws(29))]
E.SC.append(ws(26)); E.SCN.append(E.sc_rows('الحل', rows, 640, 200))
E.SC.append(ws(30)); E.SCN.append(res_scene('النتيجة…', 'Anti-HAV IgG', 'مرض', 'مناعة', ws(30), ws(30, 1), ws(31),
                                            okTxt='اطمن وسافر'))
E.SC.append(ws(32)); E.SCN.append(E.sc_outro(ws(33)))
platform_end(E, ['أنواع الأجسام المضادة', 'تحاليل فيروسات الكبد', 'تحاليل السفر والشغل'], 'تحاليل الكبد والفيروسات', segs[-1]['e'] + 0.7)

if __name__ == '__main__':
    E.main({'bt': [ws(6, 1) + 0.3, ws(7, 1) + 0.3, ws(8, 3) + 0.3], 'res': [ws(1), ws(11), ws(30, 1), ws(31)], 'sol': ws(26),
            'tick': [ws(5), ws(10)], 'clue': ws(10), 'tag': ws(13)})
