import unittest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import repository
from database import Base
from models import Task, Result

class TestDatabase(unittest.TestCase):
    def setUp(self):
        # Подготовка базы данных
        engine = create_engine("sqlite:///:memory:") #создает временную БД в оперативной памяти
        Base.metadata.create_all(engine) #создает все таблицы описанные в моделях БД. подключение - то что в скобках
        Session = sessionmaker(bind=engine) #создает фабрику сессий свчзанную с БД
        repository.Session = Session #методы репозитория теперь будут работать с тестовой базой
        self.repo = repository.TrainingRepository() #вызываем методы
        self.results = [
            Result(Task("2 + 2", 4), 4, True),
            Result(Task("3 + 3", 6), 5, False)
        ]

    def tearDown(self):
        repository.Session = None #сброс фабрики сессий

    def test_save_training(self): 
        # Подготовка
        level = "Первоклассник"
        # Действие
        training_id = self.repo.save_training(level, self.results)
        # Проверка
        self.assertIsNotNone(training_id)

    def test_get_training(self):
        # Подготовка
        training_id = self.repo.save_training(
            "Среднячок", self.results
        )
        # Действие
        training = self.repo.get_training(training_id)
        # Проверка
        self.assertEqual(training.level, "Среднячок")
        self.assertEqual(training.total, 2)

    def test_update_training(self):
        # Подготовка
        training_id = self.repo.save_training(
            "Первоклассник", self.results
        )
        # Действие
        self.repo.update_training(
            training_id, "Уверенный математик"
        )
        training = self.repo.get_training(training_id)
        # Проверка
        self.assertEqual(training.level, "Уверенный математик")

    def test_delete_training(self):
        # Подготовка
        training_id = self.repo.save_training(
            "Первоклассник", self.results
        )
        # Действие
        self.repo.delete_training(training_id)
        training = self.repo.get_training(training_id)
        # Проверка
        self.assertIsNone(training)

if __name__ == "__main__":
    unittest.main()
