import os


# формирование подробного отчета
class TextFormatter:
    def format(self, stats):
        return (
            f"Всего заданий: {stats['total']}\n"
            f"Правильных ответов: {stats['correct']}\n"
            f"Неправильных ответов: {stats['incorrect']}\n"
            f"Процент правильных ответов: {stats['percent']:.1f}%"
        )


# формирование краткого отчета
class SimpleFormatter:
    def format(self, stats):
        return f"{stats['correct']} правильных из {stats['total']}"


# вывод в консоль
class ConsoleOutput:
    def show(self, text):
        print(text)


# вывод в отдельный файл
class FileOutput:
    def show(self, text):
        os.makedirs("results", exist_ok=True)
        filename = "results/report.txt"
        with open(filename, "w", encoding="utf-8") as file:
            file.write(text)
        return filename


# мост между форматированием и выводом
class Report:
    def __init__(self, formatter, output):
        self.formatter = formatter
        self.output = output

    def display(self, stats):
        text = self.formatter.format(stats)  # формируем текст для отчета
        return self.output.show(text)
