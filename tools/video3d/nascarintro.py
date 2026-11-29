# Что такое NASCAR: вводный ролик для тех, кто знает только F1 (начало серии про другие чемпионаты). Выпуск 30.11.2026.
# Овал, пелетон сток-каров (act stockpack, условные цвета, без ливрей и спонсоров), HQ + look cinema. Камера (shots) общая для всех языков.
# Факты (по два источника в content/nascarintro.py): самогонщики, основание 1948, этапы, жёлтые флаги, драфт, Chase 2026, Daytona 500.
VIDEO = {
 "slug": "what-is-nascar",
 "stockNums": [70, 37, 58, 64, 26, 85, 92, 13, 49, 30],  # номера, не совпадающие с прежним набором реальных
 "track": "oval",
 "theme": "day",
 "hq": True,
 "look": "cinema",
 "shots": [
  {"type": "chase", "follow": "stock", "fi": 7, "dist": 13, "dist2": 11, "h": 5.5, "h2": 4.5, "side": 0, "side2": 0, "look": 30, "drop": 10, "noCut": True, "act": {"type": "stockpack", "at": 0.02}},
  {"type": "stage", "items": [{"o": "stock", "c": "#c27a2c", "s": 1.0, "retro": True}], "bg": "gold", "r": 11, "r2": 10, "h": 2.3, "h2": 2.8, "a0": -0.9, "a1": 0.3, "spin": 0.3, "ly": 0.9},
  {"type": "chase", "follow": "stock", "fi": 7, "dist": 14, "dist2": 11, "h": 6, "h2": 5, "side": 2, "side2": -1.5, "look": 40, "drop": 10, "noCut": True, "act": {"type": "stockpack", "at": 0.3, "pass": 1}},
  {"type": "chase", "follow": "stock", "fi": 7, "dist": 12, "dist2": 10, "h": 5, "h2": 4.5, "side": -1.5, "side2": 1.5, "look": 35, "drop": 10, "noCut": True, "act": {"type": "stockpack", "at": 0.15, "pass": 3}},
  {"type": "stage", "items": [{"o": "trophy", "c": "#facc15", "s": 1.0}], "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "follow": "stock", "fi": 7, "dist": 12, "dist2": 14, "h": 6, "h2": 5, "side": -2, "side2": 2, "look": 45, "drop": 10, "noCut": True, "act": {"type": "stockpack", "at": 0.55, "pass": 6}},
  {"type": "fly", "from": 0.0, "to": 0.08, "h": 60, "h2": 140, "side": -40, "ahead": 260}
 ],
 "coverShot": {"type": "chase", "follow": "stock", "fi": 7, "dist": 9, "h": 4, "side": 0, "look": 30, "drop": 0, "noCut": True, "act": {"type": "stockpack", "at": 0.02}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "follow": "stock", "fi": 7, "dist": 9, "h": 3.5, "side": -6.5, "look": 25, "drop": 2, "fov": 40, "act": {"type": "stockpack", "at": 0.02}}},
  {"name": "pack", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "follow": "stock", "fi": 7, "dist": 10, "h": 6, "side": 4, "look": 50, "drop": 3, "fov": 46, "act": {"type": "stockpack", "at": 0.25}}},
  {"name": "car", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": [{"o": "stock", "c": "#3b82f6", "s": 1.3}], "bg": "gold", "r": 12.5, "h": 2.6, "a0": 0.9, "spin": 0, "ly": 0.9, "beams": False}}
 ],
 "coverText": {"ru": {"head": "Что такое NASCAR", "sub": "Коротко для тех, кто знает только F1"}, "en": {"head": "What is NASCAR", "sub": "A quick start for F1 fans"}},
 "scenes": {
  "ru": [
   {"kind": "title", "head": "ЧТО ТАКОЕ NASCAR", "chip": "~40 машин · только налево",
    "say": "Около сорока машин в одной стае, и на овалах все поворачивают только налево. Знакомьтесь, НАСКАР.",
    "hl": ["сорока", "налево"]},
   {"kind": "big", "big": "1948", "chip": "самогонщики · Билл Франс-старший",
    "say": "Всё началось с перевозчиков самогона. В тысяча девятьсот сорок восьмом Билл Франс основал НАСКАР в Дайтона-Бич.",
    "hl": ["самогона", "сорок восьмом"]},
   {"kind": "big", "big": "3", "chip": "этапы · очки топ-10",
    "say": "Гонка делится на этапы, обычно на три. В конце этапа десять лучших получают очки.",
    "hl": ["три", "десять лучших"]},
   {"kind": "list", "head": "Жёлтый флаг и драфт", "items": ["пейс-кар", "перезапуск", "драфт"],
    "say": "После аварии выезжает пейс-кар, поле собирается и стартует заново. А в драфте едущему сзади легче.",
    "hl": ["пейс-кар", "драфте"]},
   {"kind": "big", "big": "10", "chip": "Chase · 16 пилотов · без выбываний",
    "say": "В сезоне две тысячи двадцать шестого чемпиона решали десять гонок Чейза: шестнадцать лучших, без выбываний.",
    "hl": ["десять гонок", "шестнадцать"]},
   {"kind": "big", "big": "200", "chip": "Daytona 500 · 200 кругов",
    "say": "Главная гонка года, Дайтона пятьсот. Двести кругов каждый февраль, впервые её провели в пятьдесят девятом.",
    "hl": ["Дайтона пятьсот", "февраль"]},
   {"kind": "end", "tag": "NASCAR на LapRadar",
    "say": "НАСКАР уже на ЛапРадар, с живым таймингом. Дальше расскажем и про другие чемпионаты."}
  ],
  "en": [
   {"kind": "title", "head": "WHAT IS NASCAR", "chip": "~40 cars · left turns only",
    "say": "Around forty cars in one pack, and on ovals everyone turns only left. Meet NASCAR.",
    "hl": ["forty", "left"]},
   {"kind": "big", "big": "1948", "chip": "moonshine runners · Bill France Sr.",
    "say": "It started with moonshine runners. In nineteen forty eight, Bill France founded NASCAR in Daytona Beach.",
    "hl": ["moonshine", "forty eight"]},
   {"kind": "big", "big": "3", "chip": "stages · top 10 score",
    "say": "A race is split into stages, usually three. At the end of each stage the top ten score points.",
    "hl": ["three", "top ten"]},
   {"kind": "list", "head": "Yellow flag and drafting", "items": ["pace car", "restart", "draft"],
    "say": "After a crash the pace car leads the field, the pack bunches up and restarts. In the draft, the car behind has it easier.",
    "hl": ["pace car", "draft"]},
   {"kind": "big", "big": "10", "chip": "Chase · 16 drivers · no eliminations",
    "say": "In twenty twenty six the title was settled over ten Chase races: sixteen drivers, no eliminations.",
    "hl": ["ten", "sixteen"]},
   {"kind": "big", "big": "200", "chip": "Daytona 500 · 200 laps",
    "say": "The biggest race of the year, the Daytona five hundred. Two hundred laps every February, first run in nineteen fifty nine.",
    "hl": ["Daytona", "February"]},
   {"kind": "end", "tag": "NASCAR on LapRadar",
    "say": "NASCAR is already on LapRadar, with live timing. Next up, other championships."}
  ]
 }
}
