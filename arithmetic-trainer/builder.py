from abc import ABC, abstractmethod
from random import choice
from tasks import (
    PlusCreator,
    MinusCreator,
    MultCreator,
    DivCreator,
    MultiOperationCreator,
)
from session import TrainingSession


# абстрактный строитель
class Builder(ABC):
    @abstractmethod
    def add_task(self):
        pass

    @abstractmethod
    def build(self):
        pass


# конкретный строитель тренировки
class TrainingBuilder(Builder):
    def __init__(self, level):
        self.level = level
        self.tasks = []

    def add_task(self):
        if hasattr(
            self.level, "operation_count"
        ):  # проверка относится ли уровень к блоку БЫВАЛЫЙ (существует ли у выбранного уровня метод operation_count)
            creator = (
                MultiOperationCreator()
            )  # нужно для генерации примеров с несколькими арифметическими действиями
            task = creator.create_task(self.level)
            if task is None:  # проверка получилось ли создать задание
                return self
        else:  # логика для блока НОВИЧОК
            creators = {
                "+": PlusCreator(),
                "-": MinusCreator(),
                "*": MultCreator(),
                "/": DivCreator(),
            }
            operations = (
                self.level.operations()
            )  # получает список операций разрешенных для выбранного уровня
            operation = choice(
                operations
            )  # случайно выбирает одну операцию из полученного списка
            creator = creators[
                operation
            ]  # по знаку получаем нужного создателя из словаря
            task = creator.create_task(self.level)  # вызывает метод создания задания
        self.tasks.append(task)  # добавляет созданное задание в список
        return self  # возвращает теущий объект

    def build(self):
        return TrainingSession(
            list(self.tasks)
        )  # создает объект TrainingSession и передает  список заданий


# директор управляющий процессом сборки
class TrainingDirector:
    def __init__(self, builder):
        self.builder = builder

    def construct_training(self, task_count):  # управляет процессом сборки тренировки
        for i in range(task_count):
            self.builder.add_task()
        return self.builder.build()
