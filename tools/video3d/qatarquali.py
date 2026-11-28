# Итоги квалификации Гран-при Катара 2026 (Лусаил, 28.11): поул Расселл 1:21.695, Антонелли +0,128, Норрис +0,480.
# Факты: официальный тайминг F1 (OpenF1), The Race, Autosport. Штрафов и расследований в ролике нет, решётка = итог квалификации.
# HQ-режим, ночной Лусаил, текущий look (не cinema). Машины (VIDEO.hq.cars, условные цвета, без ливрей):
# 0 серебро с бирюзой (Расселл), 1 серебро с фиолетовой полосой (Антонелли), 2 оранжевая (McLaren), 3 тёмно-синяя с красным (Red Bull).
_SIL = ["#c3c8d0", "#14b8a6", "stripe"]
_SIL2 = ["#aeb4be", "#8b5cf6", "band"]
_PAP = ["#ff8a1f", "#111827", "band"]
_NAVY = ["#1b2a6b", "#d61f3c", "stripe"]
_CV = {"type": "convoy", "at": 0.03, "v": 26, "n": 4}

# условные цвета-полоски команд в таблицах
_C = {"MER": "#2dd4bf", "RBR": "#3b5bdb", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#93c5fd", "ALP": "#f472b6", "AUD": "#a3a3a3",
      "WIL": "#2563eb", "HAA": "#e5e7eb", "CAD": "#facc15", "AMR": "#16a34a"}
_Q = [("RUS", "MER"), ("ANT", "MER"), ("NOR", "MCL"), ("PIA", "MCL"), ("HAD", "RBR"), ("VER", "RBR"), ("LEC", "FER"), ("LIN", "RB"), ("HAM", "FER"), ("LAW", "RB"),
      ("BEA", "HAA"), ("GAS", "ALP"), ("BOR", "AUD"), ("COL", "ALP"), ("CAM", "HAA"), ("HUL", "AUD"),
      ("SAI", "WIL"), ("ALB", "WIL"), ("ALO", "AMR"), ("STR", "AMR"), ("BOT", "CAD"), ("PER", "CAD")]
_GAP = {"RUS": "1:21.695", "ANT": "+0.128", "NOR": "+0.480", "PIA": "+0.550", "HAD": "+0.596", "VER": "+0.637",
        "LEC": "+1.260", "LIN": "+1.337", "HAM": "+1.413", "LAW": "+1.439"}
def _rows(a, b, **kw):
    return [{"t": t, "c": _C[tm], **({k: v(t) for k, v in kw.items() if v(t)})} for t, tm in _Q[a:b]]

_Q3 = {"type": "grid", "start": 1, "rows": _rows(0, 10, v=lambda t: _GAP.get(t)), "hi": ["RUS"]}
_Q2 = {"type": "grid", "start": 11, "out": True, "rows": _rows(10, 16)}
_Q1 = {"type": "grid", "start": 17, "out": True, "rows": _rows(16, 22)}

VIDEO = {
 "slug": "qatar-gp-2026-qualifying",
 "track": "lusail",
 "theme": "night",
 "hq": {"cars": [_SIL, _SIL2, _PAP, _NAVY], "lampFade": True},
 "shots": [
  {"type": "side", "car": 0, "side": 8.4, "side2": 7.8, "h": 1.1, "h2": 1.3, "fw": 2.5, "fw2": -1.5, "look": 0.5, "ly": 1.0, "fov": 56,
   "act": {**_CV, "at": 0.03, "v": 22}},
  {"type": "carorbit", "car": 1, "r": 14, "r2": 12, "h": 2.4, "h2": 2.8, "a0": 2.2, "a1": 2.8, "fov": 46, "ly": 0.9,
   "act": {**_CV, "at": 0.035, "v": 22}, "hud": _Q3},
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 1.5, "h2": 2.0, "a0": 0.5, "a1": 1.2, "fov": 48, "ly": 0.9,
   "act": {**_CV, "at": 0.04, "v": 22}},
  {"type": "side", "car": 3, "side": -8.2, "side2": -7.6, "h": 1.2, "h2": 1.5, "fw": 2.5, "fw2": -2.0, "look": 0.5, "ly": 1.0, "fov": 54,
   "act": {**_CV, "at": 0.05, "v": 24}},
  {"type": "carorbit", "car": 1, "r": 11.5, "r2": 10.5, "h": 1.5, "h2": 2.1, "a0": -0.5, "a1": 0.2, "fov": 48, "ly": 0.9,
   "act": {**_CV, "at": 0.045, "v": 22}},
  {"type": "carorbit", "car": 0, "r": 13, "r2": 12, "h": 2.2, "h2": 2.6, "a0": 3.6, "a1": 4.2, "fov": 46, "ly": 0.9,
   "act": {**_CV, "at": 0.038, "v": 24}, "hud": _Q2},
  {"type": "carorbit", "car": 2, "r": 14, "r2": 12.5, "h": 2.2, "h2": 2.6, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9,
   "act": {**_CV, "at": 0.034, "v": 26}, "hud": _Q1},
  {"type": "orbit", "at": 0.05, "ly": 1, "r": 380, "r2": 360, "h": 110, "h2": 95, "a0": 0.3, "a1": 0.5, "fov": 50,
   "act": {**_CV, "at": 0.04}}
 ],
 "coverText": {"ru": {"head": "Квалификация в Катаре", "sub": "Расселл на поуле"}, "en": {"head": "Qatar qualifying", "sub": "Russell on pole"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.75, "a1": 1.75, "fov": 44, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}}},
  {"name": "pole", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "side", "car": 1, "side": 6, "h": 1.2, "fw": 1, "look": 0.5, "ly": 1.0, "fov": 50, "act": {**_CV, "at": 0.04, "v": 30}}},
  {"name": "grid", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 2, "r": 10, "h": 1.5, "a0": 0.9, "a1": 0.9, "fov": 46, "ly": 0.9, "act": {**_CV, "at": 0.04, "v": 1}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "big", "chip": "Поул · Расселл",
    "say": "Кто взял поул в Катаре? Джордж Расселл, и Mercedes заняла весь первый ряд.",
    "hl": ["Расселл", "первый", "ряд"]},
   {"kind": "big", "gh": "Квалификация · Q3", "min": 6.2,
    "say": "Расселл проехал круг за одну двадцать одну шестьсот девяносто пять. Антонелли отстал на сто двадцать восемь тысячных.",
    "hl": ["сто", "двадцать", "восемь"]},
   {"kind": "big", "chip": "Норрис P3 · Пиастри P4",
    "say": "Во втором ряду обе McLaren: Норрис третий, Пиастри четвёртый.",
    "hl": ["McLaren", "второй"]},
   {"kind": "big", "chip": "Хаджар P5 · Ферстаппен P6",
    "say": "Ферстаппен только шестой, позади напарника Хаджара. Red Bull в третьем ряду.",
    "hl": ["шестой", "Хаджара"]},
   {"kind": "big", "chip": "Леклер P7 · Хэмилтон P9 · Лоусон P10",
    "say": "Леклер седьмой, Хэмилтон девятый, а десятку замкнул Лоусон. Обе Racing Bulls в Q3.",
    "hl": ["седьмой", "девятый"]},
   {"kind": "big", "gh": "Вылетели в Q2", "min": 5.0,
    "say": "В Q2 вылетели Бирман, Гасли, Бортолето, Колапинто, Камара и Хюлькенберг.",
    "hl": ["Q2"]},
   {"kind": "big", "gh": "Вылетели в Q1", "min": 5.0,
    "say": "А в Q1 остались за бортом Сайнс, Албон, Алонсо, Стролл, Боттас и Перес.",
    "hl": ["Q1"]},
   {"kind": "end", "tag": "Гран-при Катара · решётка",
    "say": "Во сколько гонка по вашему времени, смотрите на ЛапРадар.",
    "hl": ["вашему", "времени"]}
  ],
  "en": [
   {"kind": "big", "chip": "Pole · Russell",
    "say": "Who took pole in Qatar? George Russell, and Mercedes locked out the front row.",
    "hl": ["Russell", "front", "row"]},
   {"kind": "big", "gh": "Qualifying · Q3", "min": 6.2,
    "say": "Russell set a one twenty-one point six nine five. Antonelli was one hundred twenty-eight thousandths behind.",
    "hl": ["Russell", "Antonelli"]},
   {"kind": "big", "chip": "Norris P3 · Piastri P4",
    "say": "Both McLarens are on row two: Norris third, Piastri fourth.",
    "hl": ["McLarens", "two"]},
   {"kind": "big", "chip": "Hadjar P5 · Verstappen P6",
    "say": "Verstappen is only sixth, behind his teammate Hadjar. Red Bull share row three.",
    "hl": ["sixth", "Hadjar"]},
   {"kind": "big", "chip": "Leclerc P7 · Hamilton P9 · Lawson P10",
    "say": "Leclerc is seventh, Hamilton ninth, and Lawson completes the top ten. Both Racing Bulls made Q3.",
    "hl": ["seventh", "ninth"]},
   {"kind": "big", "gh": "Out in Q2", "min": 5.0,
    "say": "Out in Q2: Bearman, Gasly, Bortoleto, Colapinto, Camara and Hulkenberg.",
    "hl": ["Q2"]},
   {"kind": "big", "gh": "Out in Q1", "min": 5.0,
    "say": "And out in Q1: Sainz, Albon, Alonso, Stroll, Bottas and Perez.",
    "hl": ["Q1"]},
   {"kind": "end", "tag": "Qatar GP · starting grid",
    "say": "Check the race start in your own time zone on LapRadar.",
    "hl": ["your", "own", "time", "zone"]}
  ]
 }
}
