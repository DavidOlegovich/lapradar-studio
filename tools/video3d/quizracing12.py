# Викторина «Какой ты фанат гонок? 12 вопросов без F1 и MotoGP» (18.12.2026): 4 лёгких, 4 средних, 4 сложных, 4 варианта, 3 секунды на ответ.
# Только сток-кары, GT, прототипы и ралли. Ответы по двум источникам: Ле-Ман с 1923, Кристенсен 9, Porsche 19 побед (Wikipedia 24h Le Mans, Motorsport.com);
# Джонсон 7 титулов вровень с Петти и Эрнхардтом, 5 подряд (NASCAR.com, Guinness, Wikipedia); Петерансель 14 побед в «Дакаре», 6 мото + 8 авто (Guinness, Red Bull, Audi);
# «Дакар-2027» в Португалии и Марокко, разово (Al Jazeera, Cycle News, Autoguide, motorcycle.com); «Зелёный ад» от Стюарта, «Великая американская гонка» Дайтона 500 (Wikipedia, NASCAR.com).
VIDEO = {
 "slug": "racing-quiz-12",
 "id": "racing-quiz-12",
 "track": "oval",
 "theme": "day",
 "hq": {
  "cars": [
   [
    "#2563eb",
    "#facc15"
   ],
   [
    "#f97316",
    "#111827"
   ],
   [
    "#16a34a",
    "#f8fafc"
   ],
   [
    "#e5e7eb",
    "#dc2626"
   ]
  ],
  "models": [
   "proto",
   "gt",
   "proto",
   "gt",
   "gt",
   "proto",
   "gt",
   "proto"
  ],
  "lampFade": True
 },
 "titles": {
  "ru": "Какой ты фанат гонок? 12 вопросов без F1 и MotoGP",
  "en": "How big a racing fan are you? 12 questions beyond F1 and MotoGP"
 },
 "captions": {
  "ru": "Какой ты фанат гонок? Ле-Ман, NASCAR, ралли и Дакар: 12 вопросов без F1 и MotoGP, 3 секунды на ответ. Пиши свой счёт в комментариях #LapRadar #автоспорт #ЛеМан #Дакар #викторина",
  "en": "How big a racing fan are you? Le Mans, NASCAR, rally and Dakar: 12 questions beyond F1 and MotoGP, 3 seconds each. Drop your score in the comments #LapRadar #motorsport #LeMans #Dakar #quiz"
 },
 "coverText": {
  "ru": {
   "head": "Какой ты фанат гонок?",
   "sub": "12 вопросов без F1 и MotoGP"
  },
  "en": {
   "head": "How big a racing fan are you?",
   "sub": "Beyond F1 and MotoGP"
  }
 },
 "coverShot": {
  "type": "stage",
  "items": [
   {
    "o": "proto",
    "c": "#111827",
    "a": "#ef4444",
    "x": -3.3,
    "z": -1,
    "ry": 0.25
   },
   {
    "o": "gt",
    "c": "#facc15",
    "a": "#111827",
    "x": 0,
    "ry": 0
   },
   {
    "o": "rally",
    "c": "#f3f4f6",
    "a": "#2563eb",
    "x": 3.3,
    "z": -1,
    "ry": -0.25
   }
  ],
  "bg": "gold",
  "r": 14,
  "r2": 14,
  "h": 2.6,
  "h2": 2.6,
  "a0": 0.15,
  "a1": 0.15,
  "spin": 0,
  "ly": 0.7
 },
 "shots": [
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": 0,
   "side2": 0,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.02,
    "pass": 0
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "proto",
     "c": "#2563eb",
     "a": "#facc15",
     "s": 1.2
    }
   ],
   "bg": "blue",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "car": 0,
   "dist": 12,
   "dist2": 10,
   "h": 4.5,
   "h2": 4,
   "side": -1.2,
   "side2": 1.2,
   "look": 26,
   "drop": 3,
   "noCut": True,
   "paint": {
    "0": {
     "c": "#2563eb",
     "a": "#facc15",
     "p": "band"
    },
    "1": {
     "c": "#f97316",
     "a": "#111827",
     "p": "stripe"
    },
    "2": {
     "c": "#16a34a",
     "a": "#f8fafc",
     "p": "split"
    },
    "3": {
     "c": "#e5e7eb",
     "a": "#dc2626",
     "p": "fade"
    }
   },
   "act": {
    "type": "convoy",
    "at": "straight",
    "n": 4,
    "v": 55
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "rally",
     "c": "#f3f4f6",
     "a": "#dc2626",
     "s": 1.25
    }
   ],
   "bg": "gold",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": 0.6,
   "a1": -0.4,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": 2,
   "side2": -1.5,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.3,
    "pass": 1
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "gt",
     "c": "#f97316",
     "a": "#111827",
     "x": -2.2,
     "ry": 0.3
    },
    {
     "o": "gt",
     "c": "#16a34a",
     "a": "#f8fafc",
     "x": 2.2,
     "ry": -0.3
    }
   ],
   "bg": "red",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "carorbit",
   "car": 1,
   "r": 11,
   "r2": 10,
   "h": 2.2,
   "h2": 1.7,
   "a0": 0.7,
   "a1": 1.4,
   "fov": 48,
   "ly": 0.8,
   "paint": {
    "0": {
     "c": "#2563eb",
     "a": "#facc15",
     "p": "band"
    },
    "1": {
     "c": "#f97316",
     "a": "#111827",
     "p": "stripe"
    },
    "2": {
     "c": "#16a34a",
     "a": "#f8fafc",
     "p": "split"
    },
    "3": {
     "c": "#e5e7eb",
     "a": "#dc2626",
     "p": "fade"
    }
   },
   "act": {
    "type": "convoy",
    "at": "straight",
    "n": 2,
    "v": 16
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "rally",
     "c": "#2563eb",
     "a": "#f8fafc",
     "x": -2.2,
     "ry": 0.3
    },
    {
     "o": "proto",
     "c": "#e5e7eb",
     "a": "#dc2626",
     "x": 2.2,
     "ry": -0.3
    }
   ],
   "bg": "blue",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": -2,
   "side2": 2,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.55,
    "pass": 3
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "proto",
     "c": "#111827",
     "a": "#ef4444",
     "x": -3.3,
     "z": -1,
     "ry": 0.25
    },
    {
     "o": "gt",
     "c": "#facc15",
     "a": "#111827",
     "x": 0,
     "ry": 0
    },
    {
     "o": "rally",
     "c": "#f3f4f6",
     "a": "#2563eb",
     "x": 3.3,
     "z": -1,
     "ry": -0.25
    }
   ],
   "bg": "gold",
   "r": 14,
   "r2": 12,
   "h": 3,
   "h2": 2.6,
   "a0": 0.35,
   "a1": -0.25,
   "spin": 0.03,
   "ly": 0.7
  },
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": 0,
   "side2": 0,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.02,
    "pass": 0
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "proto",
     "c": "#2563eb",
     "a": "#facc15",
     "s": 1.2
    }
   ],
   "bg": "blue",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "car": 0,
   "dist": 12,
   "dist2": 10,
   "h": 4.5,
   "h2": 4,
   "side": -1.2,
   "side2": 1.2,
   "look": 26,
   "drop": 3,
   "noCut": True,
   "paint": {
    "0": {
     "c": "#2563eb",
     "a": "#facc15",
     "p": "band"
    },
    "1": {
     "c": "#f97316",
     "a": "#111827",
     "p": "stripe"
    },
    "2": {
     "c": "#16a34a",
     "a": "#f8fafc",
     "p": "split"
    },
    "3": {
     "c": "#e5e7eb",
     "a": "#dc2626",
     "p": "fade"
    }
   },
   "act": {
    "type": "convoy",
    "at": "straight",
    "n": 4,
    "v": 55
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "rally",
     "c": "#f3f4f6",
     "a": "#dc2626",
     "s": 1.25
    }
   ],
   "bg": "gold",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": 0.6,
   "a1": -0.4,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": 2,
   "side2": -1.5,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.3,
    "pass": 1
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "gt",
     "c": "#f97316",
     "a": "#111827",
     "x": -2.2,
     "ry": 0.3
    },
    {
     "o": "gt",
     "c": "#16a34a",
     "a": "#f8fafc",
     "x": 2.2,
     "ry": -0.3
    }
   ],
   "bg": "red",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "carorbit",
   "car": 1,
   "r": 11,
   "r2": 10,
   "h": 2.2,
   "h2": 1.7,
   "a0": 0.7,
   "a1": 1.4,
   "fov": 48,
   "ly": 0.8,
   "paint": {
    "0": {
     "c": "#2563eb",
     "a": "#facc15",
     "p": "band"
    },
    "1": {
     "c": "#f97316",
     "a": "#111827",
     "p": "stripe"
    },
    "2": {
     "c": "#16a34a",
     "a": "#f8fafc",
     "p": "split"
    },
    "3": {
     "c": "#e5e7eb",
     "a": "#dc2626",
     "p": "fade"
    }
   },
   "act": {
    "type": "convoy",
    "at": "straight",
    "n": 2,
    "v": 16
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "rally",
     "c": "#2563eb",
     "a": "#f8fafc",
     "x": -2.2,
     "ry": 0.3
    },
    {
     "o": "proto",
     "c": "#e5e7eb",
     "a": "#dc2626",
     "x": 2.2,
     "ry": -0.3
    }
   ],
   "bg": "blue",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": -2,
   "side2": 2,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.55,
    "pass": 3
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "proto",
     "c": "#111827",
     "a": "#ef4444",
     "x": -3.3,
     "z": -1,
     "ry": 0.25
    },
    {
     "o": "gt",
     "c": "#facc15",
     "a": "#111827",
     "x": 0,
     "ry": 0
    },
    {
     "o": "rally",
     "c": "#f3f4f6",
     "a": "#2563eb",
     "x": 3.3,
     "z": -1,
     "ry": -0.25
    }
   ],
   "bg": "gold",
   "r": 14,
   "r2": 12,
   "h": 3,
   "h2": 2.6,
   "a0": 0.35,
   "a1": -0.25,
   "spin": 0.03,
   "ly": 0.7
  },
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": 0,
   "side2": 0,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.02,
    "pass": 0
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "proto",
     "c": "#2563eb",
     "a": "#facc15",
     "s": 1.2
    }
   ],
   "bg": "blue",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "car": 0,
   "dist": 12,
   "dist2": 10,
   "h": 4.5,
   "h2": 4,
   "side": -1.2,
   "side2": 1.2,
   "look": 26,
   "drop": 3,
   "noCut": True,
   "paint": {
    "0": {
     "c": "#2563eb",
     "a": "#facc15",
     "p": "band"
    },
    "1": {
     "c": "#f97316",
     "a": "#111827",
     "p": "stripe"
    },
    "2": {
     "c": "#16a34a",
     "a": "#f8fafc",
     "p": "split"
    },
    "3": {
     "c": "#e5e7eb",
     "a": "#dc2626",
     "p": "fade"
    }
   },
   "act": {
    "type": "convoy",
    "at": "straight",
    "n": 4,
    "v": 55
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "rally",
     "c": "#f3f4f6",
     "a": "#dc2626",
     "s": 1.25
    }
   ],
   "bg": "gold",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": 0.6,
   "a1": -0.4,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "chase",
   "follow": "stock",
   "fi": 7,
   "dist": 13,
   "dist2": 11,
   "h": 5.5,
   "h2": 4.8,
   "side": 2,
   "side2": -1.5,
   "look": 32,
   "drop": 10,
   "noCut": True,
   "act": {
    "type": "stockpack",
    "at": 0.3,
    "pass": 1
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "gt",
     "c": "#f97316",
     "a": "#111827",
     "x": -2.2,
     "ry": 0.3
    },
    {
     "o": "gt",
     "c": "#16a34a",
     "a": "#f8fafc",
     "x": 2.2,
     "ry": -0.3
    }
   ],
   "bg": "red",
   "r": 11,
   "r2": 9.5,
   "h": 2.4,
   "h2": 2.2,
   "a0": -0.6,
   "a1": 0.3,
   "spin": 0.1,
   "ly": 0.7
  },
  {
   "type": "carorbit",
   "car": 1,
   "r": 11,
   "r2": 10,
   "h": 2.2,
   "h2": 1.7,
   "a0": 0.7,
   "a1": 1.4,
   "fov": 48,
   "ly": 0.8,
   "paint": {
    "0": {
     "c": "#2563eb",
     "a": "#facc15",
     "p": "band"
    },
    "1": {
     "c": "#f97316",
     "a": "#111827",
     "p": "stripe"
    },
    "2": {
     "c": "#16a34a",
     "a": "#f8fafc",
     "p": "split"
    },
    "3": {
     "c": "#e5e7eb",
     "a": "#dc2626",
     "p": "fade"
    }
   },
   "act": {
    "type": "convoy",
    "at": "straight",
    "n": 2,
    "v": 16
   }
  },
  {
   "type": "stage",
   "items": [
    {
     "o": "podium"
    },
    {
     "o": "trophy",
     "x": 0,
     "y": 1.2,
     "s": 0.6
    }
   ],
   "bg": "gold",
   "confetti": True,
   "beams": True,
   "r": 12,
   "r2": 10,
   "h": 3.2,
   "h2": 3.8,
   "a0": -0.5,
   "a1": 0.4,
   "spin": 0.2,
   "ly": 1.2
  },
  {
   "type": "fly",
   "from": 0.02,
   "to": 0.08,
   "h": 70,
   "h2": 150,
   "side": 40,
   "ahead": 260
  }
 ],
 "scenes": {
  "ru": [
   {
    "kind": "title",
    "head": "КАКОЙ ТЫ ФАНАТ ГОНОК?",
    "sub": "Без F1 и MotoGP",
    "chip": "Какой ты фанат гонок?",
    "say": "Какой ты фанат гонок? Двенадцать вопросов про Ле-Ман, НАСКАР, ралли и Дакар. Три секунды на ответ!",
    "hl": [
     "фанат",
     "Три"
    ]
   },
   {
    "kind": "quiz",
    "say": "Вопрос первый. Какой флаг показывают на финише гонки?",
    "min": 6.88,
    "quiz": {
     "tag": "Лёгкий · 1 из 12",
     "q": "Какой флаг показывают на финише гонки?",
     "opts": [
      "Красный",
      "Клетчатый",
      "Жёлтый",
      "Зелёный"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Клетчатый! Его видит каждый, кто доехал до финиша.",
    "min": 3.2,
    "hl": [
     "Клетчатый!"
    ],
    "quiz": {
     "tag": "Лёгкий · 1 из 12",
     "q": "Какой флаг показывают на финише гонки?",
     "opts": [
      "Красный",
      "Клетчатый",
      "Жёлтый",
      "Зелёный"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос второй. В какой стране проходят «24 часа Ле-Мана»?",
    "min": 7.11,
    "quiz": {
     "tag": "Лёгкий · 2 из 12",
     "q": "В какой стране проходят «24 часа Ле-Мана»?",
     "opts": [
      "Франция",
      "Бельгия",
      "Италия",
      "Германия"
     ],
     "ans": 0,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Во Франции! Трасса Сарт у города Ле-Ман.",
    "min": 3.2,
    "hl": [
     "Франции!"
    ],
    "quiz": {
     "tag": "Лёгкий · 2 из 12",
     "q": "В какой стране проходят «24 часа Ле-Мана»?",
     "opts": [
      "Франция",
      "Бельгия",
      "Италия",
      "Германия"
     ],
     "ans": 0,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос третий. Кто в ралли читает пилоту стенограмму трассы?",
    "min": 7.28,
    "quiz": {
     "tag": "Лёгкий · 3 из 12",
     "q": "Кто в ралли читает пилоту стенограмму трассы?",
     "opts": [
      "Механик",
      "Маршал",
      "Штурман",
      "Инженер"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Штурман! Он сидит рядом и диктует каждый поворот.",
    "min": 3.2,
    "hl": [
     "Штурман!"
    ],
    "quiz": {
     "tag": "Лёгкий · 3 из 12",
     "q": "Кто в ралли читает пилоту стенограмму трассы?",
     "opts": [
      "Механик",
      "Маршал",
      "Штурман",
      "Инженер"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос четвёртый. Какая знаменитая гонка проходит по пустыне и бездорожью?",
    "min": 8.08,
    "quiz": {
     "tag": "Лёгкий · 4 из 12",
     "q": "Какая знаменитая гонка проходит по пустыне и бездорожью?",
     "opts": [
      "Индианаполис 500",
      "Дакар",
      "Тарга Флорио",
      "Пайкс-Пик"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Дакар! Там соревнуются машины, мотоциклы и даже грузовики.",
    "min": 3.2,
    "hl": [
     "Дакар!"
    ],
    "quiz": {
     "tag": "Лёгкий · 4 из 12",
     "q": "Какая знаменитая гонка проходит по пустыне и бездорожью?",
     "opts": [
      "Индианаполис 500",
      "Дакар",
      "Тарга Флорио",
      "Пайкс-Пик"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quizend",
    "head": "Средний уровень",
    "rows": [],
    "say": "Средний уровень. Становится интереснее.",
    "hl": [
     "Средний"
    ]
   },
   {
    "kind": "quiz",
    "say": "Вопрос пятый. Какую гонку называют «Великой американской гонкой»?",
    "min": 7.56,
    "quiz": {
     "tag": "Средний · 5 из 12",
     "q": "Какую гонку называют «Великой американской гонкой»?",
     "opts": [
      "Дайтона 500",
      "Индианаполис 500",
      "12 часов Себринга",
      "Пти Ле-Ман"
     ],
     "ans": 0,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Дайтона пятьсот! Главная гонка сезона НАСКАР.",
    "min": 3.2,
    "hl": [
     "Дайтона"
    ],
    "quiz": {
     "tag": "Средний · 5 из 12",
     "q": "Какую гонку называют «Великой американской гонкой»?",
     "opts": [
      "Дайтона 500",
      "Индианаполис 500",
      "12 часов Себринга",
      "Пти Ле-Ман"
     ],
     "ans": 0,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос шестой. Как прозвали Северную петлю Нюрбургринга?",
    "min": 7.05,
    "quiz": {
     "tag": "Средний · 6 из 12",
     "q": "Как прозвали Северную петлю Нюрбургринга?",
     "opts": [
      "Храм скорости",
      "Зелёный ад",
      "Чёрный лес",
      "Карусель"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "«Зелёный ад»! Так её назвал Джеки Стюарт.",
    "min": 3.2,
    "hl": [
     "Зелёный",
     "ад»!"
    ],
    "quiz": {
     "tag": "Средний · 6 из 12",
     "q": "Как прозвали Северную петлю Нюрбургринга?",
     "opts": [
      "Храм скорости",
      "Зелёный ад",
      "Чёрный лес",
      "Карусель"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос седьмой. У какой марки больше всего побед в Ле-Мане?",
    "min": 7.22,
    "quiz": {
     "tag": "Средний · 7 из 12",
     "q": "У какой марки больше всего побед в Ле-Мане?",
     "opts": [
      "Audi",
      "Ferrari",
      "Toyota",
      "Porsche"
     ],
     "ans": 3,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Porsche! Девятнадцать общих побед, больше всех.",
    "min": 3.2,
    "hl": [
     "Porsche!"
    ],
    "quiz": {
     "tag": "Средний · 7 из 12",
     "q": "У какой марки больше всего побед в Ле-Мане?",
     "opts": [
      "Audi",
      "Ferrari",
      "Toyota",
      "Porsche"
     ],
     "ans": 3,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос восьмой. Рекорд НАСКАР: 7 титулов у Ричарда Петти, Дейла Эрнхардта и…",
    "min": 8.19,
    "quiz": {
     "tag": "Средний · 8 из 12",
     "q": "Рекорд НАСКАР: 7 титулов у Ричарда Петти, Дейла Эрнхардта и…",
     "opts": [
      "Джеффа Гордона",
      "Джимми Джонсона",
      "Тони Стюарта",
      "Кайла Буша"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Джимми Джонсона! Пять из семи титулов подряд.",
    "min": 3.2,
    "hl": [
     "Джонсона!"
    ],
    "quiz": {
     "tag": "Средний · 8 из 12",
     "q": "Рекорд НАСКАР: 7 титулов у Ричарда Петти, Дейла Эрнхардта и…",
     "opts": [
      "Джеффа Гордона",
      "Джимми Джонсона",
      "Тони Стюарта",
      "Кайла Буша"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quizend",
    "head": "Сложный уровень",
    "rows": [],
    "say": "Сложный уровень. Тут ошибаются даже знатоки.",
    "hl": [
     "Сложный"
    ]
   },
   {
    "kind": "quiz",
    "say": "Вопрос девятый. Сколько побед в Ле-Мане у рекордсмена Тома Кристенсена?",
    "min": 7.91,
    "quiz": {
     "tag": "Сложный · 9 из 12",
     "q": "Сколько побед в Ле-Мане у рекордсмена Тома Кристенсена?",
     "opts": [
      "6",
      "7",
      "9",
      "11"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Девять! Больше всех в истории гонки.",
    "min": 3.2,
    "hl": [
     "Девять!"
    ],
    "quiz": {
     "tag": "Сложный · 9 из 12",
     "q": "Сколько побед в Ле-Мане у рекордсмена Тома Кристенсена?",
     "opts": [
      "6",
      "7",
      "9",
      "11"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос десятый. Сколько раз выигрывал «Дакар» Стефан Петерансель?",
    "min": 7.56,
    "quiz": {
     "tag": "Сложный · 10 из 12",
     "q": "Сколько раз выигрывал «Дакар» Стефан Петерансель?",
     "opts": [
      "8",
      "11",
      "14",
      "17"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Четырнадцать! Шесть раз на мотоцикле и восемь на машине.",
    "min": 3.2,
    "hl": [
     "Четырнадцать!"
    ],
    "quiz": {
     "tag": "Сложный · 10 из 12",
     "q": "Сколько раз выигрывал «Дакар» Стефан Петерансель?",
     "opts": [
      "8",
      "11",
      "14",
      "17"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Вопрос одиннадцатый. В каком году прошли первые «24 часа Ле-Мана»?",
    "min": 7.62,
    "quiz": {
     "tag": "Сложный · 11 из 12",
     "q": "В каком году прошли первые «24 часа Ле-Мана»?",
     "opts": [
      "1906",
      "1923",
      "1937",
      "1950"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "В двадцать третьем! Ле-Ману больше ста лет.",
    "min": 3.2,
    "hl": [
     "больше",
     "ста"
    ],
    "quiz": {
     "tag": "Сложный · 11 из 12",
     "q": "В каком году прошли первые «24 часа Ле-Мана»?",
     "opts": [
      "1906",
      "1923",
      "1937",
      "1950"
     ],
     "ans": 1,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Последний вопрос. Где пройдёт «Дакар-2027»?",
    "min": 6.31,
    "quiz": {
     "tag": "Сложный · 12 из 12",
     "q": "Где пройдёт «Дакар-2027»?",
     "opts": [
      "Саудовская Аравия",
      "Аргентина и Чили",
      "Португалия и Марокко",
      "Египет"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "В Португалии и Марокко! Из Саудовской Аравии гонку перенесли, но только на один год.",
    "min": 3.2,
    "hl": [
     "Португалии",
     "Марокко!"
    ],
    "quiz": {
     "tag": "Сложный · 12 из 12",
     "q": "Где пройдёт «Дакар-2027»?",
     "opts": [
      "Саудовская Аравия",
      "Аргентина и Чили",
      "Португалия и Марокко",
      "Египет"
     ],
     "ans": 2,
     "abc": [
      "А",
      "Б",
      "В",
      "Г"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quizend",
    "head": "Считай очки",
    "rows": [
     "12/12 · знаток автоспорта",
     "8–11 · настоящий фанат",
     "4–7 · крепкий болельщик",
     "0–3 · смотри не только F1"
    ],
    "say": "Двенадцать из двенадцати: ты знаток автоспорта! От восьми: настоящий фанат. От четырёх: крепкий болельщик. Меньше: пора смотреть не только Формулу один.",
    "hl": [
     "знаток"
    ]
   },
   {
    "kind": "end",
    "tag": "Викторина · автоспорт",
    "say": "Пиши свой счёт в комментариях. Больше автоспорта на ЛапРадар."
   }
  ],
  "en": [
   {
    "kind": "title",
    "head": "HOW BIG A RACING FAN ARE YOU?",
    "sub": "Beyond F1 and MotoGP",
    "chip": "How big a racing fan are you?",
    "say": "How big a racing fan are you? Twelve questions about Le Mans, NASCAR, rally and the Dakar. Three seconds each!",
    "hl": [
     "fan",
     "Three"
    ]
   },
   {
    "kind": "quiz",
    "say": "Question one. Which flag is waved at the finish of a race?",
    "min": 7.16,
    "quiz": {
     "tag": "Easy · 1 of 12",
     "q": "Which flag is waved at the finish of a race?",
     "opts": [
      "Red",
      "Chequered",
      "Yellow",
      "Green"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Chequered! Everyone who makes it to the end sees it.",
    "min": 3.2,
    "hl": [
     "Chequered!"
    ],
    "quiz": {
     "tag": "Easy · 1 of 12",
     "q": "Which flag is waved at the finish of a race?",
     "opts": [
      "Red",
      "Chequered",
      "Yellow",
      "Green"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question two. Which country hosts the 24 Hours of Le Mans?",
    "min": 7.16,
    "quiz": {
     "tag": "Easy · 2 of 12",
     "q": "Which country hosts the 24 Hours of Le Mans?",
     "opts": [
      "France",
      "Belgium",
      "Italy",
      "Germany"
     ],
     "ans": 0,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "France! The Circuit de la Sarthe near the town of Le Mans.",
    "min": 3.2,
    "hl": [
     "France!"
    ],
    "quiz": {
     "tag": "Easy · 2 of 12",
     "q": "Which country hosts the 24 Hours of Le Mans?",
     "opts": [
      "France",
      "Belgium",
      "Italy",
      "Germany"
     ],
     "ans": 0,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question three. In rallying, who reads the pace notes to the driver?",
    "min": 7.74,
    "quiz": {
     "tag": "Easy · 3 of 12",
     "q": "In rallying, who reads the pace notes to the driver?",
     "opts": [
      "Mechanic",
      "Marshal",
      "Co-driver",
      "Engineer"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "The co-driver! Sitting alongside and calling every corner.",
    "min": 3.2,
    "hl": [
     "co-driver!"
    ],
    "quiz": {
     "tag": "Easy · 3 of 12",
     "q": "In rallying, who reads the pace notes to the driver?",
     "opts": [
      "Mechanic",
      "Marshal",
      "Co-driver",
      "Engineer"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question four. Which famous race crosses desert and off-road terrain?",
    "min": 7.79,
    "quiz": {
     "tag": "Easy · 4 of 12",
     "q": "Which famous race crosses desert and off-road terrain?",
     "opts": [
      "Indy 500",
      "Dakar",
      "Targa Florio",
      "Pikes Peak"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "The Dakar! Cars, bikes and even trucks take part.",
    "min": 3.2,
    "hl": [
     "Dakar!"
    ],
    "quiz": {
     "tag": "Easy · 4 of 12",
     "q": "Which famous race crosses desert and off-road terrain?",
     "opts": [
      "Indy 500",
      "Dakar",
      "Targa Florio",
      "Pikes Peak"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quizend",
    "head": "Medium level",
    "rows": [],
    "say": "Medium level. It gets trickier.",
    "hl": [
     "Medium"
    ]
   },
   {
    "kind": "quiz",
    "say": "Question five. Which race is called «The Great American Race»?",
    "min": 7.39,
    "quiz": {
     "tag": "Medium · 5 of 12",
     "q": "Which race is called «The Great American Race»?",
     "opts": [
      "Daytona 500",
      "Indy 500",
      "12 Hours of Sebring",
      "Petit Le Mans"
     ],
     "ans": 0,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "The Daytona 500! NASCAR's biggest race of the season.",
    "min": 3.2,
    "hl": [
     "Daytona"
    ],
    "quiz": {
     "tag": "Medium · 5 of 12",
     "q": "Which race is called «The Great American Race»?",
     "opts": [
      "Daytona 500",
      "Indy 500",
      "12 Hours of Sebring",
      "Petit Le Mans"
     ],
     "ans": 0,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question six. What is the Nürburgring Nordschleife nicknamed?",
    "min": 7.34,
    "quiz": {
     "tag": "Medium · 6 of 12",
     "q": "What is the Nürburgring Nordschleife nicknamed?",
     "opts": [
      "Temple of Speed",
      "Green Hell",
      "Black Forest",
      "Carousel"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "«The Green Hell»! Jackie Stewart gave it that name.",
    "min": 3.2,
    "hl": [
     "Green",
     "Hell»!"
    ],
    "quiz": {
     "tag": "Medium · 6 of 12",
     "q": "What is the Nürburgring Nordschleife nicknamed?",
     "opts": [
      "Temple of Speed",
      "Green Hell",
      "Black Forest",
      "Carousel"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question seven. Which make has won Le Mans the most times?",
    "min": 7.16,
    "quiz": {
     "tag": "Medium · 7 of 12",
     "q": "Which make has won Le Mans the most times?",
     "opts": [
      "Audi",
      "Ferrari",
      "Toyota",
      "Porsche"
     ],
     "ans": 3,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Porsche! Nineteen overall wins, more than anyone.",
    "min": 3.2,
    "hl": [
     "Porsche!"
    ],
    "quiz": {
     "tag": "Medium · 7 of 12",
     "q": "Which make has won Le Mans the most times?",
     "opts": [
      "Audi",
      "Ferrari",
      "Toyota",
      "Porsche"
     ],
     "ans": 3,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question eight. NASCAR record: 7 titles for Richard Petty, Dale Earnhardt and…",
    "min": 8.31,
    "quiz": {
     "tag": "Medium · 8 of 12",
     "q": "NASCAR record: 7 titles for Richard Petty, Dale Earnhardt and…",
     "opts": [
      "Jeff Gordon",
      "Jimmie Johnson",
      "Tony Stewart",
      "Kyle Busch"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Jimmie Johnson! Five of his seven came in a row.",
    "min": 3.2,
    "hl": [
     "Johnson!"
    ],
    "quiz": {
     "tag": "Medium · 8 of 12",
     "q": "NASCAR record: 7 titles for Richard Petty, Dale Earnhardt and…",
     "opts": [
      "Jeff Gordon",
      "Jimmie Johnson",
      "Tony Stewart",
      "Kyle Busch"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quizend",
    "head": "Hard level",
    "rows": [],
    "say": "Hard level. Even experts slip up here.",
    "hl": [
     "Hard"
    ]
   },
   {
    "kind": "quiz",
    "say": "Question nine. How many Le Mans wins does record holder Tom Kristensen have?",
    "min": 8.19,
    "quiz": {
     "tag": "Hard · 9 of 12",
     "q": "How many Le Mans wins does record holder Tom Kristensen have?",
     "opts": [
      "6",
      "7",
      "9",
      "11"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Nine! The most in the race's history.",
    "min": 3.2,
    "hl": [
     "Nine!"
    ],
    "quiz": {
     "tag": "Hard · 9 of 12",
     "q": "How many Le Mans wins does record holder Tom Kristensen have?",
     "opts": [
      "6",
      "7",
      "9",
      "11"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question ten. How many times has Stéphane Peterhansel won the Dakar?",
    "min": 7.74,
    "quiz": {
     "tag": "Hard · 10 of 12",
     "q": "How many times has Stéphane Peterhansel won the Dakar?",
     "opts": [
      "8",
      "11",
      "14",
      "17"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Fourteen! Six on bikes and eight in cars.",
    "min": 3.2,
    "hl": [
     "Fourteen!"
    ],
    "quiz": {
     "tag": "Hard · 10 of 12",
     "q": "How many times has Stéphane Peterhansel won the Dakar?",
     "opts": [
      "8",
      "11",
      "14",
      "17"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Question eleven. When was the first 24 Hours of Le Mans?",
    "min": 7.05,
    "quiz": {
     "tag": "Hard · 11 of 12",
     "q": "When was the first 24 Hours of Le Mans?",
     "opts": [
      "1906",
      "1923",
      "1937",
      "1950"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "1923! Le Mans is more than a hundred years old.",
    "min": 3.2,
    "hl": [
     "1923!"
    ],
    "quiz": {
     "tag": "Hard · 11 of 12",
     "q": "When was the first 24 Hours of Le Mans?",
     "opts": [
      "1906",
      "1923",
      "1937",
      "1950"
     ],
     "ans": 1,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quiz",
    "say": "Last question. Where will the 2027 Dakar be held?",
    "min": 6.65,
    "quiz": {
     "tag": "Hard · 12 of 12",
     "q": "Where will the 2027 Dakar be held?",
     "opts": [
      "Saudi Arabia",
      "Argentina and Chile",
      "Portugal and Morocco",
      "Egypt"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 3
    }
   },
   {
    "kind": "quiz",
    "say": "Portugal and Morocco! The race moved out of Saudi Arabia, but only for one year.",
    "min": 3.2,
    "hl": [
     "Portugal",
     "Morocco!"
    ],
    "quiz": {
     "tag": "Hard · 12 of 12",
     "q": "Where will the 2027 Dakar be held?",
     "opts": [
      "Saudi Arabia",
      "Argentina and Chile",
      "Portugal and Morocco",
      "Egypt"
     ],
     "ans": 2,
     "abc": [
      "A",
      "B",
      "C",
      "D"
     ],
     "cd": 0,
     "reveal": True
    }
   },
   {
    "kind": "quizend",
    "head": "Count your points",
    "rows": [
     "12/12 · Motorsport expert",
     "8–11 · True fan",
     "4–7 · Solid fan",
     "0–3 · Look beyond F1"
    ],
    "say": "Twelve out of twelve: you're a motorsport expert! Eight or more: a True fan. Four or more: a solid fan. Fewer: time to look beyond Formula One.",
    "hl": [
     "expert!"
    ]
   },
   {
    "kind": "end",
    "tag": "Motorsport quiz",
    "say": "Drop your score in the comments. More motorsport on LapRadar."
   }
  ]
 }
}
