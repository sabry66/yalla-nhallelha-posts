from gen import *

segs = load_segs(S + '/m2/tr36.json')
TX = ['الـ FSH عند ست عندها 29 سنة', 'طالع 22…', 'والدكتور قالها:', 'ممكن يكون مخزون المبيض قليل.', 'وهي أصلاً عاملة التحليل عشان عايزة تحمل.',
      'المتهمين:', 'الجهاز مظبوط،', 'والعينة صح،', 'والدورة منتظمة.', 'كله براءة.', 'لحد ما سألتها:', 'سحبتي يوم كام في الدورة؟…', 'قالت: اليوم 14.',
      'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', 'الـ FSH مش ثابت طول الشهر.', 'في نص الدورة،', 'قبل التبويض بشوية،', 'بيعمل قفزة مع هرمون الـ LH،',
      'فالرقم بيعلى بشكل طبيعي.', 'عشان كده تحليل مخزون المبيض', 'بيتعمل في أول الدورة،', 'والرقم من يوم تاني', 'مش زي الرقم من يوم 14.', 'الحل:',
      'الـ FSH والـ LH', 'يتسحبوا يوم 2 أو 3 من الدورة.', 'عدناه يوم 3…', '6.', 'طبيعي.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(36, segs, TX, auto_gi(TX), extra_tail=4.6); ws = E.ws

L = valcard('FSH', '22', 'mIU/mL', RED, 'مخزون قليل؟')
R = iconcard('عايزة تحمل', ic_preg(230), '29 سنة', GRN)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('مخزون المبيض قليل؟', 88), 0.05, ws(4), ws(3)))
E.SC.append(ws(5)); E.SCN.append(scene(sus3([(ic_analyzer(100), 'الجهاز', ws(6), ws(6, 1)), (ic_tube(110), 'العينة', ws(7), ws(7, 1)),
                                             (ic_calendar(100, '28', BLUE), 'الدورة منتظمة', ws(8), ws(8, 1))], ws(5), ws(9, 1))))
E.SC.append(ws(10)); E.SCN.append(scene([(headline('سحبتي يوم كام؟', 96, MUTE), 540, 420, ws(11)),
                                         (shadow(ic_calendar(440, '14'), 14, 170), 540, 780, ws(12, 1)),
                                         (chip('نص الدورة!', RED, 56), 540, 1080, ws(12, 2), None, 'up')]))
E.SC.append(ws(13)); E.SCN.append(E.sc_tag(ws(14)))
cyc = ic_cycle(900, 440)
E.SC.append(ws(15)); E.SCN.append(scene([(chip('الـ FSH مش ثابت طول الشهر', YEL, 48), 540, 420, ws(15)),
                                         (cyc, 540, 760, ws(15, 2)), (T('يوم الدورة', 'D', 34, MUTE), 540, 1010, ws(15, 2)),
                                         (chip('قفزة قبل التبويض مع الـ LH', RED, 44), 540, 1120, ws(18), None, 'up'),
                                         (chip('وده طبيعي', GRN, 44), 540, 1225, ws(19, 2), None, 'up')]))
E.SC.append(ws(20)); E.SCN.append(scene([(headline('مخزون المبيض', 100), 540, 420, ws(20)),
                                         (ic_calendar(300, '3', GRN), 760, 760, ws(21)), (chip('أول الدورة', GRN, 46), 760, 980, ws(21, 2), None, 'up'),
                                         (ic_calendar(300, '14'), 320, 760, ws(23, 3)), (chip('مش زيه', RED, 46), 320, 980, ws(23), None, 'up')]))
rows = [(sol_row(ic_calendar(100, '3', GRN), 'التحليل يوم 2 أو 3 من الدورة', GRN), ws(26))]
E.SC.append(ws(24)); E.SCN.append(E.sc_rows('الحل', rows, 700, 220))
E.SC.append(ws(27)); E.SCN.append(res_scene('عدناه يوم 3…', 'FSH (mIU/mL)', '22', '6', ws(27), ws(28), ws(29)))
E.SC.append(ws(30)); E.SCN.append(E.sc_outro(ws(31)))
platform_end(E, PREP_ROWS, 'مواعيد وتحضير كل تحليل', segs[-1]['e'] + 0.7)

if __name__ == '__main__':
    E.main({'bt': [ws(6, 1), ws(7, 1), ws(8, 1)], 'res': [ws(12, 1), ws(28), ws(29), segs[-1]['e'] + 0.8], 'sol': ws(24), 'tick': [ws(5), ws(10)],
            'clue': ws(10), 'tag': ws(13)})
