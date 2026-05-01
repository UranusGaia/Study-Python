from __future__ import annotations  # PEP 563 — all annotations become strings at runtime
from typing import Optional

# Without this import, forward references require quoting: "Node"
# With it, ALL annotations are lazily evaluated — no quoting needed.

class Node:
    def __init__(self, value: int, next: Optional[Node] = None) -> None:
        self.value = value
        self.next = next

    def append(self, value: int) -> Node:
        self.next = Node(value)
        return self.next

    def __repr__(self) -> str:
        return f"Node({self.value}) -> {self.next!r}"

head = Node(1)
head.append(2).append(3)
print(head)

# Annotations are strings at runtime (not evaluated eagerly)
import inspect
sig = inspect.signature(Node.__init__)
for name, param in sig.parameters.items():
    if param.annotation is not inspect.Parameter.empty:
        print(f"{name}: {param.annotation!r}")   # shows strings, not types

# get_type_hints() resolves them when you need the actual types
import typing
hints = typing.get_type_hints(Node.__init__)
print(hints)


# Mutual recursion — impossible without forward refs or from __future__
class Even:
    def __init__(self, n: int) -> None:
        self.n = n

    def pred(self) -> Optional[Odd]:
        return Odd(self.n - 1) if self.n > 0 else None

class Odd:
    def __init__(self, n: int) -> None:
        self.n = n

    def pred(self) -> Even:
        return Even(self.n - 1)

e = Even(4)
print(e.pred())            # Odd(3)
print(e.pred().pred())     # Even(2)
