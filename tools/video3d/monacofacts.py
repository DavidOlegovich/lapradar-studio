# Монако: 5 фактов, промо недели LapRadar League в Монако (выпуск 28.12.2026, v2: город, без травы у дороги). Факты, по два источника:
# 3,337 км, самая короткая трасса календаря, 78 кругов, ~260 км, единственное исключение из 305 км (Mercedes-AMG F1, Williams F1, Motorsport.com);
# шпилька Fairmont самый медленный поворот сезона, меньше 50 км/ч (Pirelli, Mercedes-AMG F1 45–48 км/ч, Williams ~30 mph);
# единственный тоннель в F1, изгиб в нём быстрее 260 км/ч (Pirelli, Williams F1, Wikipedia); Сенна 6 побед, 5 подряд 1989–1993 (Wikipedia, Motorsport.com, Sportskeeda);
# первая гонка 14.04.1929, победил William Grover-Williams на Bugatti (Motorsport.com, Autosport, Ferrari). Игровое Монако: LapRadar 27.12.
VIDEO = {
 "slug": "monaco-five-facts-2",
 "track": "monaco",
 "theme": "day",
 "hq": {
  "cars": [
   [
    "#dc2626",
    "#f3f4f6"
   ],
   [
    "#0f766e",
    "#f3f4f6"
   ],
   [
    "#2563eb",
    "#f3f4f6"
   ]
  ],
  "lampFade": True,
  "street": True
 },
 "look": "cinema",
 "titles": {
  "ru": "Монако: 5 фактов о самой знаменитой трассе F1",
  "en": "Monaco: 5 facts about F1's most famous track"
 },
 "shots": [
  {
   "type": "chase",
   "car": 0,
   "dist": 10,
   "dist2": 9,
   "h": 3.6,
   "h2": 3.2,
   "side": 0,
   "side2": 0,
   "look": 30,
   "drop": 2.5,
   "noCut": True,
   "act": {
    "type": "follow",
    "at": 0.3
   }
  },
  {
   "type": "low",
   "car": 0,
   "side": 2.7,
   "fw": 4.2,
   "h": 0.38,
   "fov": 52,
   "act": {
    "type": "convoy",
    "at": "straight",
    "v": 22,
    "n": 3
   }
  },
  {
   "type": "halo",
   "car": 0,
   "act": {
    "type": "convoy",
    "at": "straight",
    "v": 26,
    "n": 3
   }
  },
  {
   "type": "carorbit",
   "car": 1,
   "r": 11,
   "r2": 10,
   "h": 2.0,
   "h2": 2.4,
   "a0": 2.4,
   "a1": 3.0,
   "fov": 46,
   "ly": 0.9,
   "act": {
    "type": "convoy",
    "at": "straight",
    "v": 22,
    "n": 3
   }
  },
  {
   "type": "chase",
   "car": 0,
   "dist": 11,
   "dist2": 9.5,
   "h": 4,
   "h2": 3.4,
   "side": -1.5,
   "side2": 1.5,
   "look": 35,
   "drop": 2.5,
   "noCut": True,
   "act": {
    "type": "follow"
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "f1r",
     "c": "#1e40af",
     "a": "#e5e7eb",
     "era": "60",
     "s": 1.25
    }
   ],
   "bg": "gold",
   "r": 11,
   "r2": 9.5,
   "h": 2.6,
   "h2": 2.2,
   "a0": 1.0,
   "a1": 0.3,
   "spin": 0.05,
   "ly": 0.6
  },
  {
   "type": "fly",
   "from": 0.0,
   "to": 0.08,
   "h": 60,
   "h2": 140,
   "side": -40,
   "ahead": 260
  }
 ],
 "coverText": {
  "ru": {
   "head": "Монако",
   "sub": "5 фактов о самой знаменитой трассе"
  },
  "en": {
   "head": "Monaco",
   "sub": "5 facts about the most famous track"
  }
 },
 "coverShot": {
  "type": "carorbit",
  "car": 0,
  "r": 9.5,
  "h": 1.4,
  "a0": 1.75,
  "a1": 1.75,
  "fov": 44,
  "act": {
   "type": "convoy",
   "at": 0.04,
   "v": 1,
   "n": 2
  }
 },
 "images": [
  {
   "name": "cover",
   "w": 1200,
   "h": 630,
   "t": 2.0,
   "u": 0.5,
   "shot": {
    "type": "carorbit",
    "car": 0,
    "r": 9,
    "h": 1.3,
    "a0": 1.7,
    "a1": 1.7,
    "fov": 40,
    "act": {
     "type": "convoy",
     "at": 0.04,
     "v": 1,
     "n": 2
    }
   }
  },
  {
   "name": "car",
   "w": 1200,
   "h": 800,
   "t": 2.0,
   "u": 0.5,
   "shot": {
    "type": "stage",
    "items": [
     {
      "o": "f1",
      "c": "#00afca",
      "a": "#fec50c",
      "s": 1.0
     }
    ],
    "bg": "gold",
    "r": 12.5,
    "h": 2.6,
    "a0": 0.9,
    "spin": 0,
    "ly": 0.9,
    "beams": False
   }
  },
  {
   "name": "pack",
   "w": 1200,
   "h": 800,
   "t": 2.0,
   "u": 0.5,
   "shot": {
    "type": "chase",
    "car": 0,
    "dist": 10,
    "h": 3.4,
    "side": -2,
    "look": 30,
    "drop": 2,
    "fov": 46,
    "act": {
     "type": "follow",
     "at": 0.3
    }
   }
  }
 ],
 "scenes": {
  "ru": [
   {
    "kind": "title",
    "head": "Монако",
    "chip": "трасса недели в LapRadar League",
    "say": "Эту неделю в ЛапРадар Лиг гоняем в Монако. Пять фактов о самой знаменитой уличной трассе Формулы-1.",
    "hl": [
     "пять",
     "фактов"
    ]
   },
   {
    "kind": "big",
    "big": "3,337 км",
    "chip": "самая короткая в календаре",
    "say": "Три километра триста тридцать семь метров, самый короткий круг в календаре. Поэтому гонка всего около двухсот шестидесяти километров, это единственное исключение из правила трёхсот пяти.",
    "hl": [
     "самый",
     "короткий"
    ]
   },
   {
    "kind": "big",
    "big": "< 50 км/ч",
    "chip": "шпилька Fairmont",
    "say": "Шпилька у отеля Фэрмонт самый медленный поворот сезона: меньше пятидесяти километров в час.",
    "hl": [
     "самый",
     "медленный"
    ]
   },
   {
    "kind": "big",
    "big": "260+ км/ч",
    "chip": "единственный тоннель в F1",
    "say": "А сразу за ней единственный тоннель в Формуле-1. Изгиб внутри него проходят быстрее двухсот шестидесяти.",
    "hl": [
     "единственный",
     "тоннель"
    ]
   },
   {
    "kind": "big",
    "big": "6 побед",
    "chip": "рекорд Сенны",
    "say": "Больше всех в Монако побеждал Айртон Сенна, шесть раз, из них пять подряд, с восемьдесят девятого по девяносто третий.",
    "hl": [
     "шесть",
     "раз"
    ]
   },
   {
    "kind": "big",
    "big": "1929",
    "chip": "первая гонка",
    "say": "А первую гонку провели в двадцать девятом году. Выиграл Уильям Гровер-Уильямс на Бугатти.",
    "hl": [
     "двадцать",
     "девятом"
    ]
   },
   {
    "kind": "end",
    "tag": "LapRadar League · lapradar.com",
    "say": "Проедь Монако в ЛапРадар Лиг: узкие улицы, тоннель и гавань с яхтами. Бесплатно, прямо в браузере.",
    "hl": [
     "узкие",
     "улицы"
    ]
   }
  ],
  "en": [
   {
    "kind": "title",
    "head": "Monaco",
    "chip": "LapRadar League track of the week",
    "say": "This week LapRadar League races in Monaco. Five facts about the most famous street circuit in Formula 1.",
    "hl": [
     "five",
     "facts"
    ]
   },
   {
    "kind": "big",
    "big": "3.337 km",
    "chip": "shortest on the calendar",
    "say": "Three point three three seven kilometres, the shortest lap on the calendar. So the race is only about two hundred and sixty kilometres, the one exception to the three hundred and five kilometre rule.",
    "hl": [
     "shortest"
    ]
   },
   {
    "kind": "big",
    "big": "< 50 km/h",
    "chip": "Fairmont hairpin",
    "say": "The Fairmont hairpin is the slowest corner of the season, taken at under fifty kilometres per hour.",
    "hl": [
     "slowest"
    ]
   },
   {
    "kind": "big",
    "big": "260+ km/h",
    "chip": "the only tunnel in F1",
    "say": "Right after it comes the only tunnel in Formula 1. The kink inside is taken at more than two hundred and sixty.",
    "hl": [
     "only",
     "tunnel"
    ]
   },
   {
    "kind": "big",
    "big": "6 wins",
    "chip": "Senna's record",
    "say": "Ayrton Senna has won the most in Monaco, six times, five of them in a row from 1989 to 1993.",
    "hl": [
     "six",
     "times"
    ]
   },
   {
    "kind": "big",
    "big": "1929",
    "chip": "the first race",
    "say": "The first race was held in 1929. William Grover-Williams won it in a Bugatti.",
    "hl": [
     "1929"
    ]
   },
   {
    "kind": "end",
    "tag": "LapRadar League · lapradar.com",
    "say": "Drive Monaco in LapRadar League: narrow streets, the tunnel and a harbour full of yachts. Free, right in your browser.",
    "hl": [
     "narrow",
     "streets"
    ]
   }
  ]
 },
 "captions": {
  "ru": "Монако: самый короткий круг, самый медленный поворот, единственный тоннель, 6 побед Сенны и первая гонка в 1929. Эту неделю гоняем Монако в LapRadar League, бесплатно в браузере #LapRadar #F1 #Monaco #MonacoGP #SimRacing",
  "en": "Monaco: the shortest lap, the slowest corner, the only tunnel, 6 wins for Senna and the first race in 1929. This week LapRadar League races in Monaco, free in your browser #LapRadar #F1 #Monaco #MonacoGP #SimRacing"
 },
 "city": True
}
