# Германия без Формулы-1 на RTL и Sky с 2028 (выпуск 17.12.2026). Факты, по два источника:
# RTL отказался от торгов за права с 2028, Sky (принадлежит RTL с июня 2026) тоже уходит (GPblog 12.12, GPFans 14.12, ran.de/SID, Flashscore);
# RTL показывает F1 с 1991, дебют Шумахера, 7 титулов (GPblog, ran.de, auto-motor-und-sport, GPFans); больше €100 млн в сезон по Bild, слова Инги Лешек (GPblog, GPFans);
# зрители RTL 2,04 млн (2022) → 1,21 млн (2026) (GPFans, RacingNews365 1,21 млн); весь сезон 2027 на Sky и RTL (GPblog, Horizont);
# кандидаты Amazon, Apple, DAZN, Paramount+ по Bild (GPblog, GPFans, netzwelt), скорее всего не бесплатное ТВ (GPFans, netzwelt).
VIDEO = {
 "slug": "germany-f1-tv-2028",
 "track": "spielberg",
 "theme": "dusk",
 "hq": {
  "cars": [
   [
    "#111111",
    "#dd0000"
   ],
   [
    "#dd0000",
    "#ffcc00"
   ],
   [
    "#ffcc00",
    "#111111"
   ]
  ],
  "lampFade": True
 },
 "look": "cinema",
 "titles": {
  "ru": "Германия без Формулы-1 по ТВ? RTL и Sky уходят",
  "en": "Germany losing F1 on TV? RTL and Sky walk away"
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
     "o": "f1",
     "c": "#111111",
     "a": "#dd0000",
     "s": 1.0
    }
   ],
   "bg": "gold",
   "r": 12,
   "r2": 11,
   "h": 2.4,
   "h2": 2.8,
   "a0": -0.8,
   "a1": 0.3,
   "spin": 0.25,
   "ly": 0.9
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
   "head": "Германия без F1?",
   "sub": "RTL и Sky уходят с 2028"
  },
  "en": {
   "head": "Germany without F1?",
   "sub": "RTL and Sky out from 2028"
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
      "c": "#111111",
      "a": "#dd0000",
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
    "head": "Германия без F1?",
    "chip": "телеправа с 2028",
    "say": "Немецкие болельщики теряют привычную Формулу-1. RTL и Sky отказались бороться за права на трансляции с двадцать восьмого года.",
    "hl": [
     "отказались"
    ]
   },
   {
    "kind": "big",
    "big": "1991",
    "chip": "RTL и Шумахер",
    "say": "RTL показывает гонки с девяносто первого. Тогда же дебютировал Михаэль Шумахер, и его семь титулов немцы смотрели на этом канале.",
    "hl": [
     "семь",
     "титулов"
    ]
   },
   {
    "kind": "big",
    "big": "€100 млн+",
    "chip": "за сезон, по данным Bild",
    "say": "По данным Bild, за права просят больше ста миллионов евро в сезон. В RTL говорят, что спортивные права должны окупаться.",
    "hl": [
     "ста",
     "миллионов"
    ]
   },
   {
    "kind": "big",
    "big": "2,04 → 1,21 млн",
    "chip": "зрителей RTL на гонку",
    "say": "Зрителей тоже стало меньше. В двадцать втором гонку на RTL смотрели около двух миллионов человек, а в этом сезоне около миллиона двухсот тысяч.",
    "hl": [
     "стало",
     "меньше"
    ]
   },
   {
    "kind": "big",
    "big": "2027",
    "chip": "последний сезон",
    "say": "Весь следующий сезон ещё покажут Sky и RTL. А дальше у Формулы-1 в Германии будет новый дом.",
    "hl": [
     "новый",
     "дом"
    ]
   },
   {
    "kind": "big",
    "big": "Кто следующий?",
    "chip": "Amazon · Apple · DAZN · Paramount+",
    "say": "Кто это будет, пока неизвестно. Bild называет Amazon, Apple, DAZN и Paramount+. Скорее всего, смотреть гонки придётся по платной подписке.",
    "hl": [
     "платной",
     "подписке"
    ]
   },
   {
    "kind": "end",
    "tag": "LapRadar · lapradar.com",
    "say": "А где вы смотрите Формулу-1? Пишите в комментариях. Больше автоспорта на ЛапРадар.",
    "hl": [
     "где",
     "вы",
     "смотрите"
    ]
   }
  ],
  "en": [
   {
    "kind": "title",
    "head": "Germany without F1?",
    "chip": "TV rights from 2028",
    "say": "German fans are losing the Formula 1 they grew up with. RTL and Sky have pulled out of the race for broadcast rights from 2028.",
    "hl": [
     "pulled",
     "out"
    ]
   },
   {
    "kind": "big",
    "big": "1991",
    "chip": "RTL and Schumacher",
    "say": "RTL has shown races since 1991. That is when Michael Schumacher made his debut, and Germans watched all seven of his titles on that channel.",
    "hl": [
     "seven",
     "titles"
    ]
   },
   {
    "kind": "big",
    "big": "€100m+",
    "chip": "per season, says Bild",
    "say": "According to Bild, the asking price is more than 100 million euros a season. RTL says sports rights have to make economic sense.",
    "hl": [
     "100",
     "million"
    ]
   },
   {
    "kind": "big",
    "big": "2.04 → 1.21m",
    "chip": "RTL viewers per race",
    "say": "Audiences have shrunk too. In 2022 about two million people watched a race on RTL, this season about 1.2 million.",
    "hl": [
     "shrunk",
     "too"
    ]
   },
   {
    "kind": "big",
    "big": "2027",
    "chip": "the final season",
    "say": "Sky and RTL will still show the whole of next season. After that, F1 in Germany needs a new home.",
    "hl": [
     "new",
     "home"
    ]
   },
   {
    "kind": "big",
    "big": "Who is next?",
    "chip": "Amazon · Apple · DAZN · Paramount+",
    "say": "Nobody knows yet. Bild names Amazon, Apple, DAZN and Paramount+. Most likely, fans will need a paid subscription.",
    "hl": [
     "paid",
     "subscription"
    ]
   },
   {
    "kind": "end",
    "tag": "LapRadar · lapradar.com",
    "say": "Where do you watch Formula 1? Tell us in the comments. More motorsport on LapRadar.",
    "hl": [
     "Where",
     "do",
     "you",
     "watch"
    ]
   }
  ]
 },
 "captions": {
  "ru": "С 2028 года Формулу-1 в Германии не покажут ни RTL, ни Sky. Кто заберёт права и где вы смотрите гонки? #LapRadar #F1 #Formula1 #Германия #ТВ",
  "en": "From 2028 neither RTL nor Sky will show F1 in Germany. Who gets the rights, and where do you watch? #LapRadar #F1 #Formula1 #Germany #TV"
 }
}
