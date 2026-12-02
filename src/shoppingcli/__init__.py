"""Публичный интерфейс приложения для обработки товаров."""

from .analyzers import ShoppingCart
from .decorators import count_calls, log_calls, retry
from .factories import (
    create_category_filter,
    create_discount_applier,
    create_pipeline,
    create_tax_calculator,
)
from .pipeline import CheckoutPipeline

__version__ = "1.0.0"


__all__ = [
    "__version__",
    "ShoppingCart", "CheckoutPipeline",
    "count_calls", "log_calls", "retry",
    "create_category_filter", "create_discount_applier",
    "create_pipeline", "create_tax_calculator",
]
