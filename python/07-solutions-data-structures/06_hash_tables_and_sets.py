"""
PYTHON SOLUTIONS: Hash Tables and Sets (all 50 practice problems)

JavaScript course, Phase 5, topic 6. The problems are in 05-data-structures/06-hash-tables-and-sets/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (hashKey -> hash_key, indexFor -> index_for). In the JS
course an entry is the object `{ key, value }`; here it is the dict `{"key": ..., "value": ...}`, and a
`size` that is a property in JS is a plain attribute (or a @property) here. undefined -> None, RangeError ->
ValueError, TypeError stays TypeError, arrays -> lists. The hash functions read characters with ord(), so keep
to ordinary text (JavaScript's charCodeAt differs only for emoji and other characters above U+FFFF).

Python has dict and set, which ARE hash tables. These solutions build the tables by hand on purpose.
"""
from collections import deque
from decimal import Decimal, ROUND_HALF_UP

# ---- The hash-table kit (the Python version of the kit in "How to use this file") -----------------------
PRIME = 1000003
MAX_LOAD = 0.75


def hash_string(text):
    hash_code = 0
    for char in text:
        hash_code = (hash_code * 31 + ord(char)) % PRIME
    return hash_code


def hash_number(number):
    return abs(number) % PRIME


def hash_key(key):
    if isinstance(key, str):
        return hash_string(key)
    if isinstance(key, int) and not isinstance(key, bool):
        return hash_number(key)
    raise TypeError("keys must be strings or whole numbers")


def make_buckets(capacity):
    # One NEW list per bucket. `[[]] * capacity` (or JS `new Array(n).fill([])`) would repeat ONE list n times:
    # that is the bug of problem 07.
    return [[] for _ in range(capacity)]


class HashMap:
    """Chaining hash map: buckets are lists of {"key", "value"} entries; grows past MAX_LOAD."""

    def __init__(self, capacity=8):
        self.capacity = capacity
        self.buckets = make_buckets(capacity)
        self.size = 0

    def index_for(self, key):
        return hash_key(key) % self.capacity

    def find_entry(self, key):
        for entry in self.buckets[self.index_for(key)]:
            if entry["key"] == key:
                return entry
        return None

    def get(self, key):
        entry = self.find_entry(key)
        return None if entry is None else entry["value"]

    def has(self, key):
        return self.find_entry(key) is not None

    def set(self, key, value):
        entry = self.find_entry(key)
        if entry is not None:
            entry["value"] = value
            return
        self.buckets[self.index_for(key)].append({"key": key, "value": value})
        self.size += 1
        if self.size / self.capacity > MAX_LOAD:
            self.resize(self.capacity * 2)

    def delete(self, key):
        bucket = self.buckets[self.index_for(key)]
        for position, entry in enumerate(bucket):
            if entry["key"] == key:
                del bucket[position]
                self.size -= 1
                return True
        return False

    def keys(self):
        return [entry["key"] for bucket in self.buckets for entry in bucket]

    def resize(self, new_capacity):
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = make_buckets(new_capacity)
        for bucket in old_buckets:
            for entry in bucket:
                self.buckets[self.index_for(entry["key"])].append(entry)


def raises(error, func, *args):  # test helper: True when func(*args) raises `error`
    try:
        func(*args)
    except error:
        return True
    return False


# ---- 01 Bucket for a number ----------------------------------------------------------------------------
# Approach: the hash code of a whole number is its value without the minus sign; `%` squeezes it into 0..capacity-1.
def bucket_for_number(key, capacity):
    return abs(key) % capacity


assert bucket_for_number(42, 8) == 2 and bucket_for_number(-42, 8) == 2 and bucket_for_number(16, 8) == 0


# ---- 02 Sum of character codes ----------------------------------------------------------------------
# Approach: add up ord() of every letter. The order of the letters does not matter, which is its weakness.
def char_code_sum(text):
    return sum(ord(char) for char in text)


assert char_code_sum("ab") == 195 and char_code_sum("") == 0 and char_code_sum("cat") == char_code_sum("act") == 312


# ---- 03 Bucket for a word ---------------------------------------------------------------------------
# Approach: hash first, then reduce the hash code to a bucket index.
def bucket_for_word(word, capacity):
    return char_code_sum(word) % capacity


assert bucket_for_word("cat", 8) == 0 and bucket_for_word("dog", 8) == 2 and bucket_for_word("", 5) == 0


# ---- 04 Do two words collide --------------------------------------------------------------------------
# Approach: two DIFFERENT words in the same bucket. A word with itself is one key, not a collision.
def words_collide(word_a, word_b, capacity):
    return word_a != word_b and bucket_for_word(word_a, capacity) == bucket_for_word(word_b, capacity)


assert words_collide("listen", "silent", 8) is True and words_collide("cat", "dog", 8) is False
assert words_collide("cat", "cat", 8) is False


# ---- 05 Load factor ---------------------------------------------------------------------------------------
# Approach: entries divided by buckets (it can pass 1 for a chaining table). Reject fewer than one bucket.
def load_factor(size, capacity):
    if capacity < 1:
        raise ValueError("capacity must be at least 1")
    return size / capacity


assert load_factor(6, 8) == 0.75 and load_factor(10, 4) == 2.5 and raises(ValueError, load_factor, 3, 0)


# ---- 06 Time to resize --------------------------------------------------------------------------------
# Approach: strictly ABOVE the limit: being exactly at maxLoad is still fine.
def needs_resize(size, capacity, max_load):
    return size / capacity > max_load


assert needs_resize(7, 8, 0.75) is True and needs_resize(6, 8, 0.75) is False and needs_resize(0, 8, 0.75) is False


# ---- 07 Fix the shared buckets ----------------------------------------------------------------------
# Approach: the bug was ONE list used for every bucket (see make_buckets in the kit above). Build a new list for
# each bucket, here with a list comprehension.
buckets = make_buckets(3)
buckets[0].append("x")
assert buckets == [["x"], [], []] and make_buckets(0) == []


# ---- 08 Position matters ----------------------------------------------------------------------------
# Approach: read the word like the digits of a number: fold each letter into hash * 31 + code (mod PRIME).
def polynomial_hash(text):
    hash_code = 0
    for char in text:
        hash_code = (hash_code * 31 + ord(char)) % PRIME
    return hash_code


assert polynomial_hash("cat") == 98262 and polynomial_hash("act") == 96402 and polynomial_hash("") == 0
assert polynomial_hash("cat") == hash_string("cat")


# ---- 09 Find in a bucket ---------------------------------------------------------------------------------
# Approach: several keys can share a bucket, so compare the keys. Return None only when none matches (a stored
# value 0, "" or False is a real answer).
def bucket_get(bucket, key):
    for entry in bucket:
        if entry["key"] == key:
            return entry["value"]
    return None


assert bucket_get([{"key": "a", "value": 1}, {"key": "b", "value": 2}], "b") == 2
assert bucket_get([{"key": "a", "value": 1}], "z") is None and bucket_get([{"key": "z", "value": 0}], "z") == 0


# ---- 10 Put in a bucket --------------------------------------------------------------------------------
# Approach: update the entry that has the key, otherwise append a new one. True means "a NEW entry was added".
def bucket_put(bucket, key, value):
    for entry in bucket:
        if entry["key"] == key:
            entry["value"] = value
            return False
    bucket.append({"key": key, "value": value})
    return True


bucket = []
assert bucket_put(bucket, "a", 1) is True and bucket == [{"key": "a", "value": 1}]
assert bucket_put(bucket, "a", 5) is False and bucket == [{"key": "a", "value": 5}]


# ---- 11 Distribute the words ----------------------------------------------------------------------------
# Approach: hash each word, reduce, append to that bucket. Repeated words are stored again.
def distribute_words(words, capacity):
    result = make_buckets(capacity)
    for word in words:
        result[char_code_sum(word) % capacity].append(word)
    return result


assert distribute_words(["cat", "dog", "act"], 4) == [["cat", "act"], [], ["dog"], []]
assert distribute_words([], 3) == [[], [], []]


# ---- 12 Longest chain ----------------------------------------------------------------------------------
# Approach: the worst-case lookup walks the longest bucket. max() of the lengths, 0 for no buckets.
def longest_chain(buckets):
    return max((len(bucket) for bucket in buckets), default=0)


assert longest_chain([["a", "b"], [], ["c"]]) == 2 and longest_chain([[], []]) == 0 and longest_chain([]) == 0


# ---- 13 Count the collisions -------------------------------------------------------------------------
# Approach: remember which buckets are taken; a key landing in a taken bucket is a collision.
def count_collisions(keys, capacity):
    taken = set()
    collisions = 0
    for key in keys:
        index = key % capacity
        if index in taken:
            collisions += 1
        taken.add(index)
    return collisions


assert count_collisions([3, 11, 19, 5], 8) == 2 and count_collisions([1, 2, 3], 8) == 0
assert count_collisions([0, 8, 16, 24], 8) == 3


# ---- 14 Scan or jump ------------------------------------------------------------------------------------
# Approach: scan walks every bucket in order until the key; jump goes straight to bucket key % n. Count the
# numbers each one examines (a missing key means everything the method walks).
def scan_and_jump_costs(buckets, key):
    scan = 0
    for bucket in buckets:
        found = False
        for number in bucket:
            scan += 1
            if number == key:
                found = True
                break
        if found:
            break
    jump = 0
    for number in buckets[key % len(buckets)]:
        jump += 1
        if number == key:
            break
    return {"scan": scan, "jump": jump}


layout = [[8], [9, 1], [], [3, 11, 19]]
assert scan_and_jump_costs(layout, 19) == {"scan": 6, "jump": 3}
assert scan_and_jump_costs(layout, 7) == {"scan": 6, "jump": 3} and scan_and_jump_costs(layout, 8) == {"scan": 1, "jump": 1}


# ---- 15 Which keys move ---------------------------------------------------------------------------------
# Approach: the keys whose index key % capacity differs between the two capacities. That is why a resize must
# rehash every entry instead of copying the old buckets.
def keys_that_move(keys, old_capacity, new_capacity):
    return [key for key in keys if key % old_capacity != key % new_capacity]


assert keys_that_move([5, 9, 2, 14], 4, 8) == [5, 14] and keys_that_move([1, 2, 3], 8, 8) == []
assert keys_that_move([0, 8, 16], 8, 16) == [8]


# ---- 16 Capacity after many inserts ------------------------------------------------------------------
# Approach: simulate. After each insert, WHILE the load factor is above the limit, double the capacity.
def capacity_after_inserts(start_capacity, inserts, max_load):
    capacity = start_capacity
    for size in range(1, inserts + 1):
        while size / capacity > max_load:
            capacity *= 2
    return capacity


assert capacity_after_inserts(8, 6, 0.75) == 8 and capacity_after_inserts(8, 13, 0.75) == 32
assert capacity_after_inserts(4, 0, 0.75) == 4


# ---- 17, 18, 19, 21, 22, 23 -- ChainTable: get, has, delete, set, resize, growth, keys ---------------------
# Approach (one class for the whole family of problems):
#   get / has   walk the key's bucket; has must test the ENTRY, because a stored value can be None.
#   delete      remove the entry from its bucket, lower size, answer True/False.
#   set (19)    an existing key is updated in place: no new entry, no size change.
#   resize (21) fresh buckets, then place EVERY entry again with the new capacity (bucket 0 up, front to back).
#   growth (22) after adding a NEW key, double the capacity while size / capacity is above MAX_LOAD.
#   keys (23)   bucket order: not insertion order, and it changes when the capacity changes.
# The asserts for 17-21 and 23 keep the table below the growth limit, so one class serves them all.
class ChainTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.buckets = make_buckets(capacity)
        self.size = 0

    def index_for(self, key):
        return hash_key(key) % self.capacity

    def set(self, key, value):
        bucket = self.buckets[self.index_for(key)]
        for entry in bucket:
            if entry["key"] == key:
                entry["value"] = value  # existing key: update, do NOT add
                return
        bucket.append({"key": key, "value": value})
        self.size += 1
        if self.size / self.capacity > MAX_LOAD:
            self.resize(self.capacity * 2)

    def get(self, key):
        for entry in self.buckets[self.index_for(key)]:
            if entry["key"] == key:
                return entry["value"]
        return None

    def has(self, key):
        return any(entry["key"] == key for entry in self.buckets[self.index_for(key)])

    def delete(self, key):
        bucket = self.buckets[self.index_for(key)]
        for position, entry in enumerate(bucket):
            if entry["key"] == key:
                del bucket[position]
                self.size -= 1
                return True
        return False

    def resize(self, new_capacity):
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = make_buckets(new_capacity)
        for bucket in old_buckets:
            for entry in bucket:
                self.buckets[self.index_for(entry["key"])].append(entry)

    def keys(self):
        return [entry["key"] for bucket in self.buckets for entry in bucket]

    def entries(self):
        return [[entry["key"], entry["value"]] for bucket in self.buckets for entry in bucket]


table = ChainTable()  # 17
table.set("a", 1)
table.set("b", None)
assert table.get("a") == 1 and table.get("zz") is None and table.has("b") is True and table.has("zz") is False
table = ChainTable()  # 18: 3, 11 and 19 all land in bucket 3
table.set(3, "a")
table.set(11, "b")
table.set(19, "c")
assert table.delete(11) is True and table.delete(11) is False and table.get(19) == "c" and table.size == 2
table = ChainTable()  # 19
table.set("a", 1)
table.set("a", 2)
table.set("b", 3)
assert table.size == 2 and table.get("a") == 2 and table.get("b") == 3
table = ChainTable(4)  # 21
for key in (5, 9, 2, 14):
    table.set(key, key)
table.resize(8)
assert table.capacity == 8 and [e["key"] for e in table.buckets[1]] == [9]
assert [e["key"] for e in table.buckets[5]] == [5] and [e["key"] for e in table.buckets[6]] == [14]
assert all(table.get(key) == key for key in (5, 9, 2, 14)) and table.size == 4
table = ChainTable(4)  # 22
capacities = []
for key in (1, 2, 3, 4, 5, 6, 7):
    table.set(key, key)
    capacities.append(table.capacity)
assert capacities == [4, 4, 4, 8, 8, 8, 16]
table = ChainTable(4)
for key in (1, 2, 3):
    table.set(key, key)
table.set(1, "again")  # exactly at the limit, existing key: no growth
assert table.capacity == 4 and table.size == 3
small = ChainTable(4)  # 23
wide = ChainTable(8)
for key, value in ((9, "a"), (2, "b"), (5, "c")):
    small.set(key, value)
    wide.set(key, value)
assert small.keys() == [9, 5, 2] and wide.keys() == [9, 2, 5] and ChainTable().keys() == []
assert wide.entries() == [[9, "a"], [2, "b"], [5, "c"]]


# ---- 20 Order matters for pairs ----------------------------------------------------------------------
# Approach: the same trick as the text hash: (x * 31 + y) % PRIME, so (1, 2) and (2, 1) differ.
def hash_pair(x, y):
    return (x * 31 + y) % PRIME


assert hash_pair(1, 2) == 33 and hash_pair(2, 1) == 63 and hash_pair(1000000, 5) == 999915


# ---- 24 A HashSet on your HashMap ------------------------------------------------------------------------
# Approach: a set is a map whose values do not matter. add() is "was it missing?" plus a store of True.
class HashSet:
    def __init__(self):
        self.map = HashMap()

    @property
    def size(self):
        return self.map.size

    def add(self, value):
        if self.map.has(value):
            return False
        self.map.set(value, True)
        return True

    def has(self, value):
        return self.map.has(value)

    def delete(self, value):
        return self.map.delete(value)

    def to_array(self):
        return self.map.keys()  # bucket order


hash_set = HashSet()
assert hash_set.add(4) is True and hash_set.add(8) is True and hash_set.add(4) is False and hash_set.has(8) is True
assert hash_set.delete(8) is True and hash_set.delete(8) is False and hash_set.size == 1 and hash_set.to_array() == [4]


# ---- 25 Word counter -----------------------------------------------------------------------------------
# Approach: the map holds word -> count. mostCommon picks the highest count; a tie goes to the word that comes
# first alphabetically.
class WordCounter:
    def __init__(self):
        self.counts = HashMap()
        self.added = 0

    def add(self, word):
        self.counts.set(word, self.counts.get(word) + 1 if self.counts.has(word) else 1)
        self.added += 1

    def count_of(self, word):
        return self.counts.get(word) if self.counts.has(word) else 0

    def distinct(self):
        return self.counts.size

    def total(self):
        return self.added

    def most_common(self):
        best = None
        for word in self.counts.keys():
            count = self.counts.get(word)
            if best is None or count > self.counts.get(best) or (count == self.counts.get(best) and word < best):
                best = word
        return best


counter = WordCounter()
for word in "the cat and the hat and the bat".split():
    counter.add(word)
assert counter.count_of("the") == 3 and counter.count_of("dog") == 0 and counter.distinct() == 5
assert counter.total() == 8 and counter.most_common() == "the" and WordCounter().most_common() is None
tied = WordCounter()
for word in ("pear", "apple", "pear", "apple"):
    tied.add(word)
assert tied.most_common() == "apple"


# ---- 26 Cache hit rate -----------------------------------------------------------------------------------
# Approach: lookup is a get that also counts. A stored value of 0 or None still counts as a HIT, so test
# has(key), not the value.
class StatsCache:
    def __init__(self):
        self.map = HashMap()
        self.hits = 0
        self.misses = 0

    def put(self, key, value):
        self.map.set(key, value)

    def lookup(self, key):
        if self.map.has(key):
            self.hits += 1
            return self.map.get(key)
        self.misses += 1
        return None

    def hit_rate(self):
        lookups = self.hits + self.misses
        return self.hits / lookups if lookups else 0


cache = StatsCache()
cache.put("a", 1)
cache.lookup("a")
cache.lookup("b")
cache.lookup("a")
assert cache.hits == 2 and cache.misses == 1 and cache.hit_rate() == 0.6666666666666666 and StatsCache().hit_rate() == 0
cache.put("z", None)
cache.lookup("z")
assert cache.hits == 3


# ---- 27 Linear probing: find the slot -----------------------------------------------------------------
# Approach: start at key % n, step forward with wrap-around. An EMPTY slot ends the search (the key would have
# been stored there). A full table with an absent key must stop after one lap.
def find_key_slot(slots, key):
    count = len(slots)
    index = key % count
    for _ in range(count):
        if slots[index] is None:
            return -1
        if slots[index] == key:
            return index
        index = (index + 1) % count
    return -1


ring = [None, None, None, 3, 11, 19, None, None]
assert find_key_slot(ring, 19) == 5 and find_key_slot(ring, 35) == -1
assert find_key_slot([15, None, None, None, None, None, None, 7], 15) == 0 and find_key_slot([1, 2, 3], 9) == -1


# ---- 28 Probe counts ------------------------------------------------------------------------------------
# Approach: the same walk, counting the slots examined. The slot that ends the search counts, and a full table
# with an absent key costs one lap (n probes).
def probe_counts(slots, keys):
    count = len(slots)
    result = []
    for key in keys:
        index = key % count
        probes = 0
        while probes < count:
            probes += 1
            if slots[index] is None or slots[index] == key:
                break
            index = (index + 1) % count
        result.append(probes)
    return result


assert probe_counts(ring, [3, 19, 35, 6]) == [1, 3, 4, 1] and probe_counts([1, 2, 3], [4]) == [3]


# ---- 29, 36 -- ProbingTable: delete with a tombstone, and set that reuses one ----------------------------
# Approach: deleting must NOT write None: that would cut the probe path of keys stored after it. Write the shared
# TOMBSTONE instead. A tombstone still takes up a slot, so `used` (live + tombstones) does not drop on delete.
# set (36): update in place if the key exists (even when a tombstone is earlier on its path); otherwise take the
# FIRST reusable slot: the first tombstone, else the first empty slot. Reusing a tombstone leaves `used` alone;
# filling an empty slot adds one.
TOMBSTONE = {"deleted": True}


class ProbingTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.slots = [None] * capacity
        self.size = 0
        self.used = 0

    def start_index(self, key):
        return hash_key(key) % self.capacity

    def find_slot(self, key):
        index = self.start_index(key)
        for _ in range(self.capacity):
            slot = self.slots[index]
            if slot is None:
                return -1
            if slot is not TOMBSTONE and slot["key"] == key:
                return index
            index = (index + 1) % self.capacity
        return -1

    def get(self, key):
        index = self.find_slot(key)
        return None if index == -1 else self.slots[index]["value"]

    def delete(self, key):
        index = self.find_slot(key)
        if index == -1:
            return False
        self.slots[index] = TOMBSTONE
        self.size -= 1
        return True

    def set(self, key, value):
        found = self.find_slot(key)
        if found != -1:
            self.slots[found]["value"] = value
            return
        index = self.start_index(key)
        while self.slots[index] is not None and self.slots[index] is not TOMBSTONE:
            index = (index + 1) % self.capacity
        if self.slots[index] is None:
            self.used += 1
        self.slots[index] = {"key": key, "value": value}
        self.size += 1


probing = ProbingTable()  # 29: 3, 11, 19 sit in slots 3, 4, 5
probing.set(3, "a")
probing.set(11, "b")
probing.set(19, "c")
assert probing.delete(11) is True and probing.get(19) == "c" and probing.get(11) is None
assert probing.delete(11) is False and probing.size == 2 and probing.slots[4] is TOMBSTONE
probing = ProbingTable()  # 36
for key in (3, 11, 19):
    probing.set(key, key)
probing.delete(11)
probing.set(27, "d")
assert [s and s["key"] for s in probing.slots] == [None, None, None, 3, 27, 19, None, None]
assert probing.size == 3 and probing.used == 3
probing = ProbingTable()
for key in (3, 11, 19):
    probing.set(key, key)
probing.delete(11)
probing.set(19, "C")
assert probing.slots[4] is TOMBSTONE and probing.slots[5]["value"] == "C" and probing.size == 2 and probing.used == 3


# ---- 30 Check against the built-in map ---------------------------------------------------------------
# Approach: run every operation on your table AND on a Python dict (the trusted reference). After each one
# compare what get/has/delete returned and the two sizes. Return the first index where anything differs.
def first_mismatch(create_table, operations):
    table = create_table()
    reference = {}
    for index, operation in enumerate(operations):
        kind, key = operation[0], operation[1]
        if kind == "set":
            table.set(key, operation[2])
            reference[key] = operation[2]
        elif kind == "get":
            if table.get(key) != reference.get(key):
                return index
        elif kind == "has":
            if table.has(key) != (key in reference):
                return index
        else:  # delete
            if table.delete(key) != (reference.pop(key, KeyError) is not KeyError):
                return index
        if table.size != len(reference):
            return index
    return -1


class FirstWriteWinsTable:  # a deliberately wrong table (test helper): setting an existing key does nothing
    def __init__(self):
        self.map = HashMap()

    @property
    def size(self):
        return self.map.size

    def set(self, key, value):
        if not self.map.has(key):
            self.map.set(key, value)

    def get(self, key):
        return self.map.get(key)

    def has(self, key):
        return self.map.has(key)

    def delete(self, key):
        return self.map.delete(key)


assert first_mismatch(lambda: HashMap(), [["set", "a", 1], ["get", "a"], ["delete", "a"], ["has", "a"]]) == -1
assert first_mismatch(lambda: FirstWriteWinsTable(), [["set", "a", 1], ["set", "a", 2], ["get", "a"]]) == 2
many_ops = [["set", i % 37, i] for i in range(300)] + [["delete", i, None] for i in range(0, 40, 3)] + [["get", 5], ["has", 7]]
assert first_mismatch(lambda: HashMap(), many_ops) == -1 and first_mismatch(lambda: ChainTable(4), many_ops) == -1


# ---- 31 Same contents, different layout ----------------------------------------------------------------
# Approach: compare WHAT is stored, never how. Same size, and every key of A is in B with an equal value. Use
# has() as well as get(): a stored value of None must not be mistaken for "missing".
def same_contents(table_a, table_b):
    if table_a.size != table_b.size:
        return False
    for key in table_a.keys():
        if not table_b.has(key) or table_b.get(key) != table_a.get(key):
            return False
    return True


map_a, map_b = HashMap(8), HashMap(32)
for key, value in (("a", 1), ("b", 2), ("c", 3)):
    map_a.set(key, value)
for key, value in (("c", 3), ("b", 2), ("a", 1)):
    map_b.set(key, value)
assert same_contents(map_a, map_b) is True
only_x, only_y = HashMap(), HashMap()
only_x.set("x", None)
only_y.set("y", None)
assert same_contents(only_x, only_y) is False
map_b.set("a", 99)
assert same_contents(map_a, map_b) is False


# ---- 32 Count the key comparisons -----------------------------------------------------------------------
# Approach: walk the bucket and add one to `comparisons` for EVERY key looked at, the matching one included.
# With a hash that sends every key to bucket 0 the five lookups cost 1+2+3+4+5; a good hash costs 1 each.
class CountingTable:
    def __init__(self, capacity, hash_function):
        self.capacity = capacity
        self.hash_function = hash_function
        self.buckets = make_buckets(capacity)
        self.comparisons = 0

    def index_for(self, key):
        return self.hash_function(key) % self.capacity

    def set(self, key, value):
        self.buckets[self.index_for(key)].append({"key": key, "value": value})

    def get(self, key):
        for entry in self.buckets[self.index_for(key)]:
            self.comparisons += 1
            if entry["key"] == key:
                return entry["value"]
        return None


bad = CountingTable(8, lambda key: 0)
good = CountingTable(64, hash_string)
for key in "abcde":
    bad.set(key, key)
    good.set(key, key)
for key in "abcde":
    assert bad.get(key) == key and good.get(key) == key
assert bad.comparisons == 15 and good.comparisons == 5 and good.get("zz") is None


# ---- 33 Spread of two hash functions ------------------------------------------------------------------------
# Approach: build the buckets twice (letter sum, then hash_string, both % capacity) and compare the LONGEST
# chain of each. The shorter longest chain spreads the keys better.
def better_hash(words, capacity):
    by_sum = longest_chain(distribute_words(words, capacity))
    by_polynomial_buckets = make_buckets(capacity)
    for word in words:
        by_polynomial_buckets[hash_string(word) % capacity].append(word)
    by_polynomial = longest_chain(by_polynomial_buckets)
    if by_sum < by_polynomial:
        return "sum"
    if by_polynomial < by_sum:
        return "polynomial"
    return "tie"


from itertools import permutations  # noqa: E402  (only used by this check)

assert better_hash(["".join(p) for p in permutations("abcd")], 32) == "polynomial"
assert better_hash(["ad", "ae", "ba"], 4) == "sum" and better_hash(["ab"], 8) == "tie"


# ---- 34 Chain length histogram --------------------------------------------------------------------------
# Approach: histogram[k] = how many buckets hold exactly k entries. Its length is the longest chain plus one;
# no buckets at all gives [0].
def chain_length_histogram(buckets):
    histogram = [0] * (longest_chain(buckets) + 1)
    for bucket in buckets:
        histogram[len(bucket)] += 1
    return histogram


assert chain_length_histogram([["a", "b"], [], ["c"], [], [], ["d", "e"]]) == [3, 1, 2]
assert chain_length_histogram([[], [], []]) == [3] and chain_length_histogram([]) == [0]


# ---- 35 Longest cluster ---------------------------------------------------------------------------------
# Approach: the slots form a ring, so a run can wrap around. Start just AFTER an empty slot (then no run can be
# cut in two), walk once around counting runs of occupied slots. No empty slot at all means one run of length n.
def longest_cluster(slots):
    count = len(slots)
    if all(slot is not None for slot in slots):
        return count
    start = next(i for i in range(count) if slots[i] is None)
    best = run = 0
    for step in range(1, count + 1):
        if slots[(start + step) % count] is not None:
            run += 1
            best = max(best, run)
        else:
            run = 0
    return best


assert longest_cluster(["a", "b", None, None, "c", "d", "e"]) == 5  # the run wraps: c d e a b
assert longest_cluster([None, "a", "b", None, "c"]) == 2 and longest_cluster(["x", "y"]) == 2
assert longest_cluster([]) == 0 and longest_cluster([None, None]) == 0


# ---- 36 Reuse a tombstone: see the ProbingTable above (problems 29 and 36 share one class) ----------------


# ---- 37 Linked chains in the buckets ------------------------------------------------------------------------
# Approach: each bucket holds the FIRST node of a chain (None = empty). set updates an existing node, else the new
# node becomes the new head of its chain. delete unlinks a node: remember the previous node, or move the bucket's
# head when the first node goes.
class ChainNode:
    def __init__(self, key, value, next=None):
        self.key = key
        self.value = value
        self.next = next


class LinkedChainMap:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.buckets = [None] * capacity
        self.size = 0

    def index_for(self, key):
        return hash_key(key) % self.capacity

    def set(self, key, value):
        index = self.index_for(key)
        node = self.buckets[index]
        while node is not None:
            if node.key == key:
                node.value = value
                return
            node = node.next
        self.buckets[index] = ChainNode(key, value, self.buckets[index])
        self.size += 1

    def get(self, key):
        node = self.buckets[self.index_for(key)]
        while node is not None:
            if node.key == key:
                return node.value
            node = node.next
        return None

    def delete(self, key):
        index = self.index_for(key)
        previous, node = None, self.buckets[index]
        while node is not None:
            if node.key == key:
                if previous is None:
                    self.buckets[index] = node.next
                else:
                    previous.next = node.next
                self.size -= 1
                return True
            previous, node = node, node.next
        return False


def chain_keys(linked_map, index):  # test helper: the keys of one chain, first node first
    keys, node = [], linked_map.buckets[index]
    while node is not None:
        keys.append(node.key)
        node = node.next
    return keys


linked = LinkedChainMap()
linked.set(3, "c")
linked.set(11, "b")
linked.set(19, "a")
assert chain_keys(linked, 3) == [19, 11, 3]
linked.set(11, "B")
assert chain_keys(linked, 3) == [19, 11, 3] and linked.size == 3 and linked.get(11) == "B"
assert linked.delete(11) is True and linked.delete(19) is True and linked.delete(99) is False
assert linked.get(3) == "c" and linked.size == 1 and chain_keys(linked, 3) == [3]


# ---- 38 Pick the capacity -----------------------------------------------------------------------------------
# Approach: a key collides when its bucket (key % capacity) is already taken, so collisions = keys - distinct
# buckets. Check the candidates smallest first and keep the first best one: ties go to the smallest.
def best_capacity(keys, candidates):
    def collisions(capacity):
        return len(keys) - len({key % capacity for key in keys})

    return min(sorted(candidates), key=collisions)


assert best_capacity([0, 8, 16, 24, 32, 40], [8, 11, 16]) == 11
assert best_capacity([10, 20, 30, 40, 50], [10, 7, 9, 11]) == 7 and best_capacity([], [5, 3]) == 3


# ---- 39 Capped FIFO cache --------------------------------------------------------------------------------
# Approach: a map for the values plus a queue of keys in insertion order. A NEW key arriving at a full cache first
# evicts the oldest key (the queue's front). Updating a cached key changes no age. get changes nothing.
class FifoCache:
    def __init__(self, limit):
        self.limit = limit
        self.map = HashMap()
        self.order = deque()  # keys, oldest first

    @property
    def size(self):
        return self.map.size

    def put(self, key, value):
        if self.map.has(key):
            self.map.set(key, value)
            return
        if self.map.size >= self.limit:
            self.map.delete(self.order.popleft())
        self.map.set(key, value)
        self.order.append(key)

    def get(self, key):
        return self.map.get(key)


fifo = FifoCache(2)
fifo.put("a", 1)
fifo.put("b", 2)
fifo.put("c", 3)
assert fifo.get("a") is None and fifo.get("b") == 2 and fifo.size == 2
fifo.put("b", 20)  # an update: b keeps its place as the OLDEST key
fifo.put("d", 4)
assert fifo.get("b") is None and fifo.get("c") == 3 and fifo.get("d") == 4


# ---- 40 Keys must not change ------------------------------------------------------------------------------
# Approach: the bucket is chosen from the point's CONTENT. If the set kept the caller's own dict and the caller
# later changed point["x"], the stored point would sit in the bucket of its OLD coordinates and could not be
# found. So store a COPY.
class PointSet:
    def __init__(self, capacity=16):
        self.capacity = capacity
        self.buckets = make_buckets(capacity)
        self.size = 0

    def index_for(self, point):
        return (point["x"] * 31 + point["y"]) % self.capacity

    def has(self, point):
        for stored in self.buckets[self.index_for(point)]:
            if stored["x"] == point["x"] and stored["y"] == point["y"]:
                return True
        return False

    def add(self, point):
        if self.has(point):
            return False
        self.buckets[self.index_for(point)].append({"x": point["x"], "y": point["y"]})  # a copy
        self.size += 1
        return True


points = PointSet()
p = {"x": 1, "y": 2}
assert points.add(p) is True and points.add({"x": 1, "y": 2}) is False
p["x"] = 9
assert points.has({"x": 1, "y": 2}) is True and points.has({"x": 9, "y": 2}) is False and points.size == 1


# ---- 41 Session store with expiry ------------------------------------------------------------------------------
# Approach: the map holds id -> {data, created_at}. A session is valid while now - created_at < ttl. get() removes
# an expired session as it finds it; purge() sweeps every expired one and counts them. size counts what is stored,
# including expired sessions nobody has touched yet.
class SessionStore:
    def __init__(self, ttl):
        self.ttl = ttl
        self.map = HashMap()

    @property
    def size(self):
        return self.map.size

    def set(self, id, data, now):
        self.map.set(id, {"data": data, "created_at": now})

    def get(self, id, now):
        session = self.map.get(id)
        if session is None:
            return None
        if now - session["created_at"] < self.ttl:
            return session["data"]
        self.map.delete(id)
        return None

    def purge(self, now):
        removed = 0
        for id in self.map.keys():  # keys() is a new list, so deleting while looping is safe
            if now - self.map.get(id)["created_at"] >= self.ttl:
                self.map.delete(id)
                removed += 1
        return removed


store = SessionStore(10)
store.set("s1", {"user": "ann"}, 0)
store.set("s2", {"user": "bob"}, 5)
assert store.get("s1", 9) == {"user": "ann"} and store.get("s1", 10) is None and store.size == 1
assert store.purge(15) == 1 and store.size == 0 and store.get("nobody", 1) is None
store.set("s3", "x", 20)
store.set("s3", "y", 29)  # replacing a session restarts its timer
assert store.get("s3", 35) == "y"


# ---- 42 Insertion-ordered HashMap ------------------------------------------------------------------------------
# Approach: the hash map finds an entry in O(1); a doubly linked list remembers the order. set updates in place or
# appends at the tail; delete unlinks the entry using its own prev and next links, so no search is needed.
class OrderedEntry:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class OrderedMap:
    def __init__(self):
        self.map = HashMap()  # key -> OrderedEntry
        self.head = None
        self.tail = None
        self.size = 0

    def has(self, key):
        return self.map.has(key)

    def get(self, key):
        entry = self.map.get(key)
        return None if entry is None else entry.value

    def set(self, key, value):
        entry = self.map.get(key)
        if entry is not None:
            entry.value = value  # update in place: the order does not change
            return
        entry = OrderedEntry(key, value)
        entry.prev = self.tail
        if self.tail is None:
            self.head = entry
        else:
            self.tail.next = entry
        self.tail = entry
        self.map.set(key, entry)
        self.size += 1

    def delete(self, key):
        entry = self.map.get(key)
        if entry is None:
            return False
        if entry.prev is None:
            self.head = entry.next
        else:
            entry.prev.next = entry.next
        if entry.next is None:
            self.tail = entry.prev
        else:
            entry.next.prev = entry.prev
        self.map.delete(key)
        self.size -= 1
        return True

    def keys(self):
        keys, entry = [], self.head
        while entry is not None:
            keys.append(entry.key)
            entry = entry.next
        return keys


ordered = OrderedMap()
for key, value in (("a", 1), ("b", 2), ("c", 3)):
    ordered.set(key, value)
assert ordered.keys() == ["a", "b", "c"]
ordered.set("b", 20)
assert ordered.keys() == ["a", "b", "c"] and ordered.get("b") == 20
assert ordered.delete("b") is True and ordered.keys() == ["a", "c"] and ordered.delete("b") is False
ordered.set("b", 5)
assert ordered.keys() == ["a", "c", "b"] and ordered.size == 3 and ordered.tail.key == "b" and ordered.head.key == "a"
for key in ("a", "c", "b"):
    ordered.delete(key)
assert ordered.head is None and ordered.tail is None and ordered.size == 0


# ---- 43 LRU cache ------------------------------------------------------------------------------------------
# Approach: a hash map key -> node, plus a doubly linked list ordered by use: head = most recent, tail = least.
# get and put both move the node to the front. A new key arriving at a full cache evicts the tail first, and the
# evicted key must also be deleted from the map.
class LruNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LruCache:
    def __init__(self, limit):
        self.limit = limit
        self.map = HashMap()  # key -> LruNode
        self.head = None  # most recently used
        self.tail = None  # least recently used
        self.size = 0

    def detach(self, node):
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = None
        node.next = None

    def add_to_front(self, node):
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node

    def get(self, key):
        node = self.map.get(key)
        if node is None:
            return None
        self.detach(node)
        self.add_to_front(node)
        return node.value

    def put(self, key, value):
        node = self.map.get(key)
        if node is not None:
            node.value = value
            self.detach(node)
            self.add_to_front(node)
            return
        if self.size == self.limit:
            oldest = self.tail
            self.detach(oldest)
            self.map.delete(oldest.key)
            self.size -= 1
        node = LruNode(key, value)
        self.map.set(key, node)
        self.add_to_front(node)
        self.size += 1

    def keys(self):
        keys, node = [], self.head
        while node is not None:
            keys.append(node.key)
            node = node.next
        return keys


lru = LruCache(2)
lru.put("a", 1)
lru.put("b", 2)
assert lru.get("a") == 1
lru.put("c", 3)  # b was used least recently, so it goes
assert lru.get("b") is None and lru.keys() == ["c", "a"]
lru.put("a", 10)
lru.put("d", 4)
assert lru.get("c") is None and lru.keys() == ["d", "a"] and lru.size == 2 and lru.get("a") == 10
assert lru.keys() == ["a", "d"]


# ---- 44 Open addressing table with growth ---------------------------------------------------------------
# Approach: linear probing with wrap-around and tombstones, built from problems 27, 29 and 36. Before adding a NEW
# key, if (used + 1) / capacity would go above 0.5, REBUILD: put every live entry into fresh slots (all
# tombstones disappear). The capacity doubles when the live entries need room ((size + 1) * 4 > capacity);
# otherwise the table was mostly tombstones, and cleaning is enough.
class ProbingMap:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.slots = [None] * capacity
        self.size = 0  # live entries
        self.used = 0  # live entries + tombstones

    def start_index(self, key):
        return hash_key(key) % self.capacity

    def find_slot(self, key):
        index = self.start_index(key)
        for _ in range(self.capacity):  # at most one lap: never loop forever
            slot = self.slots[index]
            if slot is None:
                return -1
            if slot is not TOMBSTONE and slot["key"] == key:
                return index
            index = (index + 1) % self.capacity
        return -1

    def rebuild(self, new_capacity):
        live = [slot for slot in self.slots if slot is not None and slot is not TOMBSTONE]
        self.capacity = new_capacity
        self.slots = [None] * new_capacity
        for entry in live:
            index = self.start_index(entry["key"])
            while self.slots[index] is not None:
                index = (index + 1) % self.capacity
            self.slots[index] = entry
        self.used = self.size

    def get(self, key):
        index = self.find_slot(key)
        return None if index == -1 else self.slots[index]["value"]

    def has(self, key):
        return self.find_slot(key) != -1

    def set(self, key, value):
        found = self.find_slot(key)
        if found != -1:
            self.slots[found]["value"] = value
            return
        if (self.used + 1) / self.capacity > 0.5:
            self.rebuild(self.capacity * 2 if (self.size + 1) * 4 > self.capacity else self.capacity)
        index = self.start_index(key)
        while self.slots[index] is not None and self.slots[index] is not TOMBSTONE:
            index = (index + 1) % self.capacity
        if self.slots[index] is None:
            self.used += 1
        self.slots[index] = {"key": key, "value": value}
        self.size += 1

    def delete(self, key):
        index = self.find_slot(key)
        if index == -1:
            return False
        self.slots[index] = TOMBSTONE
        self.size -= 1
        return True


probing_map = ProbingMap()
for i in range(100):
    probing_map.set(i, i * 2)
assert probing_map.size == 100 and probing_map.capacity == 256 and probing_map.get(37) == 74
churn = ProbingMap()
for _ in range(50):
    churn.set("a", 1)
    churn.set("b", 2)
    churn.delete("a")
    churn.delete("b")
assert churn.capacity == 8 and churn.size == 0 and churn.has("a") is False


# ---- 45 Rate limiter by fixed window ---------------------------------------------------------------------------
# Approach: the map remembers, per user, which window the count belongs to. The window of time t is
# t // windowSeconds. A new window starts a fresh count. Count only the requests that are ALLOWED.
class RateLimiter:
    def __init__(self, limit, window_seconds):
        self.limit = limit
        self.window_seconds = window_seconds
        self.users = HashMap()  # user -> {"window": ..., "count": ...}

    def allow(self, user, now_seconds):
        window = int(now_seconds // self.window_seconds)
        state = self.users.get(user)
        if state is None or state["window"] != window:
            state = {"window": window, "count": 0}
            self.users.set(user, state)
        if state["count"] < self.limit:
            state["count"] += 1
            return True
        return False


limiter = RateLimiter(3, 10)
assert [limiter.allow("ann", t) for t in (1, 2, 3, 4, 9)] == [True, True, True, False, False]
assert limiter.allow("bob", 4) is True and limiter.allow("ann", 10) is True and RateLimiter(0, 5).allow("x", 1) is False


# ---- 46 Hash flooding: build colliding words ------------------------------------------------------------
# Approach: "Aa" and "BB" have the same hash (65*31+97 = 66*31+66 = 2112). The running hash after a block is the
# same whichever one you chose, so ANY mix of the two blocks collides. Six blocks give 2**6 = 64 strings, built
# from the bits of the counter.
def colliding_words(count):
    blocks = max(1, (count - 1).bit_length())
    return ["".join("BB" if (i >> b) & 1 else "Aa" for b in range(blocks)) for i in range(count)]


assert hash_string("Aa") == hash_string("BB")
assert colliding_words(4) == ["AaAa", "BBAa", "AaBB", "BBBB"]
for n in (1, 2, 5, 64):
    words = colliding_words(n)
    assert len(words) == n and len(set(words)) == n and len({hash_string(w) for w in words}) == 1


# ---- 47 Rehash cost over time ------------------------------------------------------------------------------
# Approach: simulate the inserts. After an insert, if the load factor is too high keep calling grow() until it
# fits, then rebuild ONCE: that moves all `size` entries. Add up the moves. Doubling makes the total about
# 1.5 moves per insert; growing by a fixed 8 buckets is far worse (quadratic).
def rehash_work(inserts, start_capacity, max_load, grow):
    capacity = start_capacity
    moved = 0
    for size in range(1, inserts + 1):
        if size / capacity > max_load:
            while size / capacity > max_load:
                capacity = grow(capacity)
            moved += size
    return moved


assert rehash_work(7, 8, 0.75, lambda c: c * 2) == 7 and rehash_work(13, 8, 0.75, lambda c: c * 2) == 20
assert rehash_work(1000, 8, 0.75, lambda c: c * 2) == 1538 and rehash_work(1000, 8, 0.75, lambda c: c + 8) == 83332
assert rehash_work(0, 8, 0.75, lambda c: c * 2) == 0


# ---- 48 Shrink after many deletes --------------------------------------------------------------------------
# Approach: delete removes the entry, then, if the table is bigger than MIN_CAPACITY and less than a quarter
# full, halves its capacity. Growing at 0.75 but shrinking only at 0.25 leaves a wide gap, so a table hovering
# around one size does not resize back and forth ("thrashing").
MIN_CAPACITY = 4


class ShrinkingTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.buckets = make_buckets(capacity)
        self.size = 0
        self.resizes = 0

    def index_for(self, key):
        return hash_key(key) % self.capacity

    def set(self, key, value):
        bucket = self.buckets[self.index_for(key)]
        for entry in bucket:
            if entry["key"] == key:
                entry["value"] = value
                return
        bucket.append({"key": key, "value": value})
        self.size += 1
        if self.size / self.capacity > 0.75:
            self.resize(self.capacity * 2)

    def get(self, key):
        for entry in self.buckets[self.index_for(key)]:
            if entry["key"] == key:
                return entry["value"]
        return None

    def resize(self, new_capacity):
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = make_buckets(new_capacity)
        self.resizes += 1
        for bucket in old_buckets:
            for entry in bucket:
                self.buckets[self.index_for(entry["key"])].append(entry)

    def delete(self, key):
        bucket = self.buckets[self.index_for(key)]
        for position, entry in enumerate(bucket):
            if entry["key"] == key:
                del bucket[position]
                self.size -= 1
                if self.capacity > MIN_CAPACITY and self.size / self.capacity < 0.25:
                    self.resize(max(MIN_CAPACITY, self.capacity // 2))
                return True
        return False


shrinking = ShrinkingTable()
for i in range(100):
    shrinking.set(i, i)
seen = [shrinking.capacity]
for i in range(99, -1, -1):
    assert shrinking.delete(i) is True
    if shrinking.capacity != seen[-1]:
        seen.append(shrinking.capacity)
assert seen == [256, 128, 64, 32, 16, 8, 4] and shrinking.size == 0 and shrinking.delete(5) is False
steady = ShrinkingTable()
for i in range(5):
    steady.set(i, i)
before = steady.resizes
for _ in range(20):
    steady.set(100, 1)
    steady.delete(100)
assert steady.resizes == before == 0


# ---- 49 Load factor trade-off ------------------------------------------------------------------------------
# Approach: the cost of finding an entry at position p in its chain is p + 1 comparisons, so the average over all
# entries is the sum of (p + 1) over every chain, divided by size. tradeoff builds a fresh table for each limit.
# (The report rounds like JavaScript's toFixed(2): halves round up.)
class TunableTable:
    def __init__(self, max_load):
        self.max_load = max_load
        self.capacity = 4
        self.buckets = make_buckets(4)
        self.size = 0

    def index_for(self, key):
        return hash_key(key) % self.capacity

    def set(self, key, value):
        bucket = self.buckets[self.index_for(key)]
        for entry in bucket:
            if entry["key"] == key:
                entry["value"] = value
                return
        bucket.append({"key": key, "value": value})
        self.size += 1
        if self.size / self.capacity > self.max_load:
            self.resize(self.capacity * 2)

    def resize(self, new_capacity):
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = make_buckets(new_capacity)
        for bucket in old_buckets:
            for entry in bucket:
                self.buckets[self.index_for(entry["key"])].append(entry)


def average_comparisons(table):
    if table.size == 0:
        return 0
    total = sum(position + 1 for bucket in table.buckets for position in range(len(bucket)))
    return total / table.size


def tradeoff(keys, max_loads):
    report = []
    for max_load in max_loads:
        table = TunableTable(max_load)
        for key in keys:
            table.set(key, True)
        average = float(Decimal(average_comparisons(table)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
        report.append({"maxLoad": max_load, "capacity": table.capacity, "average": average})
    return report


assert average_comparisons(TunableTable(0.75)) == 0
assert tradeoff(["k%d" % i for i in range(200)], [0.5, 1, 2, 4]) == [
    {"maxLoad": 0.5, "capacity": 512, "average": 1},
    {"maxLoad": 1, "capacity": 256, "average": 1.07},
    {"maxLoad": 2, "capacity": 128, "average": 1.48},
    {"maxLoad": 4, "capacity": 64, "average": 2.35},
]


# ---- 50 Design a HashMap class ------------------------------------------------------------------------------
# Approach: everything together. Separate chaining; set grows (size / capacity above 0.75 -> double); delete
# shrinks (below 0.25 -> halve, never under the INITIAL capacity); clear goes back to the initial capacity;
# keys/values/entries come out in bucket order; keys that are not strings or whole numbers raise TypeError
# (hash_key does that for every method).
class FullHashMap:
    def __init__(self, capacity=8):
        self.initial_capacity = capacity
        self.capacity = capacity
        self.buckets = make_buckets(capacity)
        self.size = 0

    def index_for(self, key):
        return hash_key(key) % self.capacity

    def find_entry(self, key):
        for entry in self.buckets[self.index_for(key)]:
            if entry["key"] == key:
                return entry
        return None

    def set(self, key, value):
        entry = self.find_entry(key)
        if entry is not None:
            entry["value"] = value
            return
        self.buckets[self.index_for(key)].append({"key": key, "value": value})
        self.size += 1
        if self.size / self.capacity > 0.75:
            self.resize(self.capacity * 2)

    def get(self, key):
        entry = self.find_entry(key)
        return None if entry is None else entry["value"]

    def has(self, key):
        return self.find_entry(key) is not None

    def delete(self, key):
        bucket = self.buckets[self.index_for(key)]
        for position, entry in enumerate(bucket):
            if entry["key"] == key:
                del bucket[position]
                self.size -= 1
                if self.capacity > self.initial_capacity and self.size / self.capacity < 0.25:
                    self.resize(max(self.initial_capacity, self.capacity // 2))
                return True
        return False

    def clear(self):
        self.capacity = self.initial_capacity
        self.buckets = make_buckets(self.initial_capacity)
        self.size = 0

    def resize(self, new_capacity):
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = make_buckets(new_capacity)
        for bucket in old_buckets:
            for entry in bucket:
                self.buckets[self.index_for(entry["key"])].append(entry)

    def keys(self):
        return [entry["key"] for bucket in self.buckets for entry in bucket]

    def values(self):
        return [entry["value"] for bucket in self.buckets for entry in bucket]

    def entries(self):
        return [[entry["key"], entry["value"]] for bucket in self.buckets for entry in bucket]

    def for_each(self, callback):
        for entry in [e for bucket in self.buckets for e in bucket]:
            callback(entry["value"], entry["key"])


full = FullHashMap()
full.set("a", 1)
full.set(7, "seven")
assert full.get("a") == 1 and full.has(7) is True and full.delete(7) is True and full.size == 1
assert raises(TypeError, full.set, 1.5, "x") and raises(TypeError, full.get, None) and raises(TypeError, full.has, True)
for i in range(100):
    full.set(i, i)
assert full.size == 101 and full.capacity == 256 and full.get(99) == 99  # 'a' plus the keys 0..99
full.clear()
assert full.size == 0 and full.capacity == 8 and full.keys() == [] and full.get(5) is None
three = FullHashMap()
for key, value in ((9, "a"), (2, "b"), (5, "c")):
    three.set(key, value)
collected = []
three.for_each(lambda value, key: collected.append((key, value)))
assert three.keys() == [9, 2, 5] and three.values() == ["a", "b", "c"] and collected == [(9, "a"), (2, "b"), (5, "c")]
assert three.entries() == [[9, "a"], [2, "b"], [5, "c"]]
for i in range(500):  # grow, then shrink back, never under the initial capacity of 8
    three.set(i, i)
for i in range(500):
    three.delete(i)
assert three.size == 0 and three.capacity <= 16 and three.capacity >= 8


print("OK")
