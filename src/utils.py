def fuzzify_temperature(temp: float) -> dict:
    """Переводит числовую температуру в нечеткие категории с коэффициентом уверенности q."""
    fuzz = {}
    if temp <= 37.2:
        fuzz["нормальная"] = 1.0 if temp <= 36.8 else (37.2 - temp) / 0.4
    if 37.0 <= temp <= 38.0:
        fuzz["субфебрильная"] = (
            (temp - 37.0) / 0.5 if temp <= 37.5 else (38.0 - temp) / 0.5
        )
    if 37.8 <= temp <= 39.5:
        fuzz["высокая"] = (temp - 37.8) / 0.7 if temp <= 38.5 else (39.5 - temp) / 1.0
    if 39.0 <= temp <= 40.5:
        fuzz["очень высокая"] = (
            (temp - 39.0) / 0.5 if temp <= 39.5 else (40.5 - temp) / 1.0
        )
    if temp >= 40.0:
        fuzz["критическая"] = 1.0 if temp >= 40.5 else (temp - 40.0) / 0.5

    return {k: round(v, 2) for k, v in fuzz.items() if v > 0}


def categorize_symptom(name: str, val: float) -> str:
    """
    Превращает число 0..1 в лингвистическую переменную,
    чтобы система поняла, какое правило нужно запустить.
    """
    if name == "runny_nose":
        return "умеренный" if val < 0.6 else "сильный"
    elif name == "sneezing":
        return "редкое" if val < 0.5 else "частое"
    elif name == "sore_throat":
        if val < 0.4:
            return "слабая"
        elif val < 0.7:
            return "умеренная"
        elif val < 0.9:
            return "сильная"
        else:
            return "острая"
    elif name == "body_ache":
        return "слабая" if val < 0.6 else "сильная"
    elif name == "headache":
        return "слабая" if val < 0.6 else "выраженная"
    elif name in ["tonsil_plaque", "chest_pain"]:
        return "присутствует" if val > 0 else "отсутствует"
    return "неизвестно"


def get_symptom_q(text_val: str) -> float:
    """Резервная функция для текстовых данных (например, начало болезни)."""
    q_map = {
        "постепенное": 0.7,
        "внезапное": 0.9,
        "нормальная": 1.0,
        "слабая": 0.5,
        "отсутствует": 1.0,
    }
    return q_map.get(text_val, 0.8)
