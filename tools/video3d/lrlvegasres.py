# LapRadar League: итоги Вегаса и старт Сузуки (выпуск 14.12.2026). Данные /api/league?week=2026-W50 14.12 07:01 UTC (неделя закрыта, status past):
# 1 Philippe 1:25.075 (mobile-tp, чемпион недели), 2 Shevtsov +1.550 (pc-fp), 3 Artem +1.825 (mobile-fp), 9 живых игроков. Неделя 3 Сузука до пн 21.12 00:00 UTC, неделя 4 Спа. Ботов и David Olegovich не упоминаем.
_CV = {"type": "convoy", "at": 0.355, "v": 34, "n": 3}
_AT = 0.372
_SPH = -110

VIDEO = {
 "slug": "lapradar-league-las-vegas-results",
 "id": "lapradar-league-las-vegas-results",
 "track": "las-vegas",
 "theme": "vegas",
 "hq": {"cars": [["deepblue"], ["bluepink"], ["whiteblue"]]},
 "look": "cinema",
 "titles": {"ru": "LapRadar League: итоги Вегаса, стартует Сузука", "en": "LapRadar League: Vegas results, Suzuka is open"},
 "captions": {
  "ru": "Лас-Вегас закрыт. Победил Philippe с телефона, Shevtsov второй, Artem третий. Теперь Сузука до следующего понедельника, бесплатно прямо в браузере #LapRadar #F1 #Suzuka #SimRacing #F1Game",
  "en": "Las Vegas is done. Philippe won it on a phone, Shevtsov was second and Artem third. Now it's Suzuka until next Monday, free in your browser #LapRadar #F1 #Suzuka #SimRacing #F1Game"
 },
 "shots": [
  {"type": "side", "car": 0, "side": 8.8, "side2": 8.2, "h": 1.1, "h2": 1.3, "fw": 2.5, "fw2": -1.5, "look": 0.5, "ly": 1.1, "fov": 56, "neon": True, "sphere": {"show": "helmet", "s": 0.3, "y": 0.58}, "act": {**_CV, "at": 0.374, "v": 22}},
  {"type": "onboard", "car": 0, "fov": 70, "eh": 1.3, "ez": 0.05, "ty": 1.6, "lx": 6, "neon": True, "sphere": {"show": "swirl"}, "act": {**_CV, "at": 0.321, "v": 30}},
  {"type": "carorbit", "car": 0, "r": 11.5, "r2": 10.5, "h": 1.5, "h2": 2.1, "a0": 0.6, "a1": 1.2, "fov": 48, "ly": 0.9, "neon": True, "sphere": {"show": "helmet", "s": 0.28, "y": 0.56}, "act": {**_CV, "at": 0.37, "v": 22, "n": 1}},
  {"type": "orbit", "at": _AT, "tside": _SPH, "ly": 42, "r": 270, "r2": 235, "h": 18, "h2": 30, "a0": 0.15, "a1": 0.45, "fov": 50, "neon": True, "sphere": {"show": "lights", "t0": 3.9, "s": 0.55}, "act": {**_CV, "at": 0.36}},
  {"type": "onboard", "car": 1, "fov": 70, "eh": 1.3, "ez": 0.05, "ty": 1.6, "lx": 6, "neon": True, "sphere": {"show": "chequer"}, "act": {**_CV, "at": 0.34, "v": 32}},
  {"type": "orbit", "at": _AT, "tside": _SPH, "ly": 40, "r": 420, "r2": 400, "h": 120, "h2": 110, "a0": 0.3, "a1": 0.4, "fov": 50, "neon": True, "sphere": {"show": "helmet"}, "act": {**_CV, "at": 0.362}},
  {"type": "carorbit", "car": 0, "r": 11.5, "r2": 10.5, "h": 1.5, "h2": 2.1, "a0": 2.2, "a1": 2.9, "fov": 48, "ly": 0.9, "neon": True, "sphere": {"show": "helmet", "s": 0.28, "y": 0.56}, "act": {**_CV, "at": 0.37, "v": 22, "n": 1}}
 ],
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.75, "a1": 1.75, "fov": 44, "neon": True, "sphere": {"show": "helmet"}, "act": {**_CV, "at": 0.366, "v": 1}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "neon": True, "sphere": {"show": "helmet"}, "act": {**_CV, "at": 0.368, "v": 1}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Итоги Вегаса", "chip": "LapRadar League · неделя 2",
    "say": "Неделя в Лас-Вегасе закрыта. В последние дни таблица перевернулась, и у ЛапРадар Лиг новый чемпион.",
    "hl": ["новый", "чемпион"]},
   {"kind": "big", "big": "1:25.075", "chip": "Philippe · победитель Вегаса",
    "say": "Победил Филипп с кругом одна двадцать пять ноль семьдесят пять. И проехал он его с телефона.",
    "hl": ["с", "телефона"]},
   {"kind": "big", "big": "+1.550", "chip": "Shevtsov второй",
    "say": "Шевцов, победитель Яс-Марины, лидировал почти всю неделю и даже улучшил свой круг. Но в итоге второй, полторы секунды позади.",
    "hl": ["лидировал"]},
   {"kind": "big", "big": "+1.825", "chip": "Artem третий · с телефона",
    "say": "Третий Артём, тоже с телефона. От второго места его отделили меньше трёх десятых.",
    "hl": ["трёх", "десятых"]},
   {"kind": "big", "big": "9 пилотов", "chip": "Вегас · неделя 2",
    "say": "За неделю на ночной трассе отметились девять пилотов. Два чемпиона за две недели, и оба разные.",
    "hl": ["оба", "разные"]},
   {"kind": "big", "big": "Сузука", "chip": "неделя 3 · до понедельника",
    "say": "А теперь Сузука, одна из самых сложных трасс календаря. Она открыта до следующего понедельника, потом Спа.",
    "hl": ["Сузука"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Бесплатно и прямо в браузере. Заходи на ЛапРадар и попробуй забрать Сузуку.",
    "hl": ["забрать", "Сузуку"]}
  ],
  "en": [
   {"kind": "title", "head": "Vegas results", "chip": "LapRadar League · week 2",
    "say": "Las Vegas week is over. The table flipped in the final days, and LapRadar League has a new champion.",
    "hl": ["new", "champion"]},
   {"kind": "big", "big": "1:25.075", "chip": "Philippe · Vegas winner",
    "say": "Philippe won with a one twenty-five point zero seven five. And he did it on a phone.",
    "hl": ["phone"]},
   {"kind": "big", "big": "+1.550", "chip": "Shevtsov second",
    "say": "Shevtsov, the Yas Marina winner, led for most of the week and even improved his lap. But he ended up second, one and a half seconds back.",
    "hl": ["led"]},
   {"kind": "big", "big": "+1.825", "chip": "Artem third · on a phone",
    "say": "Artem was third, also on a phone, less than three tenths away from second.",
    "hl": ["three", "tenths"]},
   {"kind": "big", "big": "9 drivers", "chip": "Vegas · week 2",
    "say": "Nine drivers set times on the night track this week. Two weeks, two different champions.",
    "hl": ["two", "different"]},
   {"kind": "big", "big": "Suzuka", "chip": "week 3 · until Monday",
    "say": "Now it's Suzuka, one of the toughest tracks on the calendar. It's open until next Monday, then Spa.",
    "hl": ["Suzuka"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Free, right in your browser. Go to LapRadar and try to win Suzuka.",
    "hl": ["win", "Suzuka"]}
  ]
 }
}
