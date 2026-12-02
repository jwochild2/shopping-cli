"""Проверки поведения корзины."""

import unittest

from shoppingcli import ShoppingCart, create_category_filter, create_discount_applier


class CartTests(unittest.TestCase):
    """Проверки истории и текстового представления."""

    def test_cart_applies_operations_and_keeps_history(self) -> None:
        cart = ShoppingCart([{"name": "Книга", "price": 500, "category": "books"}])
        self.assertIs(cart(create_category_filter("books")), cart)
        cart(create_discount_applier(10))
        self.assertEqual(len(cart), 1)
        self.assertEqual(cart.items[0]["price"], 450)
        self.assertEqual(cart.history(), ["filter_items", "apply"])
        cart.history().clear()
        self.assertEqual(len(cart.history()), 2)

    def test_cart_shows_first_three_names(self) -> None:
        cart = ShoppingCart(
            {"name": str(number), "price": 1, "category": "books"}
            for number in range(4)
        )
        self.assertEqual(str(cart), "ShoppingCart(4 товаров: 0, 1, 2...)")
