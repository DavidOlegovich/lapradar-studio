# Квиз «Какой ты фанат F1», 10 вопросов о сезоне 2026 (выпуск 10.12.2026). Факты: 10 побед, 20 лет, титул в Мехико за 4 гонки до конца
# (racingstatisticsf1, season26); 5 побед подряд Китай–Монако (season26); Хэмилтон первый с победами за McLaren, Mercedes, Ferrari,
# Барселона (season26); Лоусон заменял травмированного Хаджара, Зандворт, -0.115 в квалификации (Motorsport, GPblog, PlanetF1);
# спецшлемы: Пиастри 9, Гасли 9 (helmetarchive.com, один источник); поул Хаджара в Абу-Даби (RN365, abuquali26); Cadillac 0 очков;
# Red Bull 485 : McLaren 484 (Sky, RaceFans).
_CV = {"type": "convoy", "at": "straight", "v": 60, "n": 4}
_C = {"MER": "#2dd4bf", "RBR": "#3b5bdb", "MCL": "#ff8a1f", "FER": "#ef4444", "RB": "#e5e7eb", "ALP": "#f472b6"}
_D = [("ANT", "MER", "442"), ("VER", "RBR", "341"), ("RUS", "MER", "294"), ("NOR", "MCL", "284"), ("HAM", "FER", "283"),
      ("LEC", "FER", "262"), ("PIA", "MCL", "200"), ("HAD", "RBR", "130"), ("LAW", "RB", "91"), ("GAS", "ALP", "54")]
_GRID = {"type": "grid", "start": 1, "rows": [{"t": t, "c": _C[tm], "v": v} for t, tm, v in _D], "hi": ["ANT"]}
_TRO = [{"o": "vtrophy"}]
_DUO = lambda a, b: [{"o": "f1", "c": a, "s": 1.0, "x": -2.3, "ry": 0.25}, {"o": "f1", "c": b, "s": 1.0, "x": 2.3, "ry": -0.25}]

VIDEO = {
 "slug": "f1-2026-season-quiz-10-questions",
 "track": "yas-island",
 "theme": "dusk",
 "hq": {"cars": ["silver", "navy", "rosso", "papaya"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Какой ты фанат F1? 10 вопросов о сезоне 2026", "en": "How big an F1 fan are you? 10 questions on 2026"},
 "captions": {
  "ru": "10 вопросов о сезоне 2026, от простых до очень сложных. Ставь на паузу, отвечай и пиши в комментариях, сколько угадал #LapRadar #F1 #F1Quiz #Antonelli #F12026",
  "en": "10 questions on the 2026 season, from easy to really hard. Pause, answer and tell us your score in the comments #LapRadar #F1 #F1Quiz #Antonelli #F12026"
 },
 "shots": [
  {"type": "stage", "items": _TRO, "confetti": True, "bg": "gold", "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": 0.8, "a1": -0.3, "spin": 0.3, "ly": 1.0},
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.6, "h2": 3.2, "side": 0, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 0, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 2.0, "h2": 2.4, "a0": 2.4, "a1": 3.0, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 1, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "halo", "car": 1, "act": {**_CV, "v": 28}},
  {"type": "chase", "car": 0, "dist": 13, "dist2": 11.5, "h": 4.2, "h2": 3.8, "side": 1.5, "side2": -1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV, "v": 30}},
  {"type": "low", "car": 2, "side": -2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "carorbit", "car": 2, "r": 12, "r2": 11, "h": 2.2, "h2": 2.6, "a0": 1.2, "a1": 1.8, "fov": 46, "ly": 0.9, "act": {**_CV, "v": 22}},
  {"type": "chase", "car": 3, "dist": 12, "dist2": 11, "h": 4.0, "h2": 3.6, "side": -1.5, "side2": 1.0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV}},
  {"type": "low", "car": 1, "side": 2.7, "fw": 4.2, "h": 0.38, "fov": 52, "act": {**_CV}},
  {"type": "chase", "car": 0, "dist": 30, "dist2": 34, "h": 12, "h2": 14, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "v": 40}}
 ],
 "coverText": {"ru": {"head": "10 вопросов", "sub": "какой ты фанат F1"}, "en": {"head": "10 questions", "sub": "how big a fan are you"}},
 "coverShot": {"type": "carorbit", "car": 0, "r": 9.5, "h": 1.4, "a0": 1.85, "a1": 1.85, "fov": 44, "act": {**_CV, "v": 1, "n": 2}},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "carorbit", "car": 0, "r": 9, "h": 1.3, "a0": 1.7, "a1": 1.7, "fov": 40, "act": {**_CV, "v": 1, "n": 2}}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "10 вопросов", "chip": "какой ты фанат F1 · сезон 2026",
    "say": "Какой ты фанат Формулы один? Десять вопросов о сезоне двадцать шестого года. Ставь на паузу и отвечай.",
    "hl": ["на", "паузу"]},
   {"kind": "big", "big": "10", "chip": "Вопрос 1 · сколько побед у Антонелли",
    "say": "Вопрос первый. Сколько гонок выиграл чемпион Кими Антонелли? Правильный ответ: десять.",
    "hl": ["десять"]},
   {"kind": "big", "big": "20 лет", "chip": "Вопрос 2 · сколько лет чемпиону",
    "say": "Вопрос второй. Сколько лет было Антонелли, когда он стал чемпионом? Ответ: двадцать.",
    "hl": ["двадцать"]},
   {"kind": "big", "big": "Мехико", "chip": "Вопрос 3 · где решился титул",
    "say": "Вопрос третий. На каком этапе Антонелли оформил титул? Ответ: в Мехико, за четыре гонки до конца.",
    "hl": ["Мехико"]},
   {"kind": "big", "big": "5 подряд", "chip": "Вопрос 4 · сколько побед подряд",
    "say": "Вопрос четвёртый. Сколько гонок подряд Антонелли выиграл в начале сезона? Ответ: пять, от Китая до Монако.",
    "hl": ["пять"]},
   {"kind": "big", "big": "Хэмилтон", "chip": "Вопрос 5 · победы за три команды",
    "say": "Вопрос пятый. Кто стал первым, кто выигрывал за Макларен, Мерседес и Феррари? Ответ: Льюис Хэмилтон, победой в Барселоне.",
    "hl": ["Хэмилтон"]},
   {"kind": "big", "big": "Лоусон", "chip": "Вопрос 6 · кто заменил Хаджара",
    "say": "Вопрос шестой. Кто заменял травмированного Хаджара в Ред Булле? Ответ: Лиам Лоусон, в Зандворте он отстал от Макса всего на одну десятую.",
    "hl": ["Лоусон"]},
   {"kind": "big", "big": "9 шлемов", "chip": "Вопрос 7 · у кого больше всего спецшлемов",
    "say": "Вопрос седьмой, сложный. У кого больше всего специальных шлемов за сезон? Ответ: у Пиастри и Гасли, по девять.",
    "hl": ["девять"]},
   {"kind": "big", "big": "Хаджар", "chip": "Вопрос 8 · поул в последней гонке",
    "say": "Вопрос восьмой. Кто стартовал с поула в последней гонке в Абу-Даби? Ответ: Исак Хаджар, это его первый поул.",
    "hl": ["Хаджар"]},
   {"kind": "big", "big": "0", "chip": "Вопрос 9 · сколько очков у Cadillac",
    "say": "Вопрос девятый. Сколько очков за дебютный сезон набрал Кадиллак? Ответ: ноль.",
    "hl": ["ноль"]},
   {"kind": "big", "big": "1 очко", "chip": "Вопрос 10 · разница Red Bull и McLaren",
    "say": "Последний вопрос. Сколько очков отделило Ред Булл от Макларена в борьбе за третье место у команд? Ответ: одно, четыреста восемьдесят пять против четырёхсот восьмидесяти четырёх.",
    "hl": ["одно"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Сколько угадал? Пиши в комментариях. Больше о Формуле один на ЛапРадар.",
    "hl": ["Сколько", "угадал"]}
  ],
  "en": [
   {"kind": "title", "head": "10 questions", "chip": "how big an F1 fan are you · 2026",
    "say": "How big a Formula One fan are you? Ten questions on the twenty twenty-six season. Pause and answer.",
    "hl": ["Pause"]},
   {"kind": "big", "big": "10", "chip": "Q1 · how many wins for Antonelli",
    "say": "Question one. How many races did champion Kimi Antonelli win? The answer: ten.",
    "hl": ["ten"]},
   {"kind": "big", "big": "20", "chip": "Q2 · how old was the champion",
    "say": "Question two. How old was Antonelli when he became champion? The answer: twenty.",
    "hl": ["twenty"]},
   {"kind": "big", "big": "Mexico City", "chip": "Q3 · where was the title sealed",
    "say": "Question three. Where did Antonelli seal the title? The answer: Mexico City, with four races to spare.",
    "hl": ["Mexico", "City"]},
   {"kind": "big", "big": "5 in a row", "chip": "Q4 · how many wins in a row",
    "say": "Question four. How many races in a row did Antonelli win early in the season? The answer: five, from China to Monaco.",
    "hl": ["five"]},
   {"kind": "big", "big": "Hamilton", "chip": "Q5 · wins for three teams",
    "say": "Question five. Who became the first to win for McLaren, Mercedes and Ferrari? The answer: Lewis Hamilton, with his win in Barcelona.",
    "hl": ["Hamilton"]},
   {"kind": "big", "big": "Lawson", "chip": "Q6 · who stood in for Hadjar",
    "say": "Question six. Who stood in for the injured Hadjar at Red Bull? The answer: Liam Lawson, just a tenth off Max in Zandvoort qualifying.",
    "hl": ["Lawson"]},
   {"kind": "big", "big": "9 helmets", "chip": "Q7 · most special helmets",
    "say": "Question seven, a hard one. Who had the most special helmets this season? The answer: Piastri and Gasly, with nine each.",
    "hl": ["nine", "each"]},
   {"kind": "big", "big": "Hadjar", "chip": "Q8 · pole at the final race",
    "say": "Question eight. Who started on pole at the final race in Abu Dhabi? The answer: Isack Hadjar, his first ever pole.",
    "hl": ["Hadjar"]},
   {"kind": "big", "big": "0", "chip": "Q9 · Cadillac's points",
    "say": "Question nine. How many points did Cadillac score in their debut season? The answer: zero.",
    "hl": ["zero"]},
   {"kind": "big", "big": "1 point", "chip": "Q10 · Red Bull vs McLaren gap",
    "say": "Last question. How many points separated Red Bull and McLaren in the fight for third? The answer: one, four eighty-five to four eighty-four.",
    "hl": ["one"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "How many did you get? Tell us in the comments. More F1 on LapRadar.",
    "hl": ["How", "many"]}
  ]
 }
}
