import math


class Circle:
    def __init__(self, x, y, r):
        self.x = x
        self.y = y

        assert r > 0, "Радіус має бути позитивним числом!"
        self.r = r

    def length(self):
        """Повертає довжину кола."""
        return 2 * math.pi * self.r

    def square(self):
        """Повертає площу кола."""
        return math.pi * self.r ** 2

    def set_r(self, r):
        """Встановлює радіус кола."""
        assert r > 0, "Радіус має бути позитивним числом!"
        self.r = r


c = Circle(3, 4, 1)

print(c.length(), c.square())
# 6.283185307179586 3.141592653589793

c.set_r(-1)