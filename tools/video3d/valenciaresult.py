# Итоги Гран-при Валенсии MotoGP 2026 (29.11): победа Р. Фернандеса, Маркес вторым в последней гонке, Aprilia берёт зачёт производителей, второе место Беццекки, титул Moto2 у Гонсалеса.
# Факты и источники: tools/topics.md («Источники 29.11: итоги Валенсии»). Байки условные: цвета по палитре, без логотипов и названий команд в кадре.
# Время по городам не называем. Карты Валенсии в студии нет: трасса Имола (день), в кадре не выдаём её за Валенсию. HQ, не cinema (итоги гонки).
# Палитры по номерам мотоциклов: 0 nero (Фернандес), 1 rosso (Маркес), 2 arancio (Акоста), 3-4 nero (Беццекки, Мартин), 5 rosso, 6 arancio.
_BIKE = lambda at, fi=5, dist=8, dist2=6.5, h=3.2, h2=2.8, side=-2.2, side2=1.8, **k: {
    "type": "chase", "follow": "bike", "fi": fi, "dist": dist, "dist2": dist2, "h": h, "h2": h2, "side": side, "side2": side2,
    "look": 22, "drop": 2, "noCut": True, "act": {"type": "motogp", "at": at, **k}}
_PODIUM = [{"o": "bike", "c": "rosso", "n": 93, "x": -2.7, "lean": 0.3, "s": 1.15, "y": 0.4},
           {"o": "bike", "c": "nero", "n": 25, "x": 0, "lean": 0.0, "s": 1.25, "y": 0.4},
           {"o": "bike", "c": "arancio", "n": 37, "x": 2.7, "lean": -0.3, "s": 1.15, "y": 0.4}]
_DUO = [{"o": "bike", "c": "nero", "n": 72, "x": -1.5, "lean": 0.3, "s": 1.15, "y": 0.4},
        {"o": "bike", "c": "nero", "n": 89, "x": 1.5, "lean": -0.3, "s": 1.15, "y": 0.4}]
VIDEO = {
 "slug": "valencia-motogp-2026-result",
 "track": "imola",
 "theme": "day",
 "hq": {"bikes": ["nero", "rosso", "arancio", "nero", "nero", "rosso", "arancio"]},
 "coverText": {"ru": {"head": "ИТОГИ ВАЛЕНСИИ", "sub": "Фернандес выиграл, Маркес второй"},
               "en": {"head": "VALENCIA RESULT", "sub": "Fernández wins, Márquez second"}},
 "shots": [
  # 1 крючок: лидер в чёрной палитре
  _BIKE(0.12, fi=0, dist=6.5, dist2=5.5, h=2.4, h2=2.2, side=-1.1, side2=-0.9),
  # 2 подиум
  {"type": "stage", "items": _PODIUM, "bg": "gold", "confetti": True, "r": 11, "r2": 9.5, "h": 2.2, "h2": 2.6, "a0": 0.45, "a1": -0.35, "spin": 0, "ly": 1.7},
  # 3 Маркес, последняя гонка
  _BIKE(0.4, fi=5, dist=7, dist2=6, h=2.8, h2=2.6, side=2.0, side2=-1.6),
  # 4 зачёт производителей
  {"type": "stage", "items": [{"o": "bike", "c": "nero", "n": 25, "x": -1.4, "lean": 0.3, "s": 1.2, "y": 0.4}, {"o": "bike", "c": "rosso", "n": 93, "x": 1.5, "lean": -0.3, "s": 1.2, "y": 0.4}],
   "bg": "blue", "beams": True, "r": 8, "r2": 7.2, "h": 1.6, "h2": 1.9, "a0": -0.6, "a1": 0.4, "spin": 0.3, "ly": 2.1},
  # 5 борьба за второе место
  {"type": "stage", "items": _DUO, "bg": "blue", "r": 8, "r2": 7, "h": 1.6, "h2": 1.9, "a0": 0.5, "a1": -0.4, "spin": 0.3, "ly": 2.1},
  # 6 Moto2: кубок
  {"type": "stage", "items": [{"o": "trophy", "x": 0, "s": 1.2}], "confetti": True, "bg": "gold", "beams": True, "r": 7, "r2": 6, "h": 1.8, "h2": 2.0, "a0": 0.4, "a1": -0.4, "spin": 0.25, "ly": 1.6},
  # 7 конец эпохи 1000 кубов
  _BIKE(0.62, fi=3, dist=8, dist2=7, h=3.2, h2=3, side=-2.0, side2=2.0, **{"pass": 1}),
  # 8 финал
  {"type": "fly", "from": 0.0, "to": 0.08, "h": 60, "h2": 140, "side": -40, "ahead": 260}
 ],
 "coverShot": {"type": "chase", "follow": "bike", "fi": 0, "dist": 6, "h": 2.4, "side": -2.0, "look": 20, "drop": 2, "act": {"type": "motogp", "at": 0.12}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "follow": "bike", "fi": 0, "dist": 6, "h": 2.4, "side": -2.0, "look": 20, "drop": 2, "fov": 42, "act": {"type": "motogp", "at": 0.12}}},
  {"name": "podium", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": _PODIUM, "bg": "gold", "confetti": True, "r": 10.5, "h": 2.2, "a0": 0.3, "spin": 0, "ly": 1.7}},
  {"name": "farewell", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "follow": "bike", "fi": 5, "dist": 7, "h": 2.8, "side": 2.0, "look": 20, "drop": 2, "fov": 42, "act": {"type": "motogp", "at": 0.4}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "big", "chip": "Победа: Рауль Фернандес",
    "say": "Маркес прощался с Мотоджипи, но финал выиграл не он. Победил Рауль Фернандес на Априлии.",
    "hl": ["Рауль Фернандес", "Априлии"]},
   {"kind": "big", "chip": "Фернандес · Маркес +2,2 · Акоста +2,4",
    "say": "Маркес проиграл две и две десятых секунды. Третьим финишировал Педро Акоста.",
    "hl": ["две и две десятых", "Акоста"]},
   {"kind": "big", "chip": "Маркес · последняя гонка · P2",
    "say": "Для Маркеса это была последняя гонка в Мотоджипи. Он закончил карьеру вторым местом.",
    "hl": ["последняя гонка", "вторым"]},
   {"kind": "big", "chip": "Aprilia · зачёт производителей", "min": 4.6,
    "say": "Априлия выиграла зачёт производителей и прервала шестилетнюю серию Дукати.",
    "hl": ["Априлия", "шестилетнюю"]},
   {"kind": "big", "chip": "Беццекки P4 · Мартин P5",
    "say": "Борьба за второе место в чемпионате. Беццекки приехал четвёртым, Мартин пятым, серебро у Беццекки.",
    "hl": ["Беццекки", "серебро"]},
   {"kind": "big", "chip": "Moto2 · чемпион Гонсалес",
    "say": "В Мото два титул взял Мануэль Гонсалес, он опередил Изана Гевару.",
    "hl": ["Мануэль Гонсалес", "Гевару"]},
   {"kind": "big", "chip": "Конец эры 1000 кубов",
    "say": "Это была последняя гонка эры тысячи кубов. С две тысячи двадцать седьмого моторы будут на восемьсот пятьдесят.",
    "hl": ["тысячи кубов", "восемьсот пятьдесят"]},
   {"kind": "end", "tag": "Валенсия · 29 ноября",
    "say": "Итоги сезона и живая карта гонок, смотрите на ЛапРадар.",
    "hl": ["ЛапРадар"]}
  ],
  "en": [
   {"kind": "big", "chip": "Winner: Raúl Fernández",
    "say": "Márquez was saying goodbye to MotoGP, but he did not win the finale. Raúl Fernández did, on an Aprilia.",
    "hl": ["Raúl Fernández", "Aprilia"]},
   {"kind": "big", "chip": "Fernández · Márquez +2.2 · Acosta +2.4",
    "say": "Márquez lost by two point two seconds. Pedro Acosta took third.",
    "hl": ["two point two", "Acosta"]},
   {"kind": "big", "chip": "Márquez · final race · P2",
    "say": "It was Márquez's last MotoGP race. He ended his career with second place.",
    "hl": ["last MotoGP race", "second place"]},
   {"kind": "big", "chip": "Aprilia · constructors' title", "min": 4.6,
    "say": "Aprilia won the constructors' title and ended Ducati's six-year run.",
    "hl": ["Aprilia", "six-year"]},
   {"kind": "big", "chip": "Bezzecchi P4 · Martín P5",
    "say": "The fight for second in the championship. Bezzecchi finished fourth, Martín fifth, and silver went to Bezzecchi.",
    "hl": ["Bezzecchi", "silver"]},
   {"kind": "big", "chip": "Moto2 · champion González",
    "say": "In Moto2 the title went to Manuel González, ahead of Izan Guevara.",
    "hl": ["Manuel González", "Guevara"]},
   {"kind": "big", "chip": "End of the 1000cc era",
    "say": "It was the last race of the thousand cc era. From twenty twenty-seven the engines are eight hundred fifty cc.",
    "hl": ["thousand cc", "eight hundred fifty"]},
   {"kind": "end", "tag": "Valencia · 29 Nov",
    "say": "Season results and the live race map, only on LapRadar.",
    "hl": ["LapRadar"]}
  ]
 }
}
