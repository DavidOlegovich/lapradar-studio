# Брок Фини: чемпион Supercars 2026 уходит в NASCAR (выпуск 14.12.2026). Факты, по два источника:
# 24 года, чемпион Supercars 2026, многолетний контракт с RFK Racing, №99, часть сезона 2027, дебют 7 марта на COTA, полный сезон с 2028 (NASCAR.com, RACER, Jayski, Heavy);
# в 2027 продолжает весь сезон Supercars с Triple Eight (Ford Authority, NASCAR.com); третий из Supercars после Маркоса Эмброуза и Шейна ван Гисбергена (RACER, Ford Authority, EssentiallySports).
# Визуал: только сток-кары и кузовная GT, без логотипов и спонсоров.
_STOCK = {"type": "stockpack", "at": 0.02}
VIDEO = {
 "slug": "feeney-supercars-champion-to-nascar",
 "track": "oval",
 "theme": "day",
 "look": "cinema",
 "titles": {"ru": "Чемпион Supercars Брок Фини уходит в NASCAR", "en": "Supercars champion Broc Feeney heads to NASCAR"},
 "captions": {
  "ru": "Брок Фини выиграл Supercars и подписал многолетний контракт с RFK Racing. Дебют 7 марта в Остине, полный сезон NASCAR с 2028 года #LapRadar #NASCAR #Supercars #BrocFeeney #автоспорт",
  "en": "Broc Feeney won Supercars and signed a multi-year deal with RFK Racing. Debut on March 7 in Austin, full NASCAR season from 2028 #LapRadar #NASCAR #Supercars #BrocFeeney #motorsport"
 },
 "shots": [
  {"type": "chase", "follow": "stock", "fi": 7, "dist": 12, "dist2": 9, "h": 4, "h2": 3.5, "side": -3, "side2": 2, "look": 30, "drop": 2, "act": {**_STOCK}},
  {"type": "stage", "items": [{"o": "gt", "c": "#1d4ed8", "a": "#f3f4f6", "s": 1.25, "ry": 0.4}], "confetti": True, "bg": "gold", "r": 11, "r2": 9.5, "h": 2.4, "h2": 2.0, "a0": 0.9, "a1": 0.1, "spin": 0.05, "ly": 0.7},
  {"type": "stage", "items": [{"o": "stock", "c": "#f3f4f6", "n": 99, "s": 1.3}], "bg": "blue", "r": 11, "r2": 9, "h": 2.6, "h2": 3.2, "a0": -0.9, "a1": 0.3, "spin": 0.2, "ly": 0.9},
  {"type": "chase", "follow": "stock", "fi": 7, "dist": 14, "dist2": 10, "h": 6, "h2": 4, "side": 3, "side2": -2, "look": 40, "drop": 2, "act": {"type": "stockpack", "at": 0.3, "pass": 1}},
  {"type": "stage", "items": [{"o": "gt", "c": "#1d4ed8", "a": "#f3f4f6", "x": -2.6, "ry": 0.4}, {"o": "stock", "c": "#f3f4f6", "n": 99, "x": 2.6, "ry": -0.4}], "bg": "gold", "r": 13, "r2": 11, "h": 2.8, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.7},
  {"type": "orbit", "r": 420, "r2": 340, "h": 170, "h2": 130, "a0": 1.0, "a1": 1.5, "at": 0.0, "act": {"type": "stockpack", "at": 0.0}},
  {"type": "chase", "follow": "stock", "fi": 7, "dist": 10, "dist2": 14, "h": 7, "h2": 5, "side": 4, "side2": -3, "look": 50, "drop": 3, "act": {"type": "stockpack", "at": 0.55, "pass": 6}},
  {"type": "fly", "from": 0.0, "to": 0.08, "h": 60, "h2": 140, "side": -40, "ahead": 260}
 ],
 "coverText": {"ru": {"head": "Фини в NASCAR", "sub": "Чемпион Supercars · №99"}, "en": {"head": "Feeney to NASCAR", "sub": "Supercars champion · No. 99"}},
 "coverShot": {"type": "stage", "items": [{"o": "stock", "c": "#f3f4f6", "n": 99, "s": 1.3}], "bg": "blue", "r": 10, "h": 2.6, "a0": -0.5, "a1": -0.5, "spin": 0, "ly": 0.9},
 "images": [{"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5, "shot": {"type": "chase", "follow": "stock", "fi": 7, "dist": 12, "h": 4, "side": -3, "look": 30, "drop": 2, "fov": 44, "act": {**_STOCK}}}],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "Фини едет в NASCAR", "chip": "Брок Фини · 24 года",
    "say": "Свежий чемпион Supercars меняет Австралию на Америку. Брок Фини уходит в NASCAR.",
    "hl": ["уходит", "в", "NASCAR"]},
   {"kind": "big", "big": "2026", "chip": "чемпион Supercars",
    "say": "В этом году австралиец впервые выиграл Supercars, главный кузовной чемпионат Австралии. Ему всего двадцать четыре.",
    "hl": ["впервые", "выиграл"]},
   {"kind": "big", "big": "№99", "chip": "RFK Racing · контракт на несколько лет",
    "say": "Теперь он подписал многолетний контракт с командой RFK Racing. Его машина будет под номером девяносто девять.",
    "hl": ["девяносто", "девять"]},
   {"kind": "big", "big": "7 марта", "chip": "дебют · Остин",
    "say": "Дебют в Кубковой серии назначен на седьмое марта, на трассе в Остине. В следующем сезоне он проведёт значительную часть гонок.",
    "hl": ["седьмое", "марта"]},
   {"kind": "big", "big": "2 серии", "chip": "Supercars + NASCAR",
    "say": "При этом весь следующий сезон Фини продолжит гоняться и в Supercars. Две серии на разных концах планеты.",
    "hl": ["на", "разных", "концах"]},
   {"kind": "big", "big": "2028", "chip": "полный сезон NASCAR",
    "say": "А с двадцать восьмого года он выйдет на полный сезон NASCAR.",
    "hl": ["полный", "сезон"]},
   {"kind": "big", "big": "3-й", "chip": "после Эмброуза и ван Гисбергена",
    "say": "Фини станет третьей звездой Supercars в NASCAR после Маркоса Эмброуза и Шейна ван Гисбергена.",
    "hl": ["третьей", "звездой"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Как думаете, справится? Пишите в комментариях. Больше автоспорта на ЛапРадар.",
    "hl": ["справится"]}
  ],
  "en": [
   {"kind": "title", "head": "Feeney to NASCAR", "chip": "Broc Feeney · age 24",
    "say": "The new Supercars champion is swapping Australia for America. Broc Feeney is heading to NASCAR.",
    "hl": ["heading", "to", "NASCAR"]},
   {"kind": "big", "big": "2026", "chip": "Supercars champion",
    "say": "This year the Australian won Supercars, the country's top touring car series, for the first time. He is only twenty four.",
    "hl": ["first", "time"]},
   {"kind": "big", "big": "No. 99", "chip": "RFK Racing · multi-year deal",
    "say": "Now he has signed a multi-year deal with RFK Racing. His car will carry number ninety nine.",
    "hl": ["ninety", "nine"]},
   {"kind": "big", "big": "March 7", "chip": "debut · Austin",
    "say": "His Cup Series debut is set for March seventh in Austin. Next season he will race a significant number of rounds.",
    "hl": ["March", "seventh"]},
   {"kind": "big", "big": "2 series", "chip": "Supercars + NASCAR",
    "say": "And he will still race the full Supercars season next year. Two series on opposite sides of the world.",
    "hl": ["opposite", "sides"]},
   {"kind": "big", "big": "2028", "chip": "full NASCAR season",
    "say": "From twenty twenty eight he goes full time in NASCAR.",
    "hl": ["full", "time"]},
   {"kind": "big", "big": "3rd", "chip": "after Ambrose and van Gisbergen",
    "say": "Feeney will be the third Supercars star to move to NASCAR, after Marcos Ambrose and Shane van Gisbergen.",
    "hl": ["third"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Will he make it? Tell us in the comments. More motorsport on LapRadar.",
    "hl": ["make", "it"]}
  ]
 }
}
