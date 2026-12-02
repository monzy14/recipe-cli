"""Класс CookingPipeline из Задания 4 ЛР №8."""

from typing import Callable, Iterator

Operation = Callable[[list[str]], list[str]]


class CookingPipeline:
    """Последовательно применяет набор операций к списку ингредиентов."""

    def __init__(self, operations: list[Operation]) -> None:
        self._operations = list(operations)

    def process(self, ingredients: list[str]) -> list[str]:
        """Выполняет все операции конвейера над списком ингредиентов."""
        current = ingredients
        for op in self._operations:
            current = op(current)
            print(f"[{op.__name__}] -> {', '.join(current)}")
        return current

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self) -> Iterator[Operation]:
        return iter(self._operations)
