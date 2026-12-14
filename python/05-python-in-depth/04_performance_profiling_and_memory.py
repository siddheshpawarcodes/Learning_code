"""
PYTHON IN DEPTH 4: making code fast the professional way: measure, find the hot spot, fix, re-measure

Run it:   python3 04_performance_profiling_and_memory.py

THE RULES
  1. Make it CORRECT first. A fast wrong answer is worthless.
  2. MEASURE. Programmers are bad at guessing where time goes. Use a profiler, not a hunch.
  3. Fix the BIGGEST cost first. Speeding up code that takes 2% of the time changes nothing.
  4. Prefer a better ALGORITHM or data structure over tweaking lines (the Big-O lessons pay off here).
  5. Measure again, so you know it worked, and keep a test so it stays correct.

TIMING NOTE: clocks are noisy (other programs run, the CPU speeds up and down). This file therefore
asserts only on COUNTS (exact, repeatable) and on very large timing gaps, using the best of several runs.
"""
import cProfile
import collections
import functools
import io
import pstats
import sys
import time
import timeit
import tracemalloc


# ---- 1. count the work instead of timing it -----------------------------------------------
class Counted:
    """A value that counts how many times it was compared. Exact, and the same on every computer."""

    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        Counted.comparisons += 1
        return self.value == other.value

    def __hash__(self):
        return hash(self.value)


def comparisons_for(search):
    Counted.comparisons = 0
    search()
    return Counted.comparisons


# ---- 2. the same question, two algorithms: does any pair add up to the target? ------------
def has_pair_slow(nums, target):  # O(n^2): look at every pair
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return True
    return False


def has_pair_fast(nums, target):  # O(n): remember what we have seen
    seen = set()
    for x in nums:
        if target - x in seen:
            return True
        seen.add(x)
    return False


# ---- 3. a program with one hidden hot spot, for the profiler to find ----------------------
def slow_lookup(items, wanted):
    return [w for w in wanted if w in items]  # `in` on a LIST scans it: O(len(items)) per check


def build_report(n):
    items = list(range(n))  # a list...
    wanted = list(range(0, n, 3))
    found = slow_lookup(items, wanted)  # ...so this is the hot spot
    return len(found)


def fixed_report(n):
    items = set(range(n))  # a set: `in` is a hash lookup
    wanted = list(range(0, n, 3))
    return len([w for w in wanted if w in items])


def profile(func, *args):
    """Run func under cProfile; return (result, the report text sorted by cumulative time)."""
    profiler = cProfile.Profile()
    result = profiler.runcall(func, *args)
    stream = io.StringIO()
    pstats.Stats(profiler, stream=stream).sort_stats("cumulative").print_stats(8)
    return result, stream.getvalue()


# ---- 4. memory: lists hold everything, generators hold one recipe -------------------------
def peak_memory(make):
    tracemalloc.start()
    make()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


# ---- 5. caching changes the number of calls, not just the speed ---------------------------
CALLS = collections.Counter()


def price_uncached(sku):
    CALLS["uncached"] += 1
    return len(sku) * 10


@functools.lru_cache(maxsize=128)
def price_cached(sku):
    CALLS["cached"] += 1
    return len(sku) * 10


def best_time(func, repeat=3):
    return min(timeit.repeat(func, number=1, repeat=repeat))  # the best of several runs ignores random slow-downs


def test_all():
    # counting beats timing: a list search compares up to n items, a set compares about one
    n = 2000
    as_list = [Counted(i) for i in range(n)]
    as_set = set(as_list)
    target = Counted(n - 1)  # the worst case for the list: the very last item
    assert comparisons_for(lambda: target in as_list) == n
    assert comparisons_for(lambda: target in as_set) <= 2

    # two algorithms, same answers, very different work
    data = list(range(1, 1500))
    assert has_pair_slow(data, 2997) == has_pair_fast(data, 2997) is True
    assert has_pair_slow(data, 5000) == has_pair_fast(data, 5000) is False
    assert has_pair_slow([], 1) is False and has_pair_fast([5], 10) is False
    assert best_time(lambda: has_pair_slow(data, 5000)) > 5 * best_time(lambda: has_pair_fast(data, 5000))

    # a profiler shows where the time goes: the report names the hot function
    result, report = profile(build_report, 6000)
    assert result == 2000
    assert "slow_lookup" in report and "function calls" in report
    assert fixed_report(6000) == result  # same answer from the fixed version...
    assert best_time(lambda: build_report(6000)) > 5 * best_time(lambda: fixed_report(6000))  # ...far sooner

    # the right data structure for a queue: list.pop(0) shifts every item, deque.popleft does not
    def drain_list():
        items = list(range(20000))
        while items:
            items.pop(0)

    def drain_deque():
        items = collections.deque(range(20000))
        while items:
            items.popleft()

    assert best_time(drain_list) > 3 * best_time(drain_deque)

    # memory: tracemalloc measures the peak; sys.getsizeof measures one object (not what it points to)
    list_peak = peak_memory(lambda: sum([i * i for i in range(100_000)]))
    generator_peak = peak_memory(lambda: sum(i * i for i in range(100_000)))
    assert list_peak > 20 * generator_peak
    assert sys.getsizeof([]) == sys.getsizeof([]) < sys.getsizeof(list(range(100)))
    assert sys.getsizeof([[0] * 1000]) < 200  # shallow: the inner list's 1000 slots are not counted

    # caching: the cached function runs its body once per distinct argument
    for _ in range(5):
        price_uncached("ab")
        price_cached("ab")
    price_cached("abc")
    assert CALLS["uncached"] == 5 and CALLS["cached"] == 2
    info = price_cached.cache_info()
    assert (info.hits, info.misses) == (4, 2)

    # a little tool: time a block (perf_counter is the right clock for measuring durations)
    start = time.perf_counter()
    sum(range(10_000))
    assert 0 <= time.perf_counter() - start < 5


EXERCISES = """
1. Profile your own slowest script with: python3 -m cProfile -s cumulative your_script.py | head -20
2. Rewrite has_pair_slow so it sorts first and uses two pointers (O(n log n), O(1) extra space).
3. Find the duplicates in a list of 100,000 numbers three ways (nested loops, sort, set) and time them.
4. Measure str += in a loop versus ''.join(list_of_parts). Which is it, in YOUR Python version?
5. Use tracemalloc.take_snapshot() to find which line of a program allocates the most memory.
6. Read about the GIL, then explain why threads speed up waiting on the network but not number crunching.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
