from typing import Generator, Iterator
import itertools


# --- basic generator function ---
def count_up(start: int, stop: int, step: int = 1) -> Iterator[int]:
    current = start
    while current < stop:
        yield current
        current += step

print(list(count_up(0, 10, 2)))


# --- generator as lazy pipeline ---
def read_lines(text: str) -> Iterator[str]:
    for line in text.splitlines():
        yield line

def non_empty(lines: Iterator[str]) -> Iterator[str]:
    for line in lines:
        if line.strip():
            yield line

def uppercased(lines: Iterator[str]) -> Iterator[str]:
    for line in lines:
        yield line.upper()

data = "hello\n\nworld\n  \nfoo"
pipeline = uppercased(non_empty(read_lines(data)))
for line in pipeline:
    print(line)


# --- generator expressions ---
squares  = (x**2 for x in range(10))
even_sq  = (x**2 for x in range(10) if x % 2 == 0)
total    = sum(x**2 for x in range(100))
print(list(even_sq), total)


# --- yield from: delegation ---
def chain(*iterables):
    for it in iterables:
        yield from it

print(list(chain([1,2], [3,4], [5])))

def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], [5, 6]])))


# --- send(): two-way communication ---
def running_average() -> Generator[float, float, str]:
    total = count = 0.0
    while True:
        value = yield (total / count if count else 0.0)
        if value is None:
            return f"done: {total/count:.2f}"
        total += value
        count += 1

gen = running_average()
next(gen)           # prime the generator
print(gen.send(10))
print(gen.send(20))
print(gen.send(30))


# --- throw() / close() ---
def safe_gen():
    try:
        while True:
            yield
    except GeneratorExit:
        print("generator cleaned up")

g = safe_gen()
next(g)
g.close()   # triggers GeneratorExit inside the generator


# --- infinite generator with itertools.islice ---
def fibonacci() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(itertools.islice(fibonacci(), 10)))
