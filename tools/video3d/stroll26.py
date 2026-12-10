# Стролл, 14 сходов (выпуск 10.12.2026). 14 сходов: GPblog, GPFans, RN365, Sky (9.12: в списке из пяти пилотов с 14 сходами,
# значит в Абу-Даби не сошёл). Рекорд с де Чезарисом (1986, 1987) и Баррикелло (1997) (RN365, GPFans, FormulaOneHistory).
# 0 очков, лучший P12 в Малайзии (GPblog, PlanetF1, racingstatisticsf1). Aston Martin берёт вину на надёжность, мотор Honda (RN365, Sportsnaut).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_DUO = [{"o": "f1", "c": "green", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "green", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "stroll-2026-fourteen-dnfs-record",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["green", "green", "silver", "red"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Стролл: 14 сходов и ноль очков", "en": "Stroll: 14 DNFs and zero points"},
 "captions": {
  "ru": "14 сходов за сезон, ноль очков и лучший результат 12-е место. Стролл повторил антирекорд, которому почти 40 лет #LapRadar #F1 #Stroll #AstonMartin #F12026",
  "en": "14 retirements, zero points and a best finish of 12th. Stroll matched an unwanted record that's almost 40 years old #LapRadar #F1 #Stroll #AstonMartin #F12026"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "carorbit", "car": 2, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "14 сходов", "sub": "антирекорд Стролла"}, "en": {"head": "14 DNFs", "sub": "Stroll's unwanted record"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Антирекорд Стролла", "chip": "Aston Martin · сезон 2026",
    "say": "Лэнс Стролл повторил рекорд, который никто не хочет. Четырнадцать сходов за один сезон.",
    "hl": ["Четырнадцать", "сходов"]},
   {"kind": "big", "big": "14", "chip": "сходов из 23 гонок",
    "say": "Из двадцати трёх гонок Стролл не доехал до финиша в четырнадцати.",
    "hl": ["четырнадцати"]},
   {"kind": "big", "big": "1986 · 1997", "chip": "де Чезарис · Баррикелло",
    "say": "Раньше столько сходов было только у Андреа де Чезариса и Рубенса Баррикелло. Этому рекорду почти сорок лет.",
    "hl": ["почти", "сорок", "лет"]},
   {"kind": "big", "big": "0 очков", "chip": "лучший результат P12",
    "say": "За весь сезон ни одного очка. Лучший результат двенадцатое место в Малайзии.",
    "hl": ["ни", "одного", "очка"]},
   {"kind": "big", "big": "Honda", "chip": "новый мотор, старые проблемы",
    "say": "В Астон Мартин признали, что виновата надёжность. Первый год с моторами Хонда получился очень тяжёлым.",
    "hl": ["надёжность"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Выкарабкается ли Астон Мартин в двадцать седьмом? Пиши в комментариях и следи за новостями на ЛапРадар.",
    "hl": ["в", "двадцать", "седьмом"]}
  ],
  "en": [
   {"kind": "title", "head": "Stroll's unwanted record", "chip": "Aston Martin · 2026 season",
    "say": "Lance Stroll matched the record nobody wants. Fourteen retirements in one season.",
    "hl": ["Fourteen", "retirements"]},
   {"kind": "big", "big": "14", "chip": "DNFs from 23 races",
    "say": "Out of twenty-three races, Stroll failed to finish fourteen.",
    "hl": ["fourteen"]},
   {"kind": "big", "big": "1986 · 1997", "chip": "de Cesaris · Barrichello",
    "say": "Only Andrea de Cesaris and Rubens Barrichello had retired that often before. The record is almost forty years old.",
    "hl": ["almost", "forty", "years"]},
   {"kind": "big", "big": "0 points", "chip": "best finish P12",
    "say": "Not a single point all season. His best result was twelfth in Malaysia.",
    "hl": ["single", "point"]},
   {"kind": "big", "big": "Honda", "chip": "new engine, old problems",
    "say": "Aston Martin admitted reliability was to blame. The first year with Honda engines was a very hard one.",
    "hl": ["reliability"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Can Aston Martin bounce back in twenty twenty-seven? Tell us in the comments and follow the news on LapRadar.",
    "hl": ["bounce", "back"]}
  ]
 }
}
