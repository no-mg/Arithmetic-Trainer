from random import choice
from tasks import (
    PlusCreator,
    MinusCreator,
    MultCreator,
    DivCreator
)
from session import TrainingSession

#класс для сборки тренировки
class TrainingBuilder:
    def __init__(self, level, task_count): #уровень сложности + количество заданий
        self.level = level
        self.task_count = task_count

    def build(self): #создание готовой тренировки
        creators = {
            "+": PlusCreator(),
            "-": MinusCreator(),
            "*": MultCreator(),
            "/": DivCreator()
        }
        tasks = []
        operations = self.level.operations()
        for i in range(self.task_count):
            operation = choice(operations)
            creator = creators[operation]
            task = creator.create_task(self.level)
            tasks.append(task)
        return TrainingSession(tasks)