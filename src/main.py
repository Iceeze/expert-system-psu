from src.engine import ExpertSystemEngine
from src.facts import PatientData, Symptom
from src.utils import categorize_symptom, fuzzify_temperature, get_symptom_q


def input_q(prompt_text: str) -> float:
    """Функция для безопасного ввода числа от 0 до 10"""
    while True:
        try:
            val = input(prompt_text).strip()
            if not val:
                return 0
            val = int(val)
            if 0 <= val <= 10:
                return val / 10
            print("  [!] Ошибка: число должно быть от 0 до 10")
        except ValueError:
            print("  [!] Ошибка: введите целое число от 0 до 10")


def run_expert_system():
    engine = ExpertSystemEngine()
    engine.reset()

    print("=== ЭКСПЕРТНАЯ СИСТЕМА ДИАГНОСТИКИ БОЛЕЗНЕЙ ===")

    # 1. Общие данные пациента
    try:
        duration = int(input("\nДлительность болезни в днях (число): ").strip() or "0")
    except ValueError:
        duration = 0

    onset = input("Начало болезни (внезапное, постепенное): ").strip().lower()
    meds_reaction = (
        input("Реакция на жаропонижающие (нормальная, слабая, отсутствует): ")
        .strip()
        .lower()
    )

    engine.declare(
        PatientData(
            disease_duration=duration,
            onset=onset,
            q_onset=get_symptom_q(onset),
            meds_reaction=meds_reaction,
            q_meds=get_symptom_q(meds_reaction),
        )
    )

    # 2. Температура (фазификация)
    print("\n--- Температура ---")
    try:
        temp_input = float(
            input("Уровень температуры (°C, например 38.2): ").strip().replace(",", ".")
        )
    except ValueError:
        temp_input = 36.6

    fuzzy_temps = fuzzify_temperature(temp_input)
    for t_type, q_val in fuzzy_temps.items():
        engine.declare(Symptom(name="temperature", type=t_type, q=q_val))

    # 3. Качественные симптомы (Ввод от 0 до 10)
    print(
        "\n--- Симптомы (оцените выраженность от 0 до 10, где 0 - нет симптома, "
        "10 - максимальная выраженность) ---"
    )

    qualitative_symptoms = [
        ("runny_nose", "Насморк"),
        ("sneezing", "Чихание"),
        ("sore_throat", "Боль в горле"),
        ("body_ache", "Ломота в теле"),
        ("headache", "Головная боль"),
        ("tonsil_plaque", "Налет на миндалинах (0-нет, >0-есть)"),
        ("chest_pain", "Боль в груди (0-нет, >0-есть)"),
    ]

    for sym_id, sym_name in qualitative_symptoms:
        val = input_q(f"{sym_name}: ")
        if val > 0:
            # Получаем текстовую категорию для работы правил
            cat = categorize_symptom(sym_id, val)
            # Передаем в базу точное введенное число q
            engine.declare(Symptom(name=sym_id, type=cat, q=val))

    # Кашель - особый случай (нужно знать его характер)
    cough_type = (
        input("\nХарактер кашля (отсутствует, сухой, влажный, с мокротой): ")
        .strip()
        .lower()
    )
    if cough_type == "отсутствует" or not cough_type:
        engine.declare(Symptom(name="cough", type="отсутствует", q=1.0))
    else:
        cough_val = input_q("Выраженность кашля (от 0 до 10): ")
        engine.declare(Symptom(name="cough", type=cough_type, q=cough_val))

    print("\nАнализ данных и поиск решений...")
    engine.run()

    # Сортировка и фильтрация результатов
    unique_diagnoses = {}
    for d in engine.diagnoses:
        disease = d["disease"]
        if disease not in unique_diagnoses or d["cf"] > unique_diagnoses[disease]["cf"]:
            unique_diagnoses[disease] = d

    sorted_diagnoses = sorted(
        unique_diagnoses.values(), key=lambda x: x["cf"], reverse=True
    )

    print("\n================ РЕЗУЛЬТАТЫ ==================")
    print("Сработавшие правила и расчет P:")
    for r in engine.triggered_rules:
        print(f"  - {r}")

    print("\nНАИБОЛЕЕ ВЕРОЯТНЫЕ ДИАГНОЗЫ:")
    if not sorted_diagnoses:
        print("  - Не удалось определить заболевание (P = 0).")
    else:
        for i, d in enumerate(sorted_diagnoses, 1):
            print(f" {i}. {d['disease']} | Вероятность (P): {d['cf']:.2f}")
            if i == 1:
                print(f"    Рекомендации: {d['treatment']}")
    print("==============================================")


if __name__ == "__main__":
    run_expert_system()
