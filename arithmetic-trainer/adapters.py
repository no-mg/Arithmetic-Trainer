import json
import csv
import xml.etree.ElementTree as ET
import yaml
import os
from datetime import datetime

#задает общий интерфейс, через который будем сохранять данные
class DataSaver: 
    def save(self, data):
        raise NotImplementedError #вызов исключения, что метод не реализован

#класс с общей логикой для всех экспортов
class BaseExporter:
    extension = ""

    def _create_filename(self):
        os.makedirs("exports", exist_ok=True)
        date = datetime.now().strftime("%d%m%Y")
        number = 1
        #проверяем существование файла
        while os.path.exists(
            f"exports/results_{date}_{number}.{self.extension}"
        ):
            number += 1

        return f"exports/results_{date}_{number}.{self.extension}"    

class JSONExporter(BaseExporter):
    extension = "json"
    def publish(self, data):
        filename = self._create_filename()

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        return filename

class CSVExporter(BaseExporter):
    extension = "csv"

    def publish(self, data):
        filename = self._create_filename()
        #заголовки столбцов из ключей первого элемента
        if data:
            fieldnames = list(data[0].keys())
        else:
            fieldnames = [] #без данных нет нет и заголовка
        with open(filename, "w", encoding="utf-8-sig", newline="") as file:
            if fieldnames:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)

        return filename

class XMLExporter(BaseExporter):
    extension = "xml"

    def publish(self, data):
        filename = self._create_filename()
        #корневой элемент xml
        root = ET.Element("results")
        #для каждого элемента структура xml
        for item in data:
            result_element = ET.SubElement(root, "result")
            #для каждого ключа свой элемент
            for key, value in item.items():
                field = ET.SubElement(result_element, str(key))
                field.text = str(value)

        tree = ET.ElementTree(root)
        ET.indent(tree, space="    ")
        #записываем xml в файл
        tree.write(
            filename,
            encoding="utf-8",
            xml_declaration=True)
        return filename

class YAMLExporter(BaseExporter):
    extension = "yaml"

    def publish(self, data):
        filename = self._create_filename()
        with open(filename, "w", encoding="utf-8") as file:
            yaml.safe_dump(
                data,
                file,
                allow_unicode=True,
                sort_keys=False
            )
        return filename  

#адаптер. вызывает метод publish() внутри save()
class ResultsAdapter(DataSaver): 
    def __init__(self, exporter):
        self.exporter = exporter

    def save(self, data):
        return self.exporter.publish(data)