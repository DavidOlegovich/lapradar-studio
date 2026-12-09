# 10 спринтов в 2027 (выпуск 9.12.2026). Календарь 2027: 24 гонки, спринтов 10 вместо 6 (F1.com, Autosport, Sky). Впервые спринт
# в Монако (Sky, ESPN, Reuters). Спринты: Бахрейн (открытие), Австралия, Япония, Монако, Монреаль, Сильверстоун, Монца, Сан-Паулу,
# Лусаил, Абу-Даби (F1.com, Autosport). Очки в спринте первым восьми (Sky); 10 побед = 80 очков (RN365). Сезон 14.03 Бахрейн, финал
# 12.12 Абу-Даби (Sportcal, EWN). Аудитория спринт-уикендов на 12% выше (ESPN, F1).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_TRIO = [{"o": "f1", "c": "papaya", "s": 1.0, "x": 0, "z": -0.6}, {"o": "f1", "c": "red", "s": 1.0, "x": -3.2, "ry": 0.3}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 3.2, "ry": -0.3}]

VIDEO = {
 "slug": "f1-2027-ten-sprints",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["papaya", "red", "papaya", "silver"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "10 спринтов в 2027 году и даже Монако", "en": "10 Sprints in 2027, Monaco included"},
 "captions": {
  "ru": "В 2027 году спринтов будет 10 вместо 6, и впервые спринт пройдёт в Монако. Где ещё будут спринты и сколько очков они дают #LapRadar #F1 #F1Sprint #MonacoGP #F12027",
  "en": "There will be 10 Sprints in 2027 instead of 6, and Monaco gets its first ever. Where the rest are and how many points are on offer #LapRadar #F1 #F1Sprint #MonacoGP #F12027"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 1, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 2, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "stage", "items": _TRIO, "bg": "gold", "r": 13.5, "r2": 12, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "10 спринтов", "sub": "сезон 2027"}, "en": {"head": "10 Sprints", "sub": "2027 season"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "10 спринтов", "chip": "сезон 2027",
    "say": "В двадцать седьмом году в Формуле один будет рекордные десять спринтов. Раньше их было шесть.",
    "hl": ["десять", "спринтов"]},
   {"kind": "big", "big": "Монако", "chip": "первый спринт в истории",
    "say": "Главный сюрприз в Монако. Там, где обогнать почти невозможно, впервые проведут спринт.",
    "hl": ["Монако"]},
   {"kind": "big", "big": "Бахрейн → Абу-Даби", "chip": "спринт в первой и последней гонке",
    "say": "Со спринта сезон начнётся в Бахрейне и им же закончится в Абу-Даби.",
    "hl": ["начнётся", "закончится"]},
   {"kind": "big", "big": "+7", "chip": "Австралия · Япония · Монреаль · Сильверстоун · Монца · Бразилия · Катар",
    "say": "Ещё семь спринтов пройдут в Австралии, Японии, Монреале, Сильверстоуне, Монце, Бразилии и Катаре.",
    "hl": ["семь"]},
   {"kind": "big", "big": "80 очков", "chip": "очки получают первые восемь",
    "say": "За спринт очки получают первые восемь. Кто выиграет все десять, получит восемьдесят очков, это больше трёх побед в гонках.",
    "hl": ["восемьдесят", "очков"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Какой спринт ждёшь больше всего? Пиши в комментариях и следи за межсезоньем на ЛапРадар.",
    "hl": ["больше", "всего"]}
  ],
  "en": [
   {"kind": "title", "head": "10 Sprints", "chip": "2027 season",
    "say": "Formula One will have a record ten Sprints in twenty twenty-seven, up from six.",
    "hl": ["ten", "Sprints"]},
   {"kind": "big", "big": "Monaco", "chip": "first Sprint ever",
    "say": "The big surprise is Monaco. The track where overtaking is almost impossible gets its first ever Sprint.",
    "hl": ["Monaco"]},
   {"kind": "big", "big": "Bahrain → Abu Dhabi", "chip": "Sprint at the first and last race",
    "say": "The season starts with a Sprint in Bahrain and ends with one in Abu Dhabi.",
    "hl": ["starts", "ends"]},
   {"kind": "big", "big": "+7", "chip": "Australia · Japan · Montreal · Silverstone · Monza · Brazil · Qatar",
    "say": "Seven more are in Australia, Japan, Montreal, Silverstone, Monza, Brazil and Qatar.",
    "hl": ["Seven"]},
   {"kind": "big", "big": "80 points", "chip": "top eight score",
    "say": "The top eight score in a Sprint. Win all ten and that's eighty points, more than three Grand Prix wins.",
    "hl": ["eighty", "points"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Which Sprint are you most excited for? Tell us in the comments and follow the off-season on LapRadar.",
    "hl": ["most", "excited"]}
  ]
 }
}
