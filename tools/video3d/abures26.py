# Итоги Гран-при Абу-Даби 2026 (6.12, финал сезона). Ферстаппен победил, обогнав Пиастри на предпоследнем круге; 3 Антонелли,
# 4 Норрис, 5 Расселл, 6 Хэмилтон, 7 Леклер, 8 Хаджар, 9 Гасли, 10 Берман, 12 Хюлькенберг. Последняя гонка Ферстаппена с инженером Ламбиазе.
# Кубок: McLaren 456+18+12=486, Red Bull 456+25+4=485 → McLaren 3-й (но расследование по Норрису за границы трассы). Пилоты: Расселл 282+10=292,
# Норрис 274+12=286, Хэмилтон 275+8=283. Haas 31+1=32, Audi 29 → Haas 7-й. Источники: RaceFans (результат и очки), GPFans, Motorsport Week,
# PlanetF1, Yahoo/AP (6.12.2026). Машины условные, палитры по цвету команд, без ливрей и логотипов.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"RBR": "#3b5bdb", "MCL": "#ff8a1f", "MER": "#2dd4bf", "FER": "#ef4444", "ALP": "#f472b6", "HAA": "#e5e7eb"}
_R = [("VER", "RBR"), ("PIA", "MCL"), ("ANT", "MER"), ("NOR", "MCL"), ("RUS", "MER"),
      ("HAM", "FER"), ("LEC", "FER"), ("HAD", "RBR"), ("GAS", "ALP"), ("BEA", "HAA")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": f"P{i+1}"} for i, (t, tm) in enumerate(_R)], "hi": ["VER"]}
_TRO = [{"o": "vtrophy"}]

VIDEO = {
 "slug": "abu-dhabi-gp-2026-race-result",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["navy", "papaya", "silver", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Ферстаппен выиграл финал в Абу-Даби", "en": "Verstappen wins the Abu Dhabi finale"},
 "captions": {
  "ru": "Обгон Пиастри за круг до финиша и победа Ферстаппена. McLaren третий у команд, но пока идёт расследование #LapRadar #F1 #AbuDhabiGP #Verstappen #McLaren",
  "en": "A pass on Piastri with a lap to go and Verstappen wins. McLaren third in the constructors', pending an investigation #LapRadar #F1 #AbuDhabiGP #Verstappen #McLaren"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 1, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 2, "r": 13, "r2": 12, "h": 2.4, "h2": 2.8, "a0": 2.2, "a1": 2.8, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}, "hud": _GRID},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "halo", "car": 3, "act": {**_CV, "v": 28}},
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Ферстаппен победил", "sub": "финал сезона в Абу-Даби"}, "en": {"head": "Verstappen wins", "sub": "Abu Dhabi season finale"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Ферстаппен победил", "chip": "финал сезона · Абу-Даби",
    "say": "Макс Ферстаппен выиграл последнюю гонку сезона. Он обогнал Пиастри на предпоследнем круге.",
    "hl": ["предпоследнем", "круге"]},
   {"kind": "big", "big": "P1 · P2 · P3", "chip": "Ферстаппен · Пиастри · Антонелли",
    "say": "На подиуме Ферстаппен, Пиастри и чемпион Антонелли. Для Макса это последняя гонка с инженером Ламбиазе.",
    "hl": ["Ламбиазе"]},
   {"kind": "big", "gh": "Гран-при Абу-Даби · десятка", "min": 6.0,
    "say": "Норрис четвёртый, Расселл пятый, дальше обе Феррари. Хаджар со старта с поула только восьмой.",
    "hl": ["восьмой"]},
   {"kind": "big", "big": "486 : 485", "chip": "McLaren · Red Bull",
    "say": "Третье место у команд забирает Макларен, на одно очко впереди Ред Булл. Но по Норрису идёт расследование за выезды за пределы трассы.",
    "hl": ["одно", "очко"]},
   {"kind": "big", "big": "292", "chip": "Расселл · 3-е место",
    "say": "Третьим у пилотов остаётся Расселл. А Хаас благодаря очку Бермана удержал седьмое место у Ауди.",
    "hl": ["Расселл", "седьмое"]},
   {"kind": "big", "big": "Сезон 2026", "chip": "чемпион Антонелли",
    "say": "Сезон закончен, чемпион Андреа Кими Антонелли.",
    "hl": ["Антонелли"]},
   {"kind": "end", "tag": "Итоги сезона на LapRadar",
    "say": "Итоговые таблицы смотрите на ЛапРадар.",
    "hl": ["таблицы"]}
  ],
  "en": [
   {"kind": "title", "head": "Verstappen wins", "chip": "season finale · Abu Dhabi",
    "say": "Max Verstappen won the last race of the season, passing Piastri with one lap to go.",
    "hl": ["one", "lap"]},
   {"kind": "big", "big": "P1 · P2 · P3", "chip": "Verstappen · Piastri · Antonelli",
    "say": "Verstappen, Piastri and champion Antonelli on the podium. It was Max's last race with engineer Lambiase.",
    "hl": ["Lambiase"]},
   {"kind": "big", "gh": "Abu Dhabi GP · top ten", "min": 6.0,
    "say": "Norris fourth, Russell fifth, then both Ferraris. Polesitter Hadjar only eighth.",
    "hl": ["eighth"]},
   {"kind": "big", "big": "486 : 485", "chip": "McLaren · Red Bull",
    "say": "McLaren take third in the constructors' by one point from Red Bull. But Norris is under investigation for track limits.",
    "hl": ["one", "point"]},
   {"kind": "big", "big": "292", "chip": "Russell · P3",
    "say": "Russell stays third in the drivers' standings. And Bearman's point keeps Haas seventh ahead of Audi.",
    "hl": ["Russell", "seventh"]},
   {"kind": "big", "big": "Season 2026", "chip": "champion Antonelli",
    "say": "That's the season done, with Andrea Kimi Antonelli as champion.",
    "hl": ["Antonelli"]},
   {"kind": "end", "tag": "Season review on LapRadar",
    "say": "Final standings are on LapRadar.",
    "hl": ["standings"]}
  ]
 }
}
