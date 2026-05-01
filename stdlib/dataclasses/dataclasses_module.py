from dataclasses import dataclass, field, KW_ONLY, InitVar, fields, make_dataclass
from typing import ClassVar

# --- KW_ONLY sentinel (Python 3.10) ---
@dataclass
class Config:
    name: str
    _: KW_ONLY              # everything after this is keyword-only
    host: str = "localhost"
    port: int = 8080
    debug: bool = False

cfg = Config("myapp", port=9000, debug=True)
print(cfg)
# Config("myapp", 9000, True)  # TypeError — port and debug are kw-only


# --- InitVar: parameter only for __post_init__, not stored ---
@dataclass
class User:
    name: str
    password_hash: str = field(init=False, repr=False)
    raw_password: InitVar[str] = ""

    def __post_init__(self, raw_password: str) -> None:
        import hashlib
        self.password_hash = hashlib.sha256(raw_password.encode()).hexdigest()[:8]

u = User("Alice", raw_password="secret123")
print(u)   # raw_password not in repr, not stored


# --- field metadata and introspection ---
@dataclass
class Measurement:
    value: float = field(metadata={"unit": "kg", "precision": 2})
    name: str = field(default="", compare=False)

for f in fields(Measurement):
    print(f.name, f.metadata)


# --- ClassVar: not included in __init__ ---
@dataclass
class Counter:
    total: ClassVar[int] = 0
    value: int = 0

    def __post_init__(self):
        Counter.total += 1

Counter(); Counter(); Counter()
print(Counter.total)


# --- frozen + hash ---
@dataclass(frozen=True, order=True)
class Point:
    x: float
    y: float

pts = {Point(0, 0), Point(1, 0), Point(0, 1)}   # hashable
print(sorted(pts))


# --- slots=True (Python 3.10) — no __dict__, lower memory ---
@dataclass(slots=True)
class Compact:
    x: int
    y: int

c = Compact(1, 2)
print(c)
# c.z = 3  # AttributeError — no __dict__


# --- make_dataclass: dynamic creation ---
Point3D = make_dataclass("Point3D", ["x", "y", ("z", float, 0.0)])
p = Point3D(1, 2, 3.0)
print(p)
