from typing import Optional, Union, List, Dict, Tuple, Callable, Any

# Variable annotations (PEP 526)
x: int = 5
name: str = "alice"
values: List[int] = [1, 2, 3]
mapping: Dict[str, int] = {"a": 1}

# Annotation without assignment — declares intent, no runtime effect
pending: str

# Function annotations
def greet(name: str, times: int = 1) -> str:
    return (name + " ") * times

def clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))

# Optional (value or None)
def find(items: List[int], target: int) -> Optional[int]:
    for i, v in enumerate(items):
        if v == target:
            return i
    return None

# Union — multiple possible types
def stringify(value: Union[int, float, str]) -> str:
    return str(value)

# In Python 3.10+ you can write int | float | str instead of Union

# Callable
def apply(fn: Callable[[int], int], value: int) -> int:
    return fn(value)

print(apply(lambda x: x * 2, 10))

# __annotations__ holds declared annotations at runtime
print(greet.__annotations__)

# Tuple with specific shape
Point = Tuple[float, float]
def distance(a: Point, b: Point) -> float:
    return ((a[0]-b[0])**2 + (a[1]-b[1])**2) ** 0.5

print(distance((0.0, 0.0), (3.0, 4.0)))

# Any — disables type checking for that value
def accept_anything(value: Any) -> Any:
    return value
