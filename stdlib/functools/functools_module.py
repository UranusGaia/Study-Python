import functools
import time

# --- lru_cache / cache ---
@functools.lru_cache(maxsize=128)
def fib(n: int) -> int:
    if n < 2: return n
    return fib(n-1) + fib(n-2)

print([fib(i) for i in range(10)])
print(fib.cache_info())

# cache is lru_cache(maxsize=None) — unbounded, slightly faster
@functools.cache
def factorial(n: int) -> int:
    return 1 if n <= 1 else n * factorial(n-1)

print(factorial(10))


# --- partial — fix some arguments ---
def power(base, exp):
    return base ** exp

square = functools.partial(power, exp=2)
cube   = functools.partial(power, exp=3)
print(list(map(square, range(1, 6))))
print(list(map(cube,   range(1, 6))))


# --- reduce ---
from functools import reduce
total = reduce(lambda acc, x: acc + x, range(1, 6), 0)
print(total)   # 15

# flatten one level
from operator import add
nested = [[1,2], [3,4], [5]]
flat = reduce(add, nested, [])
print(flat)


# --- wraps — preserve metadata through decorators ---
def timer(fn):
    @functools.wraps(fn)   # copies __name__, __doc__, __annotations__
    def wrapper(*args, **kwargs):
        t = time.perf_counter()
        result = fn(*args, **kwargs)
        print(f"{fn.__name__} took {time.perf_counter()-t:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n: int) -> int:
    """Sum 1..n."""
    return sum(range(n))

slow_sum(1_000_000)
print(slow_sum.__name__, slow_sum.__doc__)


# --- singledispatch — dispatch on first argument type ---
@functools.singledispatch
def process(value):
    return f"generic: {value}"

@process.register(int)
def _(value: int):
    return f"int: {value * 2}"

@process.register(str)
def _(value: str):
    return f"str: {value.upper()}"

@process.register(list)
def _(value: list):
    return f"list of {len(value)}"

for v in [42, "hello", [1,2,3], 3.14]:
    print(process(v))


# --- total_ordering --- fill in missing comparison methods
@functools.total_ordering
class Version:
    def __init__(self, major, minor):
        self.major = major
        self.minor = minor

    def __eq__(self, other):
        return (self.major, self.minor) == (other.major, other.minor)

    def __lt__(self, other):
        return (self.major, self.minor) < (other.major, other.minor)

versions = [Version(2,0), Version(1,9), Version(2,1), Version(1,0)]
print([(v.major, v.minor) for v in sorted(versions)])
