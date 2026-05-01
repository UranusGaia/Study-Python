from __future__ import annotations  # for Python <3.10 compat in annotations

# PEP 585: use built-in types directly in type hints
# No more 'from typing import List, Dict, Tuple, Set, FrozenSet'

def process(items: list[int]) -> dict[str, int]:
    return {str(i): v for i, v in enumerate(items)}

print(process([10, 20, 30]))

# All standard containers work
def summary(data: list[tuple[str, int]]) -> dict[str, list[int]]:
    result: dict[str, list[int]] = {}
    for key, val in data:
        result.setdefault(key, []).append(val)
    return result

print(summary([("a", 1), ("b", 2), ("a", 3)]))

# Nested generics
Matrix = list[list[float]]

def identity(n: int) -> Matrix:
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

for row in identity(3):
    print(row)

# tuple — fixed shape vs variable length
def first_two(t: tuple[int, int, str]) -> tuple[int, int]:
    return t[0], t[1]

# tuple[int, ...] — homogeneous tuple of any length
def sum_tuple(t: tuple[int, ...]) -> int:
    return sum(t)

# frozenset, set, type
def unique_words(text: str) -> frozenset[str]:
    return frozenset(text.split())

print(unique_words("the cat sat on the mat"))

# type[] — class itself, not instance
def make(cls: type[list]) -> list:
    return cls()

print(type(make(list)))
