# LapRadar League: вторая неделя на ночном Лас-Вегасе (ролик без статьи). Выпуск 6.12.2026.
# Факты с lapradar.com/api/game/week и /api/league 6.12.2026: неделя 1 (2026-W49) Яс-Марина, лидер Shevtsov 1:19.883,
# итоги и смена трассы в понедельник 7.12 00:00 UTC, неделя 2 (2026-W50) Лас-Вегас. Зачётов четыре, вход через Google/Telegram/логин.
# Слово «лига» только в названии бренда. Look cinema, ночной Вегас с неоном и Sphere (своя графика, без логотипов).
_CV = {"type": "convoy", "at": 0.355, "v": 34, "n": 3}
_AT = 0.372
_SPH = -110

VIDEO = {
 "slug": "lapradar-league-week2-las-vegas",
 "id": "lapradar-league-week2-las-vegas",
 "track": "las-vegas",
 "theme": "vegas",
 "hq": {"cars": [["deepblue"], ["bluepink"], ["whiteblue"]]},
 "look": "cinema",
 "titles": {"ru": "LapRadar League: неделя 2 в Лас-Вегасе", "en": "LapRadar League: week 2 in Las Vegas"},
 "captions": {
  "ru": "Яс-Марина закрывается в понедельник, дальше ночной Лас-Вегас. Успей обойти лидера, игра бесплатная прямо в браузере #LapRadar #F1 #LasVegasGP #SimRacing #F1Game",
  "en": "Yas Marina closes on Monday, then it's night-time Las Vegas. Beat the leader first, it's free in your browser #LapRadar #F1 #LasVegasGP #SimRacing #F1Game"
 },
 "coverText": {"ru": {"head": "LapRadar League", "sub": "неделя 2 · Лас-Вегас"}, "en": {"head": "LapRadar League", "sub": "week 2 · Las Vegas"}},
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
   {"kind": "title", "head": "LAPRADAR LEAGUE", "chip": "неделя 2 · Лас-Вегас",
    "say": "Новая трасса в ЛапРадар Лиг: со следующей недели гоняем по ночному Лас-Вегасу.",
    "hl": ["Лас-Вегасу"]},
   {"kind": "big", "big": "1:19.883", "chip": "Яс-Марина · лидер Shevtsov",
    "say": "А пока на Яс-Марине лидирует Шевцов с кругом одна девятнадцать восемьсот восемьдесят три.",
    "hl": ["лидирует"]},
   {"kind": "big", "big": "ПН 00:00 UTC", "chip": "итоги недели",
    "say": "Обойти его можно до понедельника. В полночь по всемирному времени подведём итоги и откроем Вегас.",
    "hl": ["до", "понедельника"]},
   {"kind": "big", "big": "Лас-Вегас", "chip": "ночь · неон · Стрип",
    "say": "Ночные улицы, неон и длинная прямая по Стрипу. Здесь важна каждая точка торможения.",
    "hl": ["торможения"]},
   {"kind": "big", "big": "4 зачёта", "chip": "ПК · телефон · кокпит · сзади",
    "say": "Зачётов четыре: компьютер или телефон, вид из кокпита или сзади. В таблицу идёт лучший круг.",
    "hl": ["лучший", "круг"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Бесплатно и прямо в браузере. Заходи на ЛапРадар и выбирай ЛапРадар Лиг.",
    "hl": ["Бесплатно"]}
  ],
  "en": [
   {"kind": "title", "head": "LAPRADAR LEAGUE", "chip": "week 2 · Las Vegas",
    "say": "A new track in LapRadar League: next week we race through Las Vegas at night.",
    "hl": ["Las", "Vegas"]},
   {"kind": "big", "big": "1:19.883", "chip": "Yas Marina · leader Shevtsov",
    "say": "For now Shevtsov leads at Yas Marina with a one nineteen point eight eight three.",
    "hl": ["leads"]},
   {"kind": "big", "big": "MON 00:00 UTC", "chip": "results",
    "say": "You can still beat him until Monday. At midnight UTC we close the week and open Vegas.",
    "hl": ["Monday"]},
   {"kind": "big", "big": "Las Vegas", "chip": "night · neon · the Strip",
    "say": "Night streets, neon and a long run down the Strip. Every braking point counts here.",
    "hl": ["braking"]},
   {"kind": "big", "big": "4 categories", "chip": "PC · phone · cockpit · chase",
    "say": "Four categories: PC or phone, cockpit or chase cam. Your best lap goes on the board.",
    "hl": ["best", "lap"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Free, right in your browser. Go to LapRadar and pick LapRadar League.",
    "hl": ["Free"]}
  ]
 }
}
