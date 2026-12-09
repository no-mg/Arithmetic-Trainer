import csv
import json
import unittest
import xml.etree.ElementTree as ET
import yaml
from adapters import (
    ResultsAdapter,
    JSONExporter,
    CSVExporter,
    XMLExporter,
    YAMLExporter,
)
import os


class TestExporters(unittest.TestCase):
    def setUp(
        self,
    ):  # подготавливает исходные данные, которые будут использоваться во всех тестах
        self.data = [
            {
                "question": "2 + 2",
                "correct_answer": 4,
                "user_answer": 4,
                "correct": True,
            },
            {
                "question": "3 + 3",
                "correct_answer": 6,
                "user_answer": 5,
                "correct": False,
            },
        ]

    def test_json(self):  # проверяет сохранение результатов в формате json
        # Действие
        filename = ResultsAdapter(JSONExporter()).save(self.data)
        # Проверка
        with open(filename, encoding="utf-8") as file:
            exported = json.load(file)

        self.assertEqual(exported, self.data)
        os.remove(filename)  # удаляет временный файл

    def test_csv(self):  # проверяет сохранение результатов в формате csv
        # Действие
        filename = ResultsAdapter(CSVExporter()).save(self.data)
        # Проверка
        with open(filename, encoding="utf-8-sig", newline="") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(len(rows), 2)  # проверяет количество записей (нужно 2)
        self.assertEqual(
            rows[0]["question"], "2 + 2"
        )  # проверяет, что в первой строке csv находится вопрос
        os.remove(filename)

    def test_xml(self):  # проверяет сохранение результатов в формате xml
        # Действие
        filename = ResultsAdapter(XMLExporter()).save(self.data)
        # Проверка
        root = ET.parse(filename).getroot()
        # проверяем имя тега
        self.assertEqual(root.tag, "results")
        # првоеряем значение поля
        self.assertEqual(root.find("result/question").text, "2 + 2")
        self.assertEqual(root.find("result/correct").text, "True")
        os.remove(filename)

    def test_yaml(self):  # проверяет сохранение результатов в формате yaml
        # Действие
        filename = ResultsAdapter(YAMLExporter()).save(self.data)
        # Проверка
        with open(filename, encoding="utf-8") as file:
            exported = yaml.safe_load(file)
        self.assertEqual(exported, self.data)
        os.remove(filename)

    def test_unique_filenames(
        self,
    ):  # проверяет, что экспортер создает файлы с уникальными именами
        # Подготовка
        exporter = JSONExporter()
        # Действие
        first = exporter.publish(self.data)
        second = exporter.publish(self.data)
        # Проверка
        self.assertNotEqual(first, second)
        os.remove(first)
        os.remove(second)


if __name__ == "__main__":
    unittest.main()
