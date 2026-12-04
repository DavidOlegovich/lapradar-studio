# Итоги пятничных тренировок Гран-при Абу-Даби 2026 (Яс-Марина, 4.12).
# FP1: Ферстаппен 1:26.381, Леклер +0.254, Хэмилтон +0.292; за рулём резервисты Вести, Ивасэ, Вандорн, Кроуфорд.
# FP2: Норрис 1:25.178, Ферстаппен +0.141, Расселл +0.592, Леклер +0.676, Антонелли +0.812, Хаджар +0.836, Пиастри +0.877,
#      Хэмилтон +0.951, Гасли +1.076, Хюлькенберг +1.206, Бортолето 11, Берман 13, Камара 16.
# Источники: The Race (FP1 и FP2), PlanetF1, GPblog, F1 Live Pulse, GrandPrix247 (4.12.2026). Время сессий по городам не называем.
# Машины условные, палитры по цвету команд, без ливрей и логотипов: 0 папайя, 1 тёмно-синяя, 2 серебро, 3 красная.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"MCL": "#ff8a1f", "RBR": "#3b5bdb", "MER": "#2dd4bf", "FER": "#ef4444", "ALP": "#f472b6", "AUD": "#a3a3a3"}
_FP2 = [("NOR", "MCL", "1:25.178"), ("VER", "RBR", "+0.141"), ("RUS", "MER", "+0.592"), ("LEC", "FER", "+0.676"), ("ANT", "MER", "+0.812"),
        ("HAD", "RBR", "+0.836"), ("PIA", "MCL", "+0.877"), ("HAM", "FER", "+0.951"), ("GAS", "ALP", "+1.076"), ("HUL", "AUD", "+1.206")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": v} for t, tm, v in _FP2], "hi": ["NOR"]}

VIDEO = {
 "slug": "abu-dhabi-gp-2026-friday-practice",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["papaya", "navy", "silver", "rosso"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Пятница в Абу-Даби: Ферстаппен и Норрис", "en": "Abu Dhabi Friday: Verstappen and Norris"},
 "captions": {
  "ru": "Ферстаппен выиграл первую тренировку, Норрис вторую. Пятница перед последней гонкой сезона #LapRadar #F1 #AbuDhabiGP #Norris #Verstappen",
  "en": "Verstappen topped FP1, Norris took FP2. Friday before the last race of the season #LapRadar #F1 #AbuDhabiGP #Norris #Verstappen"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 0, "r": 13, "r2": 12, "h": 2.4, "h2": 2.8, "a0": 2.2, "a1": 2.8, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}, "hud": _GRID},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "stage", "items": [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}], "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "halo", "car": 2, "act": {**_CV, "v": 28}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Пятница в Абу-Даби", "sub": "Ферстаппен и Норрис"}, "en": {"head": "Abu Dhabi Friday", "sub": "Verstappen and Norris"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}},
  {"name": "duel", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}], "bg": "gold", "r": 13, "h": 2.8, "a0": 0.2, "spin": 0, "ly": 0.7, "beams": False}},
  {"name": "pack", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "car": 1, "dist": 13, "h": 4.2, "side": -1.5, "look": 30, "drop": 2.5, "fov": 46, "act": {**_CV, "n": 3}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Пятница в Абу-Даби", "chip": "FP1 Ферстаппен · FP2 Норрис",
    "say": "Последняя пятница сезона. Первую тренировку выиграл Ферстаппен, вторую Норрис.",
    "hl": ["Ферстаппен", "Норрис"]},
   {"kind": "big", "big": "1:25.178", "chip": "FP2 · Норрис",
    "say": "Норрис проехал круг за одну двадцать пять сто семьдесят восемь. Ферстаппен отстал всего на сто сорок одну тысячную.",
    "hl": ["сто", "сорок", "одну"]},
   {"kind": "big", "gh": "Вторая тренировка · десятка", "min": 6.0,
    "say": "Дальше Расселл и Леклер. Чемпион Антонелли пятый, почти в восьми десятых от лидера.",
    "hl": ["Антонелли", "пятый"]},
   {"kind": "big", "big": "1:26.381", "chip": "FP1 · Ферстаппен",
    "say": "В первой тренировке Ферстаппен опередил Леклера на четверть секунды. Четыре машины там вели резервные пилоты.",
    "hl": ["четверть", "секунды"]},
   {"kind": "big", "big": "456 : 456", "chip": "Red Bull и McLaren · за 3-е место",
    "say": "В битве Ред Булл и Макларен за третье место пятница вышла ничьей. Хаджар шестой, Пиастри седьмой.",
    "hl": ["ничьей", "третье"]},
   {"kind": "big", "big": "P10 · P11", "chip": "Хюлькенберг · Бортолето",
    "say": "А в борьбе за седьмое место обе Ауди во второй тренировке опередили обе машины Хаас.",
    "hl": ["седьмое", "место"]},
   {"kind": "end", "tag": "Гран-при Абу-Даби · квалификация",
    "say": "Завтра квалификация. Во сколько она по вашему времени, смотрите на ЛапРадар.",
    "hl": ["вашему", "времени"]}
  ],
  "en": [
   {"kind": "title", "head": "Abu Dhabi Friday", "chip": "FP1 Verstappen · FP2 Norris",
    "say": "The last Friday of the season. Verstappen topped first practice, Norris took the second.",
    "hl": ["Verstappen", "Norris"]},
   {"kind": "big", "big": "1:25.178", "chip": "FP2 · Norris",
    "say": "Norris set a one twenty-five point one seven eight. Verstappen was just one hundred forty-one thousandths behind.",
    "hl": ["one", "hundred", "forty-one"]},
   {"kind": "big", "gh": "Second practice · top ten", "min": 6.0,
    "say": "Russell and Leclerc came next. Champion Antonelli was fifth, almost eight tenths off the top.",
    "hl": ["Antonelli", "fifth"]},
   {"kind": "big", "big": "1:26.381", "chip": "FP1 · Verstappen",
    "say": "In first practice Verstappen beat Leclerc by a quarter of a second. Reserve drivers were in four of the cars.",
    "hl": ["quarter", "second"]},
   {"kind": "big", "big": "456 : 456", "chip": "Red Bull and McLaren · fight for P3",
    "say": "For the Red Bull and McLaren fight over third, Friday ended level. Hadjar was sixth, Piastri seventh.",
    "hl": ["level", "third"]},
   {"kind": "big", "big": "P10 · P11", "chip": "Hulkenberg · Bortoleto",
    "say": "And in the fight for seventh, both Audis were ahead of both Haas cars in second practice.",
    "hl": ["seventh"]},
   {"kind": "end", "tag": "Abu Dhabi GP · qualifying",
    "say": "Qualifying is tomorrow. Check the start in your own time zone on LapRadar.",
    "hl": ["your", "own", "time", "zone"]}
  ]
 }
}
