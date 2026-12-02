"""Фабрики-замыкания из Задания 1 ЛР №8."""

from typing import Callable

Operation = Callable[[list[str]], list[str]]


def create_slicer(thickness: float) -> Operation:
    """Возвращает операцию нарезки ингредиентов заданной толщины."""
    def operation(ingredients: list[str]) -> list[str]:
        return [f"{ing}_sliced_{thickness}mm" for ing in ingredients]
    operation.__name__ = f"Резка {thickness}мм"
    return operation


def create_marinator(sauce: str) -> Operation:
    """Возвращает операцию маринования ингредиентов в указанном соусе."""
    def operation(ingredients: list[str]) -> list[str]:
        return [f"{ing}_in_{sauce}" for ing in ingredients]
    operation.__name__ = f"Маринад {sauce}"
    return operation


def create_heater(temperature: int) -> Operation:
    """Возвращает операцию нагрева ингредиентов до указанной температуры."""
    def operation(ingredients: list[str]) -> list[str]:
        return [f"{ing}_heated_{temperature}°C" for ing in ingredients]
    operation.__name__ = f"Нагрев {temperature}C"
    return operation


def create_pipeline(operations: list[Operation]) -> Operation:
    """Объединяет список операций в единую функцию-конвейер."""
    def process(ingredients: list[str]) -> list[str]:
        for op in operations:
            ingredients = op(ingredients)
        return ingredients
    return process
