from gen import *

segs = load_segs(S + '/m2/tr42.json', 39)
HB = 'الهيموجلوبين'
TX = ['شاب داخل الطوارئ بعد حادثة', 'ونزف كتير.', f'و{HB} 14…', 'طبيعي!', 'الناس كتير اتطمنوا.',
      'المتهمين:', 'الجهاز مصبوط،', 'والاسم صح،', 'والعينة من الدراع التاني،', 'مش الدراع اللي متركب فيه المحلول.', 'كله براءة.',
      'لحد ما بصيت على الساعة…', 'العينة اتسحبت بعد الحادثة', 'بنص ساعة بس.',
      'الأرقام ما بتكدبش…', 'بس ساعات بتتلخبط.',
      'في النزيف الجسم بيخسر', 'الكرات الحمرا والبلازما', 'مع بعض،', 'فالتركيز جوه الأنبوبة', 'بيفضل زي ما هو في الأول.',
      'وبعد ساعات،', 'الجسم بيسحب مية من الأنسجة،', 'أو المريض ياخد', 'محاليل،', 'وساعتها بس الرقم يقع.',
      'وده خطر،', 'لأن الرقم الطبيعي ممكن يطمن الكل', 'والمريض بينزف.',
      'الحل:', 'في النزيف،', 'الضغط والنبض أهم من أول رقم،', f'ونعيد {HB}', 'كل كام ساعة.',
      'عدناه بعد 6 ساعات…', '9.', 'واتنقل له دم.', 'اللغز اتحل.', 'انتظرنا في فيديو جديد.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(42, segs, TX, auto_gi(TX, 2)); ws = E.ws
DK = (165, 25, 40); LT = (225, 120, 130)

# 1 hook
L = iconcard('حادثة', ic_er(220), 'نزيف كتير', RED)
R = valcard(HB, '14', 'g/dL', GRN, 'طبيعي')
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('اتطمنوا… صح؟'), 0.05, ws(2), ws(4)))
# 2 suspects
E.SC.append(ws(5)); E.SCN.append(scene(sus3([(ic_analyzer(100), 'الجهاز مصبوط', ws(6), ws(6, 1) + 0.3),
                                             (ic_folder(100), 'الاسم صح', ws(7), ws(7, 1) + 0.3),
                                             (ic_drop(100, RED), 'العينة من الدراع التاني', ws(8), ws(9, 5) + 0.2)], ws(5), ws(10, 1))))
# 3 clue
E.SC.append(ws(11)); E.SCN.append(scene([(headline('بصّيت على الساعة…', 96, MUTE), 540, 420, ws(11)),
                                         (shadow(ic_clock(380, YEL), 14, 170), 540, 740, ws(11, 4)),
                                         (chip('العينة اتسحبت بعد الحادثة', YEL, 48), 540, 1030, ws(12), None, 'up'),
                                         (chip('بنص ساعة بس!', RED, 58), 540, 1150, ws(13), None, 'up')]))
# 4 tag
E.SC.append(ws(14)); E.SCN.append(E.sc_tag(ws(15)))
# 5 why same
E.SC.append(ws(16)); E.SCN.append(scene([(headline('في النزيف', 100), 540, 400, ws(16)),
                                         (chip('كرات حمرا', RED, 48), 770, 540, ws(17)), (chip('بلازما', YEL, 48), 310, 540, ws(17, 2)),
                                         (chip('بيخرجوا مع بعض', MUTE, 44), 540, 650, ws(18), None, 'up'),
                                         (shadow(ic_tube(400, fillc=DK), 14, 160), 540, 900, ws(19)),
                                         (chip('التركيز زي ما هو', MINT, 52), 540, 1150, ws(20), None, 'up')]))
# 6 dilution
E.SC.append(ws(21)); E.SCN.append(scene([(headline('وبعد ساعات…', 100), 540, 400, ws(21)),
                                         (chip('الجسم بيسحب مية من الأنسجة', BLUE, 44), 540, 540, ws(22), None, 'up'),
                                         (chip('أو محاليل', BLUE, 44), 540, 645, ws(24), None, 'up'),
                                         (ic_tube(330, fillc=DK), 770, 880, ws(22)), (T('14', 'M', 64, GRN), 770, 1080, ws(22)),
                                         (arrow_l(170, MUTE), 540, 880, ws(25)),
                                         (ic_tube(330, fillc=LT), 310, 880, ws(25, 2)),
                                         (chip('الرقم يقع', RED, 52), 310, 1080, ws(25, 2), None, 'up')]))
# 7 danger
E.SC.append(ws(26)); E.SCN.append(scene([(headline('وده خطر!', 110, RED), 540, 420, ws(26)),
                                         (valcard('أول رقم', '14', 'g/dL', GRN, 'طبيعي', 120), 770, 800, ws(27, 1)),
                                         (neq(130), 540, 800, ws(28)),
                                         (iconcard('المريض', ic_drop(200, RED), 'بينزف', RED), 310, 800, ws(28))]))
# 8 solution
rows = [(sol_row(ic_heart(100), 'الضغط والنبض أهم من أول رقم', RED), ws(31)),
        (sol_row(ic_clock(110, BLUE), f'نعيد {HB} كل كام ساعة', BLUE), ws(32))]
E.SC.append(ws(29)); E.SCN.append(E.sc_rows('الحل', rows, 680, 210))
# 9 result
E.SC.append(ws(34)); E.SCN.append(res_scene('بعد 6 ساعات…', HB, '14', '9', ws(34), ws(35), ws(36), okTxt='اتنقل له دم', okCol=RED, newCol=RED))
# outro
E.SC.append(ws(37)); E.SCN.append(E.sc_outro(ws(38)))

if __name__ == '__main__':
    E.main({'bt': [ws(6, 1) + 0.3, ws(7, 1) + 0.3, ws(9, 5) + 0.2], 'res': [ws(13), ws(25, 2), ws(35), ws(36)], 'sol': ws(29),
            'tick': [ws(5), ws(11)], 'clue': ws(11), 'tag': ws(14)})
