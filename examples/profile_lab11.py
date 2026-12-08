"""Замеры трёх режимов на одинаковом наборе товаров"""

import cProfile
import pstats
import sys
import timeit
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main


def measure() -> None:
    """Вывести пять функций cProfile и время одного запуска каждого режима"""
    input_path = Path("data/input.json").resolve()
    number = 100
    repeats = 5

    with TemporaryDirectory() as folder:
        temp = Path(folder)
        with open(temp / "terminal.out", "w", encoding="utf-8") as terminal:
            def run_mode(mode: str) -> None:
                args = ["main.py", "-i", str(input_path), "-m", mode]
                if mode == "process":
                    args += ["-o", str(temp / "output.json"), "--category", "electronics",
                             "--percent", "15", "--rate", "0.2"]
                if mode == "analyze":
                    args += ["--category", "electronics", "--percent", "15", "--rate", "0.2"]
                with patch.object(main, "LOG_PATH", temp / "app.log"):
                    with patch.object(sys, "argv", args):
                        with redirect_stdout(terminal), redirect_stderr(terminal):
                            code = main.main()
                if code != 0:
                    raise RuntimeError(f"Режим {mode} завершился с кодом {code}")

            profile = cProfile.Profile()
            profile.runcall(lambda: [run_mode("process") for _ in range(number)])
            pstats.Stats(profile).strip_dirs().sort_stats("cumulative").print_stats(5)
            print(f"timeit: {repeats} серий по {number} запусков")
            for mode in ("process", "analyze", "stats"):
                runs = timeit.repeat(lambda: run_mode(mode), number=number, repeat=repeats)
                milliseconds = median(runs) * 1000 / number
                print(f"{mode}: {milliseconds:.3f} мс за запуск")


if __name__ == "__main__":
    measure()
