import pytest

from src.engine import ExpertSystemEngine
from src.facts import PatientData, Symptom


@pytest.fixture
def engine() -> ExpertSystemEngine:
    """Фикстура для инициализации чистого движка перед каждым тестом."""
    eng = ExpertSystemEngine()
    eng.reset()
    return eng


def test_rule_001_orvi(engine: ExpertSystemEngine):
    """Сценарий: Легкая простуда -> ОРВИ"""
    engine.declare(Symptom(name="temperature", type="субфебрильная", q=0.8))
    engine.declare(Symptom(name="runny_nose", type="сильный", q=0.9))
    engine.declare(Symptom(name="sneezing", type="частое", q=0.7))
    engine.declare(Symptom(name="sore_throat", type="умеренная", q=0.6))

    engine.run()

    diagnoses = [d["disease"] for d in engine.diagnoses]
    assert "ОРВИ" in diagnoses

    orvi_diag = next(d for d in engine.diagnoses if d["disease"] == "ОРВИ")
    expected_p = 0.85 * (0.8 + 0.9 + 0.7 + 0.6) / 4
    assert pytest.approx(orvi_diag["cf"], 0.001) == expected_p


def test_rule_002_flu(engine: ExpertSystemEngine):
    """Сценарий: Тяжелая вирусная инфекция -> Грипп"""
    engine.declare(Symptom(name="temperature", type="очень высокая", q=0.9))
    engine.declare(PatientData(onset="внезапное", q_onset=0.9))
    engine.declare(Symptom(name="body_ache", type="сильная", q=0.8))
    engine.declare(Symptom(name="headache", type="выраженная", q=0.8))
    engine.declare(Symptom(name="cough", type="сухой", q=1.0))

    engine.run()

    diagnoses = [d["disease"] for d in engine.diagnoses]
    assert "Грипп" in diagnoses


def test_rule_003_angina(engine: ExpertSystemEngine):
    """Сценарий: Острый тонзиллит -> Ангина"""
    engine.declare(Symptom(name="temperature", type="высокая", q=0.8))
    engine.declare(Symptom(name="sore_throat", type="острая", q=1.0))
    engine.declare(Symptom(name="cough", type="отсутствует", q=1.0))
    engine.declare(Symptom(name="tonsil_plaque", type="присутствует", q=0.9))

    engine.run()

    diagnoses = [d["disease"] for d in engine.diagnoses]
    assert "Ангина" in diagnoses


def test_rule_004_bronchitis(engine: ExpertSystemEngine):
    """Сценарий: Воспаление бронхов -> Острый бронхит"""
    engine.declare(Symptom(name="temperature", type="высокая", q=0.7))
    engine.declare(PatientData(disease_duration=7))
    engine.declare(Symptom(name="cough", type="влажный", q=0.8))
    engine.declare(Symptom(name="chest_pain", type="присутствует", q=0.6))

    engine.run()

    diagnoses = [d["disease"] for d in engine.diagnoses]
    assert "Острый бронхит" in diagnoses


def test_rule_008_hyperthermia(engine: ExpertSystemEngine):
    """Сценарий: Гипертермия -> Критическое состояние"""
    engine.declare(Symptom(name="temperature", type="критическая", q=1.0))
    engine.declare(PatientData(meds_reaction="отсутствует", q_meds=1.0))

    engine.run()

    diagnoses = [d["disease"] for d in engine.diagnoses]
    assert "КРИТИЧЕСКОЕ СОСТОЯНИЕ (Гипертермия)" in diagnoses

    crit_diag = next(
        d
        for d in engine.diagnoses
        if d["disease"] == "КРИТИЧЕСКОЕ СОСТОЯНИЕ (Гипертермия)"
    )
    assert crit_diag["cf"] == 1.0
