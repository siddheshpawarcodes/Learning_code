"""
PYTHON IN DEPTH 2: iterators, generators, lazy pipelines, itertools

Run it:   python3 02_iterators_generators_itertools.py

A `for` loop works on ANYTHING that can hand out items one at a time. Python calls that an
ITERABLE. This lesson shows what happens under the loop, and why the lazy style it enables
(compute an item only when someone asks for it) is how Python programs handle big data in
constant memory.

THE PROTOCOL (two methods, nothing more)
    iter(x)      asks the iterable for an ITERATOR
    next(it)     asks the iterator for the next item; it raises StopIteration when there are none
A for loop is just: it = iter(x); then next(it) again and again until StopIteration.
"""
import itertools
import sys


# ---- 1. what a for loop really does -------------------------------------------------------
def manual_for_loop(iterable):
    collected = []
    iterator = iter(iterable)
    while True:
        try:
            item = next(iterator)
        except StopIteration:
            break
        collected.append(item)
    return collected


# ---- 2. your own iterator, the long way ---------------------------------------------------
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):  # an iterator returns itself
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


# ---- 3. the same thing as a GENERATOR: `yield` writes the iterator for you ----------------
def countdown(start):
    while start > 0:
        yield start  # pause here, hand out a value, resume here on the next request
        start -= 1


def fibonacci():  # an INFINITE sequence is fine: it only works when asked
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# ---- 4. lazy pipelines: each stage pulls from the one before ------------------------------
def read_numbers(lines):
    for line in lines:
        line = line.strip()
        if line:
            yield int(line)


def only_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            yield n


def squared(numbers):
    for n in numbers:
        yield n * n


def batched(iterable, size):
    """Yield lists of `size` items: how you send 1,000,000 rows to a database 500 at a time."""
    iterator = iter(iterable)
    while True:
        chunk = list(itertools.islice(iterator, size))
        if not chunk:
            return
        yield chunk


def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)  # `yield from` hands over to another generator
        else:
            yield item


# ---- 5. a generator can receive values too (the idea behind async/await) ------------------
def running_average():
    total, count, average = 0.0, 0, None
    while True:
        value = yield average  # `yield` is also an expression: whatever send() passes in
        total += value
        count += 1
        average = total / count


# ---- 6. generator expressions and itertools -----------------------------------------------
def test_all():
    assert manual_for_loop([10, 20, 30]) == [10, 20, 30]
    assert manual_for_loop("abc") == ["a", "b", "c"] and manual_for_loop({}) == []

    numbers = [1, 2, 3]
    it = iter(numbers)
    assert (next(it), next(it), next(it)) == (1, 2, 3)
    try:
        next(it)
        raise AssertionError("an exhausted iterator must raise StopIteration")
    except StopIteration:
        pass
    assert next(it, "default") == "default"  # next() with a default never raises

    assert list(Countdown(3)) == list(countdown(3)) == [3, 2, 1]
    counter = Countdown(2)
    assert list(counter) == [2, 1] and list(counter) == []  # an iterator is single-use: it is now empty
    assert list(countdown(2)) == [2, 1] and list(countdown(2)) == [2, 1]  # a fresh generator each call

    assert list(itertools.islice(fibonacci(), 10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    # laziness: nothing runs until something asks
    log = []

    def noisy():
        for i in range(3):
            log.append("made " + str(i))
            yield i

    pipeline = noisy()
    assert log == []  # creating the generator ran none of its body
    assert next(pipeline) == 0 and log == ["made 0"]  # exactly one step

    lines = ["1", "2", "", "3", "4", "10"]
    assert list(squared(only_even(read_numbers(lines)))) == [4, 16, 100]
    assert list(batched(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]]
    assert list(flatten([1, [2, [3, [4]], 5], 6])) == [1, 2, 3, 4, 5, 6]

    average = running_average()
    next(average)  # "prime" the generator: run it up to its first yield
    assert (average.send(10), average.send(20), average.send(60)) == (10.0, 15.0, 30.0)

    # memory: a list holds every item; a generator holds one recipe
    big_list = [n * n for n in range(100_000)]
    big_generator = (n * n for n in range(100_000))
    assert sys.getsizeof(big_generator) < 1000 < sys.getsizeof(big_list)
    assert sum(big_generator) == sum(big_list)  # same answer, a tiny fraction of the memory
    assert any(n > 5 for n in range(10**12))  # stops at 6: a list of 10**12 would never fit in memory

    # itertools: a toolbox of lazy building blocks
    assert list(itertools.chain([1, 2], (3,), "ab")) == [1, 2, 3, "a", "b"]
    assert list(itertools.islice(itertools.count(10, 5), 4)) == [10, 15, 20, 25]
    assert list(itertools.accumulate([1, 2, 3, 4])) == [1, 3, 6, 10]  # running totals
    assert list(itertools.product("ab", [1, 2])) == [("a", 1), ("a", 2), ("b", 1), ("b", 2)]
    assert list(itertools.permutations("abc", 2))[:3] == [("a", "b"), ("a", "c"), ("b", "a")]
    assert list(itertools.combinations([1, 2, 3, 4], 2))[:3] == [(1, 2), (1, 3), (1, 4)]
    assert list(itertools.zip_longest([1, 2, 3], "ab", fillvalue="-")) == [(1, "a"), (2, "b"), (3, "-")]
    assert list(itertools.takewhile(lambda n: n < 4, [1, 2, 5, 3])) == [1, 2]
    pairs = [("fruit", "apple"), ("fruit", "pear"), ("veg", "kale")]  # groupby needs SORTED input
    grouped = {key: [v for _, v in group] for key, group in itertools.groupby(pairs, key=lambda p: p[0])}
    assert grouped == {"fruit": ["apple", "pear"], "veg": ["kale"]}
    assert list(zip(range(3), "abc")) == [(0, "a"), (1, "b"), (2, "c")]
    assert list(enumerate("ab", start=1)) == [(1, "a"), (2, "b")]


EXERCISES = """
1. Write read_lines(path) as a generator and count the lines containing 'ERROR' without loading the file.
2. Write a generator primes() that never ends, then take the first 20 with itertools.islice.
3. Write window(iterable, n) that yields tuples of the last n items (a sliding window), lazily.
4. Write merge_sorted(a, b) that merges two sorted iterables lazily (heapq.merge does it: compare your version).
5. Make a class whose __iter__ is a generator function (the easy way to make an iterable class).
6. Use itertools.groupby to run-length encode 'aaabccdddd' into [('a', 3), ('b', 1), ('c', 2), ('d', 4)].
"""

if __name__ == "__main__":
    test_all()
    print("OK")
