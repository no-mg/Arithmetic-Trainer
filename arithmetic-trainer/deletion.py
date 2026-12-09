import os
import shutil
from abc import ABC, abstractmethod


# проверка подтверждения
class Confirmation:

    def ask(self, message):
        # пока пользователь не даст норм ответ
        while True:
            answer = input(f"{message} (да/нет): ").strip().lower()

            if answer in ("да", "if", "yes"):
                return True

            elif answer in ("нет", "ytn", "no"):
                return False

            print("Введите да/yes или нет/no")


# общий интерфеис команд удаления
class DeletionCommand(ABC):

    @abstractmethod
    def execute(self):
        pass


# удаление истории тренировок
class DeleteTrainingHistory(DeletionCommand):

    def __init__(self, repository, confirmation):
        self.repository = repository
        self.confirmation = confirmation

    def execute(self):
        trainings = self.repository.get_all_trainings()

        if not trainings:
            print("\nИстория тренировок уже пуста.")
            return

        print(f"Сейчас сохранено тренировок: {len(trainings)}.")

        if self.confirmation.ask(
            "Вы уверены, что хотите удалить всю историю тренировок?"
        ):
            self.repository.delete_all_trainings()
            print("История тренировок удалена.")
        else:
            print("Удаление отменено.")


# удаление экспортов
class DeleteExports(DeletionCommand):

    def __init__(self, repository, confirmation):
        self.repository = repository
        self.confirmation = confirmation

    def execute(self):
        export_dir = os.path.abspath("exports")  # абсолютный путь к папке экспортов
        # папки нет физически
        if os.path.islink(export_dir):
            print("Удаление отменено.")
            return
        # папка пустая
        if not os.path.isdir(export_dir):
            self.repository.delete_all_exports()
            print("Папка exports не найдена.")
            return

        if not os.listdir(export_dir):
            self.repository.delete_all_exports()
            print("Папка exports уже пуста.")
            return

        if self.confirmation.ask(
            "Вы уверены, что хотите удалить все файлы из exports?"
        ):
            shutil.rmtree(export_dir)
            os.makedirs(export_dir, exist_ok=True)

            self.repository.delete_all_exports()

            print("Все файлы из exports удалены.")
        else:
            print("Удаление отменено.")


# единая точка управления удалением
class Deletion:

    def __init__(self, repository):
        confirmation = Confirmation()

        self.commands = {
            "history": DeleteTrainingHistory(repository, confirmation),
            "exports": DeleteExports(repository, confirmation),
        }

    def delete_training_history(self):
        self.commands["history"].execute()

    def delete_exports(self):
        self.commands["exports"].execute()
