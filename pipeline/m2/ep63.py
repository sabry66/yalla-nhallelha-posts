from ic3 import *

segs = load_segs(S + '/m2/tr63.json', 10)
TX = ['طفل 7 سنين جاله تشنج،', 'والكرات البيضا 18 ألف.', 'والكل خاف من عدوى في المخ.', 'لحد ما بصيت على الساعة…',
      'العينة اتسحبت بعد التشنج بنص ساعة.', 'التشنج بيفرز أدرينالين،', 'فالكرات اللازقة في العروق بتنزل الدم مرة واحدة.',
      'عدناه بعد 12 ساعة…', '9 آلاف.', 'اللغز اتحل.']
assert len(TX) == len(segs), (len(TX), len(segs))
E = Ep(63, segs, TX, auto_gi(TX)); ws = E.ws

L = valcard('WBC', '18', '×10³/µL', RED, 'بعد تشنج')
R = iconcard('الخوف', ic_brain(200), 'عدوى في المخ؟', YEL)
E.SC.append(ws(0)); E.SCN.append(E.sc_hook(L, R, headline('مين بيكدب؟'), ws(1), ws(2), ws(2, 5)))
E.SC.append(ws(3)); E.SCN.append(scene([(headline('الساعة', 100, MUTE), 540, 420, ws(3)),
                                        (shadow(ic_clock(280, RED), 14, 170), 540, 720, ws(3, 3)),
                                        (chip('العينة بعد التشنج بنص ساعة', RED, 52), 540, 980, ws(4, 1), None, 'up')]))
E.SC.append(ws(5)); E.SCN.append(scene([(headline('أدرينالين', 104), 540, 400, ws(5, 1)),
                                        (shadow(ic_wbc(240), 12, 160), 540, 690, ws(6)),
                                        (chip('الكرات اللازقة في العروق', YEL, 50), 540, 920, ws(6, 2), None, 'up'),
                                        (chip('بتنزل الدم مرة واحدة', RED, 50), 540, 1030, ws(6, 5), None, 'up')]))
E.SC.append(ws(7)); E.SCN.append(res_scene('بعد 12 ساعة…', 'WBC ×10³/µL', '18', '9', ws(7), ws(8), ws(8) + 0.5, okTxt='طبيعي'))
outro_at(E, ws(9))

if __name__ == '__main__':
    E.main({'bt': [], 'res': [ws(1), ws(4, 1), ws(8)], 'sol': ws(5), 'tick': [ws(3), ws(5)], 'clue': ws(3), 'tag': ws(5)})
