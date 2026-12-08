"""Декораторы из ЛР8 добавляют действия вокруг вызова функции"""

from collections.abc import Callable
from functools import wraps
from typing import Any
import logging

logger = logging.getLogger(__name__)


def log_calls(func: Callable) -> Callable:
    """Показать аргументы функции и результат её работы"""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug("[LOG] %s %s %s", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logger.debug("[LOG] -> %s", result)
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    """Посчитать, сколько раз вызвали функцию"""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        # Считаем вызов до запуска функции, даже если она выдаст ошибку
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable[[Callable], Callable]:
    """Повторить запуск функции при ошибке"""
    if times < 1:
        raise ValueError("Число попыток должно быть положительным")

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    logger.warning("[retry] %s %s/%s: %s", func.__name__, attempt, times, error)
                    if attempt == times:
                        raise  # Вернуть последнюю ошибку, если попытки закончились

        return wrapper

    return decorator
