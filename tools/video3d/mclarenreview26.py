# McLaren и право на пересмотр (выпуск 8.12.2026). Штраф Норрису 5 с стоил McLaren 3-го места у команд и около $10 млн
# призовых (The Race, PlanetF1). McLaren: не согласны, изучают Right of Review (Motorsport, Sky, RaceFans). Срок 96 часов,
# до четверга (Sky, The Race). Нужен «значимый и относящийся к делу новый элемент», недоступный раньше (The Race, Motorsport).
# Прецедент 2026: Alpine вернула Гасли подиум в Монако через пересмотр (Sky, PlanetF1). Норрис: «невероятно обидно» (Yahoo).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_DUO = [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "mclaren-right-of-review-norris-penalty",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["papaya", "silver", "navy", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "McLaren может оспорить штраф Норриса", "en": "McLaren may challenge Norris penalty"},
 "captions": {
  "ru": "Одно очко и около 10 миллионов долларов. McLaren думает, оспаривать ли штраф Норриса, и у команды есть время только до четверга #LapRadar #F1 #McLaren #Norris #RedBull",
  "en": "One point and around 10 million dollars. McLaren are deciding whether to challenge Norris's penalty and only have until Thursday #LapRadar #F1 #McLaren #Norris #RedBull"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "96 часов", "sub": "McLaren против штрафа"}, "en": {"head": "96 hours", "sub": "McLaren vs the penalty"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Будет ли пересмотр", "chip": "McLaren · штраф Норриса",
    "say": "Макларен не согласен со штрафом Норриса и думает, оспаривать ли его.",
    "hl": ["оспаривать"]},
   {"kind": "big", "big": "≈ $10 млн", "chip": "485 : 484",
    "say": "Ставки высокие. Пять секунд штрафа отдали третье место у команд Ред Буллу, а это около десяти миллионов долларов призовых.",
    "hl": ["десяти", "миллионов"]},
   {"kind": "big", "big": "96 часов", "chip": "срок до четверга",
    "say": "На запрос о пересмотре есть девяносто шесть часов после гонки. Решать команде нужно до четверга.",
    "hl": ["до", "четверга"]},
   {"kind": "big", "big": "Новое", "chip": "значимое и относящееся к делу",
    "say": "Просто не согласиться мало. Нужно новое доказательство, которого у стюардов не было, например запись телеметрии или другой ракурс камеры.",
    "hl": ["новое", "доказательство"]},
   {"kind": "big", "big": "Монако", "chip": "так Гасли вернул подиум",
    "say": "Шанс есть. В этом сезоне Альпин так вернула Гасли подиум в Монако. Но обычно такие запросы отклоняют.",
    "hl": ["обычно", "отклоняют"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Как думаешь, Макларен будет бороться? Пиши в комментариях и следи за новостями на ЛапРадар.",
    "hl": ["бороться"]}
  ],
  "en": [
   {"kind": "title", "head": "A review?", "chip": "McLaren · Norris penalty",
    "say": "McLaren disagree with Norris's penalty and are deciding whether to challenge it.",
    "hl": ["challenge"]},
   {"kind": "big", "big": "≈ $10m", "chip": "485 : 484",
    "say": "The stakes are high. Five seconds handed third in the constructors' to Red Bull, worth around ten million dollars in prize money.",
    "hl": ["ten", "million"]},
   {"kind": "big", "big": "96 hours", "chip": "deadline Thursday",
    "say": "A right of review must be requested within ninety-six hours of the race. McLaren have until Thursday.",
    "hl": ["Thursday"]},
   {"kind": "big", "big": "New", "chip": "significant and relevant",
    "say": "Disagreeing isn't enough. They need new evidence the stewards didn't have, like telemetry or another camera angle.",
    "hl": ["new", "evidence"]},
   {"kind": "big", "big": "Monaco", "chip": "how Gasly got his podium back",
    "say": "It can work. This season Alpine got Gasly's Monaco podium back that way. But most requests are turned down.",
    "hl": ["turned", "down"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Will McLaren fight it? Tell us in the comments and follow the news on LapRadar.",
    "hl": ["fight"]}
  ]
 }
}
