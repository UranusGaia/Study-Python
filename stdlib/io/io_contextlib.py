import io
import contextlib
import sys

# --- StringIO / BytesIO — in-memory file objects ---
buf = io.StringIO()
buf.write("hello ")
buf.write("world\n")
buf.write("line 2\n")
buf.seek(0)
print(buf.read())

# Capture stdout without touching the real sys.stdout
with io.StringIO() as cap:
    old = sys.stdout
    sys.stdout = cap
    print("captured output")
    print("line two")
    sys.stdout = old
    cap.seek(0)
    print("got:", cap.read())

# BytesIO
data = io.BytesIO(b"\x00\x01\x02\x03")
data.seek(2)
print(data.read())     # b'\x02\x03'


# --- contextlib.contextmanager ---
@contextlib.contextmanager
def timer(label: str):
    import time
    t = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter()-t:.4f}s")

with timer("loop"):
    total = sum(range(1_000_000))


# --- contextlib.suppress ---
with contextlib.suppress(FileNotFoundError):
    open("/nonexistent/path")
print("survived")


# --- contextlib.redirect_stdout ---
with io.StringIO() as f, contextlib.redirect_stdout(f):
    print("this goes to f")
    print("not to terminal")
    captured = f.getvalue()
print("captured:", repr(captured))


# --- contextlib.ExitStack — dynamic context managers ---
import tempfile, pathlib

files = []
with contextlib.ExitStack() as stack:
    for i in range(3):
        tmp = stack.enter_context(tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False))
        tmp.write(f"file {i}\n")
        files.append(tmp.name)
# All tmp files are closed after ExitStack exits

for path in files:
    print(pathlib.Path(path).read_text(), end="")
    pathlib.Path(path).unlink()


# --- contextlib.closing ---
class Resource:
    def close(self): print("Resource closed")

with contextlib.closing(Resource()):
    print("using resource")


# --- @contextlib.asynccontextmanager ---
import asyncio

@contextlib.asynccontextmanager
async def async_timer(label: str):
    import time
    t = time.perf_counter()
    try:
        yield
    finally:
        print(f"async {label}: {time.perf_counter()-t:.4f}s")

async def main():
    async with async_timer("task"):
        await asyncio.sleep(0)

asyncio.run(main())
