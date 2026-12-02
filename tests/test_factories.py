"""Проверки замыканий из ЛР8"""

import unittest

from shoppingcli.factories import (
    create_category_filter,
    create_discount_applier,
    create_pipeline,
    create_tax_calculator,
)
from shoppingcli.models import Item


class FactoryTests(unittest.TestCase):
    """Проверки скидки, фильтра, налога и порядка шагов"""

    items: list[Item] = [
        {"name": "Ноутбук", "price": 50000, "category": "electronics"},
        {"name": "Книга", "price": 500, "category": "books"},
    ]

    def test_discounts_keep_original_prices(self) -> None:
        self.assertEqual(create_discount_applier(10)(self.items)[0]["price"], 45000)
        self.assertEqual(create_discount_applier(20)(self.items)[0]["price"], 40000)
        self.assertEqual(self.items[0]["price"], 50000)


    def test_filter_and_price_pipeline(self) -> None:
        with self.subTest('отдельные операции'):
            self.assertEqual(create_category_filter("books")(self.items), [self.items[1]])
            self.assertEqual(create_tax_calculator(0.2)([]), [])
        with self.subTest('полная цепочка'):
            pipeline = create_pipeline([
                create_category_filter("electronics"),
                create_discount_applier(15),
                create_tax_calculator(0.2),
            ])
            self.assertEqual(pipeline(self.items), [{**self.items[0], "price": 51000}])
