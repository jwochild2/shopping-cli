"""Проверки команд без изменения файлов в data/"""

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main


class CliTests(unittest.TestCase):
    """Проверки выполнения режимов и кодов выхода"""

    def setUp(self) -> None:
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.input_path = self.root / "input.json"
        self.log_path = self.root / "data" / "app.log"
        self.input_path.write_text(
            '[{"name":"Книга","price":500,"category":"books"}]', encoding="utf-8",
        )

    def run_cli(self, *args: str) -> tuple[int, str, str]:
        """Вызвать main с временным журналом и собрать вывод"""
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(main, "LOG_PATH", self.log_path):
            with patch("sys.argv", ["main.py", *args]):
                with redirect_stdout(stdout), redirect_stderr(stderr):
                    code = main.main()
        return code, stdout.getvalue(), stderr.getvalue()

    def test_modes_and_log(self) -> None:
        with self.subTest('process и журнал'):
            output = self.root / "new" / "folder" / "output.json"
            args = ("-i", str(self.input_path), "-o", str(output), "--percent", "10", "--rate", "0.2")
            code, _, quiet = self.run_cli(*args)
            self.assertEqual(code, 0)
            self.assertIn("[INFO]", quiet)
            self.assertNotIn("[DEBUG]", quiet)
            code, _, stderr = self.run_cli(*args, "-v")
            self.assertEqual(code, 0)
            self.assertIn("[pipeline]", stderr)
            self.assertIn("Книга", output.read_text(encoding="utf-8"))
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))[0]["price"], 540)
            log = self.log_path.read_text(encoding="utf-8")
            self.assertIn("[DEBUG] [pipeline]", log)
            self.assertIn("Шаг 2 (add_tax), товаров после шага: 1", log)
            self.assertEqual(log.count("Завершение с кодом 0"), 2)
        with self.subTest('analyze и stats'):
            args = ("-i", str(self.input_path))
            code, stdout, _ = self.run_cli(*args, "-m", "analyze", "--category", "missing")
            self.assertEqual(code, 0)
            self.assertIn("ShoppingCart(0 товаров:", stdout)
            self.assertIn("История: filter_items", stdout)
            code, stdout, _ = self.run_cli(*args, "-m", "stats")
            self.assertEqual(code, 0)
            self.assertIn("Количество товаров: 1", stdout)
            self.assertIn("Общая стоимость: 500", stdout)


    def test_files_and_arguments(self) -> None:
        with self.subTest('ошибки чтения и формата'):
            self.assertEqual(self.run_cli("-i", str(self.root / "missing.json"))[0], 1)
            self.assertEqual(self.run_cli("-i", str(self.root))[0], 1)
            for invalid in ("{", "{}", '[{"name":"Книга","price":true,"category":"books"}]',
                            '[{"name":"Книга","price":NaN,"category":"books"}]'):
                with self.subTest(invalid=invalid):
                    self.input_path.write_text(invalid, encoding="utf-8")
                    code, _, stderr = self.run_cli("-i", str(self.input_path))
                    self.assertEqual(code, 3)
                    self.assertIn("Ошибка формата", stderr)
                    self.assertNotIn("Traceback", stderr)
        with self.subTest('пустой файл и ошибка записи'):
            self.input_path.write_text(" \n", encoding="utf-8")
            output = self.root / "output.json"
            code, _, stderr = self.run_cli("-i", str(self.input_path), "-o", str(output))
            self.assertEqual(code, 0)
            self.assertIn("пуст", stderr)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8")), [])
            self.assertEqual(self.run_cli("-i", str(self.input_path), "-o", str(self.root))[0], 2)
        with self.subTest('неверные аргументы'):
            for flag, value in (("--percent", "101"), ("--rate", "inf"), ("--mode", "bad")):
                with self.subTest(flag=flag):
                    self.assertEqual(self.run_cli("-i", str(self.input_path), flag, value)[0], 2)
