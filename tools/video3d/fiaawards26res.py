# Итоги FIA Awards 2026 в Шанхае (выпуск 12.12.2026). Антонелли получил кубок (GPblog, Sky Italia), отрыв 101 очко (GPblog);
# Mercedes 9-й кубок конструкторов (Sky Italia); Rookie of the Year Дрис Ван Лангендонк, 16 лет, ученик Ферстаппена, британская F4 и
# Formula Winter Series (GPblog NL, GPFans NL, F1Maximaal); чемпионы Эванс/Toyota WEC/Верляйн (Sky Italia, F1Chronicle);
# WMSC утвердил V8 с 2030 в Шанхае 10.12 (AutoRacing1, IANS, ClubS1). Action of the Year победителя не нашла, не упоминаем.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"MER": "#2dd4bf", "RBR": "#3b5bdb", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#e5e7eb", "ALP": "#f472b6"}
_D = [("ANT", "MER", "442"), ("VER", "RBR", "341"), ("RUS", "MER", "294"), ("NOR", "MCL", "284"), ("HAM", "FER", "283"),
      ("LEC", "FER", "262"), ("PIA", "MCL", "200"), ("HAD", "RBR", "130"), ("LAW", "RB", "91"), ("GAS", "ALP", "54")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": v} for t, tm, v in _D], "hi": ["ANT"]}
_TRO = [{"o": "vtrophy"}]
_DUO = lambda a, b: [{"o": "f1", "c": a, "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": b, "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "fia-awards-2026-shanghai-results",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["silver", "navy", "rosso", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "FIA Awards: Антонелли наконец с кубком", "en": "FIA Awards: Antonelli finally lifts the trophy"},
 "captions": {
  "ru": "Антонелли наконец поднял кубок чемпиона мира. А лучшим новичком года FIA назвала 16-летнего ученика Ферстаппена #LapRadar #F1 #Antonelli #FIAAwards #Mercedes",
  "en": "Antonelli finally lifted the world championship trophy. And the FIA's Rookie of the Year is a 16-year-old Verstappen protege #LapRadar #F1 #Antonelli #FIAAwards #Mercedes"
 },
 "shots": [
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "stage", "items": _DUO("papaya", "navy"), "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "halo", "car": 1, "act": {**_CV, "v": 28}},
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 30, "dist2": 34, "h": 12, "h2": 14, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "С кубком", "sub": "FIA Awards · Шанхай"}, "en": {"head": "Trophy lifted", "sub": "FIA Awards · Shanghai"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "FIA Awards", "chip": "Шанхай · итоги",
    "say": "В Шанхае прошла церемония Эф-И-А. Впервые в Китае наградили чемпионов всех серий.",
    "hl": ["впервые"]},
   {"kind": "big", "big": "Антонелли", "chip": "кубок чемпиона мира",
    "say": "Кими Антонелли наконец поднял кубок чемпиона мира. Самый молодой чемпион в истории, сто одно очко отрыва от Ферстаппена.",
    "hl": ["наконец"]},
   {"kind": "big", "big": "9-й титул", "chip": "Mercedes · Кубок конструкторов",
    "say": "Мерседес получил кубок конструкторов, это девятый такой титул команды.",
    "hl": ["девятый"]},
   {"kind": "big", "big": "16 лет", "chip": "новичок года · Ван Лангендонк",
    "say": "Новичком года стал шестнадцатилетний бельгиец Дрис Ван Лангендонк. Ученик Ферстаппена в первый же сезон выиграл два чемпионата.",
    "hl": ["Ферстаппена"]},
   {"kind": "big", "big": "Эванс · Toyota · Верляйн", "chip": "чемпионы WRC · WEC · Формулы E",
    "say": "Награды получили и другие чемпионы: Эванс в ралли, Тойота в гонках на выносливость, Верляйн в Формуле E.",
    "hl": ["другие", "чемпионы"]},
   {"kind": "big", "big": "V8 в 2030", "chip": "утверждено в Шанхае",
    "say": "А на этой неделе там же, в Шанхае, Эф-И-А окончательно утвердила возвращение моторов V8 с двадцать тридцатого года.",
    "hl": ["V8"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Сезон официально закрыт. Межсезонье на ЛапРадар.",
    "hl": ["закрыт"]}
  ],
  "en": [
   {"kind": "title", "head": "FIA Awards", "chip": "Shanghai · results",
    "say": "The FIA's awards night took place in Shanghai, the first time China has crowned the champions of every series.",
    "hl": ["first", "time"]},
   {"kind": "big", "big": "Antonelli", "chip": "world championship trophy",
    "say": "Kimi Antonelli finally lifted the world championship trophy. The youngest champion ever, a hundred and one points clear of Verstappen.",
    "hl": ["finally"]},
   {"kind": "big", "big": "9th title", "chip": "Mercedes · Constructors'",
    "say": "Mercedes collected the constructors' trophy, the team's ninth.",
    "hl": ["ninth"]},
   {"kind": "big", "big": "Age 16", "chip": "Rookie of the Year · Van Langendonck",
    "say": "Rookie of the Year is sixteen-year-old Belgian Dries Van Langendonck. Verstappen's protege won two titles in his first season.",
    "hl": ["Verstappen's"]},
   {"kind": "big", "big": "Evans · Toyota · Wehrlein", "chip": "WRC · WEC · Formula E champions",
    "say": "The other champions were honoured too: Evans in rallying, Toyota in endurance, Wehrlein in Formula E.",
    "hl": ["other", "champions"]},
   {"kind": "big", "big": "V8 in 2030", "chip": "approved in Shanghai",
    "say": "And earlier this week, also in Shanghai, the FIA formally approved the return of V8 engines from twenty thirty.",
    "hl": ["V8"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "The season is officially over. Off-season on LapRadar.",
    "hl": ["officially", "over"]}
  ]
 }
}
