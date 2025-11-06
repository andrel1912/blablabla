# circle.py
import math
from shape import Shape

class Circle(Shape):
    def __init__(self, x=0, y=0, radius=1):
        super().__init__(x, y)
        if radius <= 0:
            raise ValueError("Radien måste vara positiv")
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2

    @property
    def perimeter(self):
        return 2 * math.pi * self.radius

    def is_unit_circle(self):
        return self.radius == 1 and self.x == 0 and self.y == 0

    def __str__(self):
        return f"Cirkel med centrum ({self.x}, {self.y}) och radie {self.radius}"
