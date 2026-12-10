# LapRadar League: Вегас, середина недели (выпуск 10.12.2026). Данные /api/league 10.12 08:01 Тбилиси: Shevtsov 1:27.133 (pc-fp),
# Владимир +2.267 (mobile-tp), Malcolm +3.600 (pc-tp), David Olegovich 4-й (не упоминаем). Неделя до пн 14.12 00:00 UTC, дальше Сузука. Ботов не упоминаем.
_CV = {"type": "convoy", "at": 0.355, "v": 34, "n": 3}
_AT = 0.372
_SPH = -110

VIDEO = {
 "slug": "lapradar-league-las-vegas-midweek",
 "id": "lapradar-league-las-vegas-midweek",
 "track": "las-vegas",
 "theme": "vegas",
 "hq": {"cars": [["deepblue"], ["bluepink"], ["whiteblue"]]},
 "look": "cinema",
 "titles": {"ru": "LapRadar League: кто лидирует в Вегасе", "en": "LapRadar League: who leads in Vegas"},
 "captions": {
  "ru": "Половина недели в Лас-Вегасе позади. Shevtsov снова первый, Владимир с телефона второй, а до конца ещё четыре дня #LapRadar #F1 #LasVegasGP #SimRacing #F1Game",
  "en": "Halfway through Las Vegas week. Shevtsov leads again, Vladimir is second on a phone and there are four days left #LapRadar #F1 #LasVegasGP #SimRacing #F1Game"
 },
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
   {"kind": "title", "head": "Кто лидирует в Вегасе", "chip": "LapRadar League · неделя 2",
    "say": "Половина недели в Лас-Вегасе позади. Смотрим, кто сейчас наверху таблицы ЛапРадар Лиг.",
    "hl": ["наверху"]},
   {"kind": "big", "big": "1:27.133", "chip": "Shevtsov первый",
    "say": "Первым снова идёт Шевцов, победитель Яс-Марины. Его круг одна двадцать семь сто тридцать три.",
    "hl": ["снова"]},
   {"kind": "big", "big": "+2.267", "chip": "Владимир второй · с телефона",
    "say": "Второй Владимир, и он снова едет с телефона. Отставание чуть больше двух секунд.",
    "hl": ["с", "телефона"]},
   {"kind": "big", "big": "+3.600", "chip": "Malcolm третий",
    "say": "Третий Малкольм, новое имя в таблице. Он проигрывает лидеру три и шесть десятых.",
    "hl": ["новое", "имя"]},
   {"kind": "big", "big": "4 дня", "chip": "до понедельника · дальше Сузука",
    "say": "Вегас открыт до понедельника, так что время отыграть секунды ещё есть. А потом Сузука.",
    "hl": ["отыграть"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Бесплатно и прямо в браузере. Заходи на ЛапРадар и попробуй обогнать Шевцова.",
    "hl": ["обогнать"]}
  ],
  "en": [
   {"kind": "title", "head": "Who leads in Vegas", "chip": "LapRadar League · week 2",
    "say": "We're halfway through Las Vegas week. Here's who's on top of the LapRadar League table.",
    "hl": ["on", "top"]},
   {"kind": "big", "big": "1:27.133", "chip": "Shevtsov first",
    "say": "Shevtsov, the Yas Marina winner, leads again with a one twenty-seven point one three three.",
    "hl": ["again"]},
   {"kind": "big", "big": "+2.267", "chip": "Vladimir second · on a phone",
    "say": "Vladimir is second, once more driving on a phone, just over two seconds back.",
    "hl": ["phone"]},
   {"kind": "big", "big": "+3.600", "chip": "Malcolm third",
    "say": "Malcolm is third, a new name on the board, three point six seconds off the lead.",
    "hl": ["new", "name"]},
   {"kind": "big", "big": "4 days", "chip": "until Monday · then Suzuka",
    "say": "Vegas is open until Monday, so there's still time to find those seconds. Then it's Suzuka.",
    "hl": ["find"]},
   {"kind": "end", "tag": "LapRadar League · lapradar.com",
    "say": "Free, right in your browser. Go to LapRadar and try to beat Shevtsov.",
    "hl": ["beat"]}
  ]
 }
}
