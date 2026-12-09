from models import Result


# базовый обработчик проверки
class BaseCheck:
    def __init__(self):
        self.next_check = None  # ссылка на следующий обработчик

    def set_next(self, check):  # установка следующего обработчика
        self.next_check = check

    def check(self, task, answer):  # передача проверки дальше
        if self.next_check:
            return self.next_check.check(task, answer)


# проверка на пустой ответ
class EmptyCheck(BaseCheck):
    def check(self, task, answer):  # переопределение метода проверки
        if answer.strip() == "":  # проверка нет ли только пробелов
            return "Вы не ввели ответ", None
        return super().check(task, answer)  # если не пустой, передаем дальше


# проверка на целое число
class NumberCheck(BaseCheck):
    def check(self, task, answer):  # пытаемся преобразовать ответ в целое число
        try:
            user_answer = int(answer)
        except ValueError:  # если не удалось, возвращаем сообщение об ошибке
            return "Нужно ввести целое число", None
        return super().check(task, user_answer)  # передаем дальше


# проверка на правильность ответа
class CorrectCheck(BaseCheck):
    def check(self, task, answer):
        if answer == task.answer:  # сравнение ответа пользователя и правильного
            result = Result(task, answer, True)
            return "Правильно!", result
        else:
            result = Result(task, answer, False)
            return "Неправильно(((", result


def build():  # создание и соединение обработчиков
    empty = EmptyCheck()
    number = NumberCheck()
    correct = CorrectCheck()
    empty.set_next(number)  # соединяем 1 и 2 проверки
    number.set_next(correct)  # соединяем 2 и 3 проверки
    return empty  # начало цепочки возвращаем
