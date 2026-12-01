from abc import ABC, abstractmethod
from random import randint
from models import Task

class TaskCreator(ABC):
    @abstractmethod
    def create_task(self, level):
        pass

class PlusCreator(TaskCreator):
    def create_task(self, level):
        min, max = level.number_range()
        a = randint(min, max)
        b = randint(min, max)
        return Task(f"{a} + {b}", a + b)

class MinusCreator(TaskCreator):
    def create_task(self, level):
        min, max = level.number_range()
        a = randint(min, max)
        b = randint(min, max)
        return Task(f"{a} - {b}", a - b)

class MultCreator(TaskCreator):
    def create_task(self, level):
        min, max = level.number_range()
        a = randint(min, max)
        b = randint(min, max)
        return Task(f"{a} * {b}", a * b)

class DivCreator(TaskCreator):
    def create_task(self, level):
        min, max = level.number_range()
        a = randint(min, max)
        b = randint(min, max)
        answer = a
        count = a * b
        return Task(f"{count} / {b}", answer)