"""Чтение, проверка и запись товаров в формате JSON"""

import json
import math
from logging import Logger
from pathlib import Path
from typing import cast

from .models import Item


class DataFormatError(ValueError):
    """В файле не удалось прочитать корректный список товаров"""


def _finite_float(value: str) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"Недопустимое число {value}")
    return number


def _validate_items(data: object) -> list[Item]:
    if not isinstance(data, list):
        raise DataFormatError("ожидается JSON-массив товаров")
    for index, item in enumerate(data, 1):
        if not isinstance(item, dict):
            raise DataFormatError(f"товар №{index} должен быть объектом")
        for key in ("name", "category"):
            value = item.get(key)
            if not isinstance(value, str) or not value.strip():
                raise DataFormatError(f"товар №{index}, поле {key} должно быть непустой строкой")
        price = item.get("price")
        if type(price) not in (float, int) or price < 0:
            raise DataFormatError(f"товар №{index}, поле price должно быть числом от нуля")
        # Скидка, налог и статистика работают с числами диапазона float
        try:
            float(price)
        except OverflowError as error:
            raise DataFormatError(f"товар №{index}, поле price слишком велико") from error
    return cast(list[Item], data)


def load_data(path: Path, logger: Logger) -> list[Item]:
    """Загрузить и проверить товары, вернув пустой список для пустого файла"""
    if not path.is_file():
        if path.exists():
            raise OSError(f"путь «{path}» не является обычным файлом")
        raise FileNotFoundError(f"файл «{path}» не найден")

    try:
        raw = path.read_text(encoding="utf-8")
        if not raw.strip():
            logger.warning("Файл «%s» пуст — используется пустой список", path)
            return []
        data = json.loads(raw, parse_float=_finite_float, parse_constant=_finite_float)
        return _validate_items(data)
    except (ValueError, RecursionError) as error:
        raise DataFormatError(f"«{path}»: {error}") from error


def save_data(path: Path, items: list[Item]) -> None:
    """Записать товары в UTF-8, создав недостающие каталоги"""
    # Сначала готовим JSON, чтобы ошибка формата не затёрла старый результат
    try:
        content = json.dumps(items, ensure_ascii=False, indent=2, allow_nan=False)
    except (ValueError, RecursionError) as error:
        raise DataFormatError(f"результат нельзя представить в JSON: {error}") from error

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content + "\n", encoding="utf-8")
