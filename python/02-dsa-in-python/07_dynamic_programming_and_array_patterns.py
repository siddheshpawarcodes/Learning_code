"""
DSA IN PYTHON 7: dynamic programming in depth, plus the array patterns interviews love

Run it:   python3 07_dynamic_programming_and_array_patterns.py

Lesson 4 introduced DP with fib, coin change and edit distance. Here are the families you will meet
again and again. For EVERY DP problem, ask the same four questions:

  1. STATE      what do I need to know to describe a sub-problem?   (i, j, a remaining amount, a set...)
  2. TRANSITION how does a bigger state come from smaller ones?       (the recurrence)
  3. ORDER      which states must be filled first?                    (smaller before bigger)
  4. ANSWER     which state holds the final answer?

THE FAMILIES BELOW
  0/1 knapsack ......... each item used once            knapsack, equal-sum partition
  unbounded ............ items reusable                 counting coin combinations
  two sequences ........ a table indexed by (i, j)      longest common subsequence
  one sequence ......... best ending / best so far      longest increasing subsequence, decode ways, word break
  grid ................. paths through a matrix          min path sum, obstacles
  bitmask .............. the state is a SET of items     travelling salesman (n <= ~15)
  interval ............. the state is a range [i, j]     burst balloons
Then three non-DP patterns: Kadane (best subarray), Boyer-Moore (majority) and the monotonic deque.
"""
import itertools
import random
from bisect import bisect_left
from collections import deque
from functools import lru_cache


# ---- 0/1 knapsack and its cousins ---------------------------------------------------------
def knapsack(weights, values, capacity):
    """best[c] = most value that fits in capacity c. Loop capacity DOWNWARD so each item is used
    once: going upward would let the same item be counted again (that is the unbounded version)."""
    best = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for c in range(capacity, weight - 1, -1):
            best[c] = max(best[c], best[c - weight] + value)
    return best[capacity]


def can_partition(nums):
    """Can the numbers be split into two groups with equal sums? That is: can some subset reach total/2?
    A Python trick: an int used as a SET of reachable sums, where bit s is 1 when sum s is reachable."""
    total = sum(nums)
    if total % 2:
        return False
    reachable = 1  # only sum 0
    for x in nums:
        reachable |= reachable << x
    return bool(reachable >> (total // 2) & 1)


def count_coin_combinations(coins, amount):
    """Ways to make amount where order does not matter. Coins in the OUTER loop => each combination
    is counted once. Swap the loops and you count ORDERED sequences instead (1+2 and 2+1 differ)."""
    ways = [1] + [0] * amount
    for coin in coins:
        for a in range(coin, amount + 1):
            ways[a] += ways[a - coin]
    return ways[amount]


# ---- two sequences ------------------------------------------------------------------------
def longest_common_subsequence(a, b):
    """table[i][j] = LCS length of a[:i] and b[:j]. Then walk back from the corner to rebuild the string."""
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    out, i, j = [], len(a), len(b)
    while i and j:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i, j = i - 1, j - 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return table[len(a)][len(b)], "".join(reversed(out))


# ---- one sequence -------------------------------------------------------------------------
def lis_length(nums):
    """Longest strictly increasing subsequence in O(n log n). tails[k] = the smallest possible last
    value of an increasing subsequence of length k+1; bisect finds where each number belongs."""
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def decode_ways(s):
    """'1'->A ... '26'->Z. How many ways can a digit string be read as letters? ways[i] for the first i digits."""
    if not s or s[0] == "0":
        return 0
    ways = [1, 1] + [0] * (len(s) - 1)
    for i in range(2, len(s) + 1):
        if s[i - 1] != "0":
            ways[i] += ways[i - 1]
        if 10 <= int(s[i - 2:i]) <= 26:
            ways[i] += ways[i - 2]
    return ways[len(s)]


def word_break(s, words):
    """reachable[i] = the first i characters can be built from dictionary words."""
    words = set(words)
    reachable = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        reachable[i] = any(reachable[j] and s[j:i] in words for j in range(i))
    return reachable[len(s)]


# ---- grid ---------------------------------------------------------------------------------
def min_path_sum(grid):
    rows, cols = len(grid), len(grid[0])
    cost = [row[:] for row in grid]
    for r in range(rows):
        for c in range(cols):
            if r == 0 and c == 0:
                continue
            up = cost[r - 1][c] if r else float("inf")
            left = cost[r][c - 1] if c else float("inf")
            cost[r][c] += min(up, left)
    return cost[-1][-1]


def paths_with_obstacles(grid):  # 1 = blocked; moves are right or down
    rows, cols = len(grid), len(grid[0])
    ways = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                continue
            if r == 0 and c == 0:
                ways[r][c] = 1
            else:
                ways[r][c] = (ways[r - 1][c] if r else 0) + (ways[r][c - 1] if c else 0)
    return ways[-1][-1]


# ---- bitmask DP: travelling salesman ------------------------------------------------------
def shortest_tour(dist):
    """Held-Karp. state = (set of visited cities as a bitmask, the city we are standing in).
    O(2^n * n^2) instead of the O(n!) of trying every order: n = 12 takes a moment, 12! does not."""
    n = len(dist)
    INF = float("inf")
    best = [[INF] * n for _ in range(1 << n)]
    best[1][0] = 0  # start at city 0 with only city 0 visited
    for mask in range(1 << n):
        for last in range(n):
            if best[mask][last] == INF:
                continue
            for nxt in range(n):
                if not mask >> nxt & 1:
                    new = mask | 1 << nxt
                    best[new][nxt] = min(best[new][nxt], best[mask][last] + dist[last][nxt])
    full = (1 << n) - 1
    return min(best[full][last] + dist[last][0] for last in range(1, n)) if n > 1 else 0


# ---- interval DP --------------------------------------------------------------------------
def burst_balloons(nums):
    """Max coins from bursting all balloons (bursting i earns left * nums[i] * right). The trick:
    think of the LAST balloon burst in a range, because then its neighbours are known."""
    vals = [1] + nums + [1]
    n = len(vals)
    best = [[0] * n for _ in range(n)]
    for gap in range(2, n):  # smallest ranges first
        for left in range(n - gap):
            right = left + gap
            best[left][right] = max(
                best[left][k] + best[k][right] + vals[left] * vals[k] * vals[right] for k in range(left + 1, right)
            )
    return best[0][n - 1]


# ---- three array patterns that are not DP -------------------------------------------------
def max_subarray(nums):
    """Kadane: the best subarray ending here is either this number alone or this number added to the best ending before."""
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


def majority_element(nums):
    """Boyer-Moore voting: pairs of different values cancel; a value with a true majority survives. O(1) space."""
    candidate, votes = None, 0
    for x in nums:
        if votes == 0:
            candidate = x
        votes += 1 if x == candidate else -1
    return candidate


def max_sliding_window(nums, k):
    """Largest value in every window of k, in O(n). The deque holds INDEXES whose values decrease,
    so the front is always the current maximum; anything smaller than a newcomer can never win again."""
    window, out = deque(), []
    for i, x in enumerate(nums):
        while window and nums[window[-1]] <= x:
            window.pop()
        window.append(i)
        if window[0] <= i - k:
            window.popleft()
        if i >= k - 1:
            out.append(nums[window[0]])
    return out


# ---- tests: each answer is compared with a brute-force version on random input ------------
def test_all():
    rng = random.Random(3)

    for _ in range(60):
        n = rng.randint(0, 7)
        w = [rng.randint(1, 6) for _ in range(n)]
        v = [rng.randint(1, 9) for _ in range(n)]
        cap = rng.randint(0, 14)
        brute = max(
            (sum(v[i] for i in range(n) if m >> i & 1) for m in range(1 << n) if sum(w[i] for i in range(n) if m >> i & 1) <= cap),
            default=0,
        )
        assert knapsack(w, v, cap) == brute
        nums = [rng.randint(1, 9) for _ in range(rng.randint(1, 8))]
        subset_sums = {sum(nums[i] for i in range(len(nums)) if m >> i & 1) for m in range(1 << len(nums))}
        assert can_partition(nums) == (sum(nums) % 2 == 0 and sum(nums) // 2 in subset_sums)

    @lru_cache(maxsize=None)
    def combos(coins, amount, index):  # brute force recursion: use coin[index] or move on
        if amount == 0:
            return 1
        if amount < 0 or index == len(coins):
            return 0
        return combos(coins, amount - coins[index], index) + combos(coins, amount, index + 1)

    for _ in range(40):
        coins = tuple(sorted(rng.sample(range(1, 7), rng.randint(1, 3))))
        amount = rng.randint(0, 20)
        assert count_coin_combinations(list(coins), amount) == combos(coins, amount, 0)
    assert count_coin_combinations([1, 2, 5], 5) == 4

    def is_subsequence(small, big):
        it = iter(big)
        return all(ch in it for ch in small)

    for _ in range(60):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        brute = max(len(s) for s in ("".join(c) for r in range(len(a) + 1) for c in itertools.combinations(a, r)) if is_subsequence(s, b))
        length, text = longest_common_subsequence(a, b)
        assert length == brute == len(text) and is_subsequence(text, a) and is_subsequence(text, b)
    assert longest_common_subsequence("ABCBDAB", "BDCABA")[0] == 4

    for _ in range(80):
        nums = [rng.randint(0, 9) for _ in range(rng.randint(0, 10))]
        table = []  # the slow O(n^2) version: table[i] = longest increasing run ending at i
        for i in range(len(nums)):
            table.append(1 + max([table[j] for j in range(i) if nums[j] < nums[i]], default=0))
        assert lis_length(nums) == max(table, default=0)
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4

    @lru_cache(maxsize=None)
    def decodes(s):
        if not s:
            return 1
        if s[0] == "0":
            return 0
        return decodes(s[1:]) + (decodes(s[2:]) if len(s) > 1 and int(s[:2]) <= 26 else 0)

    for _ in range(80):
        s = "".join(rng.choice("0123456789") for _ in range(rng.randint(1, 7)))
        assert decode_ways(s) == decodes(s)
    assert decode_ways("226") == 3 and decode_ways("06") == 0 and decode_ways("12") == 2

    @lru_cache(maxsize=None)
    def breakable(s, words):
        return s == "" or any(s.startswith(w) and breakable(s[len(w):], words) for w in words)

    for _ in range(60):
        words = tuple(sorted({"".join(rng.choice("ab") for _ in range(rng.randint(1, 3))) for _ in range(3)}))
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 8)))
        assert word_break(s, words) == breakable(s, words)

    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert paths_with_obstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert paths_with_obstacles([[1, 0]]) == 0

    for _ in range(30):
        n = rng.randint(2, 6)
        dist = [[0 if i == j else rng.randint(1, 20) for j in range(n)] for i in range(n)]
        brute = min(
            dist[0][p[0]] + sum(dist[p[i]][p[i + 1]] for i in range(n - 2)) + dist[p[-1]][0]
            for p in itertools.permutations(range(1, n))
        )
        assert shortest_tour(dist) == brute

    def balloons_brute(nums):
        best = 0
        for order in itertools.permutations(range(len(nums))):
            alive, coins = list(range(len(nums))), 0
            for burst in order:
                at = alive.index(burst)
                left = nums[alive[at - 1]] if at else 1
                right = nums[alive[at + 1]] if at + 1 < len(alive) else 1
                coins += left * nums[burst] * right
                alive.pop(at)
            best = max(best, coins)
        return best

    for _ in range(25):
        nums = [rng.randint(1, 6) for _ in range(rng.randint(1, 5))]
        assert burst_balloons(nums) == balloons_brute(nums)
    assert burst_balloons([3, 1, 5, 8]) == 167

    for _ in range(80):
        nums = [rng.randint(-6, 6) for _ in range(rng.randint(1, 10))]
        assert max_subarray(nums) == max(sum(nums[i:j + 1]) for i in range(len(nums)) for j in range(i, len(nums)))
        k = rng.randint(1, len(nums))
        assert max_sliding_window(nums, k) == [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]
        votes = [rng.choice([1, 1, 2, 3]) for _ in range(rng.randint(1, 9))]
        winner = majority_element(votes)
        if votes.count(winner) * 2 > len(votes):  # the voting trick is only valid when a majority exists
            assert winner == max(set(votes), key=votes.count)
    assert majority_element([2, 2, 1, 1, 2, 2, 3]) == 2


EXERCISES = """
1. Unbounded knapsack and 'rod cutting'. Then: keep track of WHICH items knapsack chose.
2. Edit distance (lesson 4) with the table printed; then reduce its memory to two rows.
3. Longest palindromic subsequence (hint: LCS of a string and its reverse). Palindromic substrings.
4. Maximum product subarray (Kadane with a running min as well). House robber on a circle.
5. Best time to buy and sell stock with a cooldown (a small state machine as DP).
6. Matrix-chain multiplication (interval DP). Subset-sum counting with a bitmask of at most 20 items.
For each one: brute force first, then DP, then compare them on random input, as test_all does.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
