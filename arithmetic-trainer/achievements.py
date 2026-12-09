from abc import ABC, abstractmethod


# базовый класс достижения
class Achievement(ABC):
    def __init__(self, name, description):
        self.name = name
        self.description = description

    @abstractmethod
    def check(self, stats):
        pass


# первая тренировка
class FirstTraining(Achievement):
    def __init__(self):
        super().__init__("Первый шаг", "Завершить первую тренировку")

    def check(self, stats):
        return stats["trainings"] >= 1


# пять тренировок
class FiveTrainings(Achievement):
    def __init__(self):
        super().__init__("Пять тренировок", "Завершить 5 тренировок")

    def check(self, stats):
        return stats["trainings"] >= 5


# 50 решенных
class Marathoner(Achievement):
    def __init__(self):
        super().__init__("Марафонец", "Решить 50 примеров")

    def check(self, stats):
        return stats["tasks"] >= 50


# идеальная тренировка
class PerfectTraining(Achievement):
    def __init__(self):
        super().__init__("Идеально", "Пройти тренировку на 100%")

    def check(self, stats):
        return stats["perfect"] >= 1


# 3 идеальные тренировки
class ThreePerfects(Achievement):
    def __init__(self):
        super().__init__("Точность", "Пройти 3 тренировки на 100%")

    def check(self, stats):
        return stats["perfect"] >= 3


# 10 тренировок
class ExperiencedMath(Achievement):
    def __init__(self):
        super().__init__("Опытный математик", "Завершить 10 тренировок")

    def check(self, stats):
        return stats["trainings"] >= 10


# первый экспорт отчета
class FirstExport(Achievement):
    def __init__(self):
        super().__init__("Первый отчет", "Первый раз сохранить отчет")

    def check(self, stats):
        return stats["exports"] >= 1


# пять экспортов
class FiveExports(Achievement):
    def __init__(self):
        super().__init__("Документалист", "Сохранить 5 отчетов")

    def check(self, stats):
        return stats["exports"] >= 5


# первый экспорт в JSON
class FirstJSONExport(Achievement):
    def __init__(self):
        super().__init__("Любитель JSON", "Первый раз сохранить файл JSON")

    def check(self, stats):
        return stats["json"] >= 1


# первый экспорт в XML
class FirstXMLExport(Achievement):
    def __init__(self):
        super().__init__("XML-мастер", "Первый раз сохранить файл XML")

    def check(self, stats):
        return stats["xml"] >= 1


# первый экспорт в YAML
class FirstYAMLExport(Achievement):
    def __init__(self):
        super().__init__("YAML-мастер", "Первый раз сохранить файл YAML")

    def check(self, stats):
        return stats["yaml"] >= 1


# первый экспорт в CSV
class FirstCSVExport(Achievement):
    def __init__(self):
        super().__init__("Табличный гений", "Первый раз сохранить файл CSV")

    def check(self, stats):
        return stats["csv"] >= 1


# менеджер достижений
class AchievementManager:

    def __init__(self, repository):
        self.repository = repository

        self.achievements = [
            FirstTraining(),
            FiveTrainings(),
            Marathoner(),
            PerfectTraining(),
            ThreePerfects(),
            ExperiencedMath(),
            FirstExport(),
            FiveExports(),
            FirstJSONExport(),
            FirstXMLExport(),
            FirstYAMLExport(),
            FirstCSVExport(),
        ]

    def get_statistics(self):
        # получаем все тренировки
        trainings = self.repository.get_all_trainings()
        exports = self.repository.get_all_exports()
        # считаем общее количество тренировок
        total_trainings = len(trainings)
        total_exports = len(exports)

        total_tasks = 0
        for t in trainings:
            total_tasks += t.total

        # считаемколичество задач
        total_tasks = 0
        for t in trainings:
            total_tasks += t.total

        # считаем количество тренировок выполненных на 100 проц
        perfect = 0
        for t in trainings:
            if t.percent == 100:
                perfect += 1

        json_count = 0
        csv_count = 0
        xml_count = 0
        yaml_count = 0

        for e in exports:
            if e.format == "JSON":
                json_count += 1
            elif e.format == "CSV":
                csv_count += 1
            elif e.format == "XML":
                xml_count += 1
            elif e.format == "YAML":
                yaml_count += 1

        # формируем словарь со статой
        return {
            "trainings": total_trainings,
            "tasks": total_tasks,
            "perfect": perfect,
            "exports": total_exports,
            "json": json_count,
            "csv": csv_count,
            "xml": xml_count,
            "yaml": yaml_count,
        }

    def show_achievements(self):
        stats = self.get_statistics()

        print("\nТвои достижения, котик = ^ з ^ =\n")

        for achievement in self.achievements:
            if achievement.check(stats):
                print("[Получено]", achievement.name, "-", achievement.description)
            else:
                print("[Закрыто]", achievement.name, "-", achievement.description)
