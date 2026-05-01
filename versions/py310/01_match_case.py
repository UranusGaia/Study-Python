from dataclasses import dataclass

# PEP 634: Structural Pattern Matching

# --- simple value matching (like switch) ---
def http_status(code: int) -> str:
    match code:
        case 200: return "OK"
        case 404: return "Not Found"
        case 500: return "Internal Server Error"
        case _:   return "Unknown"

for c in [200, 404, 418, 500]:
    print(f"{c}: {http_status(c)}")


# --- sequence patterns ---
def describe_point(point):
    match point:
        case (0, 0):           return "origin"
        case (x, 0):           return f"x-axis at {x}"
        case (0, y):           return f"y-axis at {y}"
        case (x, y):           return f"({x}, {y})"

for p in [(0,0), (3,0), (0,4), (1,2)]:
    print(describe_point(p))


# --- mapping patterns ---
def handle_command(cmd: dict) -> str:
    match cmd:
        case {"action": "quit"}:
            return "quit"
        case {"action": "move", "direction": d}:
            return f"moving {d}"
        case {"action": "shoot", "weapon": w, **rest}:
            return f"shooting {w} with extras {rest}"
        case _:
            return "unknown command"

print(handle_command({"action": "move", "direction": "north"}))
print(handle_command({"action": "shoot", "weapon": "bow", "ammo": 5}))


# --- class patterns ---
@dataclass
class Circle:
    radius: float

@dataclass
class Rectangle:
    width: float
    height: float

def area(shape) -> float:
    match shape:
        case Circle(radius=r):
            return 3.14159 * r ** 2
        case Rectangle(width=w, height=h):
            return w * h
        case _:
            raise ValueError(f"unknown shape: {shape}")

print(area(Circle(5)))
print(area(Rectangle(3, 4)))


# --- guards ---
def classify(n: int) -> str:
    match n:
        case x if x < 0:   return f"negative ({x})"
        case 0:             return "zero"
        case x if x % 2:   return f"odd ({x})"
        case x:             return f"even ({x})"

for n in [-3, 0, 7, 8]:
    print(classify(n))


# --- OR patterns ---
def is_weekend(day: str) -> bool:
    match day.lower():
        case "saturday" | "sunday": return True
        case _:                     return False

print(is_weekend("Saturday"), is_weekend("Monday"))
