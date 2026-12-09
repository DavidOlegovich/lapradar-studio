# Квиз «Какой ты фанат F1», 10 вопросов о сезоне 2026 (выпуск 10.12.2026), разные пилоты и команды.
# Источник статистики: racingstatisticsf1.com (обзор сезона 2026): Стролл 0 очков, Aston Martin 7; Алонсо 19:2 в квалификациях;
# Антонелли выиграл Монцу с 19-го; Вегас 223 обгона; Бирман первый в «чемпионате разрушителей»; Гасли первый поул в Монце
# (+ f1guydan: Гасли среди поулменов); Хаджар пропустил 3 гонки, заменял Лоусон (+ GPblog, Motorsport); спецшлемы Пиастри и Гасли
# по 9 (helmetarchive.com); Хиракава 1 очко в Мексике (+ hirakawa.py); Red Bull 485 : McLaren 484 (Sky, RaceFans).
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
  "ru": "10 вопросов о сезоне 2026, от Стролла до спецшлемов. Ставь на паузу, отвечай и пиши в комментариях, сколько угадал #LapRadar #F1 #F1Quiz #Stroll #F12026",
  "en": "10 questions on the 2026 season, from Stroll to special helmets. Pause, answer and tell us your score in the comments #LapRadar #F1 #F1Quiz #Stroll #F12026"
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
   {"kind": "big", "big": "0", "chip": "Вопрос 1 · очки Стролла",
    "say": "Вопрос первый. Сколько очков за сезон набрал Лэнс Стролл? Ответ: ноль. Все семь очков Астон Мартина привёз Алонсо.",
    "hl": ["ноль"]},
   {"kind": "big", "big": "19 : 2", "chip": "Вопрос 2 · Алонсо против Стролла",
    "say": "Вопрос второй. Какой счёт в квалификациях у Алонсо и Стролла? Ответ: девятнадцать два в пользу Алонсо.",
    "hl": ["девятнадцать", "два"]},
   {"kind": "big", "big": "19-е", "chip": "Вопрос 3 · победа с конца решётки",
    "say": "Вопрос третий. С какого места Антонелли выиграл в Монце? Ответ: с девятнадцатого, это самая дальняя победа сезона.",
    "hl": ["девятнадцатого"]},
   {"kind": "big", "big": "Вегас", "chip": "Вопрос 4 · больше всего обгонов",
    "say": "Вопрос четвёртый. В какой гонке было больше всего обгонов? Ответ: Лас-Вегас, двести двадцать три.",
    "hl": ["Лас-Вегас"]},
   {"kind": "big", "big": "Бирман", "chip": "Вопрос 5 · чемпион по авариям",
    "say": "Вопрос пятый. Кто наломал дров дороже всех и выиграл неофициальный чемпионат разрушителей? Ответ: Олли Бирман.",
    "hl": ["Бирман"]},
   {"kind": "big", "big": "Гасли", "chip": "Вопрос 6 · первый поул в карьере",
    "say": "Вопрос шестой. Кто взял первый поул в карьере в Монце? Ответ: Пьер Гасли.",
    "hl": ["Гасли"]},
   {"kind": "big", "big": "3 гонки", "chip": "Вопрос 7 · травма Хаджара",
    "say": "Вопрос седьмой. Сколько гонок Хаджар пропустил из-за травмы запястья и кто его заменял? Ответ: три, а заменял Лиам Лоусон.",
    "hl": ["Лоусон"]},
   {"kind": "big", "big": "9 шлемов", "chip": "Вопрос 8 · больше всего спецшлемов",
    "say": "Вопрос восьмой, сложный. У кого больше всего специальных шлемов за сезон? Ответ: у Пиастри и Гасли, по девять.",
    "hl": ["девять"]},
   {"kind": "big", "big": "1 очко", "chip": "Вопрос 9 · одна гонка за Haas",
    "say": "Вопрос девятый. Сколько очков набрал Рё Хиракава в своей единственной гонке за Хаас в Мексике? Ответ: одно.",
    "hl": ["одно"]},
   {"kind": "big", "big": "485 : 484", "chip": "Вопрос 10 · Red Bull и McLaren",
    "say": "Последний вопрос. Сколько очков отделило Ред Булл от Макларена в борьбе за третье место у команд? Ответ: одно.",
    "hl": ["одно"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Сколько угадал? Пиши в комментариях. Больше о Формуле один на ЛапРадар.",
    "hl": ["Сколько", "угадал"]}
  ],
  "en": [
   {"kind": "title", "head": "10 questions", "chip": "how big an F1 fan are you · 2026",
    "say": "How big a Formula One fan are you? Ten questions on the twenty twenty-six season. Pause and answer.",
    "hl": ["Pause"]},
   {"kind": "big", "big": "0", "chip": "Q1 · Stroll's points",
    "say": "Question one. How many points did Lance Stroll score this season? The answer: zero. All seven of Aston Martin's points came from Alonso.",
    "hl": ["zero"]},
   {"kind": "big", "big": "19 : 2", "chip": "Q2 · Alonso vs Stroll",
    "say": "Question two. What was the qualifying score between Alonso and Stroll? The answer: nineteen to two to Alonso.",
    "hl": ["nineteen", "to", "two"]},
   {"kind": "big", "big": "19th", "chip": "Q3 · win from the back",
    "say": "Question three. Where did Antonelli start when he won at Monza? The answer: nineteenth, the lowest-grid win of the season.",
    "hl": ["nineteenth"]},
   {"kind": "big", "big": "Vegas", "chip": "Q4 · most overtakes",
    "say": "Question four. Which race had the most overtakes? The answer: Las Vegas, with two hundred and twenty-three.",
    "hl": ["Las", "Vegas"]},
   {"kind": "big", "big": "Bearman", "chip": "Q5 · the crash champion",
    "say": "Question five. Who topped the unofficial Destructors' Championship for crash damage? The answer: Ollie Bearman.",
    "hl": ["Bearman"]},
   {"kind": "big", "big": "Gasly", "chip": "Q6 · a first career pole",
    "say": "Question six. Who took his first career pole at Monza? The answer: Pierre Gasly.",
    "hl": ["Gasly"]},
   {"kind": "big", "big": "3 races", "chip": "Q7 · Hadjar's injury",
    "say": "Question seven. How many races did Hadjar miss with a wrist injury, and who replaced him? The answer: three, and Liam Lawson stood in.",
    "hl": ["Lawson"]},
   {"kind": "big", "big": "9 helmets", "chip": "Q8 · most special helmets",
    "say": "Question eight, a hard one. Who had the most special helmets this season? The answer: Piastri and Gasly, with nine each.",
    "hl": ["nine", "each"]},
   {"kind": "big", "big": "1 point", "chip": "Q9 · one race for Haas",
    "say": "Question nine. How many points did Ryo Hirakawa score in his one-off start for Haas in Mexico? The answer: one.",
    "hl": ["one"]},
   {"kind": "big", "big": "485 : 484", "chip": "Q10 · Red Bull vs McLaren",
    "say": "Last question. How many points separated Red Bull and McLaren in the fight for third? The answer: one.",
    "hl": ["one"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "How many did you get? Tell us in the comments. More F1 on LapRadar.",
    "hl": ["How", "many"]}
  ]
 }
}
