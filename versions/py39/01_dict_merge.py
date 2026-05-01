# PEP 584: dict merge operators  |  and  |=

defaults = {"color": "blue", "size": 10, "weight": 1.0}
overrides = {"color": "red", "size": 20}

# | creates a new merged dict (right side wins on conflict)
merged = defaults | overrides
print(merged)   # {'color': 'red', 'size': 20, 'weight': 1.0}
print(defaults) # unchanged

# |= updates in place
config = {"debug": False, "port": 8080}
extra = {"port": 9000, "workers": 4}
config |= extra
print(config)   # {'debug': False, 'port': 9000, 'workers': 4}


# Multiple merge (chained)
base = {"a": 1}
mid  = {"b": 2}
top  = {"c": 3, "a": 99}
result = base | mid | top
print(result)   # {'a': 99, 'b': 2, 'c': 3}


# Works with dict subclasses — result type follows left operand
from collections import OrderedDict
od = OrderedDict([("x", 1)])
d  = {"y": 2}
print(type(od | d))   # OrderedDict


# str.removeprefix / str.removesuffix (also Python 3.9)
path = "https://example.com/path"
print(path.removeprefix("https://"))   # "example.com/path"
print(path.removesuffix("/path"))      # "https://example.com"

# Unlike lstrip, these only remove the exact prefix/suffix once
s = "abcabc"
print(s.removeprefix("abc"))   # "abc"  (removes once)
print(s.lstrip("abc"))         # ""     (strips ALL chars from set)
