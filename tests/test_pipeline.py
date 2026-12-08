"""Проверки класса конвейера"""

import unittest

from shoppingcli import CheckoutPipeline, create_discount_applier, create_tax_calculator


class PipelineTests(unittest.TestCase):
    """Проверки обработки, длины и перебора операций"""

    def test_iterates_over_operations_in_order(self) -> None:
        operations = [create_discount_applier(10), create_tax_calculator(0.2)]
        pipeline = CheckoutPipeline(operations)
        operations.clear()
        self.assertEqual(len(pipeline), 2)
        self.assertEqual([op.__name__ for op in pipeline], ["apply", "add_tax"])

    def test_process_keeps_step_output(self) -> None:
        with self.assertLogs("shoppingcli", level="DEBUG") as journal:
            result = CheckoutPipeline([create_tax_calculator(0.2)]).process([
                {"name": "Книга", "price": 500, "category": "books"},
            ])
        self.assertEqual(result[0]["price"], 600)
        self.assertIn("[pipeline] 1 add_tax ->", "\n".join(journal.output))
