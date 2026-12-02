"""Замыкания для обработки списка товаров."""

from ..models import Item, Operation


def create_discount_applier(percent: float) -> Operation:
    """Создать операцию, которая уменьшает цену на заданный процент."""
    def apply(items: list[Item]) -> list[Item]:
        result = []
        for item in items:
            new_item = item.copy()  # Исходные цены должны сохраниться.
            new_item["price"] = round(item["price"] * (1 - percent / 100), 2)
            result.append(new_item)
        return result

    return apply


def create_category_filter(category: str) -> Operation:
    """Создать фильтр по точному совпадению категории."""
    def filter_items(items: list[Item]) -> list[Item]:
        result = []
        for item in items:
            if item["category"] == category:
                result.append(item)
        return result

    return filter_items


def create_tax_calculator(rate: float) -> Operation:
    """Создать операцию начисления налога по ставке-доле."""
    def add_tax(items: list[Item]) -> list[Item]:
        result = []
        for item in items:
            new_item = item.copy()
            new_item["price"] = round(item["price"] * (1 + rate), 2)
            result.append(new_item)
        return result

    return add_tax


def create_pipeline(operations: list[Operation]) -> Operation:
    """Создать операцию последовательного применения всех шагов."""
    def pipeline(items: list[Item]) -> list[Item]:
        for operation in operations:
            items = operation(items)
        return items

    return pipeline
