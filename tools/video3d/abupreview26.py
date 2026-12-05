# Расклад перед финалом Абу-Даби 2026 (по итогам квалификации 5.12).
# Кубок: Red Bull 456, McLaren 456, при ничьей выше Red Bull (больше побед, 4 против 3). Старт: Red Bull P1 (Хаджар) и P4 (Ферстаппен),
# McLaren P5 (Пиастри) и P7 (Норрис). Пилоты за 3-е место: Расселл 282 (P3), Хэмилтон 275 (P6), Норрис 274 (P7).
# Haas 31, Audi 29 за 7-е место: обе команды стартуют вне десятки (Хюлькенберг 12, Берман 14).
# Источники: The Race, RaceFans, Autosport (квалификация 5.12), очки из ролика abuthird26 (tools/topics.md). Без времени по городам.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_DUO = [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "abu-dhabi-gp-2026-race-preview",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["navy", "papaya", "navy", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Расклад перед финалом в Абу-Даби", "en": "Abu Dhabi finale: how they line up"},
 "captions": {
  "ru": "456 на 456, а Red Bull стартует с поула и четвёртого места. Расклад перед последней гонкой сезона #LapRadar #F1 #AbuDhabiGP #RedBull #McLaren",
  "en": "456 apiece and Red Bull starts from pole and fourth. How it lines up before the last race #LapRadar #F1 #AbuDhabiGP #RedBull #McLaren"
 },
 "shots": [
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 1, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 3, "dist": 13, "dist2": 11.5, "h": 4.2, "h2": 3.8, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV, "v": 30}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "456 : 456", "sub": "расклад перед финалом"}, "en": {"head": "456 : 456", "sub": "before the finale"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}},
  {"name": "duo", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": _DUO, "bg": "gold", "r": 13, "h": 2.8, "a0": 0.2, "spin": 0, "ly": 0.7, "beams": False}},
  {"name": "pack", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "car": 3, "dist": 13, "h": 4.2, "side": -1.5, "look": 30, "drop": 2.5, "fov": 46, "act": {**_CV, "n": 3}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "456 : 456", "chip": "Red Bull и McLaren · 3-е место",
    "say": "У Ред Булл и Макларена по четыреста пятьдесят шесть очков. При ничьей третьим останется Ред Булл, у них больше побед.",
    "hl": ["ничьей", "побед"]},
   {"kind": "big", "big": "P1 · P4", "chip": "Хаджар · Ферстаппен",
    "say": "Ред Булл стартует с поула и четвёртого места.",
    "hl": ["поула", "четвёртого"]},
   {"kind": "big", "big": "P5 · P7", "chip": "Пиастри · Норрис",
    "say": "У Макларена пятое и седьмое. Чтобы забрать третье место, им нужно набрать в гонке больше очков, чем Ред Булл.",
    "hl": ["больше", "очков"]},
   {"kind": "big", "big": "282 · 275 · 274", "chip": "Расселл · Хэмилтон · Норрис",
    "say": "Третье место у пилотов: Расселл стартует третьим, Хэмилтон шестым, Норрис седьмым.",
    "hl": ["третьим", "шестым", "седьмым"]},
   {"kind": "big", "big": "31 : 29", "chip": "Haas · Audi · за 7-е место",
    "say": "Хаас и Ауди спорят за седьмое место. Обе команды стартуют за пределами десятки, так что важно каждое очко.",
    "hl": ["каждое", "очко"]},
   {"kind": "end", "tag": "Финал сезона на LapRadar",
    "say": "Следите за гонкой в живом центре ЛапРадар.",
    "hl": ["живом", "центре"]}
  ],
  "en": [
   {"kind": "title", "head": "456 : 456", "chip": "Red Bull and McLaren · P3",
    "say": "Red Bull and McLaren both have four hundred fifty-six points. If it stays a tie, Red Bull keeps third on wins.",
    "hl": ["tie", "wins"]},
   {"kind": "big", "big": "P1 · P4", "chip": "Hadjar · Verstappen",
    "say": "Red Bull starts from pole and fourth.",
    "hl": ["pole", "fourth"]},
   {"kind": "big", "big": "P5 · P7", "chip": "Piastri · Norris",
    "say": "McLaren has fifth and seventh. To take third they need to outscore Red Bull in the race.",
    "hl": ["outscore"]},
   {"kind": "big", "big": "282 · 275 · 274", "chip": "Russell · Hamilton · Norris",
    "say": "Third in the drivers' standings: Russell starts third, Hamilton sixth, Norris seventh.",
    "hl": ["third", "sixth", "seventh"]},
   {"kind": "big", "big": "31 : 29", "chip": "Haas · Audi · fight for P7",
    "say": "Haas and Audi fight for seventh. Both start outside the top ten, so every point counts.",
    "hl": ["every", "point"]},
   {"kind": "end", "tag": "Season finale on LapRadar",
    "say": "Follow the race in the LapRadar live centre.",
    "hl": ["live", "centre"]}
  ]
 }
}
