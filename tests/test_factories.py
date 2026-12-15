import pytest

from shoppingcli.factories import (
    create_category_filter,
    create_discount_applier,
    create_pipeline,
    create_tax_calculator,
)


@pytest.mark.parametrize("percent, expected", [(0, 500), (10, 450), (100, 0)])
def test_discount_changes_price(items, percent, expected):
    discount = create_discount_applier(percent)
    assert discount(items)[0]["price"] == expected


def test_discount_keeps_original_price(items):
    discount = create_discount_applier(20)
    discount(items)
    assert items[0]["price"] == 500


def test_filter_keeps_only_books(items):
    books = create_category_filter("books")
    assert books(items) == [items[0]]


def test_tax_adds_twenty_percent(items):
    tax = create_tax_calculator(0.2)
    assert tax(items)[0]["price"] == 600


def test_tax_accepts_empty_list():
    tax = create_tax_calculator(0.2)
    assert tax([]) == []


def test_discounts_are_independent(items):
    small = create_discount_applier(10)
    large = create_discount_applier(20)
    assert small(items)[0]["price"] == 450
    assert large(items)[0]["price"] == 400


def test_pipeline_adds_delivery_after_discount(items, add_delivery):
    discount = create_discount_applier(10)
    pipeline = create_pipeline([discount, add_delivery])
    # Сначала скидка, потом доставка. Если поменять шаги, выйдет 540.
    assert pipeline(items)[0]["price"] == 550
