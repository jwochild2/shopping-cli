"""Проверки декораторов из ЛР8"""

import unittest
from contextlib import redirect_stdout
from io import StringIO

from shoppingcli.decorators import count_calls, log_calls, retry


class DecoratorTests(unittest.TestCase):
    """Проверки вывода, счётчика и повторов"""

    def test_logging_and_call_count(self) -> None:
        with self.subTest('вывод и имя функции'):
            @log_calls
            def add(first: int, second: int) -> int:
                return first + second

            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(add(3, 5), 8)
            self.assertEqual(add.__name__, "add")
            self.assertEqual(output.getvalue(), "[LOG] add (3, 5) {}\n[LOG] -> 8\n")
        with self.subTest('счётчик вызовов'):
            @count_calls
            def get_value(fail: bool = False) -> int:
                if fail:
                    raise ValueError("ошибка")
                return 42

            self.assertEqual(get_value.call_count, 0)
            self.assertEqual(get_value(), 42)
            with self.assertRaises(ValueError):
                get_value(fail=True)
            self.assertEqual(get_value.call_count, 2)


    def test_retry_succeeds_or_raises_last_error(self) -> None:
        attempts = 0

        @retry(3)
        def unstable() -> str:
            nonlocal attempts
            attempts += 1
            if attempts != 2:
                raise ValueError(str(attempts))
            return "ok"

        with redirect_stdout(StringIO()):
            self.assertEqual(unstable(), "ok")
            with self.assertRaisesRegex(ValueError, "^5$"):
                unstable()
        self.assertEqual(attempts, 5)
