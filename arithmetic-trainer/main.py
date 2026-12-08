from levels import (
    Easy,
    Medium,
    Hard,
    ExperiencedEasy,
    ExperiencedMedium,
    ExperiencedHard,
)
from builder import TrainingBuilder, TrainingDirector
from validation import build
from stats import Statistics, CachedStats
from output import Report, TextFormatter, SimpleFormatter, ConsoleOutput, FileOutput
from adapters import ResultsAdapter, JSONExporter, CSVExporter
from database import create_tables
from repository import TrainingRepository
from exformatters import SimpleExportFormatter, FullExportFormatter


def ask_number(
    message,
):  # запрашивает у пользователя кол-во заданий + проверяет введенное значение
    while (
        True
    ):  # бесконечный цикл, чтобы программа продолжала запрашивать число, пока не будет введено подходящее значение
        try:
            number = int(input(message))
            if number > 0 and number <= 50:
                return number
            print("Введите число от 1 до 50")
        except ValueError:
            print("Нужно ввести целое число")


def choose_level():  # позволяет пользователю выбрать уровень сложности
    print("\nВыберите категорию:")
    print("1 - Новичок")
    print("2 - Бывалый")
    category = input("Ваш выбор: ")
    if category == "1":
        print("\nВыберите уровень:")
        print("1 - Легкий")
        print("2 - Средний")
        print("3 - Сложный")

        choice = input("Ваш выбор: ")

        if choice == "1":
            return Easy(), "Новичок - Легкий"
        elif choice == "2":
            return Medium(), "Новичок - Средний"
        elif choice == "3":
            return Hard(), "Новичок - Сложный"

    elif category == "2":
        print("\nВыберите уровень:")
        print("1 - Легкий")
        print("2 - Средний")
        print("3 - Сложный")

        choice = input("Ваш выбор: ")

        if choice == "1":
            return ExperiencedEasy(), "Бывалый - Легкий"
        elif choice == "2":
            return ExperiencedMedium(), "Бывалый - Средний"
        elif choice == "3":
            return ExperiencedHard(), "Бывалый - Сложный"

    print("Неверный выбор")
    return choose_level()


def show_report(stats):  # отвечает за выбор формата отчета и способ его вывода
    print("\nВыберите формат отчета:")
    print("1 - Полный отчет")
    print("2 - Краткий отчет")
    choice = input("Ваш выбор: ")
    if choice == "1":
        formatter = TextFormatter()
    elif choice == "2":
        formatter = SimpleFormatter()
    else:
        print("Неверный выбор")
        return show_report(stats)
    print("\nКуда вывести отчет?")
    print("1 - В консоль")
    print("2 - В текстовый файл")
    output_choice = input("Ваш выбор: ")
    if output_choice == "1":
        output = ConsoleOutput()
    elif output_choice == "2":
        output = FileOutput()
    else:
        print("Неверный выбор")
        return show_report(stats)
    report = Report(formatter, output)
    filename = report.display(stats)
    if output_choice == "2":
        print("Отчёт сохранен в", filename)


def export_results(results):  # экспортирует результаты тренировки в CSV или JSON
    print("\nСохранить результаты?")
    print("1 - JSON")
    print("2 - CSV")
    print("3 - Не сохранять")
    choice = input("Ваш выбор: ")
    if choice == "3":
        print("Сохранение пропущено")
        return
    elif choice == "1" or choice == "2":  # выбор подробности отчета снизу
        while True:
            print("\nВыберите формат:")
            print("1 - Краткий")
            print("2 - Полный")
            format_choice = input("Ваш выбор: ")
            if format_choice == "1":
                formatter = SimpleExportFormatter()
                break
            elif format_choice == "2":
                formatter = FullExportFormatter()
                break
            else:
                print("Неверный выбор")
        data = formatter.format(
            results
        )  # вызывает метод выбранного форматировщика, преобразует в список словарей
        if choice == "1":
            adapter = ResultsAdapter(JSONExporter())
        else:
            adapter = ResultsAdapter(CSVExporter())
        filename = adapter.save(data)
        print("Результаты сохранены в", filename)
    else:
        print("Неверный выбор. Попробуйте еще раз.")
        return export_results(results)


def start_training(
    repository,
):  # проведение тренировки/сохранение результатов тренировки в БД
    level, name = choose_level()  # вызывает функцию выбора уровня
    count = ask_number("Количество заданий: ")  # запрашивает кол-во заданий
    builder = TrainingBuilder(level)
    director = TrainingDirector(builder)
    training = director.construct_training(count)
    validator = build()
    results = []
    print("\nНачинаем тренировку!")
    for task in training:  # перебираем задания тренировочной сессии
        print("\nПример: ", task.question)
        while (
            True
        ):  # цикл, который повторяет ввод ответа, пока пользователь не введет значение, прошедшее проверки
            answer = input("Ваш ответ: ")
            message, result = validator.check(task, answer)
            print(message)
            if result is not None:
                results.append(result)
                break
    print("\nТренировка завершена!")
    stats = Statistics(results)
    stats = CachedStats(stats).calculate()
    show_report(stats)
    training_id = repository.save_training(name, results)
    print("\nТренировка сохранена!")
    print("Номер тренировки: ", training_id)
    export_results(results)


def show_history(repository):  # отвечает за просмотр истории тренировок
    trainings = (
        repository.get_all_trainings()
    )  # получает все сохраненные тренировки из БД
    if not trainings:  # проверка пустой ли список тренировок
        print("\nИстория пока пуста.")
        return
    print("\nИстория тренировок:")
    for training in trainings:  # перебор всех полученных тренировок
        print(
            "Номер:",
            training.id,
            "* Дата:",
            training.date,
            "* Уровень:",
            training.level,
            "* Заданий:",
            training.total,
            "* Процент правильных ответов:",
            training.percent,
            "%",
        )


def main():  # главная функция программы
    create_tables()  # создает необходимые таблицы БД, если их еще нет
    repository = TrainingRepository()  # сохраняет тренировки + история
    while (
        True
    ):  # бесконечный цикл главного меню, чтобы после тренировки пользователь не выходил из программы сразу же
        print("\nМАТЕМАТИЧЕСКИЙ ТРЕНАЖЕР")
        print("1 - Начать тренировку")
        print("2 - История тренировок")
        print("3 - Выход из тренажера")
        choice = input("Ваш выбор: ")
        if choice == "1":
            start_training(repository)
        elif choice == "2":
            show_history(repository)
        elif choice == "3":
            print("Пока-пока")
            break
        else:
            print("Неверный выбор.")


if __name__ == "__main__":  # определение точки входа
    main()
