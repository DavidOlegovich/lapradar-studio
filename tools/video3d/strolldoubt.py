# Стролл может пропустить финал в Абу-Даби: травма спины с FP2 в Катаре, сход (14-й в сезоне, повторение рекорда), штраф Aston Martin. Выпуск 1.12.2026.
# Факты: RacingNews365 и Crash.net (29–30.11: спина с FP2, сход, 14-й сход сезона), Yahoo и Speedcafe (повторение рекорда по сходам за сезон,
# возможные замены Джак Кроуфорд и Стоффель Вандорн), PlanetF1 и Lente Desportiva (штраф €30 000, €20 000 условно на 12 месяцев, опасный пит-стоп).
# Look cinema v3, Яс-Марина в сумерках (dusk). Машины (VIDEO.hq.cars, цвета команд без логотипов): 0 и 1 зелёные (Aston Martin), 2 серебро
_AMR = ["green"]
_MER = ["silver"]
_CV = {"type": "convoy", "at": 0.03, "v": 24, "n": 3}

VIDEO = {
 "slug": "stroll-abu-dhabi-doubt-2026",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": [_AMR, _AMR, _MER], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Стролл может пропустить финал в Абу-Даби", "en": "Stroll could miss the Abu Dhabi finale"},
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {"type": "follow", "at": 0.3}},
  {"type": "carorbit", "car": 0, "r": 9.5, "r2": 8.5, "h": 1.4, "h2": 1.9, "a0": 0.6, "a1": 1.3, "fov": 46, "ly": 0.9,
   "act": {**_CV, "at": 0.04, "v": 18}},
  {"type": "side", "car": 0, "side": 4.5, "side2": 4.2, "h": 0.9, "h2": 1.0, "fw": 2.0, "fw2": -1.0, "look": 0.5, "ly": 1.0, "fov": 54, "act": {**_CV, "at": "straight", "v": 18}},
  {"type": "chase", "car": 0, "dist": 12, "dist2": 9, "h": 4.5, "h2": 3.5, "side": 3, "side2": 1, "look": 30, "drop": 2.5,
   "act": {"type": "pit", "car": 0, "box": 0.35}},
  {"type": "stage", "items": [{"o": "f1", "c": "green", "s": 1.0}], "bg": "blue", "r": 12, "r2": 11, "h": 2.4, "h2": 2.8, "a0": -0.8, "a1": 0.3, "spin": 0.25, "ly": 0.9},
  {"type": "fly", "from": 0.0, "to": 0.08, "h": 60, "h2": 140, "side": -40, "ahead": 260}
 ],
 "coverText": {"ru": {"head": "Стролл под вопросом", "sub": "Финал в Абу-Даби может пройти без него"}, "en": {"head": "Stroll in doubt", "sub": "He could miss the Abu Dhabi finale"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.75, "a1": 1.75, "fov": 44, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}}},
  {"name": "car", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": [{"o": "f1", "c": "green", "s": 1.3}], "bg": "gold", "r": 12.5, "h": 2.6, "a0": 0.9, "spin": 0, "ly": 0.9, "beams": False}},
  {"name": "pack", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "car": 0, "dist": 10, "h": 3.4, "side": -2, "look": 30, "drop": 2, "fov": 46, "act": {"type": "follow", "at": 0.3}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "СТРОЛЛ МОЖЕТ ПРОПУСТИТЬ ФИНАЛ", "chip": "Абу-Даби под вопросом",
    "say": "Лэнс Стролл может пропустить финал сезона в Абу-Даби. Всё из-за спины.",
    "hl": ["пропустить", "спины"]},
   {"kind": "big", "big": "FP2", "chip": "спина болит с пятницы в Катаре",
    "say": "Спину он повредил во второй практике в Катаре и мучился весь уик-энд. Поедет ли в Абу-Даби, неясно.",
    "hl": ["второй практике", "весь уик-энд"]},
   {"kind": "big", "big": "14", "chip": "сходов за сезон · повторение рекорда",
    "say": "В гонке Стролл сошёл. Это его четырнадцатый сход в сезоне, повторение рекорда Формулы один.",
    "hl": ["четырнадцатый", "рекорда"]},
   {"kind": "big", "big": "€30 000", "chip": "штраф Aston Martin · €20 000 условно",
    "say": "А Астон Мартин оштрафовали на тридцать тысяч евро за опасный пит-стоп. Двадцать тысяч из них условно.",
    "hl": ["тридцать тысяч", "пит-стоп"]},
   {"kind": "list", "head": "Кто может заменить", "items": ["Джак Кроуфорд", "Стоффель Вандорн"],
    "say": "Если Стролл не сможет ехать, шанс получит резервист: американец Джак Кроуфорд или Стоффель Вандорн.",
    "hl": ["Кроуфорд", "Вандорн"]},
   {"kind": "end", "tag": "Абу-Даби на LapRadar",
    "say": "Кто сядет в машину, узнаете на ЛапРадар. Время гонки проверьте в своём часовом поясе."}
  ],
  "en": [
   {"kind": "title", "head": "STROLL COULD MISS THE FINALE", "chip": "Abu Dhabi in doubt",
    "say": "Lance Stroll could miss the season finale in Abu Dhabi. The problem is his back.",
    "hl": ["miss", "back"]},
   {"kind": "big", "big": "FP2", "chip": "back pain since Friday in Qatar",
    "say": "He hurt his back in second practice in Qatar and struggled all weekend. Abu Dhabi is unclear.",
    "hl": ["second practice", "all weekend"]},
   {"kind": "big", "big": "14", "chip": "retirements this season · equals the record",
    "say": "Stroll retired from the race. That is his fourteenth retirement of the season, equalling the Formula one record.",
    "hl": ["fourteenth", "record"]},
   {"kind": "big", "big": "€30,000", "chip": "Aston Martin fine · €20,000 suspended",
    "say": "And Aston Martin was fined thirty thousand euros for an unsafe pit stop. Twenty thousand is suspended.",
    "hl": ["thirty thousand", "pit stop"]},
   {"kind": "list", "head": "Who could step in", "items": ["Jak Crawford", "Stoffel Vandoorne"],
    "say": "If Stroll can't race, a reserve gets the chance: American Jak Crawford or Stoffel Vandoorne.",
    "hl": ["Crawford", "Vandoorne"]},
   {"kind": "end", "tag": "Abu Dhabi on LapRadar",
    "say": "Find out who drives on LapRadar. Check the race time in your own time zone."}
  ]
 }
}
