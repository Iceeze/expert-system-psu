from experta import KnowledgeEngine, DefFacts, Fact, Rule


class ExpertSystemEngine(KnowledgeEngine):

    @DefFacts()
    def _initial_action(self):
        """Инициализация стартовых фактов (будет заполняться на Этапе 2)"""
        yield Fact(action="diagnose")

    # --- СКЕЛЕТЫ ПРАВИЛ ---

    # Правило 1: Диагностика ОРВИ
    @Rule()
    def rule_001_orvi(self):
        pass

    # Правило 2: Диагностика гриппа
    @Rule()
    def rule_002_flu(self):
        pass

    # Правило 3: Диагностика ангины
    @Rule()
    def rule_003_angina(self):
        pass

    # Правило 4: Подозрение на бронхит
    @Rule()
    def rule_004_bronchitis(self):
        pass

    # Правило 8: Критическое состояние (Гипертермия)
    # Зададим высокий приоритет (salience), так как это экстренная ситуация
    @Rule(salience=100)
    def rule_008_hyperthermia(self):
        pass
