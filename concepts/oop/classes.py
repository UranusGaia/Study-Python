from __future__ import annotations
from typing import Iterator

# --- dunder methods ---
class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> Vector:
        return Vector(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__   # scalar * vector

    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5

    def __bool__(self) -> bool:
        return abs(self) != 0

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __iter__(self) -> Iterator[float]:
        yield self.x
        yield self.y

    def __len__(self) -> int:
        return 2

    def __getitem__(self, idx: int) -> float:
        return (self.x, self.y)[idx]

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)
print(3 * v1)
print(abs(v2))
print(list(v1))
x, y = v1        # unpacking via __iter__
print(x, y)
print({v1, v2})  # hashable


# --- property ---
class Circle:
    def __init__(self, radius: float) -> None:
        self._radius = radius

    @property
    def radius(self) -> float:
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        if value < 0:
            raise ValueError(f"radius must be non-negative, got {value}")
        self._radius = value

    @property
    def area(self) -> float:
        import math
        return math.pi * self._radius ** 2

    @property
    def diameter(self) -> float:
        return self._radius * 2

    @diameter.setter
    def diameter(self, value: float) -> None:
        self.radius = value / 2

c = Circle(5)
c.radius = 10
c.diameter = 6
print(c.radius, c.area)


# --- __slots__: reduces memory, prevents arbitrary attributes ---
class Compact:
    __slots__ = ("x", "y")
    def __init__(self, x: float, y: float) -> None:
        self.x = x; self.y = y

c2 = Compact(1, 2)
# c2.z = 3  # AttributeError


# --- class methods and static methods ---
class Date:
    def __init__(self, year: int, month: int, day: int) -> None:
        self.year = year; self.month = month; self.day = day

    @classmethod
    def from_string(cls, s: str) -> Date:
        year, month, day = map(int, s.split("-"))
        return cls(year, month, day)

    @staticmethod
    def is_leap(year: int) -> bool:
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def __repr__(self) -> str:
        return f"Date({self.year}, {self.month}, {self.day})"

d = Date.from_string("2024-03-15")
print(d, Date.is_leap(2024))
