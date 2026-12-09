# McLaren подал запрос на пересмотр (выпуск 9.12.2026). Подан во вторник вечером 8.12 (Crash, Sky/GDR). FIA приняла запрос,
# слушание в пятницу 11.12 по видеосвязи, вызваны представители McLaren и Тим Мэйлон (Autosport, GPblog, PaddockNews24).
# Два этапа: сначала признают ли новый элемент значимым, только потом пересмотр самого штрафа (F1LivePulse, PaddockNews24).
# Ставка: 3-е место у команд (485:484) и около $10 млн (The Race, Yahoo).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_DUO = [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "mclaren-review-hearing-friday",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["papaya", "silver", "navy", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "McLaren подал протест: слушание в пятницу", "en": "McLaren review: hearing on Friday"},
 "captions": {
  "ru": "McLaren всё-таки пошёл в бой за третье место. FIA приняла запрос на пересмотр штрафа Норриса, слушание уже в пятницу #LapRadar #F1 #McLaren #Norris #RedBull",
  "en": "McLaren are fighting for third after all. The FIA has accepted their review of Norris's penalty and the hearing is on Friday #LapRadar #F1 #McLaren #Norris #RedBull"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Пятница", "sub": "McLaren против штрафа"}, "en": {"head": "Friday", "sub": "McLaren vs the penalty"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "McLaren идёт в бой", "chip": "запрос на пересмотр подан",
    "say": "Макларен всё-таки оспаривает штраф Норриса. Запрос на пересмотр команда подала во вторник вечером.",
    "hl": ["оспаривает"]},
   {"kind": "big", "big": "Пятница", "chip": "слушание по видеосвязи",
    "say": "Эф-И-А запрос приняла. Слушание пройдёт в пятницу, на него вызвали представителей Макларена и спортивного директора Эф-И-А.",
    "hl": ["в", "пятницу"]},
   {"kind": "big", "big": "Шаг 1", "chip": "есть ли новое доказательство",
    "say": "Сначала стюарды решат, есть ли у Макларена действительно новое и важное доказательство. Если нет, на этом всё закончится.",
    "hl": ["новое"]},
   {"kind": "big", "big": "Шаг 2", "chip": "пересмотр штрафа",
    "say": "Только если доказательство примут, стюарды заново посмотрят на борьбу Норриса с Расселлом и решат, оставить ли пять секунд.",
    "hl": ["пять", "секунд"]},
   {"kind": "big", "big": "485 : 484", "chip": "≈ $10 млн на кону",
    "say": "Если штраф отменят, Норрис вернётся на четвёртое место, а третье у команд снова будет у Макларена.",
    "hl": ["третье"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Решение расскажем сразу, как оно появится. Следите на ЛапРадар.",
    "hl": ["сразу"]}
  ],
  "en": [
   {"kind": "title", "head": "McLaren fight on", "chip": "review request lodged",
    "say": "McLaren are challenging Norris's penalty after all. The team lodged its review request on Tuesday evening.",
    "hl": ["challenging"]},
   {"kind": "big", "big": "Friday", "chip": "hearing by video call",
    "say": "The FIA has accepted it. The hearing is on Friday, with McLaren's representatives and the FIA sporting director called in.",
    "hl": ["Friday"]},
   {"kind": "big", "big": "Step 1", "chip": "is there new evidence",
    "say": "First the stewards decide whether McLaren really have new and significant evidence. If not, it ends there.",
    "hl": ["new"]},
   {"kind": "big", "big": "Step 2", "chip": "reviewing the penalty",
    "say": "Only if the evidence is accepted will they look again at Norris's fight with Russell and decide on the five seconds.",
    "hl": ["five", "seconds"]},
   {"kind": "big", "big": "485 : 484", "chip": "≈ $10m at stake",
    "say": "If the penalty goes, Norris is back to fourth and third in the constructors' goes back to McLaren.",
    "hl": ["third"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "We'll bring you the verdict as soon as it's out. Follow it on LapRadar.",
    "hl": ["verdict"]}
  ]
 }
}
