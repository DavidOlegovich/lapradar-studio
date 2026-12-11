# FIA Awards 2026 анонс (выпуск 11.12.2026). Церемония 12.12 в Шанхае, впервые в Китае (FIA, GPblog, Shanghai gov).
# Антонелли взял титул 1.11 в Мехико, кубок не получил; FIA отказала F1 привезти кубок для фото (GPblog, GPFans, RN365).
# Традиция: кубок только на церемонии FIA (GPFans, RN365). Норрис перестаёт быть действующим чемпионом на церемонии (RN365);
# копию чемпион оплачивает сам (Crash). Трансляция на YouTube FIA (FIA). Время по городам не называем.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"MER": "#2dd4bf", "RBR": "#3b5bdb", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#e5e7eb", "ALP": "#f472b6"}
_D = [("ANT", "MER", "442"), ("VER", "RBR", "341"), ("RUS", "MER", "294"), ("NOR", "MCL", "284"), ("HAM", "FER", "283"),
      ("LEC", "FER", "262"), ("PIA", "MCL", "200"), ("HAD", "RBR", "130"), ("LAW", "RB", "91"), ("GAS", "ALP", "54")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": v} for t, tm, v in _D], "hi": ["ANT"]}
_TRO = [{"o": "vtrophy"}]
_DUO = lambda a, b: [{"o": "f1", "c": a, "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": b, "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "fia-awards-2026-shanghai-preview",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["silver", "navy", "rosso", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Антонелли наконец получит кубок: FIA Awards в Шанхае", "en": "Antonelli finally gets the trophy: FIA Awards in Shanghai"},
 "captions": {
  "ru": "Чемпионом Антонелли стал ещё 1 ноября, а настоящий кубок увидит только завтра. FIA Awards впервые пройдут в Китае #LapRadar #F1 #Antonelli #FIAAwards #Mercedes",
  "en": "Antonelli became champion on 1 November but only gets the real trophy tomorrow. The FIA Awards head to China for the first time #LapRadar #F1 #Antonelli #FIAAwards #Mercedes"
 },
 "shots": [
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "stage", "items": _DUO("papaya", "navy"), "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "halo", "car": 1, "act": {**_CV, "v": 28}},
  {"type": "chase", "car": 0, "dist": 30, "dist2": 34, "h": 12, "h2": 14, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "12 декабря", "sub": "Антонелли получит кубок"}, "en": {"head": "12 December", "sub": "Antonelli gets the trophy"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "FIA Awards", "chip": "Шанхай · 12 декабря",
    "say": "Завтра Кими Антонелли наконец возьмёт в руки кубок чемпиона мира.",
    "hl": ["кубок", "чемпиона"]},
   {"kind": "big", "big": "1 ноября", "chip": "титул в Мехико · без кубка",
    "say": "Чемпионом он стал ещё первого ноября в Мехико, но кубка там не было. Эф-И-А отказалась привезти его даже для фото.",
    "hl": ["отказалась"]},
   {"kind": "big", "big": "Традиция", "chip": "кубок только на гала-вечере",
    "say": "По традиции кубок чемпиона вручают только на церемонии Эф-И-А в конце года, а не на гонке.",
    "hl": ["по", "традиции"]},
   {"kind": "big", "big": "Шанхай", "chip": "впервые в Китае",
    "say": "В этом году церемония впервые пройдёт в Китае, в Шанхае. Награды получат чемпионы всех серий Эф-И-А.",
    "hl": ["впервые"]},
   {"kind": "big", "big": "Норрис → Антонелли", "chip": "кубок передают из рук в руки",
    "say": "Только на этой церемонии Норрис перестанет быть действующим чемпионом и передаст кубок Антонелли. А копию домой чемпион заказывает за свой счёт.",
    "hl": ["за", "свой", "счёт"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Трансляция будет на ютуб-канале Эф-И-А. А итоги церемонии расскажем на ЛапРадар.",
    "hl": ["итоги"]}
  ],
  "en": [
   {"kind": "title", "head": "FIA Awards", "chip": "Shanghai · 12 December",
    "say": "Tomorrow Kimi Antonelli finally gets his hands on the world championship trophy.",
    "hl": ["trophy"]},
   {"kind": "big", "big": "1 November", "chip": "title in Mexico · no trophy",
    "say": "He became champion on the first of November in Mexico City, but the trophy wasn't there. The FIA wouldn't even bring it for photos.",
    "hl": ["wouldn't"]},
   {"kind": "big", "big": "Tradition", "chip": "trophy only at the gala",
    "say": "By tradition the champion's trophy is only handed over at the FIA's end-of-year ceremony, never at a race.",
    "hl": ["tradition"]},
   {"kind": "big", "big": "Shanghai", "chip": "first time in China",
    "say": "This year the ceremony is in China for the first time, in Shanghai, with champions from every FIA series.",
    "hl": ["first", "time"]},
   {"kind": "big", "big": "Norris → Antonelli", "chip": "the trophy changes hands",
    "say": "Only then does Norris stop being reigning champion and hand the trophy over. If Antonelli wants a copy at home, he pays for it himself.",
    "hl": ["pays"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "It's streamed on the FIA YouTube channel, and we'll bring you the highlights on LapRadar.",
    "hl": ["highlights"]}
  ]
 }
}
