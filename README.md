# recipe-cli

Консольная утилита на Python для пошаговой обработки списков ингредиентов и анализа рецептов.

## Вариант и формат данных
- Вариант ЛР №8: Closure_3 (предметная область: ингредиенты / рецепты).
- Формат входных данных: текстовый файл .txt (по одному ингредиенту на строку), так как данные представляют собой плоский список строк.
- Репозиторий GitHub: https://github.com/USERNAME/recipe-cli

## Структура проекта
- main.py — точка входа CLI
- src/recipecli/ — пакет с модулями factories, decorators, analyzers, pipeline
- data/input.txt — входные данные
- tests/ — модульные тесты
- examples/demo_usage.sh — примеры команд

## Установка
Требуется Python 3.10 или выше. Внешние библиотеки не нужны.

## Примеры запуска
```bash
python main.py --help
python main.py -i data/input.txt --thickness 2.0 --sauce кетчуп --temperature 80
python main.py -i data/input.txt -m analyze --thickness 3.5 --temperature 120 -v
python main.py -i data/input.txt -m stats
```

## Пример входного файла (data/input.txt)
```text
мясо
лук
картофель
морковь
соль
```

## Аргументы CLI
- -i, --input — путь к входному .txt файлу (обязательный)
- -o, --output — путь к выходному файлу (по умолчанию data/output.txt)
- -m, --mode — режим работы: process, analyze или stats (по умолчанию process)
- -v, --verbose — подробный вывод шагов через декоратор log_calls
- --thickness — толщина нарезки в мм (float)
- --sauce — соус для маринования (str)
- --temperature — температура нагрева в °C (int)

## Запуск тестов
```bash
python -m unittest discover tests -v
```

## Автор
Головнин Максим, группа ИТ-1
