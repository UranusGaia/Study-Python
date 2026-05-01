from typing import (
    TypeVar, Generic, Protocol, runtime_checkable,
    TypedDict, Literal, Final, ClassVar,
    Callable, Iterator, Generator, Iterable,
    overload, get_type_hints, cast, TYPE_CHECKING,
)
from typing import Never, Self, LiteralString   # Python 3.11+

if TYPE_CHECKING:
    from pathlib import Path   # imported only during type checking, not at runtime


# --- TypeVar and Generic ---
T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")

class Stack(Generic[T]):
    def __init__(self) -> None:
        self._data: list[T] = []

    def push(self, item: T) -> None:
        self._data.append(item)

    def pop(self) -> T:
        return self._data.pop()

s: Stack[int] = Stack()
s.push(1); s.push(2)
print(s.pop())


# --- Protocol — structural subtyping (duck typing with type checking) ---
@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...

class Circle:
    def draw(self) -> str: return "○"

class Square:
    def draw(self) -> str: return "□"

class Point:   # does NOT implement draw
    pass

def render(shape: Drawable) -> None:
    print(shape.draw())

render(Circle())
render(Square())
print(isinstance(Circle(), Drawable))   # True — runtime check


# --- TypedDict ---
class Movie(TypedDict):
    title: str
    year: int
    rating: float

def describe(m: Movie) -> str:
    return f"{m['title']} ({m['year']}) — {m['rating']:.1f}"

film: Movie = {"title": "Dune", "year": 2021, "rating": 8.0}
print(describe(film))


# --- Literal ---
Mode = Literal["r", "w", "a", "rb", "wb"]

def open_file(path: str, mode: Mode) -> None:
    print(f"opening {path} in {mode} mode")

open_file("test.txt", "r")


# --- Final and ClassVar ---
MAX_RETRIES: Final = 3
# MAX_RETRIES = 4  # type checker would flag this

class Config:
    instance_count: ClassVar[int] = 0

    def __init__(self) -> None:
        Config.instance_count += 1


# --- overload ---
@overload
def process(x: int) -> str: ...
@overload
def process(x: str) -> int: ...

def process(x):
    if isinstance(x, int):
        return str(x)
    return len(x)

print(process(42))
print(process("hello"))


# --- Callable signatures ---
def apply_twice(fn: Callable[[int], int], x: int) -> int:
    return fn(fn(x))

print(apply_twice(lambda x: x + 1, 5))


# --- Self type (Python 3.11) ---
class Builder:
    def set_name(self, name: str) -> Self:
        self._name = name
        return self

    def build(self) -> str:
        return getattr(self, "_name", "unnamed")

print(Builder().set_name("widget").build())
