import pytest

from shoppingcli.decorators import count_calls, log_calls, retry


def test_log_calls_records_call_and_result(journal):
    @log_calls
    def add(a, b):
        return a + b

    assert add(3, 5) == 8

    assert "[LOG] add (3, 5) {}" in journal.messages
    assert "[LOG] -> 8" in journal.messages


def test_count_calls_increases():
    @count_calls
    def price():
        return 500

    assert price.call_count == 0
    price()
    price()
    assert price.call_count == 2


def test_count_calls_includes_failed_call():
    @count_calls
    def fail():
        raise ValueError("Ошибка")

    with pytest.raises(ValueError):
        fail()
    assert fail.call_count == 1


def test_functions_have_separate_counters():
    @count_calls
    def first():
        return 1

    @count_calls
    def second():
        return 2

    first()
    assert first.call_count == 1
    assert second.call_count == 0


def test_retry_succeeds_on_third_attempt():
    attempts = 0

    @retry(3)
    def pay():
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ConnectionError("Нет связи")
        return "Оплачено"

    assert pay() == "Оплачено"
    assert attempts == 3


def test_retry_raises_last_error():
    attempts = 0

    @retry(3)
    def pay():
        nonlocal attempts
        attempts += 1
        raise ConnectionError(f"Попытка {attempts}")

    with pytest.raises(ConnectionError, match="^Попытка 3$"):
        pay()
    assert attempts == 3


@pytest.mark.parametrize("decorator", [log_calls, count_calls, retry(3)])
def test_wraps_keeps_name_and_docstring(decorator):
    @decorator
    def price():
        """Получить цену товара."""
        return 500

    assert price.__name__ == "price"
    assert price.__doc__ == "Получить цену товара."
