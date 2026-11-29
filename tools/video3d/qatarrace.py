# Итоги гонки Гран-при Катара 2026 (Лусаил, 29.11): победа Антонелли, Расселл второй (пенопласт под днищем), Пиастри третий.
# Факты: официальный тайминг F1 (OpenF1), Autosport, RacingNews365, formula1.com. Официальная таблица результатов в момент
# подготовки ещё не открылась, поэтому в ролике нет разрывов, очков, номеров кругов и цифр чемпионата. HQ-режим (не cinema), ночной Лусаил.
# Машины (VIDEO.hq.cars, условные цвета, без ливрей): 0 серебро с бирюзой (Расселл), 1 серебро с фиолетовой полосой (Антонелли),
# 2 оранжевая (McLaren), 3 красная (Ferrari).
_SIL = ["#c3c8d0", "#14b8a6", "stripe"]
_SIL2 = ["#aeb4be", "#8b5cf6", "band"]
_PAP = ["#ff8a1f", "#111827", "band"]
_RED = ["#d81e1e", "#f8fafc", "fade"]
_CV = {"type": "convoy", "at": 0.03, "v": 26, "n": 4}

_C = {"MER": "#2dd4bf", "RBR": "#3b5bdb", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#93c5fd", "AUD": "#a3a3a3"}
_TOP = [("ANT", "MER"), ("RUS", "MER"), ("PIA", "MCL"), ("VER", "RBR"), ("NOR", "MCL"),
        ("HAM", "FER"), ("LEC", "FER"), ("HAD", "RBR"), ("LAW", "RB"), ("BOR", "AUD")]
_FIN = {"type": "grid", "start": 1, "hi": ["ANT"], "rows": [{"t": t, "c": _C[tm]} for t, tm in _TOP]}

VIDEO = {
 "slug": "qatar-gp-2026-race",
 "track": "lusail",
 "theme": "night",
 "hq": {"cars": [_SIL, _SIL2, _PAP, _RED], "lampFade": True},
 "shots": [
  # 1 крючок: Расселл (машина 0) ведёт колонну
  {"type": "side", "car": 0, "side": 8.4, "side2": 7.8, "h": 1.1, "h2": 1.3, "fw": 2.5, "fw2": -1.5, "look": 0.5, "ly": 1.0, "fov": 56,
   "act": {**_CV, "at": 0.03, "v": 22}},
  # 2 итог: топ-10 финиша
  {"type": "carorbit", "car": 1, "r": 14, "r2": 12, "h": 2.4, "h2": 2.8, "a0": 2.2, "a1": 2.8, "fov": 46, "ly": 0.9,
   "act": {**_CV, "at": 0.035, "v": 22}, "hud": _FIN},
  # 3 Расселл лидирует, Антонелли позади
  {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 1.5, "h2": 2.0, "a0": 0.5, "a1": 1.2, "fov": 48, "ly": 0.9,
   "act": {**_CV, "at": 0.04, "v": 22}},
  # 4 пенопласт под днищем: низкий проезд рядом с машиной Расселла
  {"type": "side", "car": 0, "side": 6.5, "side2": 6.0, "h": 0.6, "h2": 0.8, "fw": 2.0, "fw2": -1.0, "look": 0.5, "ly": 0.5, "fov": 52,
   "act": {**_CV, "at": 0.05, "v": 22}},
  # 5 McLaren (оранжевая, машина 2)
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 1.5, "h2": 2.0, "a0": -0.5, "a1": 0.2, "fov": 48, "ly": 0.9,
   "act": {**_CV, "at": 0.045, "v": 22}},
  # 6 Ferrari (красная, машина 3)
  {"type": "side", "car": 3, "side": -8.2, "side2": -7.6, "h": 1.2, "h2": 1.5, "fw": 2.5, "fw2": -2.0, "look": 0.5, "ly": 1.0, "fov": 54,
   "act": {**_CV, "at": 0.05, "v": 24}},
  # 7 сходы
  {"type": "carorbit", "car": 1, "r": 13, "r2": 12, "h": 2.2, "h2": 2.6, "a0": 3.6, "a1": 4.2, "fov": 46, "ly": 0.9,
   "act": {**_CV, "at": 0.038, "v": 24}},
  # 8 финал
  {"type": "orbit", "at": 0.05, "ly": 1, "r": 380, "r2": 360, "h": 110, "h2": 95, "a0": 0.3, "a1": 0.5, "fov": 50,
   "act": {**_CV, "at": 0.04}}
 ],
 "coverText": {"ru": {"head": "Итоги гонки в Катаре", "sub": "Антонелли выиграл, Расселл потерял победу"},
               "en": {"head": "Qatar GP race result", "sub": "Antonelli wins, Russell loses out"}},
 "coverShot": {"type": "carorbit", "car": 1, "r": 9.5, "h": 1.4, "a0": 1.75, "a1": 1.75, "fov": 44, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 1, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}}},
  {"name": "win", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "side", "car": 1, "side": 6, "h": 1.2, "fw": 1, "look": 0.5, "ly": 1.0, "fov": 50, "act": {**_CV, "at": 0.04, "v": 30}}},
  {"name": "mclaren", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 2, "r": 10, "h": 1.5, "a0": 0.9, "a1": 0.9, "fov": 46, "ly": 0.9, "act": {**_CV, "at": 0.04, "v": 1}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "big", "chip": "Победа · Антонелли",
    "say": "Что отняло победу у Расселла в Катаре? Кусок пенопласта под днищем его машины.",
    "hl": ["Расселла", "пенопласта"]},
   {"kind": "big", "gh": "Итоги гонки · топ 10", "min": 6.2,
    "say": "Победил Антонелли, Расселл второй, Пиастри третий. Четвёртым финишировал Ферстаппен.",
    "hl": ["Антонелли", "второй", "третий"]},
   {"kind": "big", "chip": "Лидер: Расселл → Антонелли",
    "say": "Расселл вёл гонку с поула, а Антонелли вышел вперёд только после пит-стопов.",
    "hl": ["поула", "пит-стопов"]},
   {"kind": "big", "chip": "Пенопласт под днищем",
    "say": "Обломок пенопласта застрял под днищем Расселла, и остановка в боксах заняла слишком много времени.",
    "hl": ["пенопласта", "остановка"]},
   {"kind": "big", "chip": "Ферстаппен P4 · вице-чемпион",
    "say": "Ферстаппен удержал Норриса и финишировал четвёртым. Этого хватило, чтобы досрочно стать вице-чемпионом.",
    "hl": ["четвёртым", "вице-чемпионом"]},
   {"kind": "big", "chip": "Хэмилтон P6 · Леклер P7 · Хаджар P8",
    "say": "Хэмилтон шестой, Леклер седьмой, восьмым финишировал Хаджар.",
    "hl": ["шестой", "седьмой", "восьмым"]},
   {"kind": "big", "chip": "Сошли: Алонсо, Стролл, Линдблад",
    "say": "Не доехали Алонсо с проблемой батареи, Стролл со спиной и Линдблад с гидравликой.",
    "hl": ["Алонсо", "Стролл", "Линдблад"]},
   {"kind": "end", "tag": "Гран-при Катара · итоги",
    "say": "Впереди финал в Абу-Даби. Расписание по вашему времени смотрите на ЛапРадар.",
    "hl": ["финал", "вашему", "времени"]}
  ],
  "en": [
   {"kind": "big", "chip": "Win · Antonelli",
    "say": "What cost Russell the win in Qatar? A chunk of polystyrene stuck under his car.",
    "hl": ["Russell", "polystyrene"]},
   {"kind": "big", "gh": "Race result · top 10", "min": 6.2,
    "say": "Antonelli won, Russell was second and Piastri third. Verstappen finished fourth.",
    "hl": ["Antonelli", "second", "third"]},
   {"kind": "big", "chip": "Leader: Russell → Antonelli",
    "say": "Russell led from pole, and Antonelli only got ahead after the pit stops.",
    "hl": ["pole", "pit", "stops"]},
   {"kind": "big", "chip": "Polystyrene under the floor",
    "say": "A piece of polystyrene lodged under Russell's floor, and his pit stop took far too long.",
    "hl": ["polystyrene", "pit", "stop"]},
   {"kind": "big", "chip": "Verstappen P4 · runner-up",
    "say": "Verstappen held off Norris for fourth, and that was enough to clinch second in the championship.",
    "hl": ["fourth", "second", "championship"]},
   {"kind": "big", "chip": "Hamilton P6 · Leclerc P7 · Hadjar P8",
    "say": "Hamilton was sixth, Leclerc seventh and Hadjar finished eighth.",
    "hl": ["sixth", "seventh", "eighth"]},
   {"kind": "big", "chip": "Out: Alonso, Stroll, Lindblad",
    "say": "Alonso, with a battery problem, Stroll, with his back, and Lindblad, with hydraulics, did not finish.",
    "hl": ["Alonso", "Stroll", "Lindblad"]},
   {"kind": "end", "tag": "Qatar GP · race result",
    "say": "The Abu Dhabi finale is next. Check the schedule in your own time zone on LapRadar.",
    "hl": ["finale", "your", "own", "time", "zone"]}
  ]
 }
}
