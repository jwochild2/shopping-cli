import logging

import pytest

from shoppingcli import ShoppingCart, create_category_filter, create_discount_applier
from shoppingcli.storage import DataFormatError, load_data


def test_empty_cart_has_no_items():
    assert len(ShoppingCart([])) == 0


def test_discount_works_for_one_item(items):
    discount = create_discount_applier(10)
    result = discount([items[0]])
    assert result == [{"name": "Книга", "price": 450, "category": "books"}]


def test_filter_keeps_all_matching_items(items):
    books = create_category_filter("books")
    goods = [items[0], {"name": "Атлас", "price": 250, "category": "books"}]
    assert books(goods) == goods


def test_filter_returns_empty_list_if_nothing_matches(items):
    clothes = create_category_filter("clothes")
    assert clothes(items) == []


def test_missing_file_raises_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_data(tmp_path / "missing.json", logging.getLogger())


def test_negative_price_raises_format_error(tmp_path):
    path = tmp_path / "items.json"
    path.write_text('[{"name":"Мяч","category":"sport","price":-1}]', encoding="utf-8")
    with pytest.raises(DataFormatError, match="price"):
        load_data(path, logging.getLogger())
