import unittest
from builder import TrainingBuilder, TrainingDirector
from levels import Easy, ExperiencedEasy
from session import TrainingSession


class TestTrainingBuilder(unittest.TestCase):
    def setUp(self):
        # Подготовка
        self.level = Easy()
        self.builder = TrainingBuilder(self.level)

    def test_add_task(
        self,
    ):  # проверяет, что умеет добавлять новое задание в тренировку
        # Действие
        result = self.builder.add_task()

        # Проверка
        self.assertEqual(result, self.builder)
        self.assertEqual(len(self.builder.tasks), 1)  # проверяет количество заданий
        self.assertIsNotNone(
            self.builder.tasks[0]
        )  # проверяет, что первый элемент списка не пустой

    def test_build_training(
        self,
    ):  # проверяет, что иожет собрать несколько созанных заданий в сессию
        # Подготовка
        self.builder.add_task()
        self.builder.add_task()

        # Действие
        training = self.builder.build()  # собирает подготовленные задания в тренировку

        # Проверка
        self.assertIsInstance(training, TrainingSession)
        self.assertEqual(
            len(list(training)), 2
        )  # проверяет, что 2 задания попали в тренировку

    def test_experienced_training(self):  # проверяет создание для уровня
        # Подготовка
        builder = TrainingBuilder(ExperiencedEasy())

        # Действие
        builder.add_task()

        # Проверка
        self.assertEqual(len(builder.tasks), 1)
        self.assertIn("(", builder.tasks[0].question)
        self.assertIn(")", builder.tasks[0].question)

    def test_director_construct_training(
        self,
    ):  # проверяет работу класса TrainingDirector
        # Подготовка
        builder = TrainingBuilder(self.level)
        director = TrainingDirector(builder)

        # Действие
        training = director.construct_training(3)

        # Проверка
        self.assertIsInstance(training, TrainingSession)
        self.assertEqual(len(list(training)), 3)


if __name__ == "__main__":
    unittest.main()
