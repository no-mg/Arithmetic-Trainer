import unittest
from unittest.mock import Mock, patch
from repository import TrainingRepository
from models import Task, Result


class TestTrainingRepository(unittest.TestCase):

    def setUp(self):
        # Подготовка
        self.repository = TrainingRepository()

        self.session = Mock()
        self.session_context = Mock()
        self.session_context.__enter__ = Mock(return_value=self.session)
        self.session_context.__exit__ = Mock(return_value=False)

        self.session_patcher = patch(
            "repository.Session", return_value=self.session_context
        )
        self.training_patcher = patch("repository.Training")
        self.result_patcher = patch("repository.Result")
        self.export_patcher = patch("repository.Export")

        self.session_patcher.start()
        self.Training = self.training_patcher.start()
        self.Result = self.result_patcher.start()
        self.Export = self.export_patcher.start()

        self.training_object = Mock()
        self.training_object.id = 1
        self.Training.return_value = self.training_object

    def tearDown(self):
        # очистка после тестов
        self.session_patcher.stop()
        self.training_patcher.stop()
        self.result_patcher.stop()
        self.export_patcher.stop()

    def test_save_training(self):  # сохраняет тренировки с результатами
        results = [
            Result(Task("2 + 2", 4), 4, True),
            Result(Task("5 - 2", 3), 2, False),
        ]

        # Действие
        training_id = self.repository.save_training("Easy", results)

        # Проверка
        self.assertEqual(training_id, 1)
        self.Training.assert_called_once()
        self.assertEqual(self.Training.call_args.kwargs["level"], "Easy")
        self.assertEqual(self.Training.call_args.kwargs["total"], 2)
        self.assertEqual(self.Training.call_args.kwargs["percent"], 50.0)
        self.assertEqual(self.Result.call_count, 2)
        self.session.commit.assert_called_once()

    def test_save_training_without_results(
        self,
    ):  # сохраняет тренировки без результатов
        # Подготовка
        results = []

        # Действие
        training_id = self.repository.save_training("Easy", results)

        # Проверка
        self.assertEqual(training_id, 1)
        self.Training.assert_called_once()
        self.assertEqual(self.Training.call_args.kwargs["total"], 0)
        self.assertEqual(self.Training.call_args.kwargs["percent"], 0)
        self.Result.assert_not_called()
        self.session.commit.assert_called_once()

    def test_get_training(self):  # получает тренировку по ID
        # Подготовка
        self.session.query.return_value.filter_by.return_value.first.return_value = (
            self.training_object
        )

        # Действие
        training = self.repository.get_training(1)

        # Проверка
        self.assertEqual(training, self.training_object)
        self.session.query.return_value.filter_by.assert_called_once_with(id=1)

    def test_get_all_trainings(self):  # получает все тренировки
        # Подготовка
        trainings = [Mock(), Mock(), Mock()]
        self.session.query.return_value.all.return_value = trainings

        # Действие
        result = self.repository.get_all_trainings()

        # Проверка
        self.assertEqual(result, trainings)
        self.session.query.assert_called_once_with(self.Training)

    def test_update_training(self):  # обновляет существующую тренировку
        # Подготовка
        self.session.query.return_value.filter_by.return_value.first.return_value = (
            self.training_object
        )

        # Действие
        result = self.repository.update_training(1, "Hard")

        # Проверка
        self.assertTrue(result)
        self.assertEqual(self.training_object.level, "Hard")
        self.session.commit.assert_called_once()

    def test_update_missing_training(
        self,
    ):  # проверяет обновление несуществующей тренировки
        self.session.query.return_value.filter_by.return_value.first.return_value = None

        # Действие
        result = self.repository.update_training(100, "Hard")

        # Проверка
        self.assertFalse(result)
        self.session.commit.assert_not_called()

    def test_delete_training(self):  # удаляет тренировку по ID
        # Подготовка
        self.session.query.return_value.filter_by.return_value.first.return_value = (
            self.training_object
        )

        # Действие
        result = self.repository.delete_training(1)

        # Проверка
        self.assertTrue(result)
        self.session.delete.assert_called_once_with(self.training_object)
        self.session.commit.assert_called_once()

    def test_delete_missing_training(
        self,
    ):  # проверяет удаление несуществующей тренировки
        # Подготовка
        self.session.query.return_value.filter_by.return_value.first.return_value = None

        # Действие
        result = self.repository.delete_training(100)

        # Проверка
        self.assertFalse(result)
        self.session.delete.assert_not_called()
        self.session.commit.assert_not_called()

    def test_save_export(self):  # сохраняет информацию об экспорте
        # Подготовка
        file_format = "json"
        filename = "results.json"

        # Действие
        self.repository.save_export(file_format, filename)

        # Проверка
        self.Export.assert_called_once()
        self.assertEqual(self.Export.call_args.kwargs["format"], "json")
        self.assertEqual(self.Export.call_args.kwargs["filename"], "results.json")
        self.session.add.assert_called_once()
        self.session.commit.assert_called_once()

    def test_get_all_exports(self):  # получает все экспорты
        # Подготовка
        exports = [Mock(), Mock()]
        self.session.query.return_value.all.return_value = exports

        # Действие
        result = self.repository.get_all_exports()

        # Проверка
        self.assertEqual(result, exports)
        self.session.query.assert_called_once_with(self.Export)

    def test_get_export_count(self):  # подсчитывает экспорты определённого формата
        # Подготовка
        self.session.query.return_value.filter_by.return_value.count.return_value = 3

        # Действие
        result = self.repository.get_export_count("json")

        # Проверка
        self.assertEqual(result, 3)
        self.session.query.return_value.filter_by.assert_called_once_with(format="json")

    def test_delete_all_trainings(self):  # удаляет все тренировки
        # Подготовка

        # Действие
        self.repository.delete_all_trainings()

        # Проверка
        self.assertEqual(self.session.query.call_count, 2)
        self.session.commit.assert_called_once()

    def test_delete_all_exports(self):  # удаляет все записи об экспортах
        # Подготовка

        # Действие
        self.repository.delete_all_exports()

        # Проверка
        self.session.query.assert_called_once_with(self.Export)
        self.session.commit.assert_called_once()


if __name__ == "__main__":
    unittest.main()
