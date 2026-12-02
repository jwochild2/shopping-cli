"""Общие типы товаров и операций."""

from collections.abc import Callable
from typing import TypedDict


class Item(TypedDict):
    """Три обязательных поля товара."""

    name: str
    price: int | float
    category: str


Operation = Callable[[list[Item]], list[Item]]
