# Тест в Абу-Даби 8.12.2026, утренняя сессия (выпуск 8.12): Пиастри 1:25.568 (54 круга за 3 часа), Леклер +0.912,
# остановился у въезда на пит-лейн через ~9 минут (проблема с мотором), Форнароли (McLaren, молодой пилот) 3-й +1.032,
# Бортолето 5-й (Audi), Сайнс 6-й (Williams). Боевые пилоты пробуют прототипы шин Pirelli 2027, молодые катаются на машинах 2026.
# Источники: PlanetF1, Speedweek, AutoRacing1 (8.12.2026).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_TRIO = [{"o": "f1", "c": "papaya", "s": 1.0, "x": 0, "z": -0.6}, {"o": "f1", "c": "red", "s": 1.0, "x": -3.2, "ry": 0.3}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 3.2, "ry": -0.3}]

VIDEO = {
 "slug": "abu-dhabi-2026-post-season-test-morning",
 "track": "yas-island",
 "theme": "day",
 "hq": {"cars": ["papaya", "red", "papaya", "silver"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Тест в Абу-Даби: Пиастри быстрее всех утром", "en": "Abu Dhabi test: Piastri quickest in the morning"},
 "captions": {
  "ru": "Сезон закончился, а машины снова на трассе. Утром на тесте в Абу-Даби Пиастри почти на секунду быстрее всех, Леклер встал уже через девять минут #LapRadar #F1 #AbuDhabiGP #Piastri #F1Testing",
  "en": "The season is over but the cars are back out. Piastri led the Abu Dhabi test morning by almost a second, while Leclerc stopped after nine minutes #LapRadar #F1 #AbuDhabiGP #Piastri #F1Testing"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 1, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 2, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "stage", "items": _TRIO, "bg": "gold", "r": 13.5, "r2": 12, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "1:25.568", "sub": "Пиастри · тест утром"}, "en": {"head": "1:25.568", "sub": "Piastri · test morning"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Тест в Абу-Даби", "chip": "утренняя сессия",
    "say": "Сезон закончился, а машины снова на трассе. В Абу-Даби идёт последний тест года.",
    "hl": ["последний", "тест"]},
   {"kind": "big", "big": "1:25.568", "chip": "Пиастри · 54 круга",
    "say": "Утром быстрее всех Оскар Пиастри. Он проехал пятьдесят четыре круга.",
    "hl": ["Пиастри"]},
   {"kind": "big", "big": "+0.912", "chip": "Леклер второй",
    "say": "Леклер второй, почти секунда отставания. Его Феррари встала у пит-лейна уже через девять минут.",
    "hl": ["девять", "минут"]},
   {"kind": "big", "big": "+1.032", "chip": "Форнароли третий",
    "say": "Третий Леонардо Форнароли, молодой пилот Макларена. Бортолето пятый, Сайнс шестой.",
    "hl": ["Форнароли"]},
   {"kind": "big", "big": "Шины 2027", "chip": "прототипы Pirelli",
    "say": "Боевые пилоты пробуют прототипы шин на следующий сезон, а молодые набирают круги на нынешних машинах. Так что время здесь не главное.",
    "hl": ["не", "главное"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Вечером расскажем, чем закончился день. Итоги теста на ЛапРадар.",
    "hl": ["Вечером"]}
  ],
  "en": [
   {"kind": "title", "head": "Abu Dhabi test", "chip": "morning session",
    "say": "The season is over, but the cars are back out. The last test of the year is under way in Abu Dhabi.",
    "hl": ["last", "test"]},
   {"kind": "big", "big": "1:25.568", "chip": "Piastri · 54 laps",
    "say": "Oscar Piastri was quickest in the morning, with fifty-four laps.",
    "hl": ["Piastri"]},
   {"kind": "big", "big": "+0.912", "chip": "Leclerc second",
    "say": "Leclerc was second, almost a second back. His Ferrari stopped at the pit entry after just nine minutes.",
    "hl": ["nine", "minutes"]},
   {"kind": "big", "big": "+1.032", "chip": "Fornaroli third",
    "say": "McLaren young driver Leonardo Fornaroli was third. Bortoleto fifth, Sainz sixth.",
    "hl": ["Fornaroli"]},
   {"kind": "big", "big": "2027 tyres", "chip": "Pirelli prototypes",
    "say": "Race drivers are trying next year's prototype tyres and young drivers are getting laps in this year's cars. So lap times aren't the point.",
    "hl": ["aren't", "the", "point"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "We'll bring you the full day tonight. Test results on LapRadar.",
    "hl": ["tonight"]}
  ]
 }
}
