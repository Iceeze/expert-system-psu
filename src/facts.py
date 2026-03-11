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
    - gender (мужской, женский)
    - age (количество лет)
    - disease_duration (количество дней)
    - onset (внезапное, постепенное)
    - meds_reaction (слабая, нормальная)
    """

    ...


class Symptom(Fact):
    """
    Факты о наличии симптомов.
    Ожидаются ключи:
    - name (насморк, кашель, ломота в теле и т.д.)
    - type/intensity (выраженность)
    - q (коэффициент уверенности (принадлежности))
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
