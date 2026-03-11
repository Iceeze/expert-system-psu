import math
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

    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature",
            type=P(lambda x: x in ["нормальная", "субфебрильная"]),
            q=MATCH.q_temp,
        ),
        Symptom(
            name="runny_nose",
            type=P(lambda x: x in ["умеренный", "сильный"]),
            q=MATCH.q_nose,
        ),
        Symptom(name="sneezing", type="частое", q=MATCH.q_sneeze),
        Symptom(
            name="sore_throat",
            type=P(lambda x: x in ["слабая", "умеренная"]),
            q=MATCH.q_throat,
        ),
    )
    def rule_001_orvi(self, q_temp, q_nose, q_sneeze, q_throat):
        CF = 0.85
        avg = sum([q_temp, q_nose, q_sneeze, q_throat]) / 4
        p = CF * avg
        self.triggered_rules.append(f"RULE_001: ОРВИ (P={p:.2f})")
        self.declare(
            Diagnosis(
                disease="ОРВИ",
                cf=p,
                treatment="Обильное теплое питье, промывание носа, отдых.",
            )
        )

    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature",
            type=P(lambda x: x in ["высокая", "очень высокая"]),
            q=MATCH.q_temp,
        ),
        PatientData(onset="внезапное", q_onset=MATCH.q_onset),
        Symptom(name="body_ache", type="сильная", q=MATCH.q_ache),
        Symptom(name="headache", type="выраженная", q=MATCH.q_head),
        Symptom(name="cough", type="сухой", q=MATCH.q_cough),
    )
    def rule_002_flu(self, q_temp, q_onset, q_ache, q_head, q_cough):
        CF = 0.90
        avg = sum([q_temp, q_onset, q_ache, q_head, q_cough]) / 5
        p = CF * avg
        self.triggered_rules.append(f"RULE_002: Грипп (P={p:.2f})")
        self.declare(
            Diagnosis(
                disease="Грипп",
                cf=p,
                treatment="Постельный режим, врач на дом, жаропонижающие.",
            )
        )

    @Rule(
        Fact(action="diagnose"),
        Symptom(name="temperature", type="высокая", q=MATCH.q_temp),
        Symptom(
            name="sore_throat",
            type=P(lambda x: x in ["сильная", "острая"]),
            q=MATCH.q_throat,
        ),
        Symptom(name="cough", type="отсутствует", q=MATCH.q_cough),
        Symptom(name="tonsil_plaque", type="присутствует", q=MATCH.q_plaque),
    )
    def rule_003_angina(self, q_temp, q_throat, q_cough, q_plaque):
        CF = 0.80
        avg = sum([q_temp, q_throat, q_plaque, q_cough]) / 4
        p = CF * avg
        self.triggered_rules.append(f"RULE_003: Ангина (P={p:.2f})")
        self.declare(
            Diagnosis(
                disease="Ангина",
                cf=p,
                treatment="Антибиотики по назначению врача, полоскание.",
            )
        )

    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature",
            type=P(lambda x: x in ["субфебрильная", "высокая"]),
            q=MATCH.q_temp,
        ),
        PatientData(disease_duration=P(lambda x: x > 5)),
        Symptom(
            name="cough",
            type=P(lambda x: x in ["влажный", "с мокротой"]),
            q=MATCH.q_cough,
        ),
        Symptom(name="chest_pain", type="присутствует", q=MATCH.q_pain),
    )
    def rule_004_bronchitis(self, q_temp, q_cough, q_pain):
        CF = 0.75
        avg = sum([q_temp, q_pain, q_cough]) / 3
        p = CF * avg
        self.triggered_rules.append(f"RULE_004: Острый бронхит (P={p:.2f})")
        self.declare(
            Diagnosis(
                disease="Острый бронхит", cf=p, treatment="Муколитики, ингаляции."
            )
        )

    @Rule(
        Fact(action="diagnose"),
        Symptom(
            name="temperature",
            type=P(lambda x: x in ["очень высокая", "критическая"]),
            q=MATCH.q_temp,
        ),
        PatientData(
            meds_reaction=P(lambda x: x in ["слабая", "отсутствует"]),
            q_meds=MATCH.q_meds,
        ),
        salience=100,
    )
    def rule_008_hyperthermia(self, q_temp, q_meds):
        CF = 1.0
        avg = sum([q_temp, q_meds]) / 2
        p = CF * avg
        self.triggered_rules.append(f"RULE_008: Критическое состояние! (P={p:.2f})")
        self.declare(
            Diagnosis(
                disease="КРИТИЧЕСКОЕ СОСТОЯНИЕ (Гипертермия)",
                cf=p,
                treatment="Вызов скорой помощи!",
            )
        )

    @Rule(AS.diag << Diagnosis(disease=MATCH.d, cf=MATCH.c, treatment=MATCH.t))
    def collect_diagnoses(self, d, c, t):
        self.diagnoses.append({"disease": d, "cf": c, "treatment": t})
