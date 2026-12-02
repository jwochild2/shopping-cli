# Отчёт по лабораторной работе № 10

- **Автор:** Лобанов Егор Дмитриевич
- **Группа:** ИТ-1
- **Вариант Л.Р. № 8:** `Closure_6`
- **Предметная область:** товары и корзина
- **Дата проверок:** 2 декабря 2026
- **Среда:** macOS 27.0, Python 3.14.7
- **Публичный репозиторий:** [jwochild2/shopping-cli](https://github.com/jwochild2/shopping-cli)

JSON выбран потому, что у каждого товара несколько именованных полей: `name`, `price` и `category`.

## Аргументы командной строки

| Аргумент | Значение |
| --- | --- |
| `-i`, `--input` | Обязательный путь к входному JSON. |
| `-o`, `--output` | Путь для результата `process`, по умолчанию `data/output.json`. |
| `-m`, `--mode` | `process` (по умолчанию), `analyze` или `stats`. |
| `-v`, `--verbose` | Подробный вывод в терминал. |
| `--category` | Точное имя категории, аргумент необязателен. |
| `--percent` | Скидка от 0 до 100, аргумент необязателен. |
| `--rate` | Доля налога от 0, аргумент необязателен. |
| `-h`, `--help` | Печать справки. |

## Запуск из корня проекта и чистого клона

Проверки выполнены из корня проекта и из отдельного клона, созданного локально командой `git clone --no-local`. В обеих папках прошли прямой импорт пакета из корня, справка, все команды запуска из README, 15 тестов и сценарий `examples/demo_usage.sh`. Настройки импорта и установка зависимостей не потребовались. `git status --porcelain` остался пустым после запуска.

Совпали результаты и текстовый вывод четырёх частей ЛР8. Для `retry` использовалась предсказуемая ошибка на первой попытке и успех на второй.

### process

Команда `python3 main.py -i data/input.json -m process --category electronics --percent 15 --rate 0.2 -v` сохранила:

```json
[
  {
    "name": "Ноутбук",
    "price": 51000.0,
    "category": "electronics"
  }
]
```

В подробном выводе видны три шага и цены 50 000 → 42 500 → 51 000. Повторный запуск с теми же аргументами без `-v` скрыл промежуточные данные. Запуск без преобразований выдал предупреждение и сохранил список с исходными значениями.

### analyze

Команда `python3 main.py -i data/input.json -m analyze --category books --percent 10`:

```text
ShoppingCart(1 товаров: Книга)
История: filter_items → apply
```

### stats

Команда `python3 main.py -i data/input.json -m stats`:

```text
Количество товаров: 3
Минимальная цена: 500
Максимальная цена: 50000
Общая стоимость: 51300.0
Категории: ['books', 'electronics', 'food']
```

## Проверки файлов и кодов выхода

Таблица содержит фрагменты фактических сообщений. Временные пути сокращены до имён файлов. Запрещённые чтение и запись проверены с реальными правами доступа в macOS.

| Сценарий | Код | Фрагмент вывода |
| --- | ---: | --- |
| Нет входного файла | `1` | `не найден` |
| Входной путь — папка | `1` | `путь «data» не является обычным файлом` |
| Нет прав на чтение | `1` | `[Errno 13] Permission denied` |
| Пустой файл и создание каталогов | `0` | `Используется пустой список.` |
| Битый JSON | `3` | `Expecting property name enclosed in double quotes` |
| Неверный тип поля | `3` | `товар №1, поле price должно быть числом от нуля` |
| Неверная кодировка | `3` | `invalid start byte` |
| Нет прав на запись | `2` | `[Errno 13] Permission denied` |
| Результат указывает на папку | `2` | `[Errno 21] Is a directory` |
| Неверный режим | `2` | `invalid choice: 'wrong'` |

При проверке пустого файла программа создала вложенные выходные каталоги и записала `[]`. Во всех проверенных ошибках вывод завершился без трассировки стека.

## Вывод тестов

```text
$ python3 -m unittest discover tests -v
test_cart_applies_operations_and_keeps_history (test_analyzers.CartTests.test_cart_applies_operations_and_keeps_history) ... ok
test_cart_shows_first_three_names (test_analyzers.CartTests.test_cart_shows_first_three_names) ... ok
test_analyze_and_stats (test_cli.CliTests.test_analyze_and_stats) ... ok
test_empty_file_and_blocked_output (test_cli.CliTests.test_empty_file_and_blocked_output) ... ok
test_input_errors (test_cli.CliTests.test_input_errors) ... ok
test_invalid_arguments (test_cli.CliTests.test_invalid_arguments) ... ok
test_process_writes_utf8_and_logs_steps (test_cli.CliTests.test_process_writes_utf8_and_logs_steps) ... ok
test_count_includes_failed_calls (test_decorators.DecoratorTests.test_count_includes_failed_calls) ... ok
test_log_keeps_result_and_name (test_decorators.DecoratorTests.test_log_keeps_result_and_name) ... ok
test_retry_succeeds_or_raises_last_error (test_decorators.DecoratorTests.test_retry_succeeds_or_raises_last_error) ... ok
test_discounts_keep_original_prices (test_factories.FactoryTests.test_discounts_keep_original_prices) ... ok
test_filter_and_empty_input (test_factories.FactoryTests.test_filter_and_empty_input) ... ok
test_pipeline_discounts_then_applies_tax (test_factories.FactoryTests.test_pipeline_discounts_then_applies_tax) ... ok
test_iterates_over_operations_in_order (test_pipeline.PipelineTests.test_iterates_over_operations_in_order) ... ok
test_process_keeps_step_output (test_pipeline.PipelineTests.test_process_keeps_step_output) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.013s

OK
```

## Журнал одного запуска

Это девять строк из `data/app.log` в чистом клоне. Повторный запуск сохранил предыдущие записи и добавил новые в конец файла.

```text
[2026-12-02 17:55:17] [INFO] Запуск shopping-cli 1.0.0
[2026-12-02 17:55:17] [INFO] Аргументы: {'input': PosixPath('data/input.json'), 'output': PosixPath('data/output.json'), 'mode': 'process', 'verbose': True, 'percent': 15.0, 'category': 'electronics', 'rate': 0.2}
[2026-12-02 17:55:17] [INFO] Режим: process
[2026-12-02 17:55:17] [INFO] Загружено товаров: 3 из data/input.json
[2026-12-02 17:55:17] [INFO] Шаг 1 (filter_items), товаров после шага: 1
[2026-12-02 17:55:17] [INFO] Шаг 2 (apply), товаров после шага: 1
[2026-12-02 17:55:17] [INFO] Шаг 3 (add_tax), товаров после шага: 1
[2026-12-02 17:55:17] [INFO] Сохранено товаров: 1. Файл: data/output.json
[2026-12-02 17:55:17] [INFO] Завершение с кодом 0
```

## История Git

Снимок истории после слияния `feature/core` и `feature/cli`, до коммита с этим отчётом. В полном графе дополнительный коммит отчёта находится над снимком.

```text
$ git log --graph --oneline --all --no-decorate
* 570175b docs: описать запуск, демонстрацию и публикацию проекта
*   d298f02 merge: влить CLI и обработку файлов
|\  
| * 4790180 test: покрыть режимы CLI, журнал и ошибки файлов
| * 304d3d3 feat: добавить три режима CLI и журнал выполнения
| * 395c9da feat: добавить чтение и проверку JSON через pathlib
|/  
*   38377b2 merge: влить модульную реализацию ЛР8
|\  
| * 0829308 test: проверить поведение четырёх подпакетов ЛР8
| * 4cffc6d refactor: перенести корзину и конвейер, оформить публичные импорты
| * a863fdf refactor: перенести замыкания и декораторы из ЛР8
|/  
* 4210b20 chore: создать каркас проекта и добавить исходные товары
```

Обе ветки сохранены и слиты в `main` через `git merge --no-ff`. В истории сборки использован локальный служебный автор Git. Для следующего коммита имя и адрес задаются по инструкции в README.

Для публикации используется `git push` в указанный репозиторий. Инструкция находится в разделе 10 README.

## Проверка после упрощения кода

После коммита `646a621` повторно проверены запуск из корня и отдельного чистого клона на Python 3.14.7. В обеих папках прошли все 15 тестов, запуск трёх режимов, сравнение вывода с `-v` и без него, демонстрация и проверки кодов выхода 0, 1, 2 и 3. Результаты и текстовый вывод четырёх частей ЛР8 отдельно сравнены с исходным кодом. Они совпали на проверенных примерах.
