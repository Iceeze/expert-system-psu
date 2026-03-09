from experta import Fact


class PatientData(Fact):
    """
    Факты о состоянии пациента.
    Возможные ключи:
    - temperature_level (normal, subfebrile, high, critical)
    - disease_duration (в днях)
    - onset (sudden, gradual)
    - meds_reaction (weak, normal)
    """

    ...


class Symptom(Fact):
    """
    Факты о наличии симптомов.
    Ожидаются ключи:
    - name (название симптома: runny_nose, cough, sore_throat, body_ache, etc.)
    - type/intensity (характер или интенсивность: moderate, severe, dry, wet, etc.)
    """

    ...


class Diagnosis(Fact):
    """
    Факт, формируемый как результат вывода (Диагноз и лечение).
    Ключи:
    - disease (название заболевания)
    - cf (фактор уверенности)
    - treatment (рекомендации)
    """

    ...
