# расчет статистики тренировки
class Statistics:
    def __init__(self, results):  # принимает список результатов
        self.results = results

    def calculate(self):  # расчет статистики
        total = len(self.results)  # общее кол-во задач
        correct = 0
        for result in self.results:  # все результаты перебираем
            if result.correct:
                correct += 1
        incorrect = total - correct
        if total > 0:  # процент правильных рассчитыааем
            percent = correct / total * 100
        else:
            percent = 0
        # возвращаем статистику в виде словаря
        return {
            "total": total,
            "correct": correct,
            "incorrect": incorrect,
            "percent": percent,
        }


# кэширующий прокси для класса статистики
class CachedStats:
    def __init__(self, statistics):  # принимает объект статистики
        self.statistics = statistics
        self.result = None  # кэш изначально ПУСТОЙ

    def calculate(self):  # получаем статистику с кэшированием
        if self.result is None:
            self.result = (
                self.statistics.calculate()
            )  # если результата расчета нет, то делаем расчет
        return self.result
