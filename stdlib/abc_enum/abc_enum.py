from abc import ABC, abstractmethod
from enum import Enum, Flag, auto, StrEnum, IntEnum

# --- ABC ---
class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...

    def describe(self) -> str:   # concrete method
        return f"{type(self).__name__}: area={self.area():.2f}"

class Circle(Shape):
    def __init__(self, r: float):
        self.r = r
    def area(self)      -> float: return 3.14159 * self.r ** 2
    def perimeter(self) -> float: return 2 * 3.14159 * self.r

class Rectangle(Shape):
    def __init__(self, w: float, h: float):
        self.w = w; self.h = h
    def area(self)      -> float: return self.w * self.h
    def perimeter(self) -> float: return 2 * (self.w + self.h)

shapes: list[Shape] = [Circle(5), Rectangle(3, 4)]
for s in shapes:
    print(s.describe())

# Shape()  # TypeError: Can't instantiate abstract class


# --- Enum ---
class Direction(Enum):
    NORTH = "N"
    SOUTH = "S"
    EAST  = "E"
    WEST  = "W"

    def opposite(self) -> "Direction":
        return {
            Direction.NORTH: Direction.SOUTH,
            Direction.SOUTH: Direction.NORTH,
            Direction.EAST:  Direction.WEST,
            Direction.WEST:  Direction.EAST,
        }[self]

d = Direction.NORTH
print(d, d.name, d.value)
print(d.opposite())
print(list(Direction))

# Access by name or value
print(Direction["EAST"])
print(Direction("W"))


# --- auto() ---
class Color(Enum):
    RED   = auto()
    GREEN = auto()
    BLUE  = auto()

print(list(Color))


# --- IntEnum (interoperates with int) ---
class Priority(IntEnum):
    LOW    = 1
    MEDIUM = 2
    HIGH   = 3

print(Priority.HIGH > Priority.LOW)      # True
print(Priority.HIGH + 1)                 # 4 (int arithmetic)


# --- StrEnum (Python 3.11) ---
class Status(StrEnum):
    ACTIVE   = "active"
    INACTIVE = "inactive"
    PENDING  = "pending"

print(Status.ACTIVE == "active")         # True
print(f"status: {Status.ACTIVE}")        # status: active


# --- Flag: bitmask enum ---
class Permission(Flag):
    READ    = auto()
    WRITE   = auto()
    EXECUTE = auto()

    ALL = READ | WRITE | EXECUTE

p = Permission.READ | Permission.WRITE
print(p)
print(Permission.READ in p)      # True
print(Permission.EXECUTE in p)   # False
p |= Permission.EXECUTE
print(p)
