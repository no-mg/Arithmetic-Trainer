import os
import tempfile
import unittest
from unittest.mock import Mock, patch
from deletion import DeleteTrainingHistory, DeleteExports


class TestDeleteTrainingHistory(unittest.TestCase):
    def setUp(self):
        self.repository = Mock()
        self.confirm = Mock()

    def test_delete_when_user_says_yes(
        self,
    ):  # когда пользователь согласился на удаление
        # Подготовка
        self.repository.get_all_trainings.return_value = [1, 2, 3]
        self.confirm.ask.return_value = True
        deleter = DeleteTrainingHistory(self.repository, self.confirm)

        # Действие
        deleter.execute()

        # Проверка
        self.repository.delete_all_trainings.assert_called_once()  # проверяет, что метод был вызван один раз

    def test_cancel_when_user_says_no(self):  # когда пользователь отказался от удаления
        # Подготовка
        self.repository.get_all_trainings.return_value = [1, 2]
        self.confirm.ask.return_value = False
        deleter = DeleteTrainingHistory(self.repository, self.confirm)

        # Действие
        deleter.execute()

        # Проверка
        self.repository.delete_all_trainings.assert_not_called()


class TestDeleteExports(
    unittest.TestCase
):  # проверяет удаление экспортированных файлов
    def setUp(self):
        self.repository = Mock()
        self.confirm = Mock()

    def test_delete_exports_when_confirmed(self):  # удаление файлов после подтверждения
        # Подготовка
        with tempfile.TemporaryDirectory() as temp_dir:  # создается временная папка. п+после завершения теста удаляется
            export_dir = os.path.join(temp_dir, "exports")
            os.makedirs(export_dir)
            with open(os.path.join(export_dir, "test.json"), "w") as file:
                file.write("{}")
            self.confirm.ask.return_value = True
            deleter = DeleteExports(self.repository, self.confirm)

            # Действие
            with patch("deletion.os.path.abspath", return_value=export_dir):
                deleter.execute()

            # Проверка
            self.assertEqual(os.listdir(export_dir), [])
            self.repository.delete_all_exports.assert_called_once()

    def test_empty_exports(self):  # когда папка экспортов пустая
        # Подготовка
        with tempfile.TemporaryDirectory() as temp_dir:
            export_dir = os.path.join(temp_dir, "exports")
            os.makedirs(export_dir)
            deleter = DeleteExports(self.repository, self.confirm)

            # Действие
            with patch("deletion.os.path.abspath", return_value=export_dir):
                deleter.execute()

            # Проверка
            self.repository.delete_all_exports.assert_called_once()
            self.confirm.ask.assert_not_called()


if __name__ == "__main__":
    unittest.main()
