# shopping-cli

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)
![Лицензия MIT](https://img.shields.io/badge/License-MIT-green)

Консольная программа для работы с корзиной товаров

Она читает список из JSON, выбирает товары по категории, применяет скидку и налог и показывает сводку по ценам

## Вариант и предметная область

- Вариант Л.Р. № 8: `Closure_6` (вариант 6)
- Предметная область: товары и корзина
- Данные: список словарей в Python

## Почему JSON

JSON подходит для списка товаров, потому что у каждой записи несколько именованных полей

## Структура проекта

```text
shopping-cli/
├── .gitignore
├── LICENSE
├── README.md
├── REPORT.md
├── REPORT_COVERAGE.md
├── setup.cfg
├── requirements.txt
├── main.py                   # Запуск из терминала
├── data/
│   └── input.json            # Пример списка товаров
├── examples/
│   └── demo_usage.sh
├── shoppingcli -> src/shoppingcli
├── src/
│   └── shoppingcli/
│       ├── __init__.py
│       ├── logger.py
│       ├── models.py
│       ├── storage.py
│       ├── factories/        # Категория, скидка и налог
│       ├── decorators/       # Журнал вызовов, счётчик и повтор
│       ├── analyzers/        # Корзина и сводка по ценам
│       └── pipeline/         # Выполнение действий по порядку
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_analyzers.py
    ├── test_cli.py
    ├── test_decorators.py
    ├── test_edge_cases.py
    ├── test_factories.py
    └── test_pipeline.py
```

В подпакетах находятся четыре части ЛР8: замыкания, декораторы, корзина и конвейер

Ссылка `shoppingcli` позволяет импортировать пакет из корня проекта на macOS и Linux

`data/output.json` и `data/app.log` создаются при запуске и исключены из Git

## Установка и требования

Для запуска на macOS или Linux нужен Python 3.10 или новее

Для запуска нужен только Python

Для тестов установи pytest и coverage

```bash
git clone -b lab12 https://github.com/jwochild2/shopping-cli.git
cd shopping-cli
python3 --version
```

## Примеры запуска

Посмотреть справку

```bash
python3 main.py --help
```

Пересчитать цену и сохранить результат (`process`)

```bash
python3 main.py -i data/input.json -o data/output.json -m process --category electronics --percent 15 --rate 0.2 -v
```

В `data/output.json` останется ноутбук

После скидки цена станет 42 500, после налога — 51 000

Флаг `-v` покажет промежуточные шаги

Запуск без фильтров и пересчёта предупредит об этом и сохранит исходный список

Посмотреть корзину и историю действий (`analyze`)

```bash
python3 main.py -i data/input.json -m analyze --category books --percent 10
```

Терминал покажет одну книгу и два действия: выбор категории и скидку

Посмотреть сводку по исходным товарам (`stats`)

```bash
python3 main.py -i data/input.json -m stats
```

Сводка покажет 3 товара на общую сумму 51 300, минимальную и максимальную цены и список категорий

Для пустого списка вместо минимальной и максимальной цен выводится прочерк

Запустить демонстрацию всех режимов и двух ошибок

```bash
bash examples/demo_usage.sh
```

## Формат входного файла

Файл UTF-8 содержит массив объектов

У каждого товара обязательны непустые строки `name` и `category`, а также конечное неотрицательное число `price`

Пустой файл обрабатывается как пустой список с предупреждением

```json
[
  {"name": "Ноутбук", "price": 50000, "category": "electronics"},
  {"name": "Книга", "price": 500, "category": "books"}
]
```

## Аргументы CLI

| Аргумент | Тип | По умолчанию | Значение |
| --- | --- | --- | --- |
| `-i`, `--input` | путь | обязательный | Входной файл JSON |
| `-o`, `--output` | путь | `data/output.json` | Файл результата режима `process` |
| `-m`, `--mode` | выбор | `process` | Один из режимов `process`, `analyze`, `stats` |
| `-v`, `--verbose` | флаг | выключен | Подробный вывод, включая промежуточные списки |
| `--category` | строка | не задан | Точное имя категории с учётом регистра |
| `--percent` | число | не задан | Скидка от 0 до 100 процентов |
| `--rate` | число | не задан | Неотрицательная ставка налога долей, например `0.2` для 20% |
| `-h`, `--help` | флаг | выключен | Показать справку |

В `process` и `analyze` операции идут в порядке «категория → скидка → налог»

Без операций программа предупреждает и оставляет товары как есть

Режим `stats` работает с исходными товарами

| Код | Что означает |
| --- | --- |
| `0` | Команда выполнена |
| `1` | Входной файл отсутствует или его нельзя прочитать |
| `2` | Ошибка записи или неверные аргументы командной строки |
| `3` | Ошибка формата или числовых данных |

## Тестирование

Запусти эти команды из папки проекта

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
pytest tests/ -v
```

У меня прошли все 38 проверок

Чтобы отдельно проверить скидку, налог и фильтр, запусти `pytest tests/test_factories.py -v`

## Покрытие кода

Запусти тесты с подсчётом покрытия

```bash
coverage run -m pytest tests/ -v
coverage report
coverage html
```

Тесты выполнили 295 из 312 строк программы, получилось **95% покрытия**

Какие строки пропущены, смотри в [отчёте ЛР12](REPORT_COVERAGE.md) или в браузере в файле `htmlcov/index.html`

## Автор и репозиторий

- Автор: Лобанов Егор Дмитриевич
- Группа: ИТ-1
- Вариант Л.Р. № 8: `Closure_6`
- GitHub: [jwochild2/shopping-cli](https://github.com/jwochild2/shopping-cli)

## Логирование

Обычно в терминале видны INFO, WARNING и ERROR

С флагом `--verbose` видны и сообщения DEBUG с подробностями работы

Файл `data/app.log` хранит сообщения всех четырёх уровней и пополняется при каждом запуске

```bash
python3 main.py -i data/input.json -m process --category electronics --percent 15 --rate 0.2
python3 main.py -i data/input.json -m process --category electronics --percent 15 --rate 0.2 --verbose
tail -n 25 data/app.log
```

## Отладка

Открой учебный скрипт в отладчике

Введи `b 34`, затем `c`, чтобы остановиться на расчёте скидки

```bash
python3 -m pdb examples/debug_lab11/buggy_cart.py
python3 examples/debug_lab11/test_fixed_cart.py -v
```

Все семь ошибок и команды для отладчика есть в [отчёте об отладке](REPORT_DEBUGGING.md)

## Профилирование

Первая команда запускает cProfile

Вторая показывает пять функций, на которые уходит больше всего времени, и сравнивает три режима через timeit

```bash
python3 -m cProfile -s cumulative main.py -i data/input.json -m process --percent 15
python3 -m examples.profile_lab11
```

Замеры и способ ускорить работу описаны в [отчёте о профилировании](REPORT_PROFILING.md)
