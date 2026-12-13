# Ферстаппен на 24 часа Дайтоны (выпуск 13.12.2026). Rolex 24, 28–31 января 2027, старт сезона IMSA (Autosport, GPFans, Motor1);
# №03 Mercedes-AMG GT3 EVO, GTD Pro, Verstappen Racing с Lone Star Racing (Racer, Autosport); напарники Гунон и Хункаделья,
# победа в классе в Дайтоне 2023 (Kursiv/Motorsport, GPFans); ливрея синий/серебро как банка Red Bull, с красным и жёлтым (Motor1, Racer,
# Speedcafe); Нюрбургринг 24 в мае: лидировал, сход из-за привода за 4 часа до финиша (GPFans). Без логотипов в кадре.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 3}
_DUO = [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "silver", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "verstappen-daytona-24-livery",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["navy", "silver", "navy"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Ферстаппен едет на 24 часа Дайтоны", "en": "Verstappen is going to the Daytona 24"},
 "captions": {
  "ru": "В зимний перерыв Ферстаппен не отдыхает. В январе он дебютирует в 24 часах Дайтоны, и машина у него в цветах банки энергетика #LapRadar #Verstappen #Daytona24 #IMSA #F1",
  "en": "No winter break for Verstappen. He makes his Daytona 24 debut in January, in a car painted like an energy drink can #LapRadar #Verstappen #Daytona24 #IMSA #F1"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "halo", "car": 0, "act": {**_CV, "v": 28}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "carorbit", "car": 1, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Дайтона", "sub": "Ферстаппен · 24 часа"}, "en": {"head": "Daytona", "sub": "Verstappen · 24 hours"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Дайтона", "chip": "Ферстаппен · 24 часа",
    "say": "Пока все отдыхают, Ферстаппен едет в Америку. В январе он дебютирует в двадцатичетырёхчасовой гонке Дайтоны.",
    "hl": ["дебютирует"]},
   {"kind": "big", "big": "28–31 января", "chip": "Rolex 24 · старт сезона IMSA",
    "say": "Гонка пройдёт в конце января и откроет сезон американской серии И-М-С-А.",
    "hl": ["конце", "января"]},
   {"kind": "big", "big": "№ 03", "chip": "Mercedes-AMG GT3 · класс GTD Pro",
    "say": "Он поедет на машине класса GT3 под своим номером три, в команде Ферстаппен Рейсинг.",
    "hl": ["номером", "три"]},
   {"kind": "big", "big": "Гунон · Хункаделья", "chip": "напарники",
    "say": "Его напарники Жюль Гунон и Дани Хункаделья. В двадцать третьем году они вместе уже выиграли Дайтону в своём классе.",
    "hl": ["уже", "выиграли"]},
   {"kind": "big", "big": "Синий и серебро", "chip": "цвета банки энергетика",
    "say": "Ливрею показали на этой неделе: синий и серебро, как на банке энергетика, с красными и жёлтыми деталями.",
    "hl": ["синий", "и", "серебро"]},
   {"kind": "big", "big": "Нюрбургринг", "chip": "реванш после схода",
    "say": "На двадцати четырёх часах Нюрбургринга в мае он шёл впереди, пока за четыре часа до финиша не сломался привод. Теперь попробует снова.",
    "hl": ["попробует", "снова"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Сможет ли Макс выиграть с первой попытки? Пиши в комментариях. Больше автоспорта на ЛапРадар.",
    "hl": ["с", "первой", "попытки"]}
  ],
  "en": [
   {"kind": "title", "head": "Daytona", "chip": "Verstappen · 24 hours",
    "say": "While everyone else rests, Verstappen heads to America. In January he makes his Daytona 24 Hours debut.",
    "hl": ["debut"]},
   {"kind": "big", "big": "Jan 28–31", "chip": "Rolex 24 · IMSA season opener",
    "say": "The race is at the end of January and opens the IMSA season.",
    "hl": ["end", "of", "January"]},
   {"kind": "big", "big": "No. 03", "chip": "Mercedes-AMG GT3 · GTD Pro",
    "say": "He'll drive a GT3 car with his number three, for Verstappen Racing.",
    "hl": ["number", "three"]},
   {"kind": "big", "big": "Gounon · Juncadella", "chip": "team-mates",
    "say": "His team-mates are Jules Gounon and Dani Juncadella, who already won their class at Daytona together in twenty twenty-three.",
    "hl": ["already", "won"]},
   {"kind": "big", "big": "Blue and silver", "chip": "energy drink can colours",
    "say": "The livery was revealed this week: blue and silver like an energy drink can, with red and yellow details.",
    "hl": ["blue", "and", "silver"]},
   {"kind": "big", "big": "Nurburgring", "chip": "unfinished business",
    "say": "At the Nurburgring 24 in May he was leading until a driveshaft failed four hours from the end. Now he tries again.",
    "hl": ["tries", "again"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Can Max win at the first attempt? Tell us in the comments. More motorsport on LapRadar.",
    "hl": ["first", "attempt"]}
  ]
 }
}
