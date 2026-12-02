"""Корзина товаров с историей операций."""

from __future__ import annotations

from collections.abc import Iterable

from ..models import Item, Operation


class ShoppingCart:
    """Хранить товары и запоминать применённые операции."""

    def __init__(self, items: Iterable[Item]) -> None:
        """Скопировать список и начать пустую историю."""
        self.items = list(items)
        self._history: list[str] = []

    def __call__(self, operation: Operation) -> ShoppingCart:
        """Обновить корзину и вернуть её для цепочки вызовов."""
        self.items = operation(self.items)
        self._history.append(operation.__name__)
        return self

    def __len__(self) -> int:
        """Вернуть количество товаров."""
        return len(self.items)

    def __str__(self) -> str:
        """Показать количество товаров и до трёх названий."""
        names = []
        for item in self.items[:3]:
            names.append(item["name"])
        preview = ", ".join(names)
        if len(self.items) > 3:
            preview += "..."
        return f"ShoppingCart({len(self)} товаров: {preview})"

    def history(self) -> list[str]:
        """Вернуть копию истории операций."""
        return list(self._history)
