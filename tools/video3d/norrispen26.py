# Срочно 6.12.2026: после Гран-при Абу-Даби Норрис получил 5 секунд штрафа за обгон Расселла с выездом за пределы трассы
# на последнем круге (покинул трассу и получил преимущество). Норрис 4→5, Расселл 5→4. McLaren теряет 2 очка: 484, Red Bull 485,
# Red Bull 3-й в Кубке конструкторов. Пилоты: Расселл 294, Норрис 284, Хэмилтон 283. Расселл говорил, что обгон был честным.
# Источники: Autosport, The Race, RacingNews365, Crash.net, Yahoo (6.12.2026). Срочная новость: HQ, без cinema.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_DUO = [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "abu-dhabi-2026-norris-penalty-red-bull-third",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["papaya", "silver", "navy", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Штраф Норриса: Red Bull третий у команд", "en": "Norris penalty: Red Bull third in the constructors'"},
 "captions": {
  "ru": "Пять секунд штрафа Норрису после финиша, и третье место у команд переходит от McLaren к Red Bull. 485 против 484 #LapRadar #F1 #Norris #RedBull #McLaren",
  "en": "A five-second penalty for Norris after the flag and third in the constructors' goes from McLaren to Red Bull. 485 to 484 #LapRadar #F1 #Norris #RedBull #McLaren"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 2, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "+5 секунд", "sub": "Red Bull третий"}, "en": {"head": "+5 seconds", "sub": "Red Bull third"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "+5 секунд", "chip": "Норрис · после финиша",
    "say": "Срочно. Норрис получил пять секунд штрафа уже после Гран-при Абу-Даби.",
    "hl": ["пять", "секунд"]},
   {"kind": "big", "big": "Последний круг", "chip": "Норрис · Расселл",
    "say": "На последнем круге он обогнал Расселла, но стюарды решили, что Норрис выехал за пределы трассы и получил преимущество.",
    "hl": ["пределы", "трассы"]},
   {"kind": "big", "big": "P4 → P5", "chip": "Норрис",
    "say": "Норрис опускается с четвёртого места на пятое, а Расселл поднимается на четвёртое.",
    "hl": ["пятое"]},
   {"kind": "big", "big": "485 : 484", "chip": "Red Bull · McLaren",
    "say": "Макларен теряет два очка, и третье место в Кубке конструкторов переходит к Ред Булл. Разница одно очко.",
    "hl": ["Ред", "Булл"]},
   {"kind": "big", "big": "294", "chip": "Расселл · 3-е место",
    "say": "У пилотов Расселл третий с двумястами девяноста четырьмя очками, Норрис четвёртый, всего на очко впереди Хэмилтона.",
    "hl": ["на", "очко"]},
   {"kind": "end", "tag": "Итоговые таблицы на LapRadar",
    "say": "Обновлённые итоговые таблицы уже на ЛапРадар.",
    "hl": ["Обновлённые"]}
  ],
  "en": [
   {"kind": "title", "head": "+5 seconds", "chip": "Norris · after the flag",
    "say": "Breaking. Norris has been handed a five-second penalty after the Abu Dhabi Grand Prix.",
    "hl": ["five-second"]},
   {"kind": "big", "big": "Final lap", "chip": "Norris · Russell",
    "say": "He passed Russell on the last lap, but the stewards ruled he left the track and gained an advantage.",
    "hl": ["left", "the", "track"]},
   {"kind": "big", "big": "P4 → P5", "chip": "Norris",
    "say": "Norris drops from fourth to fifth, and Russell moves up to fourth.",
    "hl": ["fifth"]},
   {"kind": "big", "big": "485 : 484", "chip": "Red Bull · McLaren",
    "say": "McLaren lose two points and third in the constructors' goes to Red Bull, by a single point.",
    "hl": ["Red", "Bull"]},
   {"kind": "big", "big": "294", "chip": "Russell · P3",
    "say": "In the drivers' standings Russell is third on two hundred ninety-four, with Norris fourth, just one point ahead of Hamilton.",
    "hl": ["one", "point"]},
   {"kind": "end", "tag": "Final standings on LapRadar",
    "say": "The updated final standings are on LapRadar.",
    "hl": ["updated"]}
  ]
 }
}
