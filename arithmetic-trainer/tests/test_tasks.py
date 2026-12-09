import unittest
from tasks import PlusCreator, MinusCreator, MultCreator, DivCreator
from levels import Easy


class TestTasks(unittest.TestCase):
    def setUp(self):
        self.level = Easy()

    def test_addition(self):
        # Действие
        task = PlusCreator().create_task(self.level)  # передается сложность
        # Проверка
        self.assertIn("+", task.question)
        self.assertIsInstance(task.answer, int)

    def test_subtraction(self):
        # Действие
        task = MinusCreator().create_task(self.level)
        # Проверка
        self.assertIn("-", task.question)
        self.assertIsInstance(task.answer, int)

    def test_multiplication(self):
        # Действие
        task = MultCreator().create_task(self.level)
        # Проверка
        self.assertIn("*", task.question)
        self.assertIsInstance(task.answer, int)

    def test_division(self):
        # Действие
        task = DivCreator().create_task(self.level)
        # Проверка
        self.assertIn("/", task.question)
        self.assertIsInstance(task.answer, int)


if __name__ == "__main__":
    unittest.main()
