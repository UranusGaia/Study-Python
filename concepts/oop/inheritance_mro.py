from __future__ import annotations

# --- single inheritance ---
class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.name!r})"

class Dog(Animal):
    def speak(self) -> str:
        return f"{self.name} says woof"

class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name} says meow"

for a in [Dog("Rex"), Cat("Whiskers")]:
    print(a.speak())


# --- super() ---
class Employee:
    def __init__(self, name: str, salary: float) -> None:
        self.name = name
        self.salary = salary

    def describe(self) -> str:
        return f"{self.name} earns {self.salary:.0f}"

class Manager(Employee):
    def __init__(self, name: str, salary: float, reports: list[str]) -> None:
        super().__init__(name, salary)   # call parent __init__
        self.reports = reports

    def describe(self) -> str:
        base = super().describe()       # extend parent method
        return f"{base}, manages {len(self.reports)} people"

m = Manager("Alice", 120_000, ["Bob", "Carol"])
print(m.describe())


# --- MRO: Method Resolution Order (C3 linearization) ---
class A:
    def greet(self) -> str: return "A"

class B(A):
    def greet(self) -> str: return f"B -> {super().greet()}"

class C(A):
    def greet(self) -> str: return f"C -> {super().greet()}"

class D(B, C):
    def greet(self) -> str: return f"D -> {super().greet()}"

d = D()
print(d.greet())        # D -> B -> C -> A
print(D.__mro__)        # (D, B, C, A, object)


# --- mixin pattern ---
class LogMixin:
    def log(self, msg: str) -> None:
        print(f"[{type(self).__name__}] {msg}")

class SerializeMixin:
    def to_dict(self) -> dict:
        return {k: v for k, v in vars(self).items() if not k.startswith("_")}

class User(LogMixin, SerializeMixin):
    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email

    def save(self) -> None:
        self.log(f"saving {self.name}")
        data = self.to_dict()
        self.log(f"data: {data}")

u = User("Alice", "alice@example.com")
u.save()


# --- __init_subclass__: hook into subclassing ---
class Registry:
    _registry: dict[str, type] = {}

    def __init_subclass__(cls, tag: str = "", **kwargs) -> None:
        super().__init_subclass__(**kwargs)
        if tag:
            Registry._registry[tag] = cls

class Foo(Registry, tag="foo"): pass
class Bar(Registry, tag="bar"): pass

print(Registry._registry)
