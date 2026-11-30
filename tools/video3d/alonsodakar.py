# Алонсо едет на Дакар-2027 с Aston Martin: 9–23 января, Португалия и Марокко, финиш в Марракеше, 12 этапов, ~4341 км спецучастков. Выпуск 1.12.2026.
# Факты: formula1.com и Autosport (17.11: Dreadnought от Prodrive, три машины, Лёб и Мораес, 9–23 января, Португалия и Марокко),
# GPblog и Al Jazeera (штурман Марк Кома, первый Дакар в 2020), Business Day и TechGenyz (финиш в Марракеше, 12 этапов, 4341 км спецучастков),
# Autosport (цитата «Формула 1 остаётся приоритетом»), formula1.com (предсезонные тесты F1 в феврале).
# Look cinema v3, Яс-Марина в сумерках (там закончится сезон F1). Своей модели раллийной машины в студии нет, поэтому в кадре болид в зелёных цветах команды и кубок
_AMR = ["green"]
_CV = {"type": "convoy", "at": 0.03, "v": 24, "n": 2}

VIDEO = {
 "slug": "alonso-dakar-2027",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": [_AMR, _AMR], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Алонсо едет на Дакар", "en": "Alonso is going to the Dakar"},
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {"type": "follow", "at": 0.3}},
  {"type": "carorbit", "car": 1, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "at": "straight", "v": 22}},
  {"type": "side", "car": 0, "side": 4.5, "side2": 4.2, "h": 0.9, "h2": 1.0, "fw": 2.0, "fw2": -1.0, "look": 0.5, "ly": 1.0, "fov": 54, "act": {**_CV, "at": "straight", "v": 22}},
  {"type": "stage", "items": [{"o": "f1", "c": "green", "s": 1.0}], "bg": "gold", "r": 12, "r2": 11, "h": 2.4, "h2": 2.8, "a0": -0.8, "a1": 0.3, "spin": 0.25, "ly": 0.9},
  {"type": "carorbit", "car": 0, "r": 9.5, "r2": 8.5, "h": 1.4, "h2": 1.9, "a0": 0.6, "a1": 1.3, "fov": 46, "ly": 0.9,
   "act": {**_CV, "at": 0.04, "v": 20}},
  {"type": "chase", "car": 0, "dist": 11, "dist2": 9.5, "h": 4, "h2": 3.4, "side": -1.5, "side2": 1.5, "look": 35, "drop": 2.5, "noCut": True, "act": {"type": "follow"}},
  {"type": "stage", "items": [{"o": "trophy", "c": "#facc15", "s": 1.0}], "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0}
 ],
 "coverText": {"ru": {"head": "Алонсо едет на Дакар", "sub": "Через месяц после финала F1"}, "en": {"head": "Alonso goes to the Dakar", "sub": "A month after the F1 finale"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.75, "a1": 1.75, "fov": 44, "act": {**_CV, "at": 0.04, "v": 1}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "at": 0.04, "v": 1}}},
  {"name": "car", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": [{"o": "f1", "c": "green", "s": 1.3}], "bg": "gold", "r": 12.5, "h": 2.6, "a0": 0.9, "spin": 0, "ly": 0.9, "beams": False}},
  {"name": "pack", "w": 1200, "h": 800, "t": 2.0, "u": 0.5,
   "shot": {"type": "chase", "car": 0, "dist": 10, "h": 3.4, "side": -2, "look": 30, "drop": 2, "fov": 46, "act": {"type": "follow", "at": 0.3}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "АЛОНСО ЕДЕТ НА ДАКАР", "chip": "через месяц после финала F1",
    "say": "Сезон Формулы один закончится в декабре, а уже девятого января Фернандо Алонсо стартует в Дакаре.",
    "hl": ["девятого января", "Дакаре"]},
   {"kind": "big", "big": "9–23", "chip": "января 2027 · Португалия и Марокко",
    "say": "Ралли пройдёт с девятого по двадцать третье января. Старт в Португалии, финиш в Марракеше.",
    "hl": ["Португалии", "Марракеше"]},
   {"kind": "big", "big": "4341", "chip": "км спецучастков · 12 этапов",
    "say": "Двенадцать этапов и больше четырёх тысяч километров спецучастков по Сахаре.",
    "hl": ["Двенадцать", "четырёх тысяч"]},
   {"kind": "list", "head": "Aston Martin Dreadnought", "items": ["сделан Prodrive", "3 машины", "Лёб и Мораес"],
    "say": "Алонсо поедет на Астон Мартин Дредноут от Продрайв. В команде ещё Себастьен Лёб и Лукас Мораес.",
    "hl": ["Дредноут", "Лёб"]},
   {"kind": "big", "big": "2020", "chip": "первый Дакар · штурман Марк Кома",
    "say": "Это его второй Дакар. Впервые он ехал в двадцатом году, и штурманом снова будет Марк Кома.",
    "hl": ["второй", "Марк Кома"]},
   {"kind": "big", "big": "F1", "chip": "главное · в феврале тесты",
    "say": "Сам Алонсо говорит: Формула один остаётся главной. А в феврале уже тесты нового сезона.",
    "hl": ["главной", "тесты"]},
   {"kind": "end", "tag": "Больше на LapRadar",
    "say": "Больше разборов на ЛапРадар. Подписывайтесь, чтобы не пропустить старт Дакара."}
  ],
  "en": [
   {"kind": "title", "head": "ALONSO GOES TO THE DAKAR", "chip": "a month after the F1 finale",
    "say": "The Formula one season ends in December, and on the ninth of January Fernando Alonso starts the Dakar.",
    "hl": ["ninth of January", "Dakar"]},
   {"kind": "big", "big": "9–23", "chip": "January 2027 · Portugal and Morocco",
    "say": "The rally runs ninth to twenty third of January. It starts in Portugal, finishes in Marrakech.",
    "hl": ["Portugal", "Marrakech"]},
   {"kind": "big", "big": "4341", "chip": "km of special stages · 12 stages",
    "say": "Twelve stages and more than four thousand kilometres of timed stages across the Sahara.",
    "hl": ["Twelve", "four thousand"]},
   {"kind": "list", "head": "Aston Martin Dreadnought", "items": ["built by Prodrive", "3 cars", "Loeb and Moraes"],
    "say": "Alonso will drive the Aston Martin Dreadnought built by Prodrive. His team-mates are Sebastien Loeb and Lucas Moraes.",
    "hl": ["Dreadnought", "Loeb"]},
   {"kind": "big", "big": "2020", "chip": "first Dakar · co-driver Marc Coma",
    "say": "It is his second Dakar. First time was twenty twenty, and Marc Coma is his co-driver again.",
    "hl": ["second", "Marc Coma"]},
   {"kind": "big", "big": "F1", "chip": "the priority · testing in February",
    "say": "Alonso says Formula one remains his priority. Then in February comes pre-season testing.",
    "hl": ["priority", "testing"]},
   {"kind": "end", "tag": "More on LapRadar",
    "say": "More explainers on LapRadar. Follow us so you don't miss the start of the Dakar."}
  ]
 }
}
