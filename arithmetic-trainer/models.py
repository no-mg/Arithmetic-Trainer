class Task:  # математическое задание
    def __init__(self, question, answer):  # принимает вопрос + правильный ответ
        self.question = question
        self.answer = answer


class Result:  # результат выполнения задания
    def __init__(
        self, task, user_answer, correct
    ):  # принимает задание + ответ пользователя + правильный ли ответ
        self.task = task
        self.user_answer = user_answer
        self.correct = correct
