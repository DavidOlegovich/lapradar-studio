# LapRadar League: Лас-Вегас открыт (неделя 2, 2026-W50), выпуск 7.12.2026. Факты с lapradar.com/api/league 7.12 04:55 UTC:
# неделя 1 Яс-Марина закрыта, чемпион Shevtsov 1:19.883 (pc-fp), 2-й MACTXEB +0.634, 3-й Владимир (телефон) +2.325, 8 игроков.
# Неделя 2 Лас-Вегас до пн 14.12 00:00 UTC, неделя 3 Сузука. Ботов в таблице не упоминаем.
_CV = {"type": "convoy", "at": 0.355, "v": 34, "n": 3}
_AT = 0.372
_SPH = -110

VIDEO = {
 "slug": "lapradar-league-las-vegas-open",
 "id": "lapradar-league-las-vegas-open",
 "track": "las-vegas",
 "theme": "vegas",
 "hq": {"cars": [["deepblue"], ["bluepink"], ["whiteblue"]]},
 "look": "cinema",
 "titles": {"ru": "LapRadar League: Лас-Вегас открыт", "en": "LapRadar League: Las Vegas is open"},
 "captions": {
  "ru": "Неделя на Яс-Марине закрыта, победил Shevtsov. Теперь ночной Лас-Вегас до следующего понедельника, бесплатно прямо в браузере #LapRadar #F1 #LasVegasGP #SimRacing #F1Game",
  "en": "Yas Marina week is done and Shevtsov won it. Now it's night-time Las Vegas until next Monday, free in your browser #LapRadar #F1 #LasVegasGP #SimRacing #F1Game"
 },
 "coverText": {"ru": {"head": "LapRadar League", "sub": "Лас-Вегас открыт"}, "en": {"head": "LapRadar League", "sub": "Las Vegas is open"}},
 "shots": [
  {"type": "side", "car": 0, "side": 8.8, "side2": 8.2, "h": 1.1, "h2": 1.3, "fw": 2.5, "fw2": -1.5, "look": 0.5, "ly": 1.1, "fov": 56, "neon": True, "sphere": {"show": "helmet", "s": 0.3, "y": 0.58}, "act": {**_CV, "at": 0.374, "v": 22}},
  {"type": "onboard", "car": 0, "fov": 70, "eh": 1.3, "ez": 0.05, "ty": 1.6, "lx": 6, "neon": True, "sphere": {"show": "swirl"}, "act": {**_CV, "at": 0.321, "v": 30}},
  {"type": "carorbit", "car": 0, "r": 11.5, "r2": 10.5, "h": 1.5, "h2": 2.1, "a0": 0.6, "a1": 1.2, "fov": 48, "ly": 0.9, "neon": True, "sphere": {"show": "helmet", "s": 0.28, "y": 0.56}, "act": {**_CV, "at": 0.37, "v": 22, "n": 1}},
  {"type": "orbit", "at": _AT, "tside": _SPH, "ly": 42, "r": 270, "r2": 235, "h": 18, "h2": 30, "a0": 0.15, "a1": 0.45, "fov": 50, "neon": True, "sphere": {"show": "lights", "t0": 3.9, "s": 0.55}, "act": {**_CV, "at": 0.36}},
  {"type": "onboard", "car": 1, "fov": 70, "eh": 1.3, "ez": 0.05, "ty": 1.6, "lx": 6, "neon": True, "sphere": {"show": "chequer"}, "act": {**_CV, "at": 0.34, "v": 32}},
  {"type": "orbit", "at": _AT, "tside": _SPH, "ly": 40, "r": 420, "r2": 400, "h": 120, "h2": 110, "a0": 0.3, "a1": 0.4, "fov": 50, "neon": True, "sphere": {"show": "helmet"}, "act": {**_CV, "at": 0.362}}
 ],
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.75, "a1": 1.75, "fov": 44, "neon": True, "sphere": {"show": "helmet"}, "act": {**_CV, "at": 0.366, "v": 1}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "neon": True, "sphere": {"show": "helmet"}, "act": {**_CV, "at": 0.368, "v": 1}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "ЛАС-ВЕГАС ОТКРЫТ", "chip": "LapRadar League · неделя 2",
    "say": "Ночной Лас-Вегас открыт. В ЛапРадар Лиг началась вторая неделя.",
    "hl": ["Лас-Вегас", "открыт"]},
   {"kind": "big", "big": "1:19.883", "chip": "Яс-Марина · победил Shevtsov",
    "say": "Первую неделю на Яс-Марине выиграл Шевцов с кругом одна девятнадцать восемьсот восемьдесят три.",
    "hl": ["выиграл"]},
   {"kind": "big", "big": "+0.634", "chip": "MACTXEB второй · Владимир третий",
    "say": "Второе место у игрока Мастхеб, он уступил шесть десятых. Третий Владимир, и он ехал с телефона.",
    "hl": ["с", "телефона"]},
   {"kind": "big", "big": "Лас-Вегас", "chip": "ночь · неон · Стрип",
    "say": "Теперь все начинают с нуля. Ночные улицы, неон и длинная прямая, где важна каждая точка торможения.",
    "hl": ["с", "нуля"]},
   {"kind": "big", "big": "7 дней", "chip": "до понедельника · дальше Сузука",
    "say": "Вегас открыт до следующего понедельника, а потом нас ждёт Сузука. Зачётов четыре, в таблицу идёт лучший круг.",
    "hl": ["Сузука"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Бесплатно и прямо в браузере. Заходи на ЛапРадар и выбирай ЛапРадар Лиг.",
    "hl": ["Бесплатно"]}
  ],
  "en": [
   {"kind": "title", "head": "LAS VEGAS IS OPEN", "chip": "LapRadar League · week 2",
    "say": "Night-time Las Vegas is open. Week two of LapRadar League has begun.",
    "hl": ["Las", "Vegas"]},
   {"kind": "big", "big": "1:19.883", "chip": "Yas Marina · Shevtsov wins",
    "say": "Shevtsov won week one at Yas Marina with a one nineteen point eight eight three.",
    "hl": ["won"]},
   {"kind": "big", "big": "+0.634", "chip": "MACTXEB 2nd · Vladimir 3rd",
    "say": "MACTXEB was second, six tenths back. Vladimir took third, and he was driving on a phone.",
    "hl": ["phone"]},
   {"kind": "big", "big": "Las Vegas", "chip": "night · neon · the Strip",
    "say": "Now everyone starts from zero. Night streets, neon and a long straight where every braking point counts.",
    "hl": ["zero"]},
   {"kind": "big", "big": "7 days", "chip": "until Monday · then Suzuka",
    "say": "Vegas is open until next Monday, then it's Suzuka. Four categories, and your best lap goes on the board.",
    "hl": ["Suzuka"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Free, right in your browser. Go to LapRadar and pick LapRadar League.",
    "hl": ["Free"]}
  ]
 }
}
