import pytest

from shoppingcli import ShoppingCart, create_category_filter, create_discount_applier


@pytest.fixture
def cart(items):
    return ShoppingCart(items)


def test_len_counts_items(cart):
    assert len(cart) == 2


def test_call_applies_discount(cart):
    cart(create_discount_applier(10))
    assert cart.items[0]["price"] == 450


def test_call_returns_same_cart(cart):
    assert cart(create_category_filter("books")) is cart


def test_str_shows_count_and_names(cart):
    assert str(cart) == "ShoppingCart(2 товаров: Книга, Мяч)"


def test_str_shows_only_first_three_names(items):
    cart = ShoppingCart(items + items)
    assert str(cart) == "ShoppingCart(4 товаров: Книга, Мяч, Книга...)"


def test_history_lists_operations_in_order(cart):
    cart(create_category_filter("books"))
    cart(create_discount_applier(10))
    assert cart.history() == ["filter_items", "apply"]


def test_history_returns_a_copy(cart):
    cart(create_discount_applier(10))
    saved = cart.history()
    saved.clear()
    assert cart.history() == ["apply"]
