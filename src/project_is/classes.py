from typing import Any


class Fact:
    """
    Универсальный класс для представления факта в системе.
    Факт - это любая единица данных: симптом, гипотеза или решение.

    Атрибуты:
        name (str): Название факта
        value (Any): Значение факта
        cf (float): Фактор уверенности от 0.0 до 1.0
    """
    def __init__(self, name: str, value: Any, cf: float = 1.0):
        self.name = name
        self.value = value
        self.cf = cf

    def __repr__(self) -> str:
        return f"Fact(name='{self.name}', value='{self.value}', cf={self.cf:.2f})"


class Rule:
    """Класс для представления правила в Базе Знаний."""
    def __init__(self, name: str, conditions: list[dict], conclusion: Fact):
        self.name = name
        self.conditions = conditions
        self.conclusion = conclusion

    def __repr__(self) -> str:
        return f"Rule('{self.name}')"
