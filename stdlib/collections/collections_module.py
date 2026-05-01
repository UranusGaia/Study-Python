from collections import (
    namedtuple, deque, Counter, defaultdict, OrderedDict, ChainMap
)

# --- namedtuple ---
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p, p.x, p.y)
print(p._asdict())
print(p._replace(x=0))

# Typed version (Python 3.6+)
from typing import NamedTuple

class Employee(NamedTuple):
    name: str
    department: str
    salary: float = 50_000.0

e = Employee("Alice", "Engineering", 90_000.0)
print(e)


# --- deque: O(1) append/pop from both ends ---
dq = deque([1, 2, 3], maxlen=5)
dq.appendleft(0)
dq.extend([4, 5, 6])   # 6 is dropped (maxlen=5)
print(dq)

dq.rotate(2)           # rotate right by 2
print(dq)

# Efficient sliding window
window = deque(maxlen=3)
for x in range(8):
    window.append(x)
    if len(window) == 3:
        print(list(window))


# --- Counter ---
text = "mississippi"
c = Counter(text)
print(c.most_common(3))
print(c["s"])

words = "the cat sat on the mat the cat".split()
wc = Counter(words)
print(wc.most_common(3))

# Arithmetic on counters
a = Counter(a=3, b=1)
b = Counter(a=1, b=2, c=1)
print(a + b)   # sum
print(a - b)   # subtract (drops zero/negative)
print(a & b)   # intersection (min)
print(a | b)   # union (max)


# --- defaultdict ---
graph: defaultdict[str, list[str]] = defaultdict(list)
edges = [("a", "b"), ("a", "c"), ("b", "c"), ("c", "a")]
for src, dst in edges:
    graph[src].append(dst)
print(dict(graph))

word_positions: defaultdict[str, list[int]] = defaultdict(list)
for i, w in enumerate("the cat sat on the mat".split()):
    word_positions[w].append(i)
print(dict(word_positions))


# --- OrderedDict (retains insertion order — regular dicts do too in 3.7+,
#     but OrderedDict has move_to_end and equality considers order) ---
od = OrderedDict([("b", 2), ("a", 1), ("c", 3)])
od.move_to_end("b")
od.move_to_end("a", last=False)   # move to front
print(list(od))


# --- ChainMap: layered lookup (no copy) ---
defaults  = {"color": "blue", "size": 10}
overrides = {"color": "red"}
env = ChainMap(overrides, defaults)
print(env["color"])   # red
print(env["size"])    # 10 — falls back to defaults
env["weight"] = 5     # writes to the FIRST map
print(overrides)
