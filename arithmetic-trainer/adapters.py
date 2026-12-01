import json
import csv
import os
from datetime import datetime

#задает общий интерфейс, через который будем сохранять данные
class DataSaver: 
    def save(self, data):
        raise NotImplementedError #вызов исключения, что метод не реализован

class JSONExporter:
    def publish(self, data):
        os.makedirs("exports", exist_ok=True) #создание папки
        date = datetime.now().strftime("%d%m%Y") #получение даты
        number = 1
        while os.path.exists(f"exports/results_{date}_{number}.json"): #проверка существующих имен файлов, чтобы не перезаписать старый файл
            number += 1
        filename = f"exports/results_{date}_{number}.json"
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        return filename

class CSVExporter:
    def publish(self, data):
        os.makedirs("exports", exist_ok=True)
        date = datetime.now().strftime("%d%m%Y")
        number = 1
        while os.path.exists(f"exports/results_{date}_{number}.csv"):
            number += 1
        filename = f"exports/results_{date}_{number}.csv"
        with open(filename, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        return filename

#адаптер. вызывает метод publish() внутри save()
class ResultsAdapter(DataSaver): 
    def __init__(self, exporter):
        self.exporter = exporter

    def save(self, data):
        return self.exporter.publish(data)