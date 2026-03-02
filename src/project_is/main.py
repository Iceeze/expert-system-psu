from project_is.classes import Fact, Rule


class Engine:
    """Движок логического вывода."""
    def __init__(self):
        self.working_memory: list[Fact] = []
        self.knowledge_base: list[Rule] = []

    def add_fact(self, fact: Fact):
        """Добавляет исходный факт (симптом) в рабочую память."""
        print(f"[Engine] Добавлен исходный факт: {fact}")
        self.working_memory.append(fact)

    def load_rules(self):
        """Загружает правила в Базу Знаний."""
        print("[Engine] Загрузка правил в Базу Знаний...")
        # TODO: Реализовать на следующем этапе
        ...

    def run(self):
        print("\n[Engine] ===== ЗАПУСК ЦИКЛА ВЫВОДА =====")
        # TODO: Реализовать на следующем этапе
        print("[Engine] Цикл вывода завершен.")



if __name__ == "__main__":
    engine = Engine()
    
    engine.add_fact(Fact(name="temperature", value=39.2))
    engine.add_fact(Fact(name="body_ache", value="strong"))
    engine.add_fact(Fact(name="cough", value="dry"))

    engine.load_rules()

    engine.run()
