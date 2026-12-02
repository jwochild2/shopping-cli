# shopping-cli

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)
![Лицензия MIT](https://img.shields.io/badge/License-MIT-green)

Консольная программа читает товары из JSON, фильтрует их по категории и применяет скидку и налог. Она также умеет показать историю операций с корзиной или вывести статистику по исходным товарам.

## 2. Вариант ЛР8 и предметная область

ЛР10, вариант 6 — `Closure_6` из ЛР8. Предметная область — товары и корзина. В Python входные данные представлены списком словарей.

## 3. Почему JSON

JSON подходит для списка товаров, потому что у каждой записи несколько именованных полей.

## 4. Структура проекта

```text
shopping-cli/
├── .gitignore
├── LICENSE
├── README.md
├── REPORT.md
├── requirements.txt
├── main.py
├── data/
│   └── input.json
├── examples/
│   └── demo_usage.sh
├── shoppingcli -> src/shoppingcli
├── src/
│   └── shoppingcli/
│       ├── __init__.py
│       ├── models.py
│       ├── storage.py
│       ├── factories/
│       ├── decorators/
│       ├── analyzers/
│       └── pipeline/
└── tests/
    ├── __init__.py
    ├── test_analyzers.py
    ├── test_cli.py
    ├── test_decorators.py
    ├── test_factories.py
    └── test_pipeline.py
```

В подпакетах находятся четыре части ЛР8: замыкания, декораторы, корзина и конвейер. Ссылка `shoppingcli` позволяет импортировать пакет из корня проекта на macOS и Linux. `data/output.json` и `data/app.log` создаются при запуске и исключены из Git.

## 5. Установка и версия Python

Нужен Python 3.10 или новее. Откройте папку `shopping-cli` в терминале и выполните:

```bash
python3 --version
python3 main.py --help
```

В проекте используется только стандартная библиотека. Устанавливать пакеты из `requirements.txt` не требуется.

## 6. Примеры запуска

```bash
python3 main.py --help
python3 main.py -i data/input.json
python3 main.py -i data/input.json -o data/output.json -m process --category electronics --percent 15 --rate 0.2 -v
python3 main.py -i data/input.json -m analyze --category books --percent 10
python3 main.py -i data/input.json -m stats
```

- `process` сохраняет результат в JSON. Для ноутбука из примера скидка 15% уменьшает цену до 42 500, а налог 20% увеличивает её до 51 000.
- `analyze` выводит количество и первые названия товаров в корзине, а также историю операций.
- `stats` показывает количество товаров, минимальную и максимальную цену, общую стоимость и категории. Для пустого списка минимум и максимум отображаются прочерком.
- `-v` выводит подробности в терминал. Журнал `data/app.log` пополняется при каждом запуске.

Демонстрация всех режимов и двух ошибок запускается одной командой:

```bash
bash examples/demo_usage.sh
```

## 7. Формат входного файла

Файл UTF-8 содержит массив объектов. У каждого товара обязательны непустые строки `name` и `category`, а также конечное неотрицательное число `price`. Пустой файл обрабатывается как пустой список с предупреждением.

```json
[
  {"name": "Ноутбук", "price": 50000, "category": "electronics"},
  {"name": "Книга", "price": 500, "category": "books"}
]
```

## 8. Аргументы CLI

| Аргумент | Тип | По умолчанию | Значение |
| --- | --- | --- | --- |
| `-i`, `--input` | путь | обязательный | Входной файл JSON. |
| `-o`, `--output` | путь | `data/output.json` | Файл результата режима `process`. |
| `-m`, `--mode` | выбор | `process` | Один из режимов `process`, `analyze`, `stats`. |
| `-v`, `--verbose` | флаг | выключен | Подробный вывод, включая промежуточные списки. |
| `--category` | строка | не задан | Точное имя категории с учётом регистра. |
| `--percent` | число | не задан | Скидка от 0 до 100 процентов. |
| `--rate` | число | не задан | Неотрицательная ставка налога долей, например `0.2` для 20%. |
| `-h`, `--help` | флаг | выключен | Показать справку. |

В `process` и `analyze` операции идут в порядке «категория → скидка → налог». Без операций программа предупреждает и оставляет товары как есть. Режим `stats` работает с исходными товарами.

| Код | Что означает |
| --- | --- |
| `0` | Команда выполнена. |
| `1` | Входной файл отсутствует или его нельзя прочитать. |
| `2` | Ошибка записи или неверные аргументы командной строки. |
| `3` | Ошибка формата или числовых данных. |

## 9. Запуск тестов

```bash
python3 -m unittest discover tests -v
```

Фактические результаты проверок и пример журнала находятся в [REPORT.md](REPORT.md).

## 10. Автор, группа и публикация

- **Автор:** [ФИО]
- **Группа:** [номер группы]
- **URL репозитория:** [вставить публичный URL GitHub]

Перед сдачей заполните поля выше, поля автора и группы в `REPORT.md` и имя правообладателя в `LICENSE`. Создайте на GitHub пустой публичный репозиторий `shopping-cli`. При создании оставьте поля добавления README, .gitignore и лицензии выключенными, поскольку эти файлы уже есть в проекте. Скопируйте HTTPS-адрес своего репозитория и подставьте его в команды ниже.

```bash
git config --local user.name "Ваше имя"
git config --local user.email "Ваш адрес GitHub или noreply-адрес"
git add README.md REPORT.md LICENSE
git commit -m "docs: заполнить сведения об авторе и репозитории"
git remote add origin https://github.com/ВАШ-ЛОГИН/shopping-cli.git
git push -u origin main
git push origin feature/core feature/cli
```

Откройте ссылку в приватном окне браузера и убедитесь, что README виден без входа в GitHub. Для проверки опубликованной версии:

```bash
git clone https://github.com/ВАШ-ЛОГИН/shopping-cli.git shopping-cli-check
cd shopping-cli-check
python3 -m unittest discover tests -v
bash examples/demo_usage.sh
```

Преподавателю можно отправить публичную ссылку после проверки.
