"""Проверки семи исправлений в учебном скрипте"""

import unittest

from fixed_cart import (
    ITEMS, CheckoutPipeline, ShoppingCart, create_category_filter,
    create_discount_applier, create_pipeline, create_tax_calculator,
)


class FixedCartTests(unittest.TestCase):
    def setUp(self) -> None:
        self.items = [{"name": "Товар", "category": "электроника", "price": 100.0}]

    def test_discount(self) -> None:
        self.assertEqual(create_discount_applier(20)(self.items)[0]["price"], 80)

    def test_category(self) -> None:
        self.assertEqual(len(create_category_filter("электроника")(ITEMS)), 3)

    def test_tax(self) -> None:
        self.assertEqual(create_tax_calculator(0.2)(self.items)[0]["price"], 120)

    def test_factory_pipeline(self) -> None:
        pipeline = create_pipeline([create_discount_applier(10), create_tax_calculator(0.2)])
        self.assertEqual(pipeline(self.items)[0]["price"], 108)

    def test_separate_histories(self) -> None:
        cart1, cart2 = ShoppingCart(ITEMS), ShoppingCart(ITEMS)
        cart1(create_discount_applier(10))
        self.assertEqual(len(cart1.history()), 1)
        self.assertEqual(cart2.history(), [])

    def test_preview(self) -> None:
        self.assertEqual(str(ShoppingCart(ITEMS)), "ShoppingCart(5 товаров: Ноутбук, Мышка, Книга...)")

    def test_pipeline_keeps_order(self) -> None:
        result = CheckoutPipeline([create_discount_applier(10)]).process(ITEMS)
        self.assertEqual([item["name"] for item in result], [item["name"] for item in ITEMS])


if __name__ == "__main__":
    unittest.main()
