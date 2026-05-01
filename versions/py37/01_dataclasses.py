from dataclasses import dataclass, field, asdict, astuple, replace
from typing import List

@dataclass
class Point:
    x: float
    y: float

    def distance_to(self, other: "Point") -> float:
        return ((self.x - other.x)**2 + (self.y - other.y)**2) ** 0.5

p1 = Point(1.0, 2.0)
p2 = Point(4.0, 6.0)
print(p1)                        # Point(x=1.0, y=2.0) — __repr__ for free
print(p1 == Point(1.0, 2.0))     # True — __eq__ for free
print(p1.distance_to(p2))


# field() for mutable defaults and metadata
@dataclass
class Config:
    host: str = "localhost"
    port: int = 8080
    tags: List[str] = field(default_factory=list)   # mutable default — use factory
    _secret: str = field(default="", repr=False)    # hidden from repr

cfg = Config(tags=["web", "api"])
print(cfg)


# __post_init__ — runs after generated __init__
@dataclass
class Circle:
    radius: float

    def __post_init__(self):
        if self.radius <= 0:
            raise ValueError(f"radius must be positive, got {self.radius}")

    @property
    def area(self) -> float:
        import math
        return math.pi * self.radius ** 2


# frozen=True — immutable, hashable (can be used in sets/dicts)
@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int

red = Color(255, 0, 0)
palette = {red, Color(0, 255, 0)}
print(len(palette))


# Inheritance
@dataclass
class Animal:
    name: str
    sound: str

@dataclass
class Dog(Animal):
    breed: str
    sound: str = "woof"     # override default

d = Dog(name="Rex", breed="Labrador")
print(d)


# Utility functions
p = Point(3.0, 4.0)
print(asdict(p))           # {'x': 3.0, 'y': 4.0}
print(astuple(p))          # (3.0, 4.0)
p2 = replace(p, x=0.0)    # copy with changes
print(p2)
