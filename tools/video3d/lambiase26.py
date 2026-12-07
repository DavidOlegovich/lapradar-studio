# Ламбиазе уходит в McLaren (выпуск 7.12.2026). Абу-Даби 6.12 стала последней гонкой Ферстаппена с Ламбиазе, Макс выиграл
# и плакал после финиша (F1.com, Sky). Вместе с 2016 года (F1.com). McLaren 9.04.2026: Chief Racing Officer, подчиняется Стелле
# (McLaren, ESPN, F1.com). Контракт с Red Bull до конца 2027, McLaren обещал «не позже 2028» (F1.com, Racer), Sky 6.12: переходит
# в следующем году, Браун надеется увидеть его в McLaren в 2027 (RN365). Кто новый инженер Макса, не говорим: не объявлено.
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 3}
_DUO = [{"o": "f1", "c": "navy", "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": "papaya", "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "lambiase-leaves-verstappen-for-mclaren",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["navy", "papaya", "navy"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Ламбиазе уходит от Ферстаппена в McLaren", "en": "Lambiase leaves Verstappen for McLaren"},
 "captions": {
  "ru": "Десять лет вместе и победа в последней гонке. Джанпьеро Ламбиазе уходит от Ферстаппена в McLaren руководить гоночной командой #LapRadar #F1 #Verstappen #Lambiase #McLaren",
  "en": "Ten years together and a win in their last race. Gianpiero Lambiase leaves Verstappen to run McLaren's race team #LapRadar #F1 #Verstappen #Lambiase #McLaren"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "halo", "car": 0, "act": {**_CV, "v": 28}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "stage", "items": _DUO, "bg": "gold", "r": 12.5, "r2": 11, "h": 2.6, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "carorbit", "car": 1, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "Ламбиазе", "sub": "уходит в McLaren"}, "en": {"head": "Lambiase", "sub": "off to McLaren"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Конец эпохи", "chip": "Ферстаппен · Ламбиазе",
    "say": "Абу-Даби стала последней гонкой Макса Ферстаппена с инженером Джанпьеро Ламбиазе. И Макс её выиграл.",
    "hl": ["последней", "гонкой"]},
   {"kind": "big", "big": "с 2016", "chip": "десять сезонов вместе",
    "say": "Они работали вместе с две тысячи шестнадцатого года. Все четыре титула Макса он выиграл с голосом Ламбиазе в наушниках.",
    "hl": ["четыре", "титула"]},
   {"kind": "big", "big": "P1", "chip": "Абу-Даби · слёзы после финиша",
    "say": "После финиша Макс не сдержал слёз. Победа за круг до конца стала их прощальным подарком друг другу.",
    "hl": ["слёз"]},
   {"kind": "big", "big": "McLaren", "chip": "руководитель гоночной команды",
    "say": "Ламбиазе уходит в Макларен. Там он будет руководить гоночной командой и подчиняться руководителю команды Андреа Стелле.",
    "hl": ["Макларен"]},
   {"kind": "big", "big": "2027?", "chip": "контракт с Red Bull до конца 2027",
    "say": "Контракт с Ред Булл у него до конца двадцать седьмого года, но в Макларене надеются увидеть его уже в следующем сезоне.",
    "hl": ["следующем", "сезоне"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Кто станет новым инженером Макса, пока не объявили. Следите за новостями на ЛапРадар.",
    "hl": ["новым", "инженером"]}
  ],
  "en": [
   {"kind": "title", "head": "End of an era", "chip": "Verstappen · Lambiase",
    "say": "Abu Dhabi was Max Verstappen's last race with engineer Gianpiero Lambiase. And Max won it.",
    "hl": ["last", "race"]},
   {"kind": "big", "big": "since 2016", "chip": "ten seasons together",
    "say": "They had worked together since twenty sixteen. All four of Max's titles came with Lambiase's voice on the radio.",
    "hl": ["four", "titles"]},
   {"kind": "big", "big": "P1", "chip": "Abu Dhabi · tears at the flag",
    "say": "Max was in tears after the flag. A win with a lap to go was their farewell gift to each other.",
    "hl": ["tears"]},
   {"kind": "big", "big": "McLaren", "chip": "chief racing officer",
    "say": "Lambiase is off to McLaren as chief racing officer, running the race team and reporting to team principal Andrea Stella.",
    "hl": ["McLaren"]},
   {"kind": "big", "big": "2027?", "chip": "Red Bull deal runs to end of 2027",
    "say": "His Red Bull contract runs to the end of twenty twenty-seven, but McLaren hope to have him as early as next season.",
    "hl": ["next", "season"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Max's new engineer hasn't been named yet. Follow the news on LapRadar.",
    "hl": ["new", "engineer"]}
  ]
 }
}
