import unittest
from models import Task, Result
from stats import Statistics, CachedStats


class TestStatistics(unittest.TestCase):
    def setUp(self):
        self.results = [
            Result(Task("2 + 2", 4), 4, True),
            Result(Task("3 + 3", 6), 5, False),
            Result(Task("4 + 1", 5), 5, True),
        ]

    def test_calculate_statistics(self):  # проверяет правильность расчета статистики
        # Подготовка
        stats = Statistics(self.results)
        # Действие
        result = stats.calculate()
        # Проверка
        self.assertEqual(result["total"], 3)
        self.assertEqual(result["correct"], 2)
        self.assertEqual(result["incorrect"], 1)
        self.assertAlmostEqual(result["percent"], 66.67, places=1)

    def test_empty_statistics(
        self,
    ):  # проверяет работу статистики когда результатов нет
        # Подготовка
        stats = Statistics([])
        # Действие
        result = stats.calculate()
        # Проверка
        self.assertEqual(result["total"], 0)
        self.assertEqual(result["correct"], 0)
        self.assertEqual(result["incorrect"], 0)
        self.assertEqual(result["percent"], 0)

    def test_cached_statistics(
        self,
    ):  # проверяет повторное использование уже полученного результата
        # Подготовка
        stats = Statistics(self.results)
        cached = CachedStats(stats)
        # Действие
        result = cached.calculate()
        # Проверка
        self.assertEqual(result, cached.calculate())


if __name__ == "__main__":
    unittest.main()
