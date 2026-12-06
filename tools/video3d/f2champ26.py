# Чемпион Формулы 2 2026: Алекс Данн (Ирландия, Rodin Motorsport). Перед основной гонкой в Абу-Даби (6.12) он вёл 223:220.
# Цолов (Campos) плохо стартовал и на первом круге в 1-м повороте получил удар от Мари Бойи, сход с повреждениями. Титул решился сразу.
# Цолов выиграл 6 гонок за первые 7 этапов. Данн провёл в Ф2 второй сезон. Источники: The Race, Autosport, Motorsport Week, Pit Debrief (6.12.2026).
# Машины условные, без ливрей и логотипов.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_TRO = [{"o": "vtrophy"}]

VIDEO = {
 "slug": "f2-2026-champion-dunne",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["green", "silver", "navy", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Данн чемпион Формулы 2", "en": "Dunne is the Formula 2 champion"},
 "captions": {
  "ru": "Титул решился в первом повороте: Цолов сошёл, Алекс Данн чемпион Формулы 2 #LapRadar #F2 #Formula2 #Dunne #AbuDhabiGP",
  "en": "Settled at Turn 1: Tsolov is out and Alex Dunne is the Formula 2 champion #LapRadar #F2 #Formula2 #Dunne #AbuDhabiGP"
 },
 "shots": [
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 1, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "chase", "car": 1, "dist": 13, "dist2": 11.5, "h": 4.2, "h2": 3.8, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV, "v": 30}},
  {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Данн чемпион", "sub": "Формула 2 · 2026"}, "en": {"head": "Dunne champion", "sub": "Formula 2 · 2026"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}},
  {"name": "trophy", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": _TRO, "bg": "gold", "r": 9, "h": 2.4, "a0": 0.3, "spin": 0, "ly": 1.0, "beams": False}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Данн чемпион", "chip": "Формула 2 · 2026",
    "say": "Алекс Данн чемпион Формулы 2. Ирландец из Родин Моторспорт взял титул в последней гонке сезона.",
    "hl": ["чемпион"]},
   {"kind": "big", "big": "223 : 220", "chip": "Данн · Цолов перед гонкой",
    "say": "В основную гонку в Абу-Даби он вышел с преимуществом всего в три очка над Николой Цоловым.",
    "hl": ["три", "очка"]},
   {"kind": "big", "big": "Поворот 1", "chip": "Цолов сходит",
    "say": "Но всё решилось в первом повороте. Цолов плохо стартовал, а потом в него врезался Мари Бойя.",
    "hl": ["первом", "повороте"]},
   {"kind": "big", "big": "Круг 1", "chip": "сход Цолова",
    "say": "Машина Цолова получила серьёзные повреждения, и он сошёл на первом же круге. Данн стал чемпионом, что бы ни случилось дальше.",
    "hl": ["сошёл"]},
   {"kind": "big", "big": "6 побед", "chip": "Цолов · первые 7 этапов",
    "say": "Жестокий финал для Цолова: в начале сезона он выиграл шесть гонок за семь этапов.",
    "hl": ["шесть", "гонок"]},
   {"kind": "end", "tag": "Формула 2 · итоги сезона",
    "say": "Все итоги Формулы два и Формулы три смотрите на ЛапРадар.",
    "hl": ["итоги"]}
  ],
  "en": [
   {"kind": "title", "head": "Dunne champion", "chip": "Formula 2 · 2026",
    "say": "Alex Dunne is the Formula 2 champion. The Irish Rodin Motorsport driver sealed it in the final race of the year.",
    "hl": ["champion"]},
   {"kind": "big", "big": "223 : 220", "chip": "Dunne · Tsolov before the race",
    "say": "He started the Abu Dhabi feature race just three points ahead of Nikola Tsolov.",
    "hl": ["three", "points"]},
   {"kind": "big", "big": "Turn 1", "chip": "Tsolov out",
    "say": "It was over at the first corner. Tsolov made a slow start and was then hit by Mari Boya.",
    "hl": ["first", "corner"]},
   {"kind": "big", "big": "Lap 1", "chip": "Tsolov retires",
    "say": "The damage ended Tsolov's race on the opening lap, and Dunne was champion whatever happened next.",
    "hl": ["opening", "lap"]},
   {"kind": "big", "big": "6 wins", "chip": "Tsolov · first 7 rounds",
    "say": "A brutal end for Tsolov, who won six races in the first seven rounds of the season.",
    "hl": ["six", "races"]},
   {"kind": "end", "tag": "Formula 2 · season review",
    "say": "Find all the Formula 2 and Formula 3 results on LapRadar.",
    "hl": ["results"]}
  ]
 }
}
