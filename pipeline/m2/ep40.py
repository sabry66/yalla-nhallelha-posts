from gen import *

segs = load_segs(S + '/m2/tr40.json', 24)
LA = 'Lupus anticoagulant'
TX = ['الـ PTT طالع 60 ثانية… والطبيعي حوالي 35.', 'والشابة دي داخلة عملية بكرة، ومفيش عندها أي نزيف في حياتها ولا في العيلة.', 'المتهمين:',
      'الأنبوبة مليانة، ومبتاخدش سيولة،', 'وخلطنا بلازمتها ببلازما طبيعية والرقم ما اتصلحش.', 'كله براءة.', 'لحد ما افتكرت:',
      'لو البلازما الطبيعية ما صلحتش الرقم…', 'يبقى في حاجة بتعطّل التحليل.', 'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.', f'الحاجة دي اسمها {LA}،',
      'جسم مضاد بيطوّل الـ PTT جوه الأنبوبة.', 'والغريب إنه جوه الجسم بيعمل العكس:', 'بيزوّد فرصة الجلطات،', 'مش النزيف.', 'الحل:',
      'أي PTT طويل من غير نزيف،', f'نعمل Mixing study وتحاليل الـ {LA}،', 'والدكتور يحدد.', 'العملية اتعملت…', 'والدكتور ادّاها حماية من الجلطات بعدها.',
      'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(40, segs, TX, auto_gi(TX)); ws = E.ws
BLU = (70, 150, 230)

L = valcard('PTT', '60', 'ثانية', RED, 'طويل!')
R = valcard('الطبيعي', '35', 'ثانية', GRN, 'حوالي')
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('وعندها عملية بكرة!', 88), 0.05, ws(0, 5), ws(1, 3)))
drop = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); over(drop, ic_drop(280, RED), (10, 10)); over(drop, big_x(200), (50, 50))
E.SC.append(ws(1, 5)); E.SCN.append(scene([(drop, 540, 720, ws(1, 5)), (chip('مفيش نزيف في حياتها', GRN, 48), 540, 980, ws(1, 6), None, 'up'),
                                           (chip('ولا في العيلة', GRN, 48), 540, 1090, ws(1, 11), None, 'up')]))
E.SC.append(ws(2)); E.SCN.append(scene(sus3([(ic_tube(110, cap=BLU, fillc=(165, 25, 40)), 'الأنبوبة مليانة', ws(3), ws(3, 1)),
                                             (ic_pills(110), 'أدوية سيولة', ws(3, 2), ws(3, 2) + 0.5),
                                             (ic_tube(110, cap=BLU, serum=(246, 220, 140)), 'نقص عامل تجلط', ws(4), ws(4, 6))], ws(2), ws(5, 1))))
mix = Image.new('RGBA', (560, 300), (0, 0, 0, 0))
over(mix, ic_tube(260, cap=BLU, serum=(246, 220, 140)), (0, 20)); over(mix, T('+', 'M', 90, WHT), (240, 90)); over(mix, ic_tube(260, cap=BLU, serum=(250, 236, 180)), (300, 20))
E.SC.append(ws(6)); E.SCN.append(scene([(headline('البلازما الطبيعية ما صلحتش…', 80, MUTE), 540, 420, ws(7)),
                                        (mix, 540, 720, ws(7, 1)), (big_val('60', RED, 120), 540, 960, ws(7, 4)),
                                        (chip('في حاجة بتعطّل التحليل!', RED, 50), 540, 1130, ws(8, 2), None, 'up')]))
E.SC.append(ws(9)); E.SCN.append(E.sc_tag(ws(10)))
cin = card(420, 470, BLU); cbo = card(420, 470, RED)
E.SC.append(ws(11)); E.SCN.append(scene([(chip('Lupus anticoagulant', YEL, 52), 540, 420, ws(11, 3)),
                                         (cin, 770, 790, ws(12)), (T('جوه الأنبوبة', 'K', 54, WHT), 770, 610, ws(12)),
                                         (ic_tube(220, cap=BLU, fillc=(165, 25, 40)), 770, 790, ws(12, 1)), (chip('PTT أطول', BLU, 44), 770, 960, ws(12, 3)),
                                         (cbo, 310, 790, ws(13, 3)), (T('جوه الجسم', 'K', 54, WHT), 310, 610, ws(13, 3)),
                                         (clot(220), 310, 790, ws(14)), (chip('جلطات!', RED, 44), 310, 960, ws(14, 2)),
                                         (chip('مش نزيف', MUTE, 46), 540, 1150, ws(15), None, 'up')]))
rows = [(sol_row(ic_tube(110, cap=BLU, fillc=(165, 25, 40)), 'PTT طويل من غير نزيف؟', YEL), ws(17)),
        (sol_row(ic_analyzer(100), 'Mixing study + LA tests', BLUE), ws(18)), (sol_row(ic_doctor(100), 'والدكتور يحدد', GRN), ws(19))]
E.SC.append(ws(16)); E.SCN.append(E.sc_rows('الحل', rows, 640, 200))
E.SC.append(ws(20)); E.SCN.append(scene([(headline('العملية اتعملت…', 96), 540, 420, ws(20)),
                                         (shadow(circ_bg(ic_doctor(260), 380), 14, 160), 540, 760, ws(20, 1)),
                                         (ok_pill('بخير'), 540, 1020, ws(20, 1) + 0.4),
                                         (chip('وحماية من الجلطات بعدها', MINT, 46), 540, 1150, ws(21, 3), None, 'up')]))
E.SC.append(ws(22)); E.SCN.append(E.sc_outro(ws(23)))

if __name__ == '__main__':
    E.main({'bt': [ws(3, 1), ws(3, 2) + 0.5, ws(4, 6)], 'res': [ws(7, 4), ws(14), ws(20, 1) + 0.4, ws(21, 3)], 'sol': ws(16), 'tick': [ws(2), ws(6)],
            'clue': ws(6), 'tag': ws(9)})
