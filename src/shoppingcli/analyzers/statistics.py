"""Сводка по исходным товарам."""

import math

from .analyzer import ShoppingCart


def summarize(cart: ShoppingCart) -> dict[str, int | float | list[str] | None]:
    """Подсчитать количество, диапазон цен, общую цену и категории."""
    prices = [item["price"] for item in cart.items]
    return {
        "Количество товаров": len(cart),
        "Минимальная цена": min(prices, default=None),
        "Максимальная цена": max(prices, default=None),
        "Общая стоимость": round(math.fsum(prices), 2),
        "Категории": sorted({item["category"] for item in cart.items}),
    }
