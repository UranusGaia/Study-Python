from datetime import datetime
from math import pi

name = "Alice"
score = 98.5

# Basic interpolation
print(f"Hello, {name}!")

# Expressions inside braces
print(f"2 + 2 = {2 + 2}")
print(f"upper: {name.upper()}")

# Format specifiers
print(f"pi = {pi:.4f}")
print(f"score = {score:06.1f}")   # zero-padded, 1 decimal

# Alignment and padding
for word in ["left", "center", "right"]:
    print(f"{word:<10}|{word:^10}|{word:>10}")

# Thousands separator
big = 1_000_000
print(f"big = {big:,}")
print(f"big = {big:_}")

# Conversion flags
data = [1, 2, 3]
print(f"repr: {data!r}")
print(f"str:  {data!s}")
print(f"ascii: {'café'!a}")

# Nested f-strings (width from variable)
width = 12
print(f"{'padded':>{width}}")

# Date formatting
now = datetime.now()
print(f"date: {now:%Y-%m-%d}")
print(f"time: {now:%H:%M:%S}")

# f"{value=}" debug format (Python 3.8+, shown here for reference)
x = 42
print(f"{x = }")
print(f"{x * 2 = }")
