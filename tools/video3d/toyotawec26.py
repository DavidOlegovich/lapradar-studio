# WEC 2026: Toyota (выпуск 12.12.2026). Ле-Ман выиграла #7 Кобаяси/Конвей/де Врис (FIA, GDN); 8-й кубок производителей дублем в
# Барселоне (TimesLive, BusinessDay, Cyprus Mail); титул #8 в Монце 8.11 с 11-м местом (Racer, GDN); Буэми и Хартли по 5 титулов, рекорд WEC
# (Autosport, GDN); 66 часов, 8 этапов, 7 стран, 4 континента (Racer). Число титулов Хиракавы источники расходятся, не называем.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"MER": "#2dd4bf", "RBR": "#3b5bdb", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#e5e7eb", "ALP": "#f472b6"}
_D = [("ANT", "MER", "442"), ("VER", "RBR", "341"), ("RUS", "MER", "294"), ("NOR", "MCL", "284"), ("HAM", "FER", "283"),
      ("LEC", "FER", "262"), ("PIA", "MCL", "200"), ("HAD", "RBR", "130"), ("LAW", "RB", "91"), ("GAS", "ALP", "54")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": v} for t, tm, v in _D], "hi": ["ANT"]}
_TRO = [{"o": "vtrophy"}]
_DUO = lambda a, b: [{"o": "f1", "c": a, "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": b, "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "wec-2026-toyota-double-buemi-hartley-record",
 "track": "monza",
 "theme": "dusk",
 "hq": {"cars": ["red", "#f3f4f6", "red", "#f3f4f6"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "WEC 2026: Toyota вернулась, у Буэми и Хартли рекорд", "en": "WEC 2026: Toyota is back, Buemi and Hartley set a record"},
 "captions": {
  "ru": "Победа в Ле-Мане, оба титула и рекорд. Буэми и Хартли стали пятикратными чемпионами, больше нет ни у кого в истории WEC #LapRadar #WEC #LeMans #Toyota #Endurance",
  "en": "A Le Mans win, both titles and a record. Buemi and Hartley are now five-time champions, more than anyone in WEC history #LapRadar #WEC #LeMans #Toyota #Endurance"
 },
 "shots": [
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "stage", "items": _DUO("red", "#f3f4f6"), "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "halo", "car": 1, "act": {**_CV, "v": 28}},
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 30, "dist2": 34, "h": 12, "h2": 14, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "5 титулов", "sub": "рекорд WEC"}, "en": {"head": "5 titles", "sub": "a WEC record"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Итоги года в WEC", "chip": "чемпионат мира на выносливость",
    "say": "Итоги года в гонках на выносливость. После тяжёлого прошлого сезона Тойота вернулась на вершину.",
    "hl": ["вернулась"]},
   {"kind": "big", "big": "Ле-Ман", "chip": "победа машины номер 7",
    "say": "Главную гонку года, двадцать четыре часа Ле-Мана, выиграла Тойота номер семь, Кобаяси, Конвей и де Врис.",
    "hl": ["Ле-Мана"]},
   {"kind": "big", "big": "8-й титул", "chip": "Кубок производителей · Барселона",
    "say": "Кубок производителей Тойота оформила дублем в Барселоне за гонку до конца. Это её восьмой такой титул.",
    "hl": ["восьмой"]},
   {"kind": "big", "big": "Монца", "chip": "титул у машины номер 8",
    "say": "Личный титул решился в Монце. Буэми, Хартли и Хиракава доехали одиннадцатыми, и этого хватило.",
    "hl": ["одиннадцатыми"]},
   {"kind": "big", "big": "5 титулов", "chip": "Буэми и Хартли",
    "say": "Для Буэми и Хартли это пятый титул чемпионов мира. Больше нет ни у кого в истории WEC.",
    "hl": ["больше", "нет"]},
   {"kind": "big", "big": "66 часов", "chip": "8 гонок · 7 стран",
    "say": "Всего за сезон шестьдесят шесть часов гонок, восемь этапов в семи странах на четырёх континентах.",
    "hl": ["шестьдесят", "шесть"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Больше автоспорта, не только Формулы один, на ЛапРадар.",
    "hl": ["не", "только"]}
  ],
  "en": [
   {"kind": "title", "head": "The year in WEC", "chip": "World Endurance Championship",
    "say": "The year in endurance racing. After a tough season last time, Toyota are back on top.",
    "hl": ["back", "on", "top"]},
   {"kind": "big", "big": "Le Mans", "chip": "win for the number 7",
    "say": "The biggest race of the year, the Le Mans 24 Hours, went to the number seven Toyota of Kobayashi, Conway and de Vries.",
    "hl": ["Le", "Mans"]},
   {"kind": "big", "big": "8th title", "chip": "manufacturers · Barcelona",
    "say": "Toyota sealed the manufacturers' title with a one-two in Barcelona with a round to spare. It's their eighth.",
    "hl": ["eighth"]},
   {"kind": "big", "big": "Monza", "chip": "title for the number 8",
    "say": "The drivers' title was settled at Monza. Buemi, Hartley and Hirakawa finished eleventh and that was enough.",
    "hl": ["eleventh"]},
   {"kind": "big", "big": "5 titles", "chip": "Buemi and Hartley",
    "say": "For Buemi and Hartley it's a fifth world title. No one in WEC history has more.",
    "hl": ["No", "one"]},
   {"kind": "big", "big": "66 hours", "chip": "8 races · 7 countries",
    "say": "In all, sixty-six hours of racing, eight rounds in seven countries on four continents.",
    "hl": ["sixty-six"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "More motorsport beyond Formula One on LapRadar.",
    "hl": ["beyond"]}
  ]
 }
}
