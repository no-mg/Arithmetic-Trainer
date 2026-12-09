# тренировочная сессия
class TrainingSession:
    def __init__(self, tasks):  # принимает список заданий
        self.tasks = tasks
        self.index = 0

    def __iter__(self):  # запускает перебор заданий
        self.index = 0
        return self

    def __next__(self):  # получаем следующее заданиие
        if self.index >= len(self.tasks):  # проверка закончились ли задания
            raise StopIteration
        task = self.tasks[self.index]
        self.index += 1
        return task
