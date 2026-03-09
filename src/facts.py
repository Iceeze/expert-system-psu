import collections
import collections.abc

# --- Заплатка для совместимости experta с Python 3.10+ ---
collections.Mapping = collections.abc.Mapping
collections.Iterable = collections.abc.Iterable
collections.MutableMapping = collections.abc.MutableMapping
collections.Sequence = collections.abc.Sequence
# ---------------------------------------------------------

from experta import Fact


class PatientData(Fact):
    """
    Факты о состоянии пациента.
    Возможные ключи:
    - gender (male, female)
    - age (в годах)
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
