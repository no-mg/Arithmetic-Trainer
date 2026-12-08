from abc import ABC, abstractmethod


class LevelStrategy(ABC):
    @abstractmethod
    def number_range(self):
        pass

    @abstractmethod
    def operations(self):
        pass


# для блока НОВИЧОК
class Easy(LevelStrategy):
    def number_range(self):
        return 1, 10

    def operations(self):
        return ["+", "-"]


class Medium(LevelStrategy):
    def number_range(self):
        return 1, 50

    def operations(self):
        return ["+", "-", "*"]


class Hard(LevelStrategy):
    def number_range(self):
        return 1, 100

    def operations(self):
        return ["+", "-", "*", "/"]


# для блока БЫВАЛЫЙ
class ExperiencedEasy(Easy):
    def operation_count(self):
        return 2

    def parentheses(self):
        return True


class ExperiencedMedium(Medium):
    def operation_count(self):
        return 3

    def parentheses(self):
        return True


class ExperiencedHard(Hard):
    def operation_count(self):
        return 4

    def parentheses(self):
        return True
