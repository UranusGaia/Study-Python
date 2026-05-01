import threading
import multiprocessing
import queue
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed

# --- threading basics ---
results: list[int] = []
lock = threading.Lock()

def worker(n: int) -> None:
    time.sleep(0.01)
    with lock:
        results.append(n * n)

threads = [threading.Thread(target=worker, args=(i,)) for i in range(5)]
for t in threads: t.start()
for t in threads: t.join()
print("thread results:", sorted(results))


# --- Thread subclass ---
class CounterThread(threading.Thread):
    def __init__(self, start: int, stop: int):
        super().__init__(daemon=True)
        self.total = 0
        self._start = start
        self._stop = stop

    def run(self) -> None:
        self.total = sum(range(self._start, self._stop))

ct = CounterThread(0, 1_000_000)
ct.start()
ct.join()
print("thread sum:", ct.total)


# --- Condition variable (producer/consumer) ---
_queue: queue.Queue[int] = queue.Queue(maxsize=5)

def producer():
    for i in range(10):
        _queue.put(i)
        time.sleep(0.001)
    _queue.put(None)   # sentinel

def consumer():
    totals = []
    while True:
        item = _queue.get()
        if item is None: break
        totals.append(item)
    print("consumed:", totals)

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)
p.start(); c.start()
p.join();  c.join()


# --- ThreadPoolExecutor ---
def fetch(url: str) -> str:
    time.sleep(0.01)    # simulate I/O
    return f"result from {url}"

urls = [f"https://example.com/{i}" for i in range(5)]
with ThreadPoolExecutor(max_workers=3) as pool:
    futures = {pool.submit(fetch, url): url for url in urls}
    for fut in as_completed(futures):
        print(fut.result())


# --- ProcessPoolExecutor (CPU-bound work, bypasses GIL) ---
def cpu_task(n: int) -> int:
    return sum(i*i for i in range(n))

if __name__ == "__main__":    # required for multiprocessing on some platforms
    with ProcessPoolExecutor() as pool:
        inputs = [100_000, 200_000, 300_000]
        results2 = list(pool.map(cpu_task, inputs))
    print("process results:", results2)
