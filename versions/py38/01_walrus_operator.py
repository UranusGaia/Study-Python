import re

# := assigns AND returns the value in one expression

# --- while loop: read until sentinel ---
data = iter([3, 7, 1, 0, 5, 2])
total = 0
while (n := next(data, None)) is not None:
    total += n
print(f"total = {total}")


# --- filter + use without iterating twice ---
numbers = [1, 15, 3, 22, 8, 17, 5]
big = [y for x in numbers if (y := x * 2) > 20]
print(f"doubled > 20: {big}")


# --- avoid calling an expensive function twice ---
def expensive(x: int) -> int:
    return x ** 3

results = [y for x in range(5) if (y := expensive(x)) > 10]
print(f"cubes > 10: {results}")


# --- regex: match and use in one step ---
texts = ["order: 42", "total: 999", "no number here", "ref: 7"]
for text in texts:
    if m := re.search(r"\d+", text):
        print(f"  found {m.group()} in '{text}'")


# --- nested walrus: read lines until empty ---
lines = ["hello", "world", "", "after empty"]
i = 0
processed = []
while i < len(lines) and (line := lines[i]):
    processed.append(line.upper())
    i += 1
print(processed)


# --- chunk a list without slicing twice ---
def chunked(lst: list, size: int):
    while lst:
        yield lst[:size]
        lst = lst[size:]

for chunk in chunked(list(range(10)), 3):
    print(chunk)
