import math


class Figure:
    def __init__(self, name: str):
        self.name = name

    def area(self) -> float:
        return 0.0

    def __str__(self) -> str:
        return f"{self.name}: площадь {self.area():.2f}"


class Rect(Figure):
    def __init__(self, width: float, height: float):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Circle(Figure):
    def __init__(self, radius: float):
        super().__init__("Круг")
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2


figures = [Rect(3, 4), Circle(2), Rect(5, 3)]
total = 0.0

for figure in figures:
    print(figure)
    total += figure.area()

print(f"Общая площадь: {total:.2f}")