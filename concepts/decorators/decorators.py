import functools
import time
from typing import Callable, TypeVar, ParamSpec

P = ParamSpec("P")
T = TypeVar("T")


# --- basic decorator ---
def logged(fn: Callable[P, T]) -> Callable[P, T]:
    @functools.wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        print(f"calling {fn.__name__}")
        result = fn(*args, **kwargs)
        print(f"{fn.__name__} returned {result!r}")
        return result
    return wrapper

@logged
def add(a: int, b: int) -> int:
    return a + b

add(2, 3)


# --- decorator with arguments (factory) ---
def retry(times: int = 3, delay: float = 0.0):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    if attempt == times:
                        raise
                    print(f"attempt {attempt} failed: {e}, retrying...")
                    time.sleep(delay)
        return wrapper
    return decorator

attempts = 0

@retry(times=3)
def flaky() -> str:
    global attempts
    attempts += 1
    if attempts < 3:
        raise RuntimeError("not ready")
    return "ok"

print(flaky())


# --- class as decorator ---
class Memoize:
    def __init__(self, fn: Callable) -> None:
        functools.update_wrapper(self, fn)
        self.fn = fn
        self.cache: dict = {}

    def __call__(self, *args):
        if args not in self.cache:
            self.cache[args] = self.fn(*args)
        return self.cache[args]

@Memoize
def slow_square(n: int) -> int:
    time.sleep(0.001)
    return n * n

print([slow_square(i) for i in [1, 2, 1, 3, 2]])
print(slow_square.cache)


# --- stacking decorators ---
def bold(fn):
    @functools.wraps(fn)
    def wrapper(*a, **k): return f"<b>{fn(*a, **k)}</b>"
    return wrapper

def italic(fn):
    @functools.wraps(fn)
    def wrapper(*a, **k): return f"<i>{fn(*a, **k)}</i>"
    return wrapper

@bold
@italic    # applied bottom-up: italic first, then bold
def greet(name: str) -> str:
    return f"Hello, {name}"

print(greet("Alice"))    # <b><i>Hello, Alice</i></b>


# --- class decorator ---
def singleton(cls):
    instances: dict = {}
    @functools.wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Config:
    def __init__(self): self.value = 42

print(Config() is Config())   # True
