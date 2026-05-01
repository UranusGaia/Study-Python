from typing import Iterator

# --- list comprehension ---
squares = [x**2 for x in range(10)]
even_sq = [x**2 for x in range(10) if x % 2 == 0]
print(squares)
print(even_sq)

# Nested (row-major matrix)
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
for row in matrix: print(row)

# Flatten
flat = [x for row in matrix for x in row]
print(flat)


# --- dict comprehension ---
words = ["hello", "world", "foo", "bar"]
lengths = {w: len(w) for w in words}
print(lengths)

# Invert a dict
inv = {v: k for k, v in lengths.items()}
print(inv)

# Filter
long = {k: v for k, v in lengths.items() if v > 3}
print(long)


# --- set comprehension ---
text = "the quick brown fox jumps over the lazy dog"
unique_firsts = {word[0] for word in text.split()}
print(sorted(unique_firsts))


# --- generator expression (lazy) ---
gen = (x**2 for x in range(10))
print(type(gen))
print(next(gen), next(gen))
print(sum(x**2 for x in range(100)))       # no intermediate list

# Memory-efficient pipeline
data = range(1_000_000)
result = sum(x for x in data if x % 3 == 0 and x % 5 == 0)
print(result)


# --- walrus operator in comprehension ---
# Avoid calling the same function twice
import math
results = [y for x in range(1, 20) if (y := math.sqrt(x)) < 3]
print(results)

# Build pairs without double evaluation
def expensive(x): return x ** 3
computed = [(x, y) for x in range(5) if (y := expensive(x)) > 10]
print(computed)


# --- nested comprehension with condition on inner ---
board = [
    [(r, c) for c in range(3) if (r + c) % 2 == 0]
    for r in range(3)
]
print(board)


# --- comprehensions vs map/filter ---
nums = list(range(1, 11))
# Equivalent:
a = [x * 2 for x in nums if x % 2 == 0]
b = list(map(lambda x: x * 2, filter(lambda x: x % 2 == 0, nums)))
print(a == b)
