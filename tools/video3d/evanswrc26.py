# WRC 2026: Эванс чемпион (выпуск 12.12.2026). 5 вторых мест 2020-21, 2023-25 (Autosport, TopGear); финал на Сардинии 4.10, бой трёх
# пилотов Toyota (Racer, MotorSportMagazine); прокол у Эванса на финальном СУ (MotoringResearch); Сольберг вылетел за 2 поворота до финиша
# (Autosport, RN365); очки 243/238/237 (Racer, Toyota UK); первый валлиец, первый британец после Бёрнса 2001 (Autosport, Crash, Reuters).
# Визуально машины F1 условно (модели раллийной машины нет), без логотипов.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"MER": "#2dd4bf", "RBR": "#3b5bdb", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#e5e7eb", "ALP": "#f472b6"}
_D = [("ANT", "MER", "442"), ("VER", "RBR", "341"), ("RUS", "MER", "294"), ("NOR", "MCL", "284"), ("HAM", "FER", "283"),
      ("LEC", "FER", "262"), ("PIA", "MCL", "200"), ("HAD", "RBR", "130"), ("LAW", "RB", "91"), ("GAS", "ALP", "54")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": v} for t, tm, v in _D], "hi": ["ANT"]}
_TRO = [{"o": "vtrophy"}]
_DUO = lambda a, b: [{"o": "f1", "c": a, "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": b, "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "wrc-2026-evans-champion",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["#f3f4f6", "red", "#f3f4f6", "red"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "WRC 2026: Эванс наконец чемпион", "en": "WRC 2026: Evans is finally champion"},
 "captions": {
  "ru": "Пять раз второй, и вот наконец чемпион мира по ралли. Эванс взял титул, когда Сольберг вылетел за два поворота до финиша сезона #LapRadar #WRC #ElfynEvans #Rally #Toyota",
  "en": "Five times runner-up and finally world rally champion. Evans took the title when Solberg crashed two corners from the end of the season #LapRadar #WRC #ElfynEvans #Rally #Toyota"
 },
 "shots": [
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "stage", "items": _DUO("#f3f4f6", "red"), "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "halo", "car": 1, "act": {**_CV, "v": 28}},
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 30, "dist2": 34, "h": 12, "h2": 14, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Эванс", "sub": "чемпион WRC 2026"}, "en": {"head": "Evans", "sub": "2026 WRC champion"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Итоги года в ралли", "chip": "WRC 2026",
    "say": "Не только Формулой один жив автоспорт. В ралли в этом году был один из самых безумных финалов в истории.",
    "hl": ["безумных", "финалов"]},
   {"kind": "big", "big": "5 раз второй", "chip": "2020 · 2021 · 2023 · 2024 · 2025",
    "say": "Элфин Эванс пять раз заканчивал чемпионат мира вторым. Казалось, титула у него не будет никогда.",
    "hl": ["пять", "раз"]},
   {"kind": "big", "big": "3 пилота Toyota", "chip": "Эванс · Сольберг · Пайари",
    "say": "В финал на Сардинии он приехал лидером, а за титул с ним бились двое напарников по Тойоте, Оливер Сольберг и Сами Пайари.",
    "hl": ["напарников"]},
   {"kind": "big", "big": "2 поворота", "chip": "Сольберг вылетел",
    "say": "На последнем спецучастке Эванс проколол колесо, и титул уходил к Сольбергу. Но за два поворота до финиша Сольберг вылетел с трассы.",
    "hl": ["два", "поворота"]},
   {"kind": "big", "big": "243 · 238 · 237", "chip": "пять очков на троих",
    "say": "Итог: Эванс двести сорок три очка, Сольберг двести тридцать восемь, Пайари двести тридцать семь.",
    "hl": ["двести", "сорок", "три"]},
   {"kind": "big", "big": "с 2001", "chip": "первый британец после Бёрнса",
    "say": "Эванс первый чемпион из Уэльса и первый британский чемпион мира по ралли после Ричарда Бёрнса в две тысячи первом.",
    "hl": ["первый"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Больше автоспорта, не только Формулы один, на ЛапРадар.",
    "hl": ["не", "только"]}
  ],
  "en": [
   {"kind": "title", "head": "The year in rallying", "chip": "WRC 2026",
    "say": "Motorsport isn't only Formula One. Rallying had one of the wildest finales in its history this year.",
    "hl": ["wildest", "finales"]},
   {"kind": "big", "big": "5x runner-up", "chip": "2020 · 2021 · 2023 · 2024 · 2025",
    "say": "Elfyn Evans had finished second in the world championship five times. It looked like the title would never come.",
    "hl": ["five", "times"]},
   {"kind": "big", "big": "3 Toyota drivers", "chip": "Evans · Solberg · Pajari",
    "say": "He led into the Sardinia finale, fighting two Toyota team-mates, Oliver Solberg and Sami Pajari.",
    "hl": ["team-mates"]},
   {"kind": "big", "big": "2 corners", "chip": "Solberg crashes",
    "say": "On the final stage Evans had a puncture and the title was slipping to Solberg. Then, two corners from the end, Solberg went off.",
    "hl": ["two", "corners"]},
   {"kind": "big", "big": "243 · 238 · 237", "chip": "five points across three",
    "say": "Final score: Evans two hundred and forty-three, Solberg two thirty-eight, Pajari two thirty-seven.",
    "hl": ["two", "hundred"]},
   {"kind": "big", "big": "since 2001", "chip": "first Brit since Burns",
    "say": "Evans is Wales' first champion and Britain's first world rally champion since Richard Burns in two thousand and one.",
    "hl": ["first"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "More motorsport beyond Formula One on LapRadar.",
    "hl": ["beyond"]}
  ]
 }
}
