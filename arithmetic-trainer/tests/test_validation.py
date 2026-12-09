import unittest
from models import Task
from validation import build


class TestValidation(unittest.TestCase):
    def setUp(self):
        self.validator = build()
        self.task = Task("2 + 3", 5)

    def test_correct_answer(self):
        # Действие
        message, result = self.validator.check(
            self.task, "5"
        )  # передаем задание и ответ пользователя (5)
        # Проверка
        self.assertEqual(message, "Правильно!")
        self.assertTrue(result.correct)

    def test_wrong_answer(self):
        # Действие
        message, result = self.validator.check(self.task, "7")
        # Проверка
        self.assertEqual(message, "Неправильно(((")
        self.assertFalse(result.correct)

    def test_empty_answer(self):
        # Действие
        message, result = self.validator.check(self.task, "")
        # Проверка
        self.assertEqual(message, "Вы не ввели ответ")
        self.assertIsNone(result)

    def test_not_number(self):
        # Действие
        message, result = self.validator.check(self.task, "привет")
        # Проверка
        self.assertEqual(message, "Нужно ввести целое число")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
