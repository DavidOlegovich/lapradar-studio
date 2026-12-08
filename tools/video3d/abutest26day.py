# Итоги теста в Абу-Даби 8.12.2026 (выпуск 8.12 вечер): Хаджар 1:24.870, 113 кругов, улучшился в конце дня; Норрис +0.582
# (1:25.452, ехал после обеда вместо Пиастри); Вести (Mercedes) 1:25.476; Иваса (Red Bull) 1:25.506; Пиастри 5-й 1:25.568.
# Ферстаппен тест пропустил; у Ferrari проблемы у Леклера и Хэмилтона. Источники: GPblog, Grande Premio, Crash.net (8.12.2026).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_TRIO = [{"o": "f1", "c": "navy", "s": 1.0, "x": 0, "z": -0.6}, {"o": "f1", "c": "papaya", "s": 1.0, "x": -3.2, "ry": 0.3}, {"o": "f1", "c": "silver", "s": 1.0, "x": 3.2, "ry": -0.3}]

VIDEO = {
 "slug": "abu-dhabi-2026-post-season-test-results",
 "track": "yas-island",
 "theme": "day",
 "hq": {"cars": ["navy", "papaya", "silver", "navy"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Итоги теста в Абу-Даби: Хаджар быстрее всех", "en": "Abu Dhabi test: Hadjar ends the year on top"},
 "captions": {
  "ru": "Последний день Формулы 1 в 2026 году. Хаджар обошёл Норриса в конце теста, Ферстаппен не приехал, у Ferrari снова проблемы #LapRadar #F1 #Hadjar #RedBull #F1Testing",
  "en": "The last day of F1 in 2026. Hadjar beat Norris late in the test, Verstappen sat it out and Ferrari had trouble again #LapRadar #F1 #Hadjar #RedBull #F1Testing"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 1, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 2, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "stage", "items": _TRIO, "bg": "gold", "r": 13.5, "r2": 12, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "1:24.870", "sub": "Хаджар · итоги теста"}, "en": {"head": "1:24.870", "sub": "Hadjar · test results"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Итоги теста", "chip": "Абу-Даби · последний день года",
    "say": "Последний день Формулы один в этом году закончился. Быстрее всех на тесте в Абу-Даби Исак Хаджар.",
    "hl": ["Хаджар"]},
   {"kind": "big", "big": "1:24.870", "chip": "Хаджар · 113 кругов",
    "say": "Хаджар проехал сто тринадцать кругов и лучшее время показал уже в конце дня.",
    "hl": ["в", "конце", "дня"]},
   {"kind": "big", "big": "+0.582", "chip": "Норрис второй",
    "say": "Норрис второй. Утром за Макларен ездил Пиастри, а после обеда за руль сел Ландо.",
    "hl": ["Норрис"]},
   {"kind": "big", "big": "P3 · P4", "chip": "Вести · Иваса",
    "say": "Третий Фредерик Вести из Мерседеса, четвёртый Аюму Иваса во второй машине Ред Булла. Пиастри в итоге пятый.",
    "hl": ["Вести", "Иваса"]},
   {"kind": "big", "big": "Ferrari", "chip": "проблемы у Леклера и Хэмилтона",
    "say": "У Феррари тяжёлый день, технические проблемы были и у Леклера, и у Хэмилтона. А Ферстаппен на тест не приехал.",
    "hl": ["тяжёлый", "день"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Теперь до зимних тестов машины на трассу не выйдут. Все новости межсезонья на ЛапРадар.",
    "hl": ["межсезонья"]}
  ],
  "en": [
   {"kind": "title", "head": "Test results", "chip": "Abu Dhabi · last day of the year",
    "say": "Formula One's last day of the year is done. Isack Hadjar was quickest at the Abu Dhabi test.",
    "hl": ["Hadjar"]},
   {"kind": "big", "big": "1:24.870", "chip": "Hadjar · 113 laps",
    "say": "Hadjar did a hundred and thirteen laps and set his best time late in the day.",
    "hl": ["late"]},
   {"kind": "big", "big": "+0.582", "chip": "Norris second",
    "say": "Norris was second. Piastri drove the McLaren in the morning and Lando took over after lunch.",
    "hl": ["Norris"]},
   {"kind": "big", "big": "P3 · P4", "chip": "Vesti · Iwasa",
    "say": "Mercedes reserve Frederik Vesti was third and Ayumu Iwasa fourth in the second Red Bull. Piastri ended up fifth.",
    "hl": ["Vesti", "Iwasa"]},
   {"kind": "big", "big": "Ferrari", "chip": "trouble for Leclerc and Hamilton",
    "say": "A tough day for Ferrari, with technical problems for both Leclerc and Hamilton. Verstappen skipped the test.",
    "hl": ["tough", "day"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "The cars won't run again until winter testing. Off-season news on LapRadar.",
    "hl": ["Off-season"]}
  ]
 }
}
