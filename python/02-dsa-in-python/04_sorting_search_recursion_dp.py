"""
DSA IN PYTHON 4: sorting, binary search, backtracking, dynamic programming, greedy

Run it:   python3 04_sorting_search_recursion_dp.py

IN REAL CODE you call sorted() (Timsort, O(n log n)) and bisect. You still write merge sort
and quick sort by hand once, because they teach divide and conquer, which the other
techniques here build on.

PATTERN CHEAT SHEET
  sorted input / "find x fast"      -> binary search
  "all combinations/arrangements"   -> backtracking (choose, explore, un-choose)
  overlapping subproblems           -> dynamic programming (memoise, or fill a table)
  a locally best pick is always safe -> greedy (always PROVE it, or test against brute force)
"""
import bisect
from functools import lru_cache


# ---- sorting ----------------------------------------------------------------------------
def merge_sort(items):  # O(n log n) always, uses O(n) extra space, stable
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left, right = merge_sort(items[:mid]), merge_sort(items[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= keeps equal items in original order (stability)
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]


def quick_sort(items):  # O(n log n) on average, O(n^2) worst case
    if len(items) <= 1:
        return items
    pivot = items[len(items) // 2]
    return (quick_sort([x for x in items if x < pivot]) + [x for x in items if x == pivot]
            + quick_sort([x for x in items if x > pivot]))


# ---- binary search ----------------------------------------------------------------------
def binary_search(nums, target):  # sorted input, O(log n)
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def min_speed_to_finish(piles, hours):  # "binary search on the ANSWER": koko eating bananas
    def hours_needed(speed):
        return sum(-(-p // speed) for p in piles)  # ceiling division without floats

    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(mid) <= hours:
            hi = mid  # works, so try slower
        else:
            lo = mid + 1  # too slow
    return lo


# ---- backtracking: choose, explore, un-choose --------------------------------------------
def subsets(nums):
    out, path = [], []

    def go(start):
        out.append(path[:])  # copy! `path` keeps changing
        for i in range(start, len(nums)):
            path.append(nums[i])  # choose
            go(i + 1)  # explore
            path.pop()  # un-choose

    go(0)
    return out


def permutations(nums):
    out, path, used = [], [], [False] * len(nums)

    def go():
        if len(path) == len(nums):
            out.append(path[:])
            return
        for i, n in enumerate(nums):
            if not used[i]:
                used[i] = True
                path.append(n)
                go()
                path.pop()
                used[i] = False

    go()
    return out


# ---- dynamic programming ----------------------------------------------------------------
@lru_cache(maxsize=None)
def fib(n):  # memoisation: O(2^n) becomes O(n)
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def coin_change(coins, amount):  # fewest coins; bottom-up table of size amount+1
    best = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                best[a] = min(best[a], best[a - c] + 1)
    return best[amount] if best[amount] != float("inf") else -1


def length_of_lis(nums):  # longest increasing subsequence in O(n log n) with bisect
    tails = []  # tails[k] = smallest possible last value of an increasing run of length k+1
    for n in nums:
        i = bisect.bisect_left(tails, n)
        if i == len(tails):
            tails.append(n)
        else:
            tails[i] = n
    return len(tails)


def edit_distance(a, b):  # classic 2D DP: dp[i][j] = cost to turn a[:i] into b[:j]
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        dp[i][0] = i
    for j in range(len(b) + 1):
        dp[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[-1][-1]


def house_robber(nums):  # DP with two variables instead of a table
    take, skip = 0, 0
    for n in nums:
        take, skip = skip + n, max(take, skip)
    return max(take, skip)


# ---- greedy -----------------------------------------------------------------------------
def max_non_overlapping(intervals):  # always keep the meeting that ends earliest
    count, end = 0, float("-inf")
    for s, e in sorted(intervals, key=lambda iv: iv[1]):
        if s >= end:
            count += 1
            end = e
    return count


def merge_intervals(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


def test_all():
    data = [5, 2, 9, 1, 5, 6, -3, 0]
    assert merge_sort(data) == quick_sort(data) == sorted(data)
    assert merge_sort([]) == [] and quick_sort([7]) == [7]
    nums = [1, 3, 5, 7, 9, 11]
    assert binary_search(nums, 7) == 3 and binary_search(nums, 4) == -1
    assert bisect.bisect_left(nums, 7) == 3 and bisect.bisect_right(nums, 7) == 4
    assert min_speed_to_finish([3, 6, 7, 11], 8) == 4

    assert sorted(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    assert len(permutations([1, 2, 3])) == 6 and [1, 3, 2] in permutations([1, 2, 3])

    assert fib(50) == 12586269025
    assert coin_change([1, 2, 5], 11) == 3 and coin_change([2], 3) == -1
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert edit_distance("horse", "ros") == 3 and edit_distance("", "abc") == 3
    assert house_robber([2, 7, 9, 3, 1]) == 12

    assert max_non_overlapping([(1, 3), (2, 4), (3, 5), (0, 6), (5, 7)]) == 3
    assert merge_intervals([[1, 3], [8, 10], [2, 6], [15, 18], [17, 20]]) == [[1, 6], [8, 10], [15, 20]]


EXERCISES = """
1. Implement heap sort and counting sort. 2. Search in a rotated sorted array.
3. Find the first and last position of a value in a sorted array (bisect_left/bisect_right).
4. N-Queens or Sudoku solver with backtracking. 5. Combination Sum.
6. 0/1 Knapsack. 7. Longest Common Subsequence. 8. Word Break. 9. Jump Game (greedy vs DP).
For every DP problem: write the plain recursion first, add @lru_cache, then convert to a table.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
