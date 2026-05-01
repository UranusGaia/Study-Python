from typing import TypeVar, Generic, Protocol, runtime_checkable, override

# PEP 695: Type Parameter Syntax (Python 3.12)

# New 'type' statement — explicit alias, not just assignment
type Vector = list[float]
type Matrix = list[Vector]

def dot(a: Vector, b: Vector) -> float:
    return sum(x * y for x, y in zip(a, b))

v1: Vector = [1.0, 2.0, 3.0]
v2: Vector = [4.0, 5.0, 6.0]
print(dot(v1, v2))


# Generic functions with new [T] syntax (no more TypeVar boilerplate)
def first[T](items: list[T]) -> T:
    return items[0]

def zip_with[T, U, R](f: "Callable[[T, U], R]", a: list[T], b: list[U]) -> list[R]:
    return [f(x, y) for x, y in zip(a, b)]

print(first([10, 20, 30]))
print(first(["a", "b", "c"]))


# Generic class with new syntax
class Stack[T]:
    def __init__(self) -> None:
        self._data: list[T] = []

    def push(self, item: T) -> None:
        self._data.append(item)

    def pop(self) -> T:
        return self._data.pop()

    def __len__(self) -> int:
        return len(self._data)

s: Stack[int] = Stack()
s.push(1); s.push(2); s.push(3)
print(s.pop(), s.pop())


# @override decorator — marks intentional method overrides (PEP 698, 3.12)
class Base:
    def compute(self, x: int) -> int:
        return x

class Derived(Base):
    @override
    def compute(self, x: int) -> int:   # typo 'compote' would be caught by type checker
        return x * 2

print(Derived().compute(5))


# Type alias with generics
type Callback[T] = "Callable[[T], None]"

# Constrained TypeVar with new syntax
def largest[T: (int, float, str)](items: list[T]) -> T:
    return max(items)

print(largest([3, 1, 4, 1, 5]))
print(largest(["banana", "apple", "cherry"]))
