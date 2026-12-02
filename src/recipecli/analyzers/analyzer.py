"""Класс Recipe из Задания 3 ЛР №8."""

from typing import Callable

Operation = Callable[[list[str]], list[str]]


class Recipe:
    """Хранит список ингредиентов и историю применённых операций."""

    def __init__(self, ingredients: list[str]) -> None:
        self._ingredients = list(ingredients)
        self._history: list[str] = []

    def __call__(self, operation: Operation) -> "Recipe":
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)
        return self

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        return f'Recipe: {", ".join(self._ingredients[:3])}'

    def history(self) -> list[str]:
        """Возвращает список названий выполненных операций."""
        return self._history
