"""
PYTHON FOR BACKEND 5: concurrency, threads and asyncio (standard library only)

Run it:   python3 05_async_and_concurrency.py

THE PROBLEM A web server spends most of its time WAITING (for the database, another API, a disk).
If it handles one request at a time, one slow call stalls everybody. Concurrency means making
progress on many things while some of them wait.

WHICH TOOL?
  waiting on network/disk/DB (I/O-bound)   asyncio (thousands of tasks, one thread) or threads
  heavy number-crunching (CPU-bound)       multiprocessing / ProcessPoolExecutor. In CPython the GIL
                                           lets only one thread run Python code at a time, so threads
                                           do NOT speed up CPU work, only waiting.
  blocking library, cannot be changed      run it in a thread: asyncio.to_thread(...)

ASYNCIO IN FIVE LINES
  async def f(): ...        a coroutine function; calling it creates a coroutine, it does not run yet
  await something()         "pause me here until this finishes, and let other tasks run meanwhile"
  asyncio.run(main())       start the event loop (do this once, at the very top)
  asyncio.gather(a, b, c)   run several awaitables concurrently, collect all results
  THE GOLDEN RULE: never call a blocking function (time.sleep, requests.get, a slow loop) inside
  `async def`. It freezes the whole event loop and every other request with it.

HOW THIS CONNECTS TO FASTAPI (see lesson 3): an `async def` endpoint runs ON the event loop, so it
must only await non-blocking things. A plain `def` endpoint is run in a thread pool for you, which is
why the Todo API (using the blocking sqlite3 module) correctly used `def`.
"""
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor


async def fake_api_call(number: int, delay: float = 0.2) -> int:
    await asyncio.sleep(delay)  # stands in for a network request: we WAIT, we do not work
    return number * 10


async def sequential_vs_concurrent() -> None:
    start = time.perf_counter()
    one_by_one = [await fake_api_call(n) for n in range(5)]  # each await finishes before the next starts
    sequential = time.perf_counter() - start

    start = time.perf_counter()
    together = await asyncio.gather(*(fake_api_call(n) for n in range(5)))  # all five wait at the same time
    concurrent = time.perf_counter() - start

    assert one_by_one == together == [0, 10, 20, 30, 40]  # same answers, in the same order
    assert sequential >= 0.9  # 5 x 0.2 seconds
    assert concurrent < 0.6  # about 0.2 seconds: the waits overlapped


async def limiting_concurrency() -> None:
    gate = asyncio.Semaphore(2)  # at most 2 at a time: be polite to the API or database you call
    running = peak = 0

    async def guarded(n: int) -> int:
        nonlocal running, peak
        async with gate:
            running += 1
            peak = max(peak, running)
            result = await fake_api_call(n, delay=0.05)
            running -= 1
            return result

    results = await asyncio.gather(*(guarded(n) for n in range(6)))
    assert results == [0, 10, 20, 30, 40, 50] and peak == 2


async def timeouts_and_failures() -> None:
    try:
        await asyncio.wait_for(fake_api_call(1, delay=1.0), timeout=0.05)  # never wait forever on anything
    except asyncio.TimeoutError:
        pass
    else:
        raise AssertionError("should have timed out")

    async def sometimes_fails(n: int) -> int:
        if n == 2:
            raise ValueError("bad item")
        return n

    outcomes = await asyncio.gather(*(sometimes_fails(n) for n in range(4)), return_exceptions=True)
    assert outcomes[0] == 0 and outcomes[3] == 3  # one failure does not lose the other results
    assert isinstance(outcomes[2], ValueError)


async def blocking_calls_freeze_the_loop() -> None:
    ticks = 0

    async def heartbeat() -> None:  # proves whether the event loop is alive
        nonlocal ticks
        while True:
            ticks += 1
            await asyncio.sleep(0.05)

    task = asyncio.create_task(heartbeat())
    await asyncio.sleep(0)  # let the heartbeat run once
    assert ticks == 1

    time.sleep(0.3)  # BAD: a blocking call inside async code
    assert ticks == 1  # the heartbeat could not run at all while we blocked: the whole server was frozen

    await asyncio.to_thread(time.sleep, 0.3)  # GOOD: the blocking call runs in a worker thread
    assert ticks >= 3  # the loop kept ticking, so other requests would have been served
    task.cancel()


def threads_for_blocking_io() -> None:
    def blocking_download(n: int) -> int:
        time.sleep(0.1)  # a library call you cannot make async
        return n * n

    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as pool:
        squares = list(pool.map(blocking_download, range(5)))
    assert squares == [0, 1, 4, 9, 16] and time.perf_counter() - start < 0.4  # 0.5 s of waiting, in 0.1 s


EXERCISES = """
1. Write fetch_all(urls, limit) that downloads many pages with at most `limit` at once
   (simulate each with asyncio.sleep) and returns results in the original order.
2. Add a retry helper: await retry(coro_factory, attempts=3, delay=0.1) that retries on ValueError.
3. Build a producer/consumer pipeline with asyncio.Queue: one task fills it, three tasks drain it.
4. Time a CPU-heavy function (sum of squares up to 10**7) in 4 threads versus 4 processes
   (ProcessPoolExecutor). Which is faster, and why?
5. Make the Todo API's endpoints `async def` with an async driver (aiosqlite or asyncpg) and measure.
"""


async def run_async_sections() -> None:
    for section in (sequential_vs_concurrent, limiting_concurrency, timeouts_and_failures,
                    blocking_calls_freeze_the_loop):
        await section()
        print(f"  ok  {section.__name__}")


def main() -> None:
    asyncio.run(run_async_sections())  # ONE event loop for the whole program
    threads_for_blocking_io()
    print("  ok  threads_for_blocking_io")
    print("OK")


if __name__ == "__main__":
    main()
