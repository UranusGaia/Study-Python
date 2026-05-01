from functools import reduce

# --- map / filter / zip / enumerate ---
nums = [1, 2, 3, 4, 5]
print(list(map(lambda x: x**2, nums)))
print(list(filter(lambda x: x % 2 == 0, nums)))

pairs = list(zip("abcde", nums))
print(pairs)

for i, v in enumerate(["a", "b", "c"], start=1):
    print(i, v)


# --- sorted / min / max with key ---
words = ["banana", "apple", "fig", "cherry"]
print(sorted(words, key=len))
print(sorted(words, key=lambda w: (len(w), w)))
print(min(words, key=len))
print(max(nums, key=lambda x: -x))   # min via negation


# --- any / all ---
data = [2, 4, 6, 7, 8]
print(any(x % 2 for x in data))    # True — 7 is odd
print(all(x > 0 for x in data))    # True


# --- zip with unzip pattern ---
keys = ["a", "b", "c"]
vals = [1, 2, 3]
d = dict(zip(keys, vals))
print(d)

unzipped_keys, unzipped_vals = zip(*d.items())
print(list(unzipped_keys), list(unzipped_vals))


# --- iter with sentinel ---
import random
random.seed(42)
rolls = list(iter(lambda: random.randint(1, 6), 6))   # stop when 6 rolled
print(f"rolls until 6: {rolls}")


# --- vars / dir / getattr / hasattr / callable ---
class Foo:
    x = 10
    def method(self): pass

obj = Foo()
print(vars(obj))                     # instance __dict__
print(hasattr(obj, "x"))
print(getattr(obj, "x", "default"))
print(callable(obj.method))
print(callable(obj.x))


# --- isinstance / issubclass ---
print(isinstance(3.14, (int, float)))
print(issubclass(bool, int))


# --- hash / id ---
print(hash("hello"))
a = b = [1, 2]
print(id(a) == id(b))   # same object


# --- repr / str / format ---
print(repr("tab\there"))
print(format(3.14159, ".2f"))
print(format(255, "#010x"))


# --- chr / ord ---
print([chr(c) for c in range(65, 91)])   # A-Z
print(ord("Z"))
