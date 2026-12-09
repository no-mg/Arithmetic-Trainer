import unittest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import repository
from database import Base
from models import Task, Result


class TestDatabase(unittest.TestCase):
    def setUp(self):
        # Подготовка базы данных
        self.engine = create_engine(
            "sqlite:///:memory:"
        )  # создает временную БД в оперативной памяти
        Base.metadata.create_all(
            self.engine
        )  # создает все таблицы описанные в моделях БД. подключение - то что в скобках
        self.TestSession = sessionmaker(
            bind=self.engine
        )  # создает фабрику сессий свчзанную с БД
        self.original_session = (
            repository.Session
        )  # методы репозитория теперь будут работать с тестовой базой
        repository.Session = self.TestSession

        self.repo = repository.TrainingRepository()  # вызываем методы
        self.results = [
            Result(Task("2 + 2", 4), 4, True),
            Result(Task("3 + 3", 6), 5, False),
        ]

    def tearDown(self):
        repository.Session = (
            self.original_session
        )  # восстанавливаем исходную фабрику сессии
        self.engine.dispose()  # закрываем соединения базы

    def test_save_training(self):
        # Подготовка
        level = "Первоклассник"
        # Действие
        training_id = self.repo.save_training(level, self.results)
        # Проверка
        self.assertIsNotNone(training_id)

    def test_get_training(self):
        # Подготовка
        training_id = self.repo.save_training("Среднячок", self.results)
        # Действие
        training = self.repo.get_training(training_id)
        # Проверка
        self.assertEqual(training.level, "Среднячок")
        self.assertEqual(training.total, 2)

    def test_update_training(self):
        # Подготовка
        training_id = self.repo.save_training("Первоклассник", self.results)
        # Действие
        self.repo.update_training(training_id, "Уверенный математик")
        training = self.repo.get_training(training_id)
        # Проверка
        self.assertEqual(training.level, "Уверенный математик")

    def test_delete_training(self):
        # Подготовка
        training_id = self.repo.save_training("Первоклассник", self.results)
        # Действие
        self.repo.delete_training(training_id)
        training = self.repo.get_training(training_id)
        # Проверка
        self.assertIsNone(training)


if __name__ == "__main__":
    unittest.main()
