# Квалификация Гран-при Абу-Даби 2026 (5.12): поул Хаджар 1:23.956 (первый в карьере, лучший во всех трёх частях),
# 2 Антонелли, 3 Расселл, 4 Ферстаппен (жаловался на сцепление), 5 Пиастри, 6 Хэмилтон, 7 Норрис, 8 Леклер, 9 Линдблад, 10 Лоусон.
# Красный флаг в Q2: машина Бортолето остановилась на трассе. Источники: The Race, RaceFans, Autosport, Motorsport Week (5.12.2026).
# Машины условные, палитры по цвету команд, без ливрей и логотипов: 0 тёмно-синяя, 1 серебро, 2 папайя, 3 красная.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"RBR": "#3b5bdb", "MER": "#2dd4bf", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#e5e7eb"}
_Q = [("HAD", "RBR", "1:23.956"), ("ANT", "MER", "P2"), ("RUS", "MER", "P3"), ("VER", "RBR", "P4"), ("PIA", "MCL", "P5"),
      ("HAM", "FER", "P6"), ("NOR", "MCL", "P7"), ("LEC", "FER", "P8"), ("LIN", "RB", "P9"), ("LAW", "RB", "P10")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": v} for t, tm, v in _Q], "hi": ["HAD"]}
_DUO = [{"o": "f1", "c": "silver", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "navy", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "abu-dhabi-gp-2026-qualifying",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["navy", "silver", "papaya", "rosso"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Хаджар на поуле в Абу-Даби", "en": "Hadjar on pole in Abu Dhabi"},
 "captions": {
  "ru": "Первый поул Хаджара в карьере, Mercedes второй и третий, Ферстаппен четвёртый #LapRadar #F1 #AbuDhabiGP #Hadjar #RedBull",
  "en": "Hadjar's first career pole, Mercedes second and third, Verstappen fourth #LapRadar #F1 #AbuDhabiGP #Hadjar #RedBull"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 1, "r": 13, "r2": 12, "h": 2.4, "h2": 2.8, "a0": 2.2, "a1": 2.8, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}, "hud": _GRID},
  {"type": "chase", "car": 2, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "halo", "car": 3, "act": {**_CV, "v": 28}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Хаджар на поуле", "sub": "квалификация в Абу-Даби"}, "en": {"head": "Hadjar on pole", "sub": "Abu Dhabi qualifying"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}},
  {"name": "duo", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": _DUO, "bg": "gold", "r": 13, "h": 2.8, "a0": 0.2, "spin": 0, "ly": 0.7, "beams": False}},
  {"name": "pack", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "car": 1, "dist": 13, "h": 4.2, "side": -1.5, "look": 30, "drop": 2.5, "fov": 46, "act": {**_CV, "n": 3}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Хаджар на поуле", "chip": "первый поул в карьере",
    "say": "Исак Хаджар взял первый поул в карьере. Он был быстрейшим во всех трёх частях квалификации.",
    "hl": ["первый", "поул"]},
   {"kind": "big", "big": "1:23.956", "chip": "поул · Хаджар",
    "say": "Его круг одна двадцать три девятьсот пятьдесят шесть. Быстрее восьмидесяти четырёх секунд больше не проехал никто.",
    "hl": ["восьмидесяти", "четырёх"]},
   {"kind": "big", "gh": "Квалификация · десятка", "min": 6.0,
    "say": "Второй и третий Антонелли и Расселл. Ферстаппен только четвёртый, он жаловался на сцепление.",
    "hl": ["Ферстаппен", "четвёртый"]},
   {"kind": "big", "big": "P5 · P7", "chip": "Пиастри · Норрис",
    "say": "Макларен ниже: Пиастри пятый, Норрис седьмой. Между ними Хэмилтон.",
    "hl": ["пятый", "седьмой"]},
   {"kind": "big", "big": "Красный флаг", "chip": "Q2 · Бортолето",
    "say": "Во второй части машина Бортолето остановилась на трассе, и сессию останавливали красным флагом.",
    "hl": ["красным", "флагом"]},
   {"kind": "end", "tag": "Гран-при Абу-Даби · гонка",
    "say": "Завтра последняя гонка сезона. Во сколько она по вашему времени, смотрите на ЛапРадар.",
    "hl": ["вашему", "времени"]}
  ],
  "en": [
   {"kind": "title", "head": "Hadjar on pole", "chip": "first career pole",
    "say": "Isack Hadjar took the first pole of his career. He was fastest in all three parts of qualifying.",
    "hl": ["first", "pole"]},
   {"kind": "big", "big": "1:23.956", "chip": "pole · Hadjar",
    "say": "His lap was a one twenty-three point nine five six. Nobody else went under eighty-four seconds.",
    "hl": ["eighty-four", "seconds"]},
   {"kind": "big", "gh": "Qualifying · top ten", "min": 6.0,
    "say": "Antonelli and Russell are second and third. Verstappen is only fourth, he complained about grip.",
    "hl": ["Verstappen", "fourth"]},
   {"kind": "big", "big": "P5 · P7", "chip": "Piastri · Norris",
    "say": "McLaren is further back: Piastri fifth, Norris seventh, with Hamilton between them.",
    "hl": ["fifth", "seventh"]},
   {"kind": "big", "big": "Red flag", "chip": "Q2 · Bortoleto",
    "say": "In the second part Bortoleto's car stopped on track and the session was red flagged.",
    "hl": ["red", "flagged"]},
   {"kind": "end", "tag": "Abu Dhabi GP · race",
    "say": "The last race of the season is tomorrow. Check the start in your own time zone on LapRadar.",
    "hl": ["your", "own", "time", "zone"]}
  ]
 }
}
