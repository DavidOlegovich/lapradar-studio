# Викторина «Какой ты фанат F1? Сложный уровень», выпуск 1 (ролик ru+en, на сайт не добавляем).
# Формат как у quiz_medium1.py: крючок-карточка, 6 вопросов (kind "quiz"), 4 секунды отсчёта, ответ (quiz.reveal) с пояснением, «Считай очки», финал.
# Сложно, но не запредельно: история, регламент, трасса, команда, рекорд; вопрос 5 технический «с подвохом» (DRS убрали в 2026).
# Ответы сверены по двум источникам на 29.11.2026 (ссылки в tools/topics.md). Рекордов, которые могла изменить гонка, нет.
# HQ + look cinema (новые Разборы с 30.11.2026), Спа днём (вопрос 3 про неё), машины в условных цветах без логотипов.
_CPS, _CD = 17.5, 4


def _ask(tag, q, opts, ans, say, abc):
    return {"kind": "quiz", "say": say, "min": round(len(say) / _CPS + 0.55 + _CD + 0.3, 2),
            "quiz": {"tag": tag, "q": q, "opts": opts, "ans": ans, "abc": abc, "cd": _CD}}


def _rev(ask, say, hl=None):
    return {"kind": "quiz", "say": say, "min": 3.4, "hl": hl or [], "quiz": {**ask["quiz"], "reveal": True, "cd": 0}}


def _qs(items, abc, tag):
    out = []
    for k, (q, opts, ans, s_ask, s_rev, hl) in enumerate(items):
        a = _ask(tag.format(k + 1), q, opts, ans, s_ask, abc); out += [a, _rev(a, s_rev, hl)]
    return out


_P = {"0": {"c": "#166534", "a": "#fde68a", "p": "stripe"}, "1": {"c": "#b91c1c", "a": "#f8fafc", "p": "band"},
      "2": {"c": "#1e293b", "a": "#38bdf8", "p": "split"}, "3": {"c": "#e5e7eb", "a": "#7c3aed", "p": "fade"}}
_CV = {"type": "convoy", "at": "straight", "n": 4, "v": 60}
_ORB = lambda a0, a1, t0=0: {"type": "carorbit", "car": 0, "r": 11, "r2": 10, "h": 2.2, "h2": 1.7, "a0": a0, "a1": a1, "fov": 48, "ly": 0.8, "paint": _P, "act": {**_CV, "v": 16, "n": 1, "t0": t0}}
_CAR = lambda c, a, p, bg, a0=-0.4, a1=0.3: {"type": "stage", "items": [{"o": "f1", "c": c, "a": a, "p": p, "x": -1.6, "ry": 0.35}, {"o": "trophy", "x": 2.4, "y": 0, "s": 0.55}], "bg": bg, "confetti": True, "r": 12, "r2": 10.5, "h": 3, "h2": 3.6, "a0": a0, "a1": a1, "spin": 0, "ly": 1.0}

_RU = [
 ("Кто единственный стал чемпионом мира F1 посмертно?", ["Жиль Вильнёв", "Йохен Риндт", "Джим Кларк"], 1,
  "Вопрос первый. Кто единственный стал чемпионом мира посмертно? Вильнёв, Риндт или Кларк?",
  "Йохен Риндт! Он погиб на Монце в семидесятом, а титул остался за ним.", ["Риндт!"]),
 ("Какую часть дистанции лидер должен проехать для полных очков?", ["90%", "50%", "75%"], 2,
  "Вопрос второй. Какую часть дистанции должен проехать лидер, чтобы гонка принесла полные очки? Девяносто, пятьдесят или семьдесят пять процентов?",
  "Семьдесят пять процентов! Если меньше, очки режут по шкале, а до двух кругов их не дают вовсе.", ["Семьдесят", "пять"]),
 ("Какая трасса самая длинная в календаре 2026 года?", ["Спа-Франкоршам", "Баку", "Сильверстоун"], 0,
  "Вопрос третий. Какая трасса самая длинная в календаре двадцать шестого года? Спа, Баку или Сильверстоун?",
  "Спа-Франкоршам, семь километров и четыре метра! Это самый длинный круг сезона.", ["Спа-Франкоршам,", "семь"]),
 ("Какая команда выиграла самый первый Кубок конструкторов в 1958 году?", ["Ferrari", "Cooper", "Vanwall"], 2,
  "Вопрос четвёртый. Какая команда выиграла самый первый Кубок конструкторов в пятьдесят восьмом? Феррари, Купер или Ванвол?",
  "Ванвол! Британцы выиграли Кубок, хотя титул пилотов взял Хоторн из Феррари, на одно очко.", ["Ванвол!"]),
 ("Чего больше нет у машин F1 с 2026 года?", ["Halo", "DRS", "Гибридная установка"], 1,
  "А теперь вопрос с подвохом! Чего больше нет у машин Формулы один с двадцать шестого года? Хало, ди-ар-эс или гибридной установки?",
  "Ди-ар-эс! Теперь крылья подвижные у всех, а для атаки есть режим обгона.", ["Ди-ар-эс!"]),
 ("Кто выиграл больше всех Гран-при Монако?", ["Айртон Сенна", "Михаэль Шумахер", "Ален Прост"], 0,
  "Последний вопрос. Кто выиграл больше всех Гран-при Монако? Сенна, Шумахер или Прост?",
  "Айртон Сенна, шесть побед! У Шумахера и Грэма Хилла по пять.", ["Сенна,", "шесть"]),
]
_EN = [
 ("Who is the only posthumous F1 world champion?", ["Gilles Villeneuve", "Jochen Rindt", "Jim Clark"], 1,
  "Question one. Who is the only posthumous world champion? Villeneuve, Rindt, or Clark?",
  "Jochen Rindt! He died at Monza in nineteen seventy, and the title stayed with him.", ["Rindt!"]),
 ("How much of the race distance must the leader cover for full points?", ["90%", "50%", "75%"], 2,
  "Question two. How much of the race distance must the leader cover for full points? Ninety, fifty, or seventy-five percent?",
  "Seventy-five percent! Less than that and points are cut on a scale, with none before two laps.", ["Seventy-five"]),
 ("Which track is the longest on the 2026 calendar?", ["Spa-Francorchamps", "Baku", "Silverstone"], 0,
  "Question three. Which track is the longest on the twenty twenty-six calendar? Spa, Baku, or Silverstone?",
  "Spa-Francorchamps, seven kilometres and four metres! The longest lap of the season.", ["Spa-Francorchamps,", "seven"]),
 ("Which team won the very first Constructors' title in 1958?", ["Ferrari", "Cooper", "Vanwall"], 2,
  "Question four. Which team won the very first Constructors' title in nineteen fifty-eight? Ferrari, Cooper, or Vanwall?",
  "Vanwall! The British team took the Cup, while Hawthorn of Ferrari won the drivers' title by one point.", ["Vanwall!"]),
 ("What's gone from F1 cars since 2026?", ["The halo", "DRS", "The hybrid system"], 1,
  "Now a trick question! What's gone from Formula One cars since twenty twenty-six? The halo, DRS, or the hybrid system?",
  "DRS! The wings are now active on every car, and there's an overtake mode for attacking.", ["DRS!"]),
 ("Who has the most Monaco Grand Prix wins?", ["Ayrton Senna", "Michael Schumacher", "Alain Prost"], 0,
  "Last one. Who has the most Monaco Grand Prix wins? Senna, Schumacher, or Prost?",
  "Ayrton Senna, with six! Schumacher and Graham Hill have five each.", ["Senna,", "six!"]),
]

VIDEO = {
 "slug": "f1-fan-quiz-hard-1",
 "id": "f1-fan-quiz-hard-1",
 "track": "spa-francorchamps",
 "theme": "day",
 "hq": True,
 "look": "cinema",
 "titles": {"ru": "Какой ты фанат F1? Сложный уровень", "en": "How big an F1 fan are you? Hard level"},
 "captions": {
  "ru": "Какой ты фанат F1? Сложный уровень: 6 вопросов для настоящих знатоков, 4 секунды на ответ. Пиши свой счёт в комментариях! Живая карта гонок: lapradar.com",
  "en": "How big an F1 fan are you? Hard level: 6 questions for real experts, 4 seconds each. Drop your score in the comments! Live race map: lapradar.com",
 },
 "coverText": {"ru": {"head": "Какой ты фанат F1?", "sub": "Сложный уровень"}, "en": {"head": "How big an F1 fan are you?", "sub": "Hard level"}},
 "shots": [
  # крючок: сложный уровень
  {"type": "chase", "car": 0, "dist": 13, "dist2": 11, "h": 5, "h2": 4.2, "side": 0, "side2": 1.2, "look": 30, "drop": 3, "noCut": True, "paint": _P, "act": {**_CV}},
  # 1: Риндт
  _ORB(0.7, 1.4),
  {"type": "stage", "items": [{"o": "trophy", "x": 0, "y": 0, "s": 0.8}], "bg": "gold", "beams": True, "r": 9, "r2": 8, "h": 2.2, "h2": 2.8, "a0": -0.3, "a1": 0.4, "spin": 0.4, "ly": 1.2},
  # 2: 75% дистанции
  {"type": "chase", "car": 3, "dist": 30, "dist2": 26, "h": 12, "h2": 10, "side": 3, "look": 30, "drop": 3, "fov": 50, "noCut": True, "paint": _P, "act": {**_CV, "v": 50}},
  {"type": "side", "car": 0, "side": 6.5, "side2": 6, "h": 1.0, "h2": 1.3, "fw": 2.5, "fw2": -1.5, "look": 0.5, "ly": 0.9, "fov": 52, "paint": _P, "act": {**_CV, "v": 40, "n": 1}},
  # 3: самая длинная трасса (пролёт над Спа)
  {"type": "fly", "from": 0.1, "to": 0.2, "h": 110, "h2": 80, "side": 40, "ahead": 260},
  {"type": "chase", "car": 0, "dist": 12, "dist2": 10.5, "h": 4.5, "h2": 4, "side": -1.2, "side2": 1.2, "look": 24, "drop": 3, "noCut": True, "paint": _P, "act": {**_CV, "n": 2, "t0": 2}},
  # 4: Ванвол, первый Кубок конструкторов
  _ORB(-1.2, -0.5, 2),
  _CAR("#166534", "#fde68a", "stripe", "gold", 0.4, -0.3),
  # 5: вопрос с подвохом: DRS убрали в 2026
  {"type": "side", "car": 0, "side": -6.5, "side2": -6, "h": 1.0, "h2": 1.3, "fw": 0.5, "fw2": 2.5, "look": 0.5, "ly": 0.9, "fov": 52, "paint": _P, "act": {**_CV, "v": 40, "n": 1}},
  _ORB(-0.4, 0.3, 6),
  # 6: рекордсмен Монако
  _ORB(0.4, 1.1, 4),
  _CAR("#1e293b", "#38bdf8", "split", "blue"),
  # итог и финал
  {"type": "stage", "items": [{"o": "podium"}, {"o": "trophy", "x": 0, "y": 1.2, "s": 0.6}], "bg": "gold", "confetti": True, "beams": True, "r": 12, "r2": 10, "h": 3.2, "h2": 3.8, "a0": -0.5, "a1": 0.4, "spin": 0.2, "ly": 1.2},
  {"type": "fly", "from": 0.02, "to": 0.08, "h": 70, "h2": 150, "side": 40, "ahead": 260}
 ],
 "coverShot": {"type": "chase", "car": 3, "dist": 12, "h": 3.4, "side": 1.5, "look": 24, "drop": 2, "fov": 44, "paint": _P, "act": {**_CV, "v": 6}},
 "scenes": {
  "ru": [
   {"kind": "quizend", "head": "Сложный уровень", "rows": ["Какой ты фанат F1?", "Сложный уровень", "6 вопросов · 4 секунды"],
    "say": "Готов к сложному уровню? Шесть вопросов для настоящих фанатов Формулы один. Справишься?", "hl": ["сложному", "Справишься?"]},
   *_qs(_RU, ["А", "Б", "В"], "Вопрос {} из 6"),
   {"kind": "quizend", "head": "Считай очки", "rows": ["6/6 · легенда паддока", "4-5 · настоящий знаток", "0-3 · начни со среднего"],
    "say": "Шесть из шести: ты легенда паддока! Четыре или пять: настоящий знаток. Меньше: потренируйся на среднем уровне.", "hl": ["легенда"]},
   {"kind": "end", "tag": "Викторина · сложный уровень",
    "say": "Пиши свой счёт в комментариях, а гонки смотри на живой карте ЛапРадар."}
  ],
  "en": [
   {"kind": "quizend", "head": "Hard level", "rows": ["How big an F1 fan are you?", "Hard level", "6 questions · 4 seconds"],
    "say": "Ready for the hard level? Six questions for real Formula One fans. Can you handle it?", "hl": ["hard", "handle"]},
   *_qs(_EN, ["A", "B", "C"], "Question {} of 6"),
   {"kind": "quizend", "head": "Count your points", "rows": ["6/6 · Paddock legend", "4-5 · Real expert", "0-3 · Try medium first"],
    "say": "Six out of six: you're a paddock legend! Four or five: a real expert. Fewer: practice on the medium level first.", "hl": ["legend!"]},
   {"kind": "end", "tag": "F1 quiz · hard level",
    "say": "Drop your score in the comments, and follow the races on the LapRadar live map."}
  ]
 }
}
