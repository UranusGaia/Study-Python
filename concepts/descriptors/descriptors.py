from __future__ import annotations
from typing import Any, overload

# Descriptors control attribute access at the class level.
# __get__, __set__, __delete__ are invoked automatically.

# --- data descriptor (implements __set__ or __delete__) ---
class Validated:
    """Descriptor that validates a numeric value is in [min, max]."""

    def __set_name__(self, owner: type, name: str) -> None:
        self.public_name = name
        self.private_name = "_" + name

    def __init__(self, lo: float, hi: float) -> None:
        self.lo = lo
        self.hi = hi

    def __get__(self, obj: Any, objtype: type | None = None) -> float:
        if obj is None:
            return self     # accessed on class, not instance
        return getattr(obj, self.private_name, self.lo)

    def __set__(self, obj: Any, value: float) -> None:
        if not (self.lo <= value <= self.hi):
            raise ValueError(f"{self.public_name} must be in [{self.lo}, {self.hi}], got {value}")
        setattr(obj, self.private_name, value)


class Color:
    red   = Validated(0, 255)
    green = Validated(0, 255)
    blue  = Validated(0, 255)

    def __init__(self, r: float, g: float, b: float) -> None:
        self.red = r; self.green = g; self.blue = b

    def __repr__(self) -> str:
        return f"Color({self.red}, {self.green}, {self.blue})"

c = Color(255, 128, 0)
print(c)
try:
    c.red = 300
except ValueError as e:
    print(e)


# --- non-data descriptor (only __get__, no __set__) ---
class cached_property:
    """Compute once, then store on the instance (no re-computation)."""
    def __init__(self, fn):
        self.fn = fn
        self.attrname = None

    def __set_name__(self, owner, name):
        self.attrname = name

    def __get__(self, obj, objtype=None):
        if obj is None: return self
        val = self.fn(obj)
        obj.__dict__[self.attrname] = val   # shadow the descriptor
        return val

class Circle:
    def __init__(self, radius: float):
        self.radius = radius

    @cached_property
    def area(self) -> float:
        import math
        print("  computing area...")
        return math.pi * self.radius ** 2

circle = Circle(5)
print(circle.area)   # computed
print(circle.area)   # retrieved from __dict__, descriptor not called


# --- property is a built-in descriptor ---
class Temperature:
    def __init__(self, celsius: float = 0.0) -> None:
        self._celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9/5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float) -> None:
        self.celsius = (value - 32) * 5/9

t = Temperature(100)
print(t.fahrenheit)
t.fahrenheit = 32
print(t.celsius)
