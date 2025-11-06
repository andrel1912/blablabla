# rectangle.py
from shape import Shape

class Rectangle(Shape):
    def __init__(self, x=0, y=0, width=1, height=1):
        super().__init__(x, y)
        if width <= 0 or height <= 0:
            raise ValueError("Bredd och höjd måste vara positiva")
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def __str__(self):
        return f"Rektangel med centrum ({self.x}, {self.y}), bredd {self.width} och höjd {self.height}"
