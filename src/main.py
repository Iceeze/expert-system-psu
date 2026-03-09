from src.engine import ExpertSystemEngine
from src.facts import PatientData, Symptom


def run_expert_system():
    engine = ExpertSystemEngine()
    engine.reset()

    print("=== ЭКСПЕРТНАЯ СИСТЕМА ДИАГНОСТИКИ ПРОСТУДНЫХ ЗАБОЛЕВАНИЙ ===")
    print("Отвечайте на вопросы, используя предложенные варианты в скобках.\n")

    # --- Ввод данных пациента ---
    try:
        duration = int(
            input("Длительность болезни в днях (число, например, 3): ").strip() or "0"
        )
    except ValueError:
        duration = 0

    onset = input("Начало болезни (внезапное, постепенное): ").strip().lower()
    meds_reaction = (
        input("Реакция на жаропонижающие (нормальная, слабая, отсутствует): ")
        .strip()
        .lower()
    )

    engine.declare(
        PatientData(disease_duration=duration, onset=onset, meds_reaction=meds_reaction)
    )

    # --- Ввод симптомов ---
    print("\n--- Симптомы ---")
    temp = (
        input(
            "Уровень температуры (нормальная, субфебрильная, высокая, очень высокая, критическая): "
        )
        .strip()
        .lower()
    )
    engine.declare(Symptom(name="temperature", type=temp))

    runny_nose = input("Насморк (нет, умеренный, сильный, затяжной): ").strip().lower()
    if runny_nose != "нет":
        engine.declare(Symptom(name="runny_nose", type=runny_nose))

    sneezing = (
        input("Чихание (нет, редкое, частое, приступообразное): ").strip().lower()
    )
    if sneezing != "нет":
        engine.declare(Symptom(name="sneezing", type=sneezing))

    sore_throat = (
        input("Боль в горле (отсутствует, слабая, умеренная, сильная, острая): ")
        .strip()
        .lower()
    )
    if sore_throat != "отсутствует":
        engine.declare(Symptom(name="sore_throat", type=sore_throat))

    cough = (
        input("Кашель (отсутствует, сухой, влажный, с мокротой, лающий): ")
        .strip()
        .lower()
    )
    engine.declare(Symptom(name="cough", type=cough))

    body_ache = (
        input("Ломота в теле (нет, слабая, умеренная, сильная): ").strip().lower()
    )
    if body_ache != "нет":
        engine.declare(Symptom(name="body_ache", type=body_ache))

    headache = input("Головная боль (нет, слабая, выраженная): ").strip().lower()
    if headache != "нет":
        engine.declare(Symptom(name="headache", type=headache))

    tonsil_plaque = (
        input("Налет на миндалинах (присутствует, нет) [Enter = нет]: ").strip().lower()
        or "нет"
    )
    if tonsil_plaque == "присутствует":
        engine.declare(Symptom(name="tonsil_plaque", type=tonsil_plaque))

    chest_pain = (
        input("Боль в груди (присутствует, нет) [Enter = нет]: ").strip().lower()
        or "нет"
    )
    if chest_pain == "присутствует":
        engine.declare(Symptom(name="chest_pain", type=chest_pain))

    # Запуск вывода
    print("\nАнализ данных и поиск решений...")
    engine.run()

    # Вывод результатов
    print("\n================ РЕЗУЛЬТАТЫ ==================")
    print("Сработавшие правила (блок объяснений):")
    if not engine.triggered_rules:
        print("  - Нет сработавших правил.")
    for r in engine.triggered_rules:
        print(f"  - [Сработало] {r}")

    print("\nПоставленные диагнозы:")
    if not engine.diagnoses:
        print("  - Не удалось определить заболевание по введенным симптомам.")
    for d in engine.diagnoses:
        print(f"  * Диагноз: {d['disease']} (Достоверность: {d['cf']})")
        print(f"    Рекомендации: {d['treatment']}")
    print("==============================================")


if __name__ == "__main__":
    run_expert_system()
