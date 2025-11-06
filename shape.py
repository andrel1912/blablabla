# shape.py
from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    @property
    @abstractmethod
    def area(self):
        pass

    @property
    @abstractmethod
    def perimeter(self):
        pass

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    # Jämförelser baserat på area
    def __eq__(self, other):
        return self.area == other.area

    def __lt__(self, other):
        return self.area < other.area

    def __le__(self, other):
        return self.area <= other.area

    def __gt__(self, other):
        return self.area > other.area

    def __ge__(self, other):
        return self.area >= other.area
