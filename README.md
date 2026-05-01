# Python Study

Structured workspace for learning Python 3.6 → 3.12+, covering language evolution and the full standard library.

## Run any file

```bash
python3 versions/py310/01_match_case.py
python3 stdlib/itertools/itertools_module.py
python3 practice/concepts/generators/generators.py
```

No build step — every file is a self-contained script.

## Structure

```
versions/       language features introduced per Python version
  py36/         f-strings, type annotations
  py37/         dataclasses, postponed annotations
  py38/         walrus operator :=, positional-only params
  py39/         dict merge |, builtin generics (list[int])
  py310/        match/case structural pattern matching
  py311/        exception groups, except*
  py312/        type alias syntax, @override

stdlib/         standard library — one topic per file
  builtins/     built-in functions and types
  collections/  namedtuple, deque, Counter, defaultdict, ChainMap
  itertools/    chain, product, combinations, groupby, islice …
  functools/    partial, reduce, lru_cache, cache, wraps, singledispatch
  pathlib/      Path, os, shutil
  io/           io, contextlib, sys
  strings/      str methods, re, textwrap
  datetime/     datetime, date, timedelta, timezone
  math_stats/   math, random, statistics, decimal, fractions
  typing/       type hints, generics, protocols, TypeVar
  dataclasses/  @dataclass, field(), KW_ONLY, __post_init__
  abc_enum/     ABC, abstractmethod, Enum, Flag, StrEnum
  json_csv/     json, csv
  concurrency/  threading, multiprocessing, asyncio
  testing/      unittest, doctest
  logging/      logging, handlers, formatters

concepts/       core Python patterns not tied to a version
  oop/          classes, dunder methods, inheritance, MRO
  decorators/   function & class decorators, functools.wraps
  generators/   yield, send, yield from, generator expressions
  context_managers/  __enter__/__exit__, contextlib
  comprehensions/    list/dict/set/generator, walrus, nesting
  descriptors/  __get__/__set__/__delete__, property, slots

practice/       YOUR area — same structure, empty stubs to implement
  versions/
  stdlib/
  concepts/
```

## Minimum Python version

Python 3.12 (installed: `python3 --version`).  
Files in `versions/py36–py311/` use only features available from that version onward.
