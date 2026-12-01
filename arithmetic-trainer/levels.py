from abc import ABC, abstractmethod

class LevelStrategy(ABC):
    @abstractmethod
    def number_range(self):
        pass
    @abstractmethod
    def operations(self):
        pass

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