# Ferrari после Катара 2026: Хэмилтон «мы отстаём от всех на год», худшая квалификация сезона, командная тактика в конце гонки. Выпуск 1.12.2026.
# Факты: PlanetF1 и Crash.net (29.11, «year behind», Q7/Q9, Вассёр: худшая квалификация сезона), Crash.net и Archyde (30.11, финиш 6/7,
# приказ держать позиции, когда Леклер подъехал на ~0,5 с), f1livepulse (отставание ~57,5 и ~58,0 с от победителя), Yahoo (механизм ADUO).
# Look cinema v3, ночной Лусаил. Машины (VIDEO.hq.cars, цвета команд без логотипов): 0 и 1 красные (Ferrari), 2 серебро (Mercedes)
_FER = ["rosso"]
_MER = ["silver"]
_CV = {"type": "convoy", "at": 0.03, "v": 24, "n": 3}

VIDEO = {
 "slug": "ferrari-year-behind-2026",
 "track": "lusail",
 "theme": "night",
 "hq": {"cars": [_FER, _FER, _MER], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Ferrari: «мы отстаём на год»", "en": "Ferrari: \"we are a year behind\""},
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {"type": "follow", "at": 0.3}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV, "at": "straight", "v": 22}},
  {"type": "halo", "car": 0, "act": {**_CV, "at": "straight", "v": 26}},
  {"type": "carorbit", "car": 1, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "at": "straight", "v": 22}},
  {"type": "chase", "car": 0, "dist": 11, "dist2": 9.5, "h": 4, "h2": 3.4, "side": -1.5, "side2": 1.5, "look": 35, "drop": 2.5, "noCut": True, "act": {"type": "follow"}},
  {"type": "stage", "items": [{"o": "f1", "c": "rosso", "s": 1.0}], "bg": "red", "r": 12, "r2": 11, "h": 2.4, "h2": 2.8, "a0": -0.8, "a1": 0.3, "spin": 0.25, "ly": 0.9},
  {"type": "fly", "from": 0.0, "to": 0.08, "h": 60, "h2": 140, "side": -40, "ahead": 260}
 ],
 "coverText": {"ru": {"head": "Ferrari: «отстаём на год»", "sub": "Хэмилтон после Катара"}, "en": {"head": "Ferrari: a year behind", "sub": "Hamilton after Qatar"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.75, "a1": 1.75, "fov": 44, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "at": 0.04, "v": 1, "n": 2}}},
  {"name": "car", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": [{"o": "f1", "c": "rosso", "s": 1.3}], "bg": "gold", "r": 12.5, "h": 2.6, "a0": 0.9, "spin": 0, "ly": 0.9, "beams": False}},
  {"name": "pack", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "car": 0, "dist": 10, "h": 3.4, "side": -2, "look": 30, "drop": 2, "fov": 46, "act": {"type": "follow", "at": 0.3}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "FERRARI: «ОТСТАЁМ НА ГОД»", "chip": "Хэмилтон после Катара",
    "say": "«Мы отстаём от всех на год». Так Льюис Хэмилтон оценил Феррари после Катара.",
    "hl": ["на год", "Феррари"]},
   {"kind": "big", "big": "P7 · P9", "chip": "квалификация · Леклер +1,2 с",
    "say": "В квалификации Леклер седьмой, больше секунды от поула, Хэмилтон девятый. Вассёр назвал её худшей в сезоне.",
    "hl": ["седьмой", "худшей"]},
   {"kind": "list", "head": "В чём проблема", "items": ["мотор", "скорость на прямых"],
    "say": "Главная беда в моторе: на прямых красным машинам не хватает скорости. В команде уже знают, где ошиблись.",
    "hl": ["моторе", "прямых"]},
   {"kind": "big", "big": "6 · 7", "chip": "финиш · почти минута до победителя",
    "say": "В гонке Хэмилтон шестой, Леклер седьмой, почти минута до победителя.",
    "hl": ["шестой", "минута"]},
   {"kind": "big", "big": "0,5 с", "chip": "приказ держать позиции",
    "say": "В конце Леклер подобрался на полсекунды, но команда велела держать позиции. Рисковать новой стычкой не стали.",
    "hl": ["полсекунды", "держать позиции"]},
   {"kind": "big", "big": "2027", "chip": "шанс догнать",
    "say": "Догнать помогут дополнительные послабления для отстающих моторов. Но Хэмилтон честно признаёт: это очень трудно.",
    "hl": ["послабления", "трудно"]},
   {"kind": "end", "tag": "Ferrari на LapRadar",
    "say": "Финал сезона в Абу-Даби смотрите на ЛапРадар. Время гонки проверьте в своём часовом поясе."}
  ],
  "en": [
   {"kind": "title", "head": "FERRARI: \"A YEAR BEHIND\"", "chip": "Hamilton after Qatar",
    "say": "\"We are a year behind everybody.\" That is Lewis Hamilton's verdict on Ferrari after Qatar.",
    "hl": ["year behind", "Ferrari"]},
   {"kind": "big", "big": "P7 · P9", "chip": "qualifying · Leclerc +1.2 s",
    "say": "Leclerc qualified seventh, over a second off pole, with Hamilton ninth. Vasseur called it the season's worst.",
    "hl": ["seventh", "worst"]},
   {"kind": "list", "head": "Where it hurts", "items": ["power unit", "straight-line speed"],
    "say": "The power unit is the problem: the red cars lack speed on the straights. The team knows where it erred.",
    "hl": ["power unit", "straights"]},
   {"kind": "big", "big": "6 · 7", "chip": "finish · almost a minute down",
    "say": "In the race Hamilton was sixth and Leclerc seventh, almost a minute behind the winner.",
    "hl": ["sixth", "minute"]},
   {"kind": "big", "big": "0.5 s", "chip": "hold position order",
    "say": "Leclerc closed to half a second, but the team said hold position. No risk of another clash.",
    "hl": ["half a second", "hold position"]},
   {"kind": "big", "big": "2027", "chip": "a chance to catch up",
    "say": "Extra development allowances for struggling engines should help. But Hamilton admits it will be very hard.",
    "hl": ["allowances", "hard"]},
   {"kind": "end", "tag": "Ferrari on LapRadar",
    "say": "Follow the Abu Dhabi finale on LapRadar. Check the race time in your own time zone."}
  ]
 }
}
