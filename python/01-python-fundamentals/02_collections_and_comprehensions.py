"""
PYTHON FUNDAMENTALS 2: lists, tuples, dicts, sets, comprehensions, generators

Run it:   python3 02_collections_and_comprehensions.py

WHAT YOU LEARN
  1. list (ordered, mutable)      4. set (unique, fast membership)
  2. tuple (ordered, immutable)   5. comprehensions, sorted(key=), lambda
  3. dict (key -> value)          6. Counter, defaultdict, copy vs deepcopy, generators

WHICH ONE DO I PICK?
  list  -> an ordered pile you will change         tuple -> a fixed record, usable as a dict key
  dict  -> look things up by a key in O(1)         set   -> "have I seen this?" in O(1), no duplicates
"""
import copy
from collections import Counter, defaultdict, namedtuple


def lists():
    nums = [5, 2, 8]
    nums.append(1)  # add one at the end        O(1)
    nums.extend([7, 3])  # add many at the end
    nums.insert(0, 9)  # add at the front          O(n): everything shifts right
    assert nums == [9, 5, 2, 8, 1, 7, 3]
    assert nums.pop() == 3 and nums.pop(0) == 9  # pop() end O(1), pop(0) O(n)
    nums.remove(8)  # removes the first VALUE equal to 8
    assert nums == [5, 2, 1, 7]
    assert sorted(nums) == [1, 2, 5, 7] and nums == [5, 2, 1, 7]  # sorted() returns a new list
    nums.sort(reverse=True)  # .sort() changes the list in place and returns None
    assert nums == [7, 5, 2, 1]
    assert nums[1:3] == [5, 2] and nums[::-1] == [1, 2, 5, 7]
    first, *middle, last = nums  # star-unpacking
    assert (first, middle, last) == (7, [5, 2], 1)
    grid = [[0] * 3 for _ in range(2)]  # correct 2D list: one new row per iteration
    grid[0][0] = 1
    assert grid == [[1, 0, 0], [0, 0, 0]]
    bad = [[0] * 3] * 2  # BUG: both rows are the SAME list object
    bad[0][0] = 1
    assert bad == [[1, 0, 0], [1, 0, 0]]


Point = namedtuple("Point", "x y")


def tuples():
    p = (3, 4)
    try:
        p[0] = 9
    except TypeError:
        pass
    else:
        raise AssertionError("tuples are immutable")
    seen = {(0, 0): "origin", (1, 2): "a"}  # tuples are hashable, so they can be dict keys
    assert seen[(1, 2)] == "a"
    pt = Point(1, 2)
    assert pt.x == 1 and pt == (1, 2)  # a namedtuple is a tuple with names


def dicts():
    stock = {"apple": 3, "pear": 0}
    assert stock.get("kiwi") is None and stock.get("kiwi", 0) == 0  # .get never raises
    try:
        stock["kiwi"]
    except KeyError:
        pass
    stock["kiwi"] = 5
    stock.setdefault("fig", 1)  # set only if missing
    stock.update(pear=2)
    assert stock == {"apple": 3, "pear": 2, "kiwi": 5, "fig": 1}
    assert list(stock) == ["apple", "pear", "kiwi", "fig"]  # insertion order is kept
    assert {k: v * 2 for k, v in stock.items() if v > 1} == {"apple": 6, "pear": 4, "kiwi": 10}
    assert {**{"a": 1}, **{"a": 2, "b": 3}} == {"a": 2, "b": 3}  # merge, right side wins
    assert "apple" in stock  # membership tests KEYS
    del stock["apple"]
    assert "apple" not in stock


def sets():
    a, b = {1, 2, 3}, {3, 4}
    assert a | b == {1, 2, 3, 4}  # union
    assert a & b == {3}  # intersection
    assert a - b == {1, 2}  # difference
    assert a ^ b == {1, 2, 4}  # symmetric difference
    assert list(dict.fromkeys([3, 1, 3, 2, 1])) == [3, 1, 2]  # de-duplicate, keep order
    assert len(set("mississippi")) == 4  # m, i, s, p
    assert set() != {}  # {} is an empty DICT; use set() for an empty set


def comprehensions_and_sorting():
    assert [n * n for n in range(5)] == [0, 1, 4, 9, 16]
    assert [n for n in range(10) if n % 3 == 0] == [0, 3, 6, 9]
    assert [(x, y) for x in (1, 2) for y in "ab"] == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]
    assert {len(w) for w in ["aa", "bb", "ccc"]} == {2, 3}
    people = [("Asha", 31), ("Ben", 25), ("Cy", 31)]
    assert sorted(people, key=lambda p: p[1]) == [("Ben", 25), ("Asha", 31), ("Cy", 31)]  # stable
    assert sorted(people, key=lambda p: (-p[1], p[0])) == [("Asha", 31), ("Cy", 31), ("Ben", 25)]
    assert max(people, key=lambda p: p[1])[0] == "Asha"  # first maximum wins
    assert list(map(str.upper, ["a", "b"])) == ["A", "B"]


def counting_and_copying():
    counts = Counter("banana")
    assert counts == {"a": 3, "n": 2, "b": 1} and counts.most_common(1) == [("a", 3)]
    groups = defaultdict(list)  # missing key -> new empty list automatically
    for word in ["eat", "tea", "tan", "ate", "nat"]:
        groups["".join(sorted(word))].append(word)
    assert groups["aet"] == ["eat", "tea", "ate"]

    original = [[1, 2], [3]]
    shallow = original.copy()  # new outer list, SAME inner lists
    deep = copy.deepcopy(original)  # everything duplicated
    original[0].append(99)
    assert shallow[0] == [1, 2, 99] and deep[0] == [1, 2]


def countdown(n):
    while n > 0:
        yield n  # a generator produces values one at a time, on demand
        n -= 1


def generators():
    assert list(countdown(3)) == [3, 2, 1]
    squares = (n * n for n in range(10 ** 9))  # nothing is computed yet: no memory blow-up
    assert next(squares) == 0 and next(squares) == 1
    assert sum(n for n in range(101)) == 5050


EXERCISES = """
1. Write dedupe(items) returning unique items in first-seen order.
2. Write invert(d) swapping keys and values of a dict (what if two keys share a value?).
3. Group a list of words by length into a dict of lists using defaultdict.
4. Write flatten(list_of_lists) with a comprehension, then as a generator.
5. Given a sentence, print the 3 most common words with Counter.
"""


def main():
    for section in (lists, tuples, dicts, sets, comprehensions_and_sorting, counting_and_copying, generators):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":
    main()
