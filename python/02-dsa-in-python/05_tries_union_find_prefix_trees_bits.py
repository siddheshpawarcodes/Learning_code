"""
DSA IN PYTHON 5: tries, union-find, prefix sums, Fenwick and segment trees, bit tricks

Run it:   python3 05_tries_union_find_prefix_trees_bits.py

These are the "second tier" structures. Each one exists to make ONE operation fast:

  trie            "which words start with this prefix?"           O(length of the word)
  union-find      "are these two things in the same group?"       about O(1) per call
  prefix sums     "what is the sum of items i..j?" (many times)   O(1) after an O(n) setup
  Fenwick tree    prefix sums that ALSO change                    O(log n) for both
  segment tree    range sum / min / max that also change          O(log n) for both
  bit tricks      tiny, fast integer tests and set encodings      O(1)

HOW TO CHECK YOUR OWN CODE: every structure below is tested against a slow, obviously correct
brute-force version on random input (random.Random(seed) makes the "random" input repeatable).
That habit finds more bugs than any hand-picked example.
"""
import random


# ---- trie ---------------------------------------------------------------------------------
class Trie:
    """A tree where each edge is one character, so words that share a prefix share a path."""

    END = "$"  # a key that cannot be a letter marks "a word ends here"

    def __init__(self):
        self.root = {}

    def insert(self, word):  # O(len(word))
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node[self.END] = True

    def _walk(self, text):
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word):  # exact word?
        node = self._walk(word)
        return node is not None and self.END in node

    def starts_with(self, prefix):  # any word with this prefix?
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix):  # autocomplete, in alphabetical order
        node = self._walk(prefix)
        found = []

        def collect(current, path):
            if current is None:
                return
            if self.END in current:
                found.append(prefix + path)
            for ch in sorted(k for k in current if k != self.END):
                collect(current[ch], path + ch)

        collect(node, "")
        return found


# ---- union-find (disjoint set union) ------------------------------------------------------
class UnionFind:
    """Groups items into sets. find(x) names x's group; union(a, b) merges two groups.
    Two tricks make it nearly O(1): PATH COMPRESSION (point things straight at the root)
    and UNION BY SIZE (hang the smaller tree under the bigger one)."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # compress the path we just walked
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):  # returns False when they were already together
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True


def first_redundant_edge(n, edges):
    """The edge that closes a cycle (the first one whose ends are already connected)."""
    uf = UnionFind(n)
    for a, b in edges:
        if not uf.union(a, b):
            return (a, b)
    return None


# ---- prefix sums and difference arrays ----------------------------------------------------
def build_prefix(nums):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return prefix  # prefix[i] = sum of the first i items


def range_sum(prefix, i, j):  # sum of nums[i..j] inclusive, O(1)
    return prefix[j + 1] - prefix[i]


def count_subarrays_with_sum(nums, k):
    """How many contiguous subarrays add up to k? Works with negatives (two pointers would not).
    Idea: sum(i..j) == k  <=>  prefix[j+1] - prefix[i] == k, so count earlier prefixes equal to prefix - k."""
    seen = {0: 1}
    running = total = 0
    for x in nums:
        running += x
        total += seen.get(running - k, 0)
        seen[running] = seen.get(running, 0) + 1
    return total


def apply_range_adds(size, updates):
    """updates = (left, right, amount) many times, then read everything once: O(n + updates)."""
    diff = [0] * (size + 1)
    for left, right, amount in updates:
        diff[left] += amount
        diff[right + 1] -= amount
    out, running = [], 0
    for i in range(size):
        running += diff[i]
        out.append(running)
    return out


# ---- Fenwick tree (binary indexed tree) ---------------------------------------------------
class Fenwick:
    """Prefix sums that can change. Each slot stores the sum of a block whose length is the
    lowest set bit of its index (see the bit tricks below), so both walks take O(log n)."""

    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)  # 1-based on purpose: index 0 would loop forever

    def add(self, i, delta):  # nums[i] += delta   (i is 0-based for the caller)
        i += 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i  # jump to the next block that covers i

    def prefix(self, i):  # sum of nums[0..i]
        i += 1
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i  # drop the lowest set bit
        return total

    def range(self, i, j):
        return self.prefix(j) - (self.prefix(i - 1) if i > 0 else 0)


# ---- segment tree -------------------------------------------------------------------------
class SegmentTree:
    """Range query (sum, min, max, gcd...) plus point update, both O(log n).
    Bottom-up layout: leaves live at tree[n : 2n]; node i combines children 2i and 2i+1."""

    def __init__(self, nums, combine, identity):
        self.n = len(nums)
        self.combine = combine
        self.identity = identity  # the value that changes nothing: 0 for sum, infinity for min
        self.tree = [identity] * self.n + list(nums)
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = combine(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, i, value):
        i += self.n
        self.tree[i] = value
        while i > 1:
            i //= 2
            self.tree[i] = self.combine(self.tree[2 * i], self.tree[2 * i + 1])

    def query(self, left, right):  # half-open range [left, right)
        result = self.identity
        left += self.n
        right += self.n
        while left < right:
            if left & 1:
                result = self.combine(result, self.tree[left])
                left += 1
            if right & 1:
                right -= 1
                result = self.combine(result, self.tree[right])
            left //= 2
            right //= 2
        return result


# ---- bit tricks ---------------------------------------------------------------------------
def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0  # n & (n-1) clears the lowest set bit: one bit set => nothing left


def count_set_bits(n):  # Brian Kernighan: one loop pass per set bit
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def single_number(nums):
    """Every value appears twice except one. x ^ x == 0 and x ^ 0 == x, so XOR cancels the pairs."""
    result = 0
    for x in nums:
        result ^= x
    return result


def all_subsets(items):
    """A subset is a bitmask: bit i set means "take items[i]". 2**n masks cover every subset."""
    return [[items[i] for i in range(len(items)) if mask >> i & 1] for mask in range(1 << len(items))]


def test_all():
    rng = random.Random(7)

    # trie
    trie = Trie()
    for w in ["car", "card", "care", "cat", "dog", "do"]:
        trie.insert(w)
    assert trie.search("car") and not trie.search("ca") and trie.starts_with("ca") and not trie.starts_with("cb")
    assert trie.words_with_prefix("car") == ["car", "card", "care"]
    assert trie.words_with_prefix("do") == ["do", "dog"] and trie.words_with_prefix("x") == []

    # union-find vs a brute-force "label everything" version
    for _ in range(50):
        n = rng.randint(2, 12)
        uf, label = UnionFind(n), list(range(n))
        for _ in range(rng.randint(0, 14)):
            a, b = rng.randrange(n), rng.randrange(n)
            uf.union(a, b)
            old, new = label[a], label[b]
            label = [new if x == old else x for x in label]
        assert uf.groups == len(set(label))
        for a in range(n):
            for b in range(n):
                assert (uf.find(a) == uf.find(b)) == (label[a] == label[b])
    assert first_redundant_edge(4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]) == (3, 0)
    assert first_redundant_edge(3, [(0, 1), (1, 2)]) is None

    # prefix sums, subarray counting, difference array
    nums = [3, -1, 4, 1, -5, 9, 2]
    prefix = build_prefix(nums)
    assert all(range_sum(prefix, i, j) == sum(nums[i:j + 1]) for i in range(len(nums)) for j in range(i, len(nums)))
    for _ in range(60):
        data = [rng.randint(-3, 3) for _ in range(rng.randint(0, 12))]
        k = rng.randint(-4, 4)
        brute = sum(1 for i in range(len(data)) for j in range(i, len(data)) if sum(data[i:j + 1]) == k)
        assert count_subarrays_with_sum(data, k) == brute
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert apply_range_adds(5, [(0, 2, 1), (1, 4, 2), (3, 3, 5)]) == [1, 3, 3, 7, 2]

    # Fenwick and segment trees vs plain lists, with random updates
    for _ in range(40):
        n = rng.randint(1, 15)
        data = [rng.randint(-9, 9) for _ in range(n)]
        fen = Fenwick(n)
        for i, x in enumerate(data):
            fen.add(i, x)
        seg_sum = SegmentTree(data, lambda a, b: a + b, 0)
        seg_min = SegmentTree(data, min, float("inf"))
        for _ in range(25):
            i = rng.randrange(n)
            value = rng.randint(-9, 9)
            fen.add(i, value - data[i])
            data[i] = value
            seg_sum.update(i, value)
            seg_min.update(i, value)
            left = rng.randrange(n)
            right = rng.randint(left, n - 1)
            assert fen.range(left, right) == seg_sum.query(left, right + 1) == sum(data[left:right + 1])
            assert seg_min.query(left, right + 1) == min(data[left:right + 1])

    # bit tricks
    assert [n for n in range(1, 40) if is_power_of_two(n)] == [1, 2, 4, 8, 16, 32]
    assert not is_power_of_two(0) and not is_power_of_two(-4)
    assert all(count_set_bits(n) == bin(n).count("1") for n in range(300))
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert 12 & -12 == 4 and 40 & -40 == 8  # the lowest set bit, which the Fenwick tree walks on
    assert sorted(all_subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    assert -5 & 0xFF == 251  # Python ints never overflow: use a mask to see a fixed width


EXERCISES = """
1. Trie: add delete(word), and a method that returns the longest common prefix of all words.
2. Union-find: count islands in a grid, then solve "accounts merge" (merge accounts sharing an email).
3. Prefix sums: product of array except self; 2D prefix sums for a rectangle sum query.
4. Fenwick: count inversions in an array (how many pairs i < j have a[i] > a[j]).
5. Segment tree: range maximum with point updates; then try lazy propagation for range adds.
6. Bits: find the two numbers that appear once while the rest appear twice; reverse the bits of an integer.
For each, write the slow obvious version first and compare the two on random input, as test_all does.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
