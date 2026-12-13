# Как появился WEC (выпуск 14–15.12.2026). Факты, по два источника:
# 1923 первые 24 часа Ле-Мана, сегодня этап WEC (WEC Magazin, 24h-lemans.com); 1953 первый чемпионат мира спорткаров, первая гонка в Себринге, титул Ferrari (Wikipedia, 24h-lemans.com, Ferrari);
# 1992 чемпионат закрыт, вернулся через 20 лет (Wikipedia, Toyota Gazoo Racing); ILMC 2010 и объявление 3.6.2011 FIA и ACO (The Race, Toyota, Motorsport Magazine);
# первая гонка WEC в Себринге в марте 2012, титул Audi, пилоты Лоттерер, Трелуйе, Фесслер (fiawec.com, 24h-lemans.com);
# победители Ле-Мана в эпоху WEC: Audi 2012–14, Porsche 2015–17, Toyota 2018–22, Ferrari 2023–25 (fiawec.com, fia.com);
# Hypercar с 2021 вместо LMP1, LMH и LMDh, 3 производителя, сейчас 8 (fiawec.com, Racer, duPont Registry); Ferrari 499P три Ле-Мана подряд (Ferrari, TopGear). Без логотипов.
_PROTOS = [{"o": "proto", "c": "#e11d48", "x": -3.6, "z": -1.2, "ry": 0.35}, {"o": "proto", "c": "#f3f4f6", "a": "#e11d48", "x": 0, "z": 0, "ry": 0}, {"o": "proto", "c": "navy", "x": 3.6, "z": -1.2, "ry": -0.35}]
_RETRO = [{"o": "stock", "retro": True, "c": "#e11d48", "n": 22, "s": 1.1, "x": -2.4, "ry": 0.4}, {"o": "stock", "retro": True, "c": "#f3f4f6", "n": 4, "s": 1.1, "x": 2.4, "ry": -0.4}]
_CV = {"type": "convoy", "at": "straight", "v": 64}

VIDEO = {
 "slug": "how-wec-was-born",
 "track": "imola",
 "theme": "night",
 "hq": {"cars": ["#e11d48", ["#f3f4f6", "#e11d48"], "navy", "#facc15", ["papaya", "#111827"], "#22c55e"],
        "models": ["proto", "proto", "proto", "proto", "gt", "gt"], "lampFade": True},
 "look": "cinema",
 "titles": {"ru": "Как появился WEC: от Ле-Мана 1923 года до гиперкаров", "en": "How WEC was born: from Le Mans 1923 to Hypercars"},
 "captions": {
  "ru": "Откуда взялся чемпионат мира по гонкам на выносливость и почему там гоняют прототипы и гиперкары. История WEC за минуту #LapRadar #WEC #LeMans #Hypercar #автоспорт",
  "en": "Where the World Endurance Championship came from and why it races prototypes and Hypercars. The WEC story in a minute #LapRadar #WEC #LeMans #Hypercar #motorsport"
 },
 "shots": [
  {"type": "chase", "car": 0, "dist": 10, "dist2": 9, "h": 3.4, "h2": 3.0, "side": 1.2, "side2": 0, "look": 30, "drop": 2.5, "noCut": True, "act": {**_CV, "ids": [0, 1, 2]}},
  {"type": "stage", "items": _RETRO, "bg": "gold", "r": 13, "r2": 11, "h": 2.6, "h2": 3.0, "a0": 0.4, "a1": -0.2, "spin": 0.04, "ly": 0.6},
  {"type": "stage", "items": _RETRO[:1], "bg": "blue", "r": 9.5, "r2": 8, "h": 1.8, "h2": 2.4, "a0": 1.1, "a1": 0.3, "spin": 0.05, "ly": 0.5},
  {"type": "stage", "items": _RETRO[1:], "bg": "blue", "r": 10, "r2": 11, "h": 3.2, "h2": 3.6, "a0": -0.4, "a1": -0.7, "spin": 0.02, "ly": 0.5, "beams": False},
  {"type": "low", "car": 1, "side": 2.8, "fw": 4.5, "h": 0.42, "fov": 52, "act": {**_CV, "ids": [1, 0]}},
  {"type": "carorbit", "car": 0, "r": 10, "r2": 9, "h": 1.8, "h2": 2.2, "a0": 2.4, "a1": 3.1, "fov": 46, "ly": 0.8, "act": {**_CV, "ids": [0, 2], "v": 22}},
  {"type": "chase", "car": 3, "dist": 9, "dist2": 8, "h": 3.0, "h2": 2.6, "side": -1.2, "side2": 0.6, "look": 30, "drop": 2.4, "noCut": True, "act": {**_CV, "ids": [3, 4, 5]}},
  {"type": "stage", "items": _PROTOS, "bg": "gold", "r": 14, "r2": 12, "h": 2.8, "h2": 3.2, "a0": 0.3, "a1": -0.3, "spin": 0.04, "ly": 0.6},
  {"type": "low", "car": 0, "side": -2.8, "fw": 4.5, "h": 0.42, "fov": 52, "act": {**_CV, "ids": [0]}},
  {"type": "chase", "car": 0, "dist": 26, "dist2": 28, "h": 10, "h2": 11, "side": -2, "side2": 0, "look": 30, "drop": 3, "noCut": True, "act": {**_CV, "ids": [0, 1, 2, 3, 4, 5], "v": 44}}
 ],
 "coverText": {"ru": {"head": "WEC", "sub": "Как появился чемпионат"}, "en": {"head": "WEC", "sub": "How it was born"}},
 "coverShot": {"type": "stage", "items": _PROTOS, "bg": "gold", "r": 12.5, "h": 2.6, "a0": 0.2, "a1": 0.2, "spin": 0, "ly": 0.6},
 "images": [
  {"name": "cover", "w": 1200, "h": 630, "t": 2.0, "u": 0.5,
   "shot": {"type": "stage", "items": _PROTOS, "bg": "gold", "r": 12, "h": 2.4, "a0": 0.15, "a1": 0.15, "spin": 0, "ly": 0.6}}
 ],
 "scenes": {
  "ru": [
   {"kind": "title", "head": "WEC", "chip": "Как появился чемпионат",
    "say": "Чемпионат мира по гонкам на выносливость. Откуда он взялся и почему там гоняют не болиды, а прототипы и гиперкары?",
    "hl": ["прототипы", "и", "гиперкары"]},
   {"kind": "big", "big": "1923", "chip": "1923 · первые 24 часа Ле-Мана",
    "say": "Всё началось ещё в двадцатых годах прошлого века с первой гонки двадцать четыре часа Ле-Мана. Она жива до сих пор и сегодня это главный этап чемпионата.",
    "hl": ["двадцать", "четыре", "часа"]},
   {"kind": "big", "big": "1953", "chip": "первый чемпионат мира",
    "say": "В пятьдесят третьем ФИА запустила первый чемпионат мира для спорткаров. Первая гонка прошла в Себринге, а титул взяла Феррари.",
    "hl": ["первый", "чемпионат", "мира"]},
   {"kind": "big", "big": "1992", "chip": "пауза на 20 лет",
    "say": "Чемпионат много раз менял названия, а в девяносто втором закрылся. Мирового первенства на выносливость не было двадцать лет.",
    "hl": ["двадцать", "лет"]},
   {"kind": "big", "big": "2011", "chip": "ФИА + ACO",
    "say": "Возвращение началось с Межконтинентального кубка Ле-Мана в двадцать десятом. А в июне двадцать одиннадцатого ФИА и организаторы Ле-Мана объявили новый чемпионат мира.",
    "hl": ["новый", "чемпионат", "мира"]},
   {"kind": "big", "big": "2012", "chip": "первый сезон WEC",
    "say": "Первая гонка WEC прошла в марте двадцать двенадцатого опять в Себринге, как и шестьдесят лет назад. Первый титул взяла Ауди.",
    "hl": ["опять", "в", "Себринге"]},
   {"kind": "big", "big": "3+ подряд", "chip": "Ауди · Порше · Тойота",
    "say": "Потом эпоха гибридных прототипов. Ауди, Порше и Тойота по очереди выигрывали Ле-Ман, и каждая минимум три раза подряд.",
    "hl": ["три", "раза", "подряд"]},
   {"kind": "big", "big": "2021", "chip": "класс Гиперкар",
    "say": "В двадцать первом главным классом стал Гиперкар. Начинали всего три производителя, а сейчас их восемь.",
    "hl": ["Гиперкар"]},
   {"kind": "big", "big": "2023–2025", "chip": "Феррари · три Ле-Мана",
    "say": "Феррари вернулась в высший класс и выиграла Ле-Ман три раза подряд, с двадцать третьего по двадцать пятый.",
    "hl": ["три", "раза", "подряд"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "А вы смотрите гонки на выносливость? Пишите в комментариях. Больше автоспорта на ЛапРадар.",
    "hl": ["на", "выносливость"]}
  ],
  "en": [
   {"kind": "title", "head": "WEC", "chip": "How it was born",
    "say": "The World Endurance Championship. Where did it come from, and why does it race prototypes and Hypercars instead of single seaters?",
    "hl": ["prototypes", "and", "Hypercars"]},
   {"kind": "big", "big": "1923", "chip": "1923 · first Le Mans 24 Hours",
    "say": "It all started in nineteen twenty three with the first Le Mans twenty four hours. The race is still going and today it is the championship's biggest event.",
    "hl": ["twenty", "four", "hours"]},
   {"kind": "big", "big": "1953", "chip": "first world championship",
    "say": "In fifty three the FIA launched the first world championship for sports cars. The first race was at Sebring, and Ferrari took the title.",
    "hl": ["first", "world", "championship"]},
   {"kind": "big", "big": "1992", "chip": "a 20 year gap",
    "say": "The championship changed its name many times and folded in ninety two. There was no world endurance title for twenty years.",
    "hl": ["twenty", "years"]},
   {"kind": "big", "big": "2011", "chip": "FIA + ACO",
    "say": "The comeback began with the Intercontinental Le Mans Cup in twenty ten. In June twenty eleven the FIA and the Le Mans organisers announced a new world championship.",
    "hl": ["new", "world", "championship"]},
   {"kind": "big", "big": "2012", "chip": "first WEC season",
    "say": "The first WEC race was held in March twenty twelve, at Sebring again, just like sixty years earlier. Audi won the first title.",
    "hl": ["Sebring", "again"]},
   {"kind": "big", "big": "3+ in a row", "chip": "Audi · Porsche · Toyota",
    "say": "Then came the hybrid prototype era. Audi, Porsche and Toyota took turns winning Le Mans, each at least three times in a row.",
    "hl": ["three", "times", "in", "a", "row"]},
   {"kind": "big", "big": "2021", "chip": "the Hypercar class",
    "say": "In twenty twenty one Hypercar became the top class. It started with just three manufacturers, and now there are eight.",
    "hl": ["Hypercar"]},
   {"kind": "big", "big": "2023–2025", "chip": "Ferrari · three Le Mans wins",
    "say": "Ferrari returned to the top class and won Le Mans three years in a row, from twenty twenty three to twenty twenty five.",
    "hl": ["three", "years", "in", "a", "row"]},
   {"kind": "end", "tag": "LapRadar · lapradar.com",
    "say": "Do you watch endurance racing? Tell us in the comments. More motorsport on LapRadar.",
    "hl": ["endurance", "racing"]}
  ]
 }
}
