import unittest
from unittest.mock import Mock
from achievements import (
    AchievementManager,
    FirstTraining,
    FiveTrainings,
    Marathoner,
    PerfectTraining,
    ThreePerfects,
    ExperiencedMath,
    FirstExport,
    FiveExports,
    FirstJSONExport,
    FirstXMLExport,
    FirstYAMLExport,
    FirstCSVExport,
)


class TestAchievements(unittest.TestCase):

    def setUp(self):
        # Подготовка
        self.repository = Mock()

        self.trainings = [
            Mock(total=10, percent=100),
            Mock(total=10, percent=100),
            Mock(total=10, percent=80),
            Mock(total=10, percent=90),
            Mock(total=10, percent=100),
        ]

        self.exports = [
            Mock(format="JSON"),
            Mock(format="JSON"),
            Mock(format="CSV"),
            Mock(format="XML"),
            Mock(format="YAML"),
        ]

        self.repository.get_all_trainings.return_value = self.trainings
        self.repository.get_all_exports.return_value = self.exports

        self.manager = AchievementManager(self.repository)

    def test_get_statistics(
        self,
    ):  # подсчитывает количество тренировок/заданий/идеальных тренировок и экспортов по форматам
        # Действие
        stats = self.manager.get_statistics()

        # Проверка
        self.assertEqual(stats["trainings"], 5)
        self.assertEqual(stats["tasks"], 50)
        self.assertEqual(stats["perfect"], 3)
        self.assertEqual(stats["exports"], 5)
        self.assertEqual(stats["json"], 2)
        self.assertEqual(stats["csv"], 1)
        self.assertEqual(stats["xml"], 1)
        self.assertEqual(stats["yaml"], 1)

    def test_first_training(
        self,
    ):  # проверяет получение достижения за первую тренировку
        # Подготовка
        achievement = FirstTraining()

        # Проверка
        self.assertTrue(achievement.check({"trainings": 1}))
        self.assertFalse(achievement.check({"trainings": 0}))

    def test_five_trainings(self):  # проверяет получение достижения за пять тренировок
        achievement = FiveTrainings()

        self.assertTrue(achievement.check({"trainings": 5}))
        self.assertFalse(achievement.check({"trainings": 4}))

    def test_marathoner(self):  # проверяет получение достижения за 50 решённых заданий
        achievement = Marathoner()

        self.assertTrue(achievement.check({"tasks": 50}))
        self.assertFalse(achievement.check({"tasks": 49}))

    def test_perfect_training(
        self,
    ):  # проверяет получение достижения за одну идеальную тренировку
        achievement = PerfectTraining()

        self.assertTrue(achievement.check({"perfect": 1}))
        self.assertFalse(achievement.check({"perfect": 0}))

    def test_three_perfects(
        self,
    ):  # проверяет получение достижения за три идеальные тренировки
        achievement = ThreePerfects()

        self.assertTrue(achievement.check({"perfect": 3}))
        self.assertFalse(achievement.check({"perfect": 2}))

    def test_experienced_math(
        self,
    ):  # проверяет получение достижения за десять тренировок
        achievement = ExperiencedMath()

        self.assertTrue(achievement.check({"trainings": 10}))
        self.assertFalse(achievement.check({"trainings": 9}))

    def test_first_export(self):  # проверяет получение достижения за первый экспорт
        achievement = FirstExport()

        self.assertTrue(achievement.check({"exports": 1}))
        self.assertFalse(achievement.check({"exports": 0}))

    def test_five_exports(self):  # проверяет получение достижения за пять экспортов
        achievement = FiveExports()

        self.assertTrue(achievement.check({"exports": 5}))
        self.assertFalse(achievement.check({"exports": 4}))

    def test_first_json_export(
        self,
    ):  # проверяет получение достижения за первый экспорт в JSON
        achievement = FirstJSONExport()

        self.assertTrue(achievement.check({"json": 1}))
        self.assertFalse(achievement.check({"json": 0}))

    def test_first_xml_export(
        self,
    ):  # проверяет получение достижения за первый экспорт в XML
        achievement = FirstXMLExport()

        self.assertTrue(achievement.check({"xml": 1}))
        self.assertFalse(achievement.check({"xml": 0}))

    def test_first_yaml_export(
        self,
    ):  # проверяет получение достижения за первый экспорт в YAML
        achievement = FirstYAMLExport()

        self.assertTrue(achievement.check({"yaml": 1}))
        self.assertFalse(achievement.check({"yaml": 0}))

    def test_first_csv_export(
        self,
    ):  # проверяет получение достижения за первый экспорт в CSV
        achievement = FirstCSVExport()

        self.assertTrue(achievement.check({"csv": 1}))
        self.assertFalse(achievement.check({"csv": 0}))

    def test_show_achievements(self):  # проверяет вывод достижений без ошибок
        # проверяем что достижения выводятся без ошибок
        self.manager.show_achievements()


if __name__ == "__main__":
    unittest.main()
