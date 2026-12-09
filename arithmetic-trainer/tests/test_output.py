import os
import unittest
import tempfile
from unittest.mock import patch
from output import TextFormatter, SimpleFormatter, ConsoleOutput, FileOutput, Report


class TestOutput(unittest.TestCase):

    def setUp(self):
        # Подготовка
        self.stats = {"total": 10, "correct": 8, "incorrect": 2, "percent": 80.0}

    def test_text_formatter(self):
        # Подготовка
        formatter = TextFormatter()

        # Действие
        result = formatter.format(self.stats)

        # Проверка
        self.assertIn("Всего заданий: 10", result)
        self.assertIn("Правильных ответов: 8", result)
        self.assertIn("Неправильных ответов: 2", result)
        self.assertIn("80.0%", result)

    def test_simple_formatter(self):
        # Подготовка
        formatter = SimpleFormatter()

        # Действие
        result = formatter.format(self.stats)

        # Проверка
        self.assertEqual(result, "8 правильных из 10")

    def test_console_output(self):
        # Подготовка
        output = ConsoleOutput()

        # Действие
        with patch("builtins.print") as mock_print:
            output.show("Тестовый отчет")

        # Проверка
        mock_print.assert_called_once_with("Тестовый отчет")

    def test_file_output(self):
        # Подготовка
        output = FileOutput()

        # Действие
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch("output.os.makedirs"):
                with patch("builtins.open", create=True) as mock_open:
                    filename = output.show("Тестовый отчет")

            # Проверка
            self.assertEqual(filename, "results/report.txt")
            mock_open.assert_called_once_with(
                "results/report.txt", "w", encoding="utf-8"
            )
            mock_open.return_value.__enter__.return_value.write.assert_called_once_with(
                "Тестовый отчет"
            )

    def test_text_formatter_console_output(self):
        # Подготовка
        report = Report(TextFormatter(), ConsoleOutput())

        # Действие
        with patch("builtins.print") as mock_print:
            result = report.display(self.stats)

        # Проверка
        self.assertIsNone(result)
        mock_print.assert_called_once()
        self.assertIn("Всего заданий: 10", mock_print.call_args[0][0])

    def test_text_formatter_file_output(self):
        # Подготовка
        report = Report(TextFormatter(), FileOutput())

        # Действие
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch("output.os.makedirs"):
                with patch("builtins.open", create=True):
                    result = report.display(self.stats)

        # Проверка
        self.assertEqual(result, "results/report.txt")

    def test_simple_formatter_console_output(self):
        # Подготовка
        report = Report(SimpleFormatter(), ConsoleOutput())

        # Действие
        with patch("builtins.print") as mock_print:
            result = report.display(self.stats)

        # Проверка
        self.assertIsNone(result)
        mock_print.assert_called_once_with("8 правильных из 10")

    def test_simple_formatter_file_output(self):
        # Подготовка
        report = Report(SimpleFormatter(), FileOutput())

        # Действие
        with patch("output.os.makedirs"):
            with patch("builtins.open", create=True) as mock_open:
                result = report.display(self.stats)

        # Проверка
        self.assertEqual(result, "results/report.txt")
        mock_open.return_value.__enter__.return_value.write.assert_called_once_with(
            "8 правильных из 10"
        )


if __name__ == "__main__":
    unittest.main()
