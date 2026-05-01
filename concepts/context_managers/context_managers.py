import contextlib
import time
import threading

# --- __enter__ / __exit__ protocol ---
class ManagedFile:
    def __init__(self, path: str, mode: str = "r") -> None:
        self.path = path
        self.mode = mode
        self._file = None

    def __enter__(self):
        self._file = open(self.path, self.mode)
        return self._file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._file:
            self._file.close()
        # Return True to suppress exceptions, False/None to propagate
        return False

import tempfile, pathlib
with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
    tmp_path = f.name
    f.write("hello\nworld\n")

with ManagedFile(tmp_path) as f:
    print(f.read())
pathlib.Path(tmp_path).unlink()


# --- contextlib.contextmanager ---
@contextlib.contextmanager
def timer(label: str = ""):
    t = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - t
        print(f"{label or 'block'}: {elapsed:.4f}s")

with timer("sum"):
    total = sum(range(1_000_000))


# --- Exception handling in context manager ---
@contextlib.contextmanager
def suppress_and_log(*exceptions):
    try:
        yield
    except exceptions as e:
        print(f"suppressed {type(e).__name__}: {e}")

with suppress_and_log(ValueError, KeyError):
    raise ValueError("bad value")

print("execution continues")


# --- Reusable context manager class ---
class Lock:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.acquired_count = 0

    def __enter__(self):
        self._lock.acquire()
        self.acquired_count += 1
        return self

    def __exit__(self, *args):
        self._lock.release()
        return False

lock = Lock()
with lock:
    print(f"lock acquired (count={lock.acquired_count})")


# --- contextlib.ExitStack: dynamic / conditional managers ---
@contextlib.contextmanager
def step(name: str):
    print(f"  enter {name}")
    yield
    print(f"  exit {name}")

managers = ["A", "B", "C"]
with contextlib.ExitStack() as stack:
    for name in managers:
        stack.enter_context(step(name))
    print("  inside all")
# All exit in LIFO order after the block


# --- async context manager ---
import asyncio

class AsyncDB:
    async def __aenter__(self):
        await asyncio.sleep(0)   # simulate connection
        print("db connected")
        return self

    async def __aexit__(self, *args):
        await asyncio.sleep(0)   # simulate disconnect
        print("db closed")

    async def query(self, sql: str) -> list:
        return [{"id": 1}]

async def main():
    async with AsyncDB() as db:
        rows = await db.query("SELECT 1")
        print(rows)

asyncio.run(main())
