# Отказ в right of review McLaren (выпуск 13.12.2026). Стюарды отклонили запрос 12.12: 360-градусная запись была доступна в
# воскресенье и не даёт нового взгляда (Autosport, F1LivePulse, Thursday Times); обжаловать нельзя (Yahoo, AutoRacing1);
# Red Bull 485 : McLaren 484, около $10 млн (AutoRacing1, Motorbiscuit).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_DUO = [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "mclaren-review-verdict-norris",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["papaya", "silver", "navy", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Пересмотра не будет: Red Bull остаётся третьим", "en": "No review: Red Bull stay third"},
 "captions": {
  "ru": "Стюарды отказали McLaren, штраф Норриса остаётся. Red Bull третий у команд с отрывом в одно очко, и обжаловать это уже нельзя #LapRadar #F1 #McLaren #Norris #RedBull",
  "en": "The stewards turned McLaren down and Norris's penalty stands. Red Bull are third by a single point and there is no appeal #LapRadar #F1 #McLaren #Norris #RedBull"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Отказ", "sub": "Red Bull третий"}, "en": {"head": "Rejected", "sub": "Red Bull stay third"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Решение принято", "chip": "McLaren · штраф Норриса",
    "say": "Стюарды вынесли решение по запросу Макларена. Пересмотра не будет, штраф Норриса остаётся.",
    "hl": ["Пересмотра", "не", "будет"]},
   {"kind": "big", "big": "360°", "chip": "новая съёмка McLaren",
    "say": "Макларен принёс запись с камер обзора триста шестьдесят градусов с машин Норриса и Расселла.",
    "hl": ["триста", "шестьдесят"]},
   {"kind": "big", "big": "Не новое", "chip": "запись была доступна в воскресенье",
    "say": "Но стюарды решили, что эта запись была доступна ещё в день гонки, и её могли запросить раньше. Да и нового взгляда на борьбу она не даёт.",
    "hl": ["доступна"]},
   {"kind": "big", "big": "485 : 484", "chip": "Red Bull третий",
    "say": "Значит, итог не меняется. Ред Булл третий у команд, Макларен четвёртый, разница одно очко.",
    "hl": ["одно", "очко"]},
   {"kind": "big", "big": "Финал", "chip": "обжаловать нельзя",
    "say": "Обжаловать отказ в пересмотре нельзя. Около десяти миллионов долларов призовых уходят Ред Буллу.",
    "hl": ["нельзя"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Справедливо, как думаешь? Пиши в комментариях. Все итоги сезона на ЛапРадар.",
    "hl": ["Справедливо"]}
  ],
  "en": [
   {"kind": "title", "head": "Verdict is in", "chip": "McLaren · Norris penalty",
    "say": "The stewards have ruled on McLaren's request. There will be no review, and Norris's penalty stands.",
    "hl": ["no", "review"]},
   {"kind": "big", "big": "360°", "chip": "McLaren's new footage",
    "say": "McLaren brought three-sixty camera footage from Norris's and Russell's cars.",
    "hl": ["three-sixty"]},
   {"kind": "big", "big": "Not new", "chip": "available on Sunday",
    "say": "But the stewards said that footage was available on race day and could have been requested earlier. And it added no new perspective.",
    "hl": ["available"]},
   {"kind": "big", "big": "485 : 484", "chip": "Red Bull third",
    "say": "So nothing changes. Red Bull are third in the constructors', McLaren fourth, one point apart.",
    "hl": ["one", "point"]},
   {"kind": "big", "big": "Final", "chip": "no appeal",
    "say": "A rejected review can't be appealed. Around ten million dollars in prize money goes to Red Bull.",
    "hl": ["can't"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Fair call? Tell us in the comments. The full season wrap is on LapRadar.",
    "hl": ["Fair"]}
  ]
 }
}
