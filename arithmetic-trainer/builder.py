from abc import ABC, abstractmethod
from random import choice
from tasks import (
    PlusCreator,
    MinusCreator,
    MultCreator,
    DivCreator
)
from session import TrainingSession

#абстрактный строитель
class Builder(ABC):
    @abstractmethod
    def add_task(self):
        pass

    @abstractmethod
    def build(self):
        pass

#конкретный строитель тренировки
class TrainingBuilder(Builder):
    def __init__(self, level):
        self.level = level
        self.tasks = []

    def add_task(self):
        creators = {
            "+": PlusCreator(),
            "-": MinusCreator(),
            "*": MultCreator(),
            "/": DivCreator()
        }
        operations = self.level.operations()
        operation = choice(operations)
        creator = creators[operation]
        task = creator.create_task(self.level)
        self.tasks.append(task)
        return self

    def build(self):
        return TrainingSession(list(self.tasks))

#директор, управляющий процессом сборки
class TrainingDirector:
    def __init__(self, builder):
        self.builder = builder

    def construct_training(self, task_count):
        for i in range(task_count):
            self.builder.add_task()
        return self.builder.build()