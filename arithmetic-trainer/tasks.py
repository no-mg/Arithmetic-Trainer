from abc import ABC, abstractmethod
from random import randint, choice
import ast
import operator
from fractions import Fraction  # нужен для работы с дробями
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


# вычисляет математическое выражение для блока БЫВАЛЫЙ и возвращает правильный ответ
def calculate_expression(expression):
    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    def calculate(
        node,
    ):  # вложенная функция, которая разбирает математическое выражение на части и вычисляет их. node один элемент дерева которое создал ast
        if isinstance(
            node, ast.Expression
        ):  # проверяет является ли элемент общим выражением
            return calculate(node.body)
        if (
            isinstance(node, ast.Constant) and type(node.value) is int
        ):  # проверяет является ли элемент целым числом
            return Fraction(
                node.value
            )  # преобразует в Fraction чтобы выполнить точные вычисления

        if isinstance(
            node, ast.BinOp
        ):  # проверяет является ли элемент арифметической операцией между двумя частями выраженияя
            operation = operations.get(type(node.op))  # ищет эту операцию в словаре

            if (
                operation is None
            ):  # если операция не поддерживается, то вычисление прекращается
                return None

            left = calculate(node.left)
            right = calculate(node.right)

            if (
                left is None or right is None
            ):  # проверяет удалось ли вычислить обе части выражения
                return None

            if (
                isinstance(node.op, ast.Div) and right == 0
            ):  # проверяет не происходит ли деление на ноль
                return None

            return operation(
                left, right
            )  # если все проверки пройдены, то выполняет наденную операцию и возвращает результат

        return None  # если не подходит ни под одну из проверок

    try:
        tree = ast.parse(
            expression, mode="eval"
        )  # разбирает строку с математическим выражением и получает дерево
        result = calculate(tree)
    except (
        SyntaxError,
        ZeroDivisionError,
        TypeError,
    ):  # еслио время выполнениявозникла одна из ошибок, товозвращаем None
        return None

    if result is None:  # проверяет удалось ли вычислить
        return None

    if result.denominator != 1:  # проверяет является ли результат целым числом
        return None

    return result.numerator  # если проверки пройдены, то возвращает правильный ответ


# создатель примеров с несколькими действиями
class MultiOperationCreator(TaskCreator):
    def create_task(self, level):  # создает одно задание
        min_value, max_value = (
            level.number_range()
        )  # получает минимательное и максимальное число для выбранного уровня
        operations = level.operations()  # получает список разрешенный операций
        operation_count = (
            level.operation_count()
        )  # получает количество доступных действий

        for attempt in range(
            100
        ):  # запускат до 100 попыток создать подходчщее задание, чтобы случайно не получился пример с неподходящим ответом
            numbers = []  # пустой список для случайных чисел

            for i in range(
                operation_count + 1
            ):  # чисел нужно на одно больше чем действий
                number = randint(
                    min_value, max_value
                )  # создает случайное число в пределах
                numbers.append(number)

                selected_operations = (
                    []
                )  # пустой список для случайных математических действий

            for i in range(
                operation_count
            ):  # повторяет выбор действия столько раз сколько должно быть в примере
                operation = choice(operations)  # случайное действие из доступных
                selected_operations.append(operation)

                expression = str(
                    numbers[0]
                )  # начинает составлять пример с первого числа и превращает в текст для удобства добавления знаков и чисел
            for i in range(operation_count):
                expression += f" {selected_operations[i]} {numbers[i + 1]}"

            if level.parentheses():  # проверяет нужны ли скобки на выбранном уровне
                expression = ParenthesesCreator.add_parentheses(expression)

            answer = calculate_expression(expression)  # вычисляет пример и сохраняет

            if (
                answer is not None
            ):  # проверяет удалось ли выилить пример и подходит ли ответ
                return Task(expression, answer)

        print(
            "Ошибка: не удалось создать корректное выражение."
        )  # все 100 попыток не подошли
        return None


# создатель примеров со скобками
class ParenthesesCreator:
    @staticmethod
    def add_parentheses(
        expression,
    ):  # создает метод, принимающий готовое выражение и добавляет скобки в него
        parts = (
            expression.split()
        )  # разделчет выражение на отдельные элементы и записывает в список
        operation_positions = (
            []
        )  # пустой список для записи позиций математических операций
        for i in range(len(parts)):  # пытается найти математические операции
            if parts[i] in ["+", "-", "*", "/"]:
                operation_positions.append(i)

        if not operation_positions:  # проверяет нашлись ли операции
            return expression
        start = choice(
            range(len(operation_positions))
        )  # НАЧАЛО. случайно выбирает одну из найденных операций, чтобы заключить выражение в скобки
        end = choice(
            range(start, len(operation_positions))
        )  # КОНЕЦ. случайно выбирает одну из найденных операций, чтобы заключить выражение в скобки
        first_number_index = (
            operation_positions[start] - 1
        )  # находит позицию числа перед выбранной начальной позицией. Перед этим числом будет поставлена открывающая скобка
        last_number_index = (
            operation_positions[end] + 1
        )  # находит позицию числа перед выбранной начальной позицией. Перед этим числом будет поставлена закрывающая скобка
        parts.insert(first_number_index, "(")
        parts.insert(last_number_index + 2, ")")
        return " ".join(parts)
