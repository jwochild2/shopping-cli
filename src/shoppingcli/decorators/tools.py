"""Декораторы из ЛР8."""

from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, Protocol, TypeVar, cast

P = ParamSpec("P")
R = TypeVar("R")
R_co = TypeVar("R_co", covariant=True)


class CountedFunction(Protocol[P, R_co]):
    """Вызываемая функция с атрибутом числа вызовов."""

    call_count: int

    def __call__(self, *args: P.args, **kwargs: P.kwargs) -> R_co:
        """Вызвать обёрнутую функцию."""
        ...


def log_calls(func: Callable[P, R]) -> Callable[P, R]:
    """Печатать аргументы и возвращаемое значение."""
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("[LOG]", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        print("[LOG] ->", result)
        return result

    return wrapper


def count_calls(func: Callable[P, R]) -> CountedFunction[P, R]:
    """Считать все вызовы, включая завершившиеся исключением."""
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        counted.call_count += 1
        return func(*args, **kwargs)

    counted = cast(CountedFunction[P, R], wrapper)
    counted.call_count = 0
    return counted


def retry(times: int = 3) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Повторять вызов при ошибке, пока остаются попытки."""
    if times < 1:
        raise ValueError("Число попыток должно быть положительным")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    print("[retry]", func.__name__, attempt, "/", times, ":", error)
                    if attempt == times:
                        raise
            raise AssertionError("Цикл повторов не выполнился")

        return wrapper

    return decorator
