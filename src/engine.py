import collections
import collections.abc

# --- Заплатка для совместимости experta с Python 3.10+ ---
collections.Mapping = collections.abc.Mapping
collections.Iterable = collections.abc.Iterable
collections.MutableMapping = collections.abc.MutableMapping
collections.Sequence = collections.abc.Sequence
# ---------------------------------------------------------

from experta import KnowledgeEngine, DefFacts, Fact, Rule, MATCH, P, AS
from src.facts import PatientData, Symptom, Diagnosis


class ExpertSystemEngine(KnowledgeEngine):
    def __init__(self):
        super().__init__()
        self.triggered_rules = []
        self.diagnoses = []

    @DefFacts()
    def _initial_action(self):
        yield Fact(action="diagnose")

    # Правило 1: Диагностика ОРВИ
    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature", type=P(lambda x: x in ["нормальная", "субфебрильная"])
        ),
        Symptom(name="runny_nose", type=P(lambda x: x in ["умеренный", "сильный"])),
        Symptom(name="sneezing", type="частое"),
        Symptom(name="sore_throat", type=P(lambda x: x in ["слабая", "умеренная"])),
    )
    def rule_001_orvi(self):
        self.triggered_rules.append("RULE_001: Легкая простуда -> ОРВИ")
        self.declare(
            Diagnosis(
                disease="ОРВИ",
                cf=0.85,
                treatment="Обильное теплое питье, промывание носа солевым раствором, отдых.",
            )
        )

    # Правило 2: Диагностика гриппа
    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature", type=P(lambda x: x in ["высокая", "очень высокая"])
        ),
        PatientData(onset="внезапное"),
        Symptom(name="body_ache", type="сильная"),
        Symptom(name="headache", type="выраженная"),
        Symptom(name="cough", type="сухой"),
    )
    def rule_002_flu(self):
        self.triggered_rules.append("RULE_002: Тяжелая вирусная инфекция -> Грипп")
        self.declare(
            Diagnosis(
                disease="Грипп",
                cf=0.90,
                treatment="Строгий постельный режим, вызов врача на дом, жаропонижающие (парацетамол/ибупрофен).",
            )
        )

    # Правило 3: Диагностика ангины
    @Rule(
        Fact(action="diagnose"),
        Symptom(name="temperature", type="высокая"),
        Symptom(name="sore_throat", type=P(lambda x: x in ["сильная", "острая"])),
        Symptom(name="cough", type="отсутствует"),
        Symptom(name="tonsil_plaque", type="присутствует"),
    )
    def rule_003_angina(self):
        self.triggered_rules.append("RULE_003: Острый тонзиллит -> Ангина")
        self.declare(
            Diagnosis(
                disease="Ангина",
                cf=0.80,
                treatment="Обязательная консультация врача для назначения антибиотиков, полоскание горла антисептиками.",
            )
        )

    # Правило 4: Подозрение на бронхит
    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature", type=P(lambda x: x in ["субфебрильная", "высокая"])
        ),
        PatientData(disease_duration=P(lambda x: x > 5)),
        Symptom(name="cough", type=P(lambda x: x in ["влажный", "с мокротой"])),
        Symptom(name="chest_pain", type="присутствует"),
    )
    def rule_004_bronchitis(self):
        self.triggered_rules.append("RULE_004: Воспаление бронхов -> Острый бронхит")
        self.declare(
            Diagnosis(
                disease="Острый бронхит",
                cf=0.75,
                treatment="Прием муколитиков, ингаляции, исключение раздражителей.",
            )
        )

    # Правило 8: Критическое состояние (приоритетное)
    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature", type=P(lambda x: x in ["очень высокая", "критическая"])
        ),
        PatientData(meds_reaction=P(lambda x: x in ["слабая", "отсутствует"])),
        salience=100,
    )
    def rule_008_hyperthermia(self):
        self.triggered_rules.append("RULE_008: Гипертермия -> Критическое состояние!")
        self.declare(
            Diagnosis(
                disease="КРИТИЧЕСКОЕ СОСТОЯНИЕ (Гипертермия)",
                cf=1.0,
                treatment="Немедленный вызов скорой помощи. Физические методы охлаждения.",
            )
        )

    # Сборщик диагнозов
    @Rule(AS.diag << Diagnosis(disease=MATCH.d, cf=MATCH.c, treatment=MATCH.t))
    def collect_diagnoses(self, d, c, t):
        self.diagnoses.append({"disease": d, "cf": c, "treatment": t})
