"""Консольная точка входа shopping-cli."""

import argparse
import logging
import math
import sys
from pathlib import Path

from shoppingcli import (
    CheckoutPipeline,
    ShoppingCart,
    __version__,
    create_category_filter,
    create_discount_applier,
    create_tax_calculator,
)
from shoppingcli.analyzers import summarize
from shoppingcli.models import Item, Operation
from shoppingcli.storage import DataFormatError, load_data, save_data

LOG_PATH = Path(__file__).resolve().parent / "data" / "app.log"


class LoggingParser(argparse.ArgumentParser):
    """Дополнить обычное сообщение argparse записью ошибки в журнал."""

    def __init__(self, logger: logging.Logger, *, description: str, epilog: str) -> None:
        """Сохранить журнал для ошибок аргументов."""
        super().__init__(description=description, epilog=epilog)
        self.logger = logger

    def error(self, message: str) -> None:
        """Записать ошибку и завершиться с кодом argparse 2."""
        self.logger.error("Неверные аргументы: %s", message)
        super().error(message)


def _percent(value: str) -> float:
    number = float(value)
    if not 0 <= number <= 100:
        raise argparse.ArgumentTypeError("скидка должна быть от 0 до 100")
    return number


def _rate(value: str) -> float:
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("налог должен быть конечным числом от 0")
    return number


def parse_args(logger: logging.Logger) -> argparse.Namespace:
    """Прочитать пути, режим и настройки операций."""
    parser = LoggingParser(
        logger,
        description="Обработка товаров из файла JSON.",
        epilog="Пример: python3 main.py -i data/input.json --percent 15 --category electronics --rate 0.2",
    )
    parser.add_argument("-i", "--input", type=Path, required=True, help="путь к входному JSON")
    parser.add_argument("-o", "--output", type=Path, default=Path("data/output.json"),
                        help="путь к результату process (по умолчанию data/output.json)")
    parser.add_argument("-m", "--mode", choices=("process", "analyze", "stats"),
                        default="process", help="сохранение, разбор корзины или статистика")
    parser.add_argument("-v", "--verbose", action="store_true", help="показать подробности выполнения")
    parser.add_argument("--percent", type=_percent, help="скидка от 0 до 100")
    parser.add_argument("--category", type=str, help="точное имя категории")
    parser.add_argument("--rate", type=_rate, help="ставка налога долей (0.2 означает 20%%)")
    return parser.parse_args()


def build_operations(args: argparse.Namespace) -> list[Operation]:
    """Собрать действия из указанных пользователем настроек."""
    operations = []
    # Сначала выбираем товары, затем меняем их цены.
    if args.category is not None:
        operations.append(create_category_filter(args.category))
    if args.percent is not None:
        operations.append(create_discount_applier(args.percent))
    if args.rate is not None:
        operations.append(create_tax_calculator(args.rate))
    return operations


def mode_process(
    items: list[Item], operations: list[Operation], output: Path, logger: logging.Logger,
) -> None:
    """Обработать товары конвейером и сохранить JSON."""
    result = CheckoutPipeline(operations).process(items, logger=logger)
    save_data(output, result)
    logger.info("Сохранено товаров: %s. Файл: %s", len(result), output)
    print(f"Сохранено товаров: {len(result)}. Файл: {output}")


def mode_analyze(
    items: list[Item], operations: list[Operation], logger: logging.Logger,
) -> None:
    """Применить операции через корзину и показать её историю."""
    cart = ShoppingCart(items)
    for number, operation in enumerate(operations, 1):
        cart(operation)
        logger.info("Шаг %s (%s), товаров после шага: %s", number, operation.__name__, len(cart))
        logger.debug("Товары после шага: %s", cart.items)
    print(cart)
    print("История:", " → ".join(cart.history()) or "пусто")
    logger.info("Анализ завершён. Товаров в корзине: %s", len(cart))


def mode_stats(items: list[Item], logger: logging.Logger) -> None:
    """Показать пять показателей по исходным товарам."""
    for name, value in summarize(ShoppingCart(items)).items():
        if value is None:
            print(f"{name}: —")
        else:
            print(f"{name}: {value}")
    logger.info("Статистика выведена для %s товаров", len(items))


def _run(logger: logging.Logger, console: logging.StreamHandler) -> int:
    logger.info("Запуск shopping-cli %s", __version__)
    try:
        args = parse_args(logger)
    except SystemExit as exit_request:
        # argparse завершает разбор через SystemExit при --help или ошибке.
        return int(exit_request.code)
    if args.verbose:
        console.setLevel(logging.DEBUG)
        logger.debug("Подробный вывод включён для shopping-cli %s", __version__)
    logger.info("Аргументы: %s", vars(args))
    logger.info("Режим: %s", args.mode)

    try:
        items = load_data(args.input, logger)
    except OSError as error:
        logger.error("Ошибка чтения «%s»: %s", args.input, error)
        return 1
    except DataFormatError as error:
        logger.error("Ошибка формата: %s", error)
        return 3

    logger.info("Загружено товаров: %s из %s", len(items), args.input)
    logger.debug("Исходные товары: %s", items)
    operations = build_operations(args)
    if args.mode != "stats" and not operations:
        logger.warning("Операции не заданы. Товары оставлены без изменений.")

    try:
        if args.mode == "process":
            mode_process(items, operations, args.output, logger)
        elif args.mode == "analyze":
            mode_analyze(items, operations, logger)
        else:
            if operations:
                logger.warning("Режим stats показывает исходные данные. Операции пропущены.")
            mode_stats(items, logger)
    except (OSError, UnicodeError) as error:
        logger.error("Ошибка записи «%s»: %s", args.output, error)
        return 2
    except (DataFormatError, OverflowError) as error:
        logger.error("Ошибка обработки данных: %s", error)
        return 3
    return 0


def main() -> int:
    """Настроить журнал, запустить выбранный режим и вернуть код выхода."""
    logger = logging.Logger("shoppingcli", level=logging.DEBUG)
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(LOG_PATH, mode="a", encoding="utf-8")
    except OSError as error:
        print(f"Ошибка записи журнала «{LOG_PATH}»: {error}", file=sys.stderr)
        return 2

    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s", datefmt="%Y-%m-%d %H:%M:%S",
    ))
    console = logging.StreamHandler()
    console.setLevel(logging.WARNING)
    console.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
    logger.addHandler(file_handler)
    logger.addHandler(console)
    try:
        code = _run(logger, console)
        logger.info("Завершение с кодом %s", code)
        return code
    finally:
        file_handler.close()


if __name__ == "__main__":
    sys.exit(main())
