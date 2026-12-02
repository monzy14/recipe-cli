"""CLI-утилита для обработки списков ингредиентов (ЛР №10, вариант Closure_3)."""

import argparse
import sys
from datetime import datetime
from pathlib import Path
from typing import Callable

ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from recipecli import CookingPipeline, Recipe, __version__  # noqa: E402
from recipecli.decorators import log_calls  # noqa: E402
from recipecli.factories import create_heater, create_marinator, create_slicer  # noqa: E402

LOG_PATH = Path("data") / "app.log"
Operation = Callable[[list[str]], list[str]]


def write_log(level: str, message: str) -> None:
    """Записывает событие в data/app.log в режиме дозаписи."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(f"[{ts}] [{level}] {message}\n")


def load_data(filepath: Path) -> tuple[list[str], int]:
    """Читает список ингредиентов из текстового файла."""
    if not filepath.exists():
        msg = f"Ошибка: файл '{filepath}' не найден."
        print(msg, file=sys.stderr)
        write_log("ERROR", msg)
        return [], 1

    if filepath.is_dir():
        msg = f"Ошибка: путь '{filepath}' указывает на директорию, а не на файл."
        print(msg, file=sys.stderr)
        write_log("ERROR", msg)
        return [], 1

    try:
        raw = filepath.read_text(encoding="utf-8")
    except PermissionError:
        msg = f"Ошибка: нет прав на чтение файла '{filepath}'."
        print(msg, file=sys.stderr)
        write_log("ERROR", msg)
        return [], 1
    except UnicodeDecodeError:
        msg = f"Ошибка: неверный формат/кодировка файла '{filepath}' (ожидается UTF-8)."
        print(msg, file=sys.stderr)
        write_log("ERROR", msg)
        return [], 3

    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    if not lines:
        warn = f"Предупреждение: файл '{filepath}' пуст."
        print(warn)
        write_log("WARNING", warn)
        return [], 0

    write_log("INFO", f"Загружен файл: {filepath} ({len(lines)} элементов)")
    return lines, 0


def save_data(filepath: Path, lines: list[str]) -> int:
    """Сохраняет результат построчно в выходной файл."""
    try:
        filepath.parent.mkdir(parents=True, exist_ok=True)
        content = "\n".join(lines) + ("\n" if lines else "")
        filepath.write_text(content, encoding="utf-8")
    except PermissionError:
        msg = f"Ошибка: нет прав на запись в '{filepath}'."
        print(msg, file=sys.stderr)
        write_log("ERROR", msg)
        return 2
    except OSError as exc:
        msg = f"Ошибка записи файла '{filepath}': {exc}"
        print(msg, file=sys.stderr)
        write_log("ERROR", msg)
        return 2

    write_log("INFO", f"Результат сохранён в: {filepath} ({len(lines)} строк)")
    return 0


def build_operations(args: argparse.Namespace) -> list[Operation]:
    """Собирает список фабрик на основе аргументов CLI."""
    ops: list[Operation] = []
    if args.thickness is not None:
        ops.append(create_slicer(args.thickness))
    if args.sauce is not None:
        ops.append(create_marinator(args.sauce))
    if args.temperature is not None:
        ops.append(create_heater(args.temperature))

    if args.verbose:
        wrapped: list[Operation] = []
        for op in ops:
            name = op.__name__
            logged = log_calls(op)
            logged.__name__ = name
            wrapped.append(logged)
        return wrapped
    return ops


def mode_process(data: list[str], args: argparse.Namespace) -> list[str]:
    """Режим конвейерной обработки через CookingPipeline."""
    ops = build_operations(args)
    if not ops:
        print("Предупреждение: фильтры не заданы — возвращаю исходные данные.")
        write_log("WARNING", "Фильтры не заданы, данные оставлены без изменений")
        return data

    pipeline = CookingPipeline(ops)
    result = pipeline.process(data)
    write_log("INFO", f"Выполнен конвейер ({len(pipeline)} шагов), итог: {len(result)} элементов")
    return result


def mode_analyze(data: list[str], args: argparse.Namespace) -> list[str]:
    """Режим анализа рецепта через класс Recipe."""
    ops = build_operations(args)
    recipe = Recipe(data)
    for op in ops:
        recipe(op)
        write_log("INFO", f"Применена операция '{op.__name__}', элементов: {len(recipe)}")

    summary = [
        str(recipe),
        f"Количество ингредиентов: {len(recipe)}",
        f"История операций: {', '.join(recipe.history()) or 'нет'}",
    ]
    for line in summary:
        print(line)
    return summary


def mode_stats(data: list[str]) -> list[str]:
    """Режим вывода сводной статистики по входным ингредиентам."""
    recipe = Recipe(data)
    unique_count = len(set(data))
    avg_len = round(sum(len(x) for x in data) / len(data), 2) if data else 0.0
    longest = max(data, key=len) if data else "-"

    stats_lines = [
        f"Всего ингредиентов: {len(recipe)}",
        f"Уникальных ингредиентов: {unique_count}",
        f"Средняя длина названия: {avg_len}",
        f"Самый длинный ингредиент: {longest}",
    ]
    for line in stats_lines:
        print(line)
    write_log("INFO", f"Рассчитана статистика: всего={len(recipe)}, уникальных={unique_count}")
    return stats_lines


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="CLI-утилита для обработки ингредиентов и рецептов (Closure_3)."
    )
    parser.add_argument("-i", "--input", required=True, type=Path, help="Входной .txt файл.")
    parser.add_argument("-o", "--output", default=Path("data/output.txt"), type=Path, help="Выходной файл.")
    parser.add_argument("-m", "--mode", default="process", choices=["process", "analyze", "stats"], help="Режим работы.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробное логирование операций.")
    parser.add_argument("--thickness", type=float, default=None, help="Толщина нарезки (мм).")
    parser.add_argument("--sauce", type=str, default=None, help="Соус для маринования.")
    parser.add_argument("--temperature", type=int, default=None, help="Температура нагрева (°C).")
    return parser.parse_args()


def main() -> int:
    """Главная функция приложения."""
    args = parse_args()
    write_log("INFO", f"Запуск recipe-cli v{__version__}")
    write_log("INFO", f"Аргументы: mode={args.mode}, input={args.input}, output={args.output}")

    data, code = load_data(args.input)
    if code != 0:
        return code

    if args.mode == "process":
        output_lines = mode_process(data, args)
    elif args.mode == "analyze":
        output_lines = mode_analyze(data, args)
    else:
        output_lines = mode_stats(data)

    save_code = save_data(args.output, output_lines)
    if save_code != 0:
        return save_code

    write_log("INFO", "Работа успешно завершена (код 0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
