import unittest
from models import Task, Result


class TestModels(unittest.TestCase):

    def setUp(self):
        # Подготовка
        self.task = Task("5 + 2", 7)

    def test_task(self):
        # Действие
        task = Task("10 - 4", 6)
        # Проверка
        self.assertEqual(task.question, "10 - 4")
        self.assertEqual(task.answer, 6)

    def test_correct_result(self):

        # Действие
        result = Result(self.task, 7, True)
        # Проверка
        self.assertEqual(result.task, self.task)
        self.assertEqual(result.user_answer, 7)
        self.assertTrue(result.correct)

    def test_incorrect_result(self):
        # Действие
        result = Result(self.task, 5, False)
        # Проверка
        self.assertEqual(result.task, self.task)
        self.assertEqual(result.user_answer, 5)
        self.assertFalse(result.correct)


if __name__ == "__main__":
    unittest.main()
