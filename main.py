import argparse
import logging
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from recipecli import Recipe, CookingPipeline
from recipecli.factories import create_slicer, create_marinator, create_heater


def parse_args():
    parser = argparse.ArgumentParser(description="Утилита обработки рецептов")
    parser.add_argument("-i", "--input", required=True, help="Входной .txt файл")
    parser.add_argument("-o", "--output", default="data/output.txt", help="Выходной файл")
    parser.add_argument(
        "-m", "--mode", default="process", choices=["process", "analyze", "stats"], help="Режим работы"
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    parser.add_argument("--thickness", type=float, default=2.0, help="Толщина нарезки в мм")
    parser.add_argument("--sauce", default="маринад", help="Соус для маринования")
    parser.add_argument("--temperature", type=int, default=180, help="Температура нагрева")
    return parser.parse_args()


def build_pipeline(thickness, sauce, temperature, verbose):
    ops = []
    if thickness is not None:
        ops.append(create_slicer(thickness))
    if sauce is not None:
        ops.append(create_marinator(sauce))
    if temperature is not None:
        ops.append(create_heater(temperature))
    return CookingPipeline(ops)


def get_statistics(data):
    return f"Всего: {len(data)}, Уникальных: {len(set(data))}"


def main():
    args = parse_args()

    os.makedirs("data", exist_ok=True)
    logging.basicConfig(
        filename="data/app.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        encoding="utf-8",
    )

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            items = [line.strip() for line in f if line.strip()]

        if not items:
            raise ValueError("Входной файл пуст")

        if args.mode == "process":
            pipeline = build_pipeline(args.thickness, args.sauce, args.temperature, args.verbose)
            result_lines = pipeline.process(items)

        elif args.mode == "analyze":
            recipe = Recipe(items)
            ops = []
            if args.thickness is not None:
                ops.append(create_slicer(args.thickness))
            if args.sauce is not None:
                ops.append(create_marinator(args.sauce))
            if args.temperature is not None:
                ops.append(create_heater(args.temperature))
            for op in ops:
                recipe(op)
            result_lines = [
                str(recipe),
                f"Количество ингредиентов: {len(recipe)}",
                f"История операций: {', '.join(recipe.history())}",
            ]

        else:
            result_lines = [get_statistics(items)]

        output_text = "\n".join(result_lines) + "\n"
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output_text)

        print(output_text.strip())
        logging.info("Успешный запуск в режиме %s", args.mode)
        return 0

    except ValueError as err:
        print(f"Ошибка данных: {err}")
        logging.error("Ошибка данных: %s", err)
        return 1
    except OSError as err:
        print(f"Ошибка файла: {err}")
        logging.error("Ошибка файла: %s", err)
        return 2
    except Exception as err:
        print(f"Непредвиденная ошибка: {err}")
        logging.error("Непредвиденная ошибка: %s", err)
        return 3


if __name__ == "__main__":
    sys.exit(main())
