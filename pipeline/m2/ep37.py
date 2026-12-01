from gen import *

segs = load_segs(S + '/m2/tr37.json')
TX = ['طفل عنده 5 سنين أكل فول أخضر،', 'وبعدها بيومين البول بقى لونه زي الشاي،', 'ووشه اصفرّ.', 'والكل قال:', 'أنيميا الفول.',
      'بس تحليل الـ G6PD طلع طبيعي.', 'المتهمين:', 'الجهاز مظبوط،', 'والعينة اتحللت في يومها،', 'والـ Coombs سالب.', 'كله براءة.',
      'لحد ما شفت تاريخ التحليل…', 'اتسحب تاني يوم من التكسير،', 'والـ Retic عالية.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.',
      'الإنزيم ده بيبقى أعلى في الكرات الحمرا الصغيرة الجديدة.', 'والكرات القديمة اللي الإنزيم فيها ناقص', 'هي اللي اتكسرت ومشيت.',
      'فاللي فاضل في الدم كرات شابة،', 'والتحليل يطلع طبيعي بالغلط.', 'الحل:', 'بعد أي تكسير،', 'نعيد تحليل الـ G6PD بعد 3 شهور.',
      'عدناه بعد 3 شهور…', 'ناقص فعلاً.', 'والأهل عرفوا يبعدوه عن الفول', 'وأدوية معينة.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(37, segs, TX, auto_gi(TX)); ws = E.ws
TEA = (150, 80, 30)

L = iconcard('البول', ic_tube(240, cap=(240, 200, 60), fillc=TEA), 'لونه زي الشاي', RED)
R = valcard('G6PD', 'طبيعي', '', GRN, 'التحليل', vsz=110)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('أنيميا الفول؟'), ws(1, 2), ws(5, 1), ws(4)))
E.SC.append(ws(6)); E.SCN.append(scene(sus3([(ic_analyzer(100), 'الجهاز', ws(7), ws(7, 1)), (ic_tube(110), 'العينة', ws(8), ws(8, 2)),
                                             (ic_tube(110, cap=PUR), 'Coombs سالب', ws(9), ws(9, 1))], ws(6), ws(10, 1))))
E.SC.append(ws(11)); E.SCN.append(scene([(headline('تاريخ التحليل…', 96, MUTE), 540, 420, ws(11)),
                                         (shadow(ic_calendar(400, '2'), 14, 170), 540, 760, ws(12)),
                                         (chip('تاني يوم من التكسير', YEL, 50), 540, 1030, ws(12, 2), None, 'up'),
                                         (chip('Retic عالية', RED, 50), 540, 1140, ws(13), None, 'up')]))
E.SC.append(ws(14)); E.SCN.append(E.sc_tag(ws(15)))
young = ic_rbc(170, glow=(245, 197, 24, 90)); old = ic_rbc(170, col=(120, 60, 70)); bx = big_x(120)
it = [(chip('G6PD', YEL, 56), 540, 420, ws(16))]
for j in range(3):
    it.append((young, 760, 640 + j * 190, ws(16, 5) + j * 0.1))
    it.append((old, 320, 640 + j * 190, ws(17, 1) + j * 0.1, ws(18, 2)))
it += [(chip('جديدة: إنزيم عالي', GRN, 40), 760, 1220, ws(16, 5), None, 'up'),
       (chip('قديمة: إنزيم ناقص', RED, 40), 320, 1220, ws(17, 1), ws(18, 2), 'up'),
       (bx, 320, 830, ws(18, 2)), (chip('اتكسرت ومشيت', RED, 40), 320, 1220, ws(18, 2) + 0.2, None, 'up')]
E.SC.append(ws(16)); E.SCN.append(scene(it))
it = [(headline('اللي فاضل… كرات شابة', 84), 540, 420, ws(19))]
for j, (x, y) in enumerate(((330, 700), (540, 640), (750, 700), (430, 860), (650, 860))): it.append((young, x, y, ws(19, 3) + j * 0.08))
it.append((chip('التحليل يطلع طبيعي بالغلط', RED, 48), 540, 1080, ws(20, 2), None, 'up'))
E.SC.append(ws(19)); E.SCN.append(scene(it))
rows = [(sol_row(ic_calendar(100, '3', GRN), 'نعيد التحليل بعد 3 شهور', GRN), ws(23))]
E.SC.append(ws(21)); E.SCN.append(E.sc_rows('الحل', rows, 700, 220))
E.SC.append(ws(24)); E.SCN.append(res_scene('بعد 3 شهور…', 'G6PD', 'طبيعي', 'ناقص', ws(24), ws(25), ws(25) + 0.5, okTxt='التشخيص اتأكد',
                                            okCol=YEL, newCol=RED, notes=[(chip('بعيد عن الفول وأدوية معينة', MINT, 42), ws(26))]))
E.SC.append(ws(28)); E.SCN.append(E.sc_outro(ws(29)))

if __name__ == '__main__':
    E.main({'bt': [ws(7, 1), ws(8, 2), ws(9, 1)], 'res': [ws(12), ws(13), ws(25), ws(26)], 'sol': ws(21), 'tick': [ws(6), ws(11)],
            'clue': ws(11), 'tag': ws(14)})
