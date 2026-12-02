"""Конвейер обработки товаров."""

from collections.abc import Iterable, Iterator
from logging import Logger

from ..models import Item, Operation


class CheckoutPipeline:
    """Применять операции в порядке добавления."""

    def __init__(self, operations: Iterable[Operation]) -> None:
        """Скопировать операции в собственный список."""
        self._operations = list(operations)

    def process(self, items: list[Item], *, logger: Logger | None = None) -> list[Item]:
        """Обработать товары и записать каждый шаг."""
        for number, operation in enumerate(self._operations, 1):
            items = operation(items)
            if logger is None:
                print("[pipeline]", number, operation.__name__, "->", items)
            else:
                logger.info("Шаг %s (%s), товаров после шага: %s",
                            number, operation.__name__, len(items))
                logger.debug("[pipeline] %s %s -> %s", number, operation.__name__, items)
        return items

    def __len__(self) -> int:
        """Вернуть число операций."""
        return len(self._operations)

    def __iter__(self) -> Iterator[Operation]:
        """Перебирать операции в порядке выполнения."""
        return iter(self._operations)
