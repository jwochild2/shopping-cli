import logging

import pytest


@pytest.fixture
def items():
    # Каждый тест получает новый список товаров.
    return [
        {"name": "Книга", "price": 500, "category": "books"},
        {"name": "Мяч", "price": 300, "category": "sport"},
    ]


@pytest.fixture
def add_delivery():
    # Добавляем к цене каждого товара 100 рублей за доставку.
    def delivery(goods):
        result = []
        for item in goods:
            copy = item.copy()
            copy["price"] += 100
            result.append(copy)
        return result

    return delivery


@pytest.fixture
def journal(caplog, monkeypatch):
    # После запуска CLI журнал перестаёт передавать записи в pytest.
    # Возвращаем передачу записей только на время этого теста.
    logger = logging.getLogger("shoppingcli")
    monkeypatch.setattr(logger, "propagate", True)
    caplog.set_level(logging.DEBUG, logger="shoppingcli")
    return caplog
