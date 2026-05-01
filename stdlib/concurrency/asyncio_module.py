import asyncio
import time

# --- basic coroutine ---
async def greet(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"Hello, {name}!"

async def main_basic():
    result = await greet("Alice", 0.1)
    print(result)

asyncio.run(main_basic())


# --- gather: run concurrently ---
async def timed_task(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name} done"

async def main_gather():
    t = time.perf_counter()
    results = await asyncio.gather(
        timed_task("A", 0.1),
        timed_task("B", 0.2),
        timed_task("C", 0.05),
    )
    elapsed = time.perf_counter() - t
    print(results)
    print(f"elapsed: {elapsed:.2f}s (not 0.35s — they ran concurrently)")

asyncio.run(main_gather())


# --- TaskGroup (Python 3.11) ---
async def main_taskgroup():
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(timed_task("X", 0.05))
        t2 = tg.create_task(timed_task("Y", 0.1))
    print(t1.result(), t2.result())

asyncio.run(main_taskgroup())


# --- async generator ---
async def count_up(n: int):
    for i in range(n):
        await asyncio.sleep(0)
        yield i

async def main_gen():
    async for val in count_up(5):
        print(val, end=" ")
    print()

asyncio.run(main_gen())


# --- async context manager ---
class AsyncResource:
    async def __aenter__(self):
        await asyncio.sleep(0)
        print("resource acquired")
        return self

    async def __aexit__(self, *args):
        await asyncio.sleep(0)
        print("resource released")

    async def use(self):
        return 42

async def main_ctx():
    async with AsyncResource() as r:
        print(await r.use())

asyncio.run(main_ctx())


# --- semaphore: limit concurrency ---
async def limited_task(sem: asyncio.Semaphore, name: str) -> str:
    async with sem:
        await asyncio.sleep(0.05)
        return f"{name} done"

async def main_sem():
    sem = asyncio.Semaphore(2)   # max 2 concurrent
    tasks = [limited_task(sem, f"task-{i}") for i in range(6)]
    results = await asyncio.gather(*tasks)
    print(results)

asyncio.run(main_sem())


# --- asyncio.Queue ---
async def producer(q: asyncio.Queue) -> None:
    for i in range(5):
        await q.put(i)
        await asyncio.sleep(0.01)
    await q.put(None)

async def consumer(q: asyncio.Queue) -> None:
    while True:
        item = await q.get()
        if item is None: break
        print(f"consumed {item}")

async def main_queue():
    q: asyncio.Queue[int | None] = asyncio.Queue()
    await asyncio.gather(producer(q), consumer(q))

asyncio.run(main_queue())
