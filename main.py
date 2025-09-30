

from typing import List, Dict, Tuple, Set, Optional



# Нации
NATIONS = {
    "ussr", "germany", "usa", "france", "uk", "japan", "china", "czech", "poland", "sweden", "italy"
}

# Классы
CLASSES = {
    "light_tank", "medium_tank", "heavy_tank", "tank_destroyer", "self_propelled_gun"
}

# Уровни
ROMAN_LEVELS_ORDERED = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"]
ROMAN_INDEX = {r: i for i, r in enumerate(ROMAN_LEVELS_ORDERED)}

# Премиум-статусы
PREMIUM_STATUSES = {"premium", "standard"}

# Факты: танк -> нация, класс, уровень, статус, (hp, avg_damage)

TANK_NATION: Dict[str, str] = {
    'MS-1': 'ussr',
    'T-34': 'ussr',
    'KV-1': 'ussr',
    'IS-7': 'ussr',
    'Object 268': 'ussr',
    'Pz.Kpfw. II': 'germany',
    'Tiger I': 'germany',
    'Maus': 'germany',
    'Grille 15': 'germany',
    'M4 Sherman': 'usa',
    'T110E5': 'usa',
    'T92 HMC': 'usa',
    'AMX 13 75': 'france',
    'Bat.-Châtillon 25 t': 'france',
    'Cromwell': 'uk',

    'T-54': 'ussr',
    'IS-3': 'ussr',
    'SU-152': 'ussr',
    'Pz.Kpfw. IV Ausf. H': 'germany',
    'E 100': 'germany',
    'Rhm.-Borsig Waffenträger': 'germany',
    'M18 Hellcat': 'usa',
    'M103': 'usa',
    'AMX 50 B': 'france',
    'Centurion Mk. 7/1': 'uk',
    'Type 5 Heavy': 'japan',
    'Strv 103B': 'sweden',
    'Progetto M40 mod. 65': 'italy',
    'TVP T 50/51': 'czech',
    '60TP Lewandowskiego': 'poland',

    # Премиум
    'KV-5': 'ussr',
    'Löwe': 'germany',
    'T26E5 Patriot': 'usa',
    'AMX CDC': 'france',
    'Type 59': 'china',
}

TANK_CLASS: Dict[str, str] = {
    'MS-1': 'light_tank',
    'T-34': 'medium_tank',
    'KV-1': 'heavy_tank',
    'IS-7': 'heavy_tank',
    'Object 268': 'tank_destroyer',
    'Pz.Kpfw. II': 'light_tank',
    'Tiger I': 'heavy_tank',
    'Maus': 'heavy_tank',
    'Grille 15': 'tank_destroyer',
    'M4 Sherman': 'medium_tank',
    'T110E5': 'heavy_tank',
    'T92 HMC': 'self_propelled_gun',
    'AMX 13 75': 'light_tank',
    'Bat.-Châtillon 25 t': 'medium_tank',
    'Cromwell': 'medium_tank',

    'T-54': 'medium_tank',
    'IS-3': 'heavy_tank',
    'SU-152': 'tank_destroyer',
    'Pz.Kpfw. IV Ausf. H': 'medium_tank',
    'E 100': 'heavy_tank',
    'Rhm.-Borsig Waffenträger': 'tank_destroyer',
    'M18 Hellcat': 'tank_destroyer',
    'M103': 'heavy_tank',
    'AMX 50 B': 'heavy_tank',
    'Centurion Mk. 7/1': 'medium_tank',
    'Type 5 Heavy': 'heavy_tank',
    'Strv 103B': 'tank_destroyer',
    'Progetto M40 mod. 65': 'medium_tank',
    'TVP T 50/51': 'medium_tank',
    '60TP Lewandowskiego': 'heavy_tank',

    # Премиум
    'KV-5': 'heavy_tank',
    'Löwe': 'heavy_tank',
    'T26E5 Patriot': 'heavy_tank',
    'AMX CDC': 'medium_tank',
    'Type 59': 'medium_tank',
}

TANK_LEVEL: Dict[str, str] = {
    'MS-1': 'i',
    'T-34': 'v',
    'KV-1': 'v',
    'IS-7': 'x',
    'Object 268': 'x',
    'Pz.Kpfw. II': 'ii',
    'Tiger I': 'vii',
    'Maus': 'x',
    'Grille 15': 'x',
    'M4 Sherman': 'v',
    'T110E5': 'x',
    'T92 HMC': 'x',
    'AMX 13 75': 'vii',
    'Bat.-Châtillon 25 t': 'x',
    'Cromwell': 'vi',

    'T-54': 'ix',
    'IS-3': 'viii',
    'SU-152': 'vii',
    'Pz.Kpfw. IV Ausf. H': 'v',
    'E 100': 'x',
    'Rhm.-Borsig Waffenträger': 'viii',
    'M18 Hellcat': 'vi',
    'M103': 'ix',
    'AMX 50 B': 'x',
    'Centurion Mk. 7/1': 'ix',
    'Type 5 Heavy': 'x',
    'Strv 103B': 'x',
    'Progetto M40 mod. 65': 'x',
    'TVP T 50/51': 'x',
    '60TP Lewandowskiego': 'x',

    # Премиум
    'KV-5': 'viii',
    'Löwe': 'viii',
    'T26E5 Patriot': 'viii',
    'AMX CDC': 'viii',
    'Type 59': 'viii',
}

TANK_PREMIUM: Dict[str, str] = {
    'KV-1': 'standard',
    'IS-7': 'standard',
    'T-34': 'standard',
    'M4 Sherman': 'standard',
    'Cromwell': 'standard',
    'Tiger I': 'standard',
    'AMX 13 75': 'standard',
    'Pz.Kpfw. II': 'standard',
    'MS-1': 'standard',
    'Object 268': 'standard',
    'Maus': 'standard',
    'Grille 15': 'standard',
    'T110E5': 'standard',
    'T92 HMC': 'standard',
    'Bat.-Châtillon 25 t': 'standard',

    'T-54': 'standard',
    'IS-3': 'standard',
    'SU-152': 'standard',
    'Pz.Kpfw. IV Ausf. H': 'standard',
    'E 100': 'standard',
    'Rhm.-Borsig Waffenträger': 'standard',
    'M18 Hellcat': 'standard',
    'M103': 'standard',
    'AMX 50 B': 'standard',
    'Centurion Mk. 7/1': 'standard',
    'Type 5 Heavy': 'standard',
    'Strv 103B': 'standard',
    'Progetto M40 mod. 65': 'standard',
    'TVP T 50/51': 'standard',
    '60TP Lewandowskiego': 'standard',

    # Премиум
    'KV-5': 'premium',
    'Löwe': 'premium',
    'T26E5 Patriot': 'premium',
    'AMX CDC': 'premium',
    'Type 59': 'premium',
}

TANK_STATS: Dict[str, Tuple[int, int]] = {
    'MS-1': (120, 40),
    'T-34': (460, 110),
    'KV-1': (660, 110),
    'IS-7': (2400, 490),
    'Object 268': (1800, 850),
    'Pz.Kpfw. II': (160, 30),
    'Tiger I': (1500, 220),
    'Maus': (3000, 490),
    'Grille 15': (1600, 750),
    'M4 Sherman': (510, 110),
    'T110E5': (2200, 400),
    'T92 HMC': (1100, 2250),
    'AMX 13 75': (1000, 135),
    'Bat.-Châtillon 25 t': (1900, 300),
    'Cromwell': (960, 135),

    'T-54': (1800, 320),
    'IS-3': (1500, 390),
    'SU-152': (870, 700),
    'Pz.Kpfw. IV Ausf. H': (440, 110),
    'E 100': (2700, 750),
    'Rhm.-Borsig Waffenträger': (1100, 750),
    'M18 Hellcat': (570, 240),
    'M103': (1850, 400),
    'AMX 50 B': (2000, 400),
    'Centurion Mk. 7/1': (1650, 390),
    'Type 5 Heavy': (2900, 600),
    'Strv 103B': (1900, 390),
    'Progetto M40 mod. 65': (1950, 360),
    'TVP T 50/51': (1800, 320),
    '60TP Lewandowskiego': (2600, 750),

    # Премиум
    'KV-5': (1780, 320),
    'Löwe': (1650, 320),
    'T26E5 Patriot': (1550, 240),
    'AMX CDC': (1400, 240),
    'Type 59': (1300, 250),
}

ALL_TANKS: List[str] = list(TANK_NATION.keys())

# =========================
# ПРАВИЛА
# =========================

def heavy_hitpoints(tank: str) -> bool:
    hp, _ = TANK_STATS[tank]
    return hp > 1500

def high_damage(tank: str) -> bool:
    _, dmg = TANK_STATS[tank]
    return dmg > 400

def is_artillery(tank: str) -> bool:
    return TANK_CLASS[tank] == 'self_propelled_gun'

def same_level_and_nation(t1: str, t2: str) -> bool:
    return (TANK_LEVEL[t1] == TANK_LEVEL[t2] and
            TANK_NATION[t1] == TANK_NATION[t2] and
            t1 != t2)

def beginner_friendly(tank: str) -> bool:
    lvl = TANK_LEVEL[tank]
    low = ROMAN_INDEX[lvl] <= ROMAN_INDEX['v']
    return low and TANK_PREMIUM.get(tank, 'standard') == 'standard'

def tank_heavy_and_hitpoints(tank: str) -> bool:
    return TANK_CLASS[tank] == 'heavy_tank' and heavy_hitpoints(tank)

def high_level(tank: str) -> bool:
    idx = ROMAN_INDEX[TANK_LEVEL[tank]]
    return ROMAN_INDEX['viii'] <= idx <= ROMAN_INDEX['x']

PRIORITY_RULES = {
    'прочность': heavy_hitpoints,
    'урон': high_damage,
    'артиллерия': is_artillery,
    'новичок': beginner_friendly,
    'высокий_уровень': high_level,
    'тяжёлый_и_прочный': tank_heavy_and_hitpoints,
}

# =========================
# Парсинг
# =========================

def parse_fixed_line(line: str) -> Dict:
    """
    Пример:
    "нации=ussr,germany; классы=heavy_tank,medium_tank; уровни=v-x; статус=standard; приоритеты=прочность,урон"
    """
    data = {
        "nations": [],
        "classes": [],
        "levels": None,
        "premium": None,
        "priorities": [],
    }

    chunks = [c.strip() for c in line.split(";")]
    for ch in chunks:
        if "=" not in ch:
            continue
        key, val = [x.strip() for x in ch.split("=", 1)]
        low_key = key.lower()
        if low_key in ("нации", "nations"):
            vals = [v.strip().lower() for v in val.split(",") if v.strip()]
            data["nations"] = [v for v in vals if v in NATIONS]
        elif low_key in ("классы", "classes"):
            vals = [v.strip().lower() for v in val.split(",") if v.strip()]
            data["classes"] = [v for v in vals if v in CLASSES]
        elif low_key in ("уровни", "levels"):
            data["levels"] = parse_levels_spec(val)
        elif low_key in ("статус", "status"):
            v = val.strip().lower()
            data["premium"] = v if v in PREMIUM_STATUSES else None
        elif low_key in ("приоритеты", "priorities"):
            vals = [v.strip().lower() for v in val.split(",") if v.strip()]
            data["priorities"] = [v for v in vals if v in PRIORITY_RULES.keys()]

    return data

def parse_levels_spec(spec: str) -> Optional[Set[str]]:
    s = spec.strip().lower()
    if s in ("любой", "any", "все", "all", ""):
        return None
    if "-" in s:
        a, b = [x.strip() for x in s.split("-", 1)]
        if a in ROMAN_INDEX and b in ROMAN_INDEX and ROMAN_INDEX[a] <= ROMAN_INDEX[b]:
            return set(ROMAN_LEVELS_ORDERED[ROMAN_INDEX[a]: ROMAN_INDEX[b] + 1])
        else:
            return None
    else:
        return {s} if s in ROMAN_INDEX else None

# =========================
# Фильтрация и оценка
# =========================

def tank_matches_filters(
    tank: str,
    nations: List[str],
    classes: List[str],
    levels: Optional[Set[str]],
    premium: Optional[str]
) -> bool:
    if nations and TANK_NATION[tank] not in nations:
        return False
    if classes and TANK_CLASS[tank] not in classes:
        return False
    if levels is not None and TANK_LEVEL[tank] not in levels:
        return False
    if premium is not None and TANK_PREMIUM.get(tank, 'standard') != premium:
        return False
    return True

def score_tank_by_priorities(tank: str, priorities: List[str]) -> Tuple[int, List[str]]:
    hits = []
    for p in priorities:
        fn = PRIORITY_RULES.get(p)
        if fn and fn(tank):
            hits.append(p)
    return (len(hits), hits)

def explain_rule_label(label: str) -> str:
    if label == 'прочность':
        return "прочный (HP > 1500)"
    if label == 'урон':
        return "высокий урон (средний урон > 400)"
    if label == 'артиллерия':
        return "САУ"
    if label == 'новичок':
        return "подходит для новичков (уровень I–V, статус standard)"
    if label == 'высокий_уровень':
        return "высокий уровень (VIII–X)"
    if label == 'тяжёлый_и_прочный':
        return "тяжёлый и прочный"
    return label

# =========================
# Рекомендатель
# =========================

def recommend(params: Dict) -> List[Dict]:
    nations = params.get("nations", [])
    classes = params.get("classes", [])
    levels = params.get("levels", None)
    premium = params.get("premium", None)
    priorities = params.get("priorities", [])

    candidates = [t for t in ALL_TANKS if tank_matches_filters(t, nations, classes, levels, premium)]

    results = []
    for t in candidates:
        score, hits = score_tank_by_priorities(t, priorities)
        facts = {
            "нация": TANK_NATION[t],
            "класс": TANK_CLASS[t],
            "уровень": TANK_LEVEL[t],
            "статус": TANK_PREMIUM.get(t, "standard"),
            "hp": TANK_STATS[t][0],
            "avg_damage": TANK_STATS[t][1],
        }
        results.append({
            "tank": t,
            "score": score,
            "rule_hits": hits,
            "facts": facts,
        })
    # Сортировка: по баллу ↓, затем по уровню ↓, затем по HP ↓
    def sort_key(item):
        lvl_idx = ROMAN_INDEX[item["facts"]["уровень"]]
        hp = item["facts"]["hp"]
        return (-item["score"], -lvl_idx, -hp, item["tank"])
    results.sort(key=sort_key)
    return results

def format_result_list(results: List[Dict]) -> str:
    if not results:
        return "К сожалению, по заданным критериям вариантов не найдено. Попробуйте ослабить фильтры."
    lines = []
    for i, r in enumerate(results, 1):
        t = r["tank"]
        f = r["facts"]
        hits = r["rule_hits"]
        hit_texts = [explain_rule_label(h) for h in hits]
        base_hits = f"(совпадений по приоритетам: {len(hits)})" if hits else "(совпадений по приоритетам: 0)"
        lines.append(
            f"{i}. {t} — нация={f['нация']}, класс={f['класс']}, уровень={f['уровень']}, статус={f['статус']}, HP={f['hp']}, урон/выстрел={f['avg_damage']}"
        )
        if hit_texts:
            lines.append(f"   Правила совпали: {', '.join(hit_texts)} {base_hits}")
        else:
            lines.append(f"   Правила совпали: нет {base_hits}")
        lines.append(f"   Итоговый балл: {r['score']}")
    return "\n".join(lines)

# =========================
# Точка входа
# =========================

def main():
    print("=== Рекомендательная система ===")
    print("Можно ввести ОДНУ строку фиксированного формата или пройти короткий диалог.")
    print("Формат строки: нации=...; классы=...; уровни=<i|...|x или a-b|любой>; статус=<premium|standard>; приоритеты=<прочность,урон,артиллерия,новичок,высокий_уровень,тяжёлый_и_прочный>")
    print("Пример: нации=ussr,germany; классы=heavy_tank,medium_tank; уровни=v-x; статус=standard; приоритеты=прочность,урон")
    print("-" * 100)

    choice = input("Вставьте строку сейчас и нажмите Enter (или оставьте пусто для диалога):\n> ").strip()
    if choice:
        params = parse_fixed_line(choice)
        if not any([params["nations"], params["classes"], params["levels"], params["premium"], params["priorities"]]):
            print("Строка не распознана. Перейдём к короткому диалогу.")
            params = short_dialog_collect()
    else:
        params = short_dialog_collect()

    print("\nПодобираю варианты...\n")
    results = recommend(params)
    print(format_result_list(results))

    if results:
        print("\nПохожие машины того же уровня и нации (правило: same_level_and_nation):")
        shown_pairs = set()
        for r in results[:5]:
            t1 = r["tank"]
            peers = [t2 for t2 in ALL_TANKS if same_level_and_nation(t1, t2)]
            if peers:
                for t2 in peers:
                    pair = tuple(sorted([t1, t2]))
                    if pair in shown_pairs:
                        continue
                    shown_pairs.add(pair)
                    print(f"- {pair[0]} ↔ {pair[1]} (нация={TANK_NATION[t1]}, уровень={TANK_LEVEL[t1]})")
        if not shown_pairs:
            print("- подходящих пар не найдено.")

def short_dialog_collect() -> Dict:
    print("Ответьте на несколько вопросов (пустой ввод = пропустить поле).")
    data = {
        "nations": [],
        "classes": [],
        "levels": None,
        "premium": None,
        "priorities": [],
    }
    data["nations"] = ask_choice_list(
        f"Предпочтительные нации (через запятую) [{', '.join(sorted(NATIONS))}]: ",
        NATIONS, allow_empty=True
    )
    data["classes"] = ask_choice_list(
        f"Предпочтительные классы (через запятую) [{', '.join(sorted(CLASSES))}]: ",
        CLASSES, allow_empty=True
    )
    data["levels"] = ask_levels(
        "Уровни (пример: 'v-x', 'vii' или оставьте пусто для 'любой'): "
    )
    prem = input("Статус (premium/standard, пусто = любой): ").strip().lower()
    data["premium"] = prem if prem in PREMIUM_STATUSES else None
    data["priorities"] = ask_priorities(
        f"Приоритеты (через запятую) [{', '.join(sorted(PRIORITY_RULES.keys()))}]: "
    )
    return data

def ask_choice_list(prompt: str, allowed: Set[str], allow_empty: bool = True) -> List[str]:
    while True:
        s = input(prompt).strip()
        if not s and allow_empty:
            return []
        vals = [v.strip().lower() for v in s.split(",") if v.strip()]
        good = [v for v in vals if v in allowed]
        if good or (allow_empty and not vals):
            return good
        print("Некорректные значения. Допустимо:", ", ".join(sorted(allowed)))

def ask_levels(prompt: str) -> Optional[Set[str]]:
    while True:
        s = input(prompt).strip()
        if not s:
            return None
        parsed = parse_levels_spec(s)
        if parsed is None:
            print("Некорректный формат. Примеры: 'vii', 'v-x', 'любой'.")
        else:
            return parsed

def ask_priorities(prompt: str) -> List[str]:
    allowed = set(PRIORITY_RULES.keys())
    return ask_choice_list(prompt, allowed, allow_empty=True)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nЗавершено пользователем.")
