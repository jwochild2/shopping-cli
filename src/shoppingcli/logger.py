"""Настройка журнала shopping-cli"""

import logging
from pathlib import Path


def setup_logging(log_file: Path, verbose: bool = False) -> logging.Logger:
    """Записывать DEBUG в файл и показывать в терминале INFO или DEBUG"""
    log_file.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.INFO)

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logger = logging.getLogger("shoppingcli")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    for handler in (console, file_handler):
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
