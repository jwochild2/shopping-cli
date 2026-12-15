import logging

import pytest


@pytest.fixture
def items():
    # У каждого теста свой список товаров
    return [
        {"name": "Книга", "price": 500, "category": "books"},
        {"name": "Мяч", "price": 300, "category": "sport"},
    ]


@pytest.fixture
def add_delivery():
    # Прибавляем 100 рублей за доставку к каждой цене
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
    # Включаем перехват записей на время теста
    logger = logging.getLogger("shoppingcli")
    monkeypatch.setattr(logger, "propagate", True)
    caplog.set_level(logging.DEBUG, logger="shoppingcli")
    return caplog
