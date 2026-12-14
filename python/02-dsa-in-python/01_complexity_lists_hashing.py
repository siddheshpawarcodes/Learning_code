"""
DSA IN PYTHON 1: Big-O, two pointers, sliding window, prefix sums and hashing

Run it:   python3 01_complexity_lists_hashing.py

BIG-O IN ONE TABLE (n = number of items)
  O(1)       index a list, dict/set lookup, list.append (amortised)
  O(log n)   binary search, heap push/pop
  O(n)       loop once, `x in list`, list.insert(0, x), list.pop(0)
  O(n log n) sorted(), merge sort
  O(n^2)     a loop inside a loop (brute-force pair checking)

THE FIVE-STEP HABIT FOR EVERY PROBLEM: (1) restate it, (2) try a tiny example by hand,
(3) write the brute force, (4) find the repeated work, (5) remove it with the right tool.
Each problem below shows the brute force first, then the optimised version, and asserts
that both agree.
"""
from collections import Counter, defaultdict


# ---- hashing: trade memory for time ---------------------------------------------------
def two_sum_brute(nums, target):  # O(n^2): try every pair
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


def two_sum(nums, target):  # O(n): remember what we have seen in a dict
    seen = {}  # value -> index
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []


def group_anagrams(words):  # words with the same sorted letters are anagrams
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())


def first_unique_char(s):  # Counter = frequency table
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


# ---- two pointers: walk from both ends, or with two speeds -----------------------------
def two_sum_sorted(nums, target):  # O(n), O(1) space, input must be sorted
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        total = nums[lo] + nums[hi]
        if total == target:
            return [lo, hi]
        if total < target:
            lo += 1  # need a bigger sum: move the small end up
        else:
            hi -= 1
    return []


def is_palindrome(text):
    chars = [c.lower() for c in text if c.isalnum()]
    lo, hi = 0, len(chars) - 1
    while lo < hi:
        if chars[lo] != chars[hi]:
            return False
        lo, hi = lo + 1, hi - 1
    return True


def remove_duplicates_sorted(nums):  # in place, returns the new length ("slow/fast" pointers)
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


# ---- sliding window: a moving range instead of re-scanning -----------------------------
def max_sum_window(nums, k):  # best sum of k consecutive items, O(n)
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]  # add the new item, drop the old one
        best = max(best, window)
    return best


def longest_unique_substring(s):  # window grows right, shrinks left on a repeat
    last_seen, start, best = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1
        last_seen[ch] = i
        best = max(best, i - start + 1)
    return best


# ---- prefix sums: answer many range-sum questions in O(1) each -------------------------
class RangeSum:
    def __init__(self, nums):
        self.prefix = [0]
        for n in nums:
            self.prefix.append(self.prefix[-1] + n)  # prefix[i] = sum of the first i items

    def query(self, left, right):  # inclusive on both ends
        return self.prefix[right + 1] - self.prefix[left]


def subarrays_with_sum(nums, k):  # prefix sums + hashing: count subarrays summing to k, O(n)
    count, running, seen = 0, 0, Counter({0: 1})
    for n in nums:
        running += n
        count += seen[running - k]
        seen[running] += 1
    return count


def test_all():
    nums = [2, 7, 11, 15]
    assert two_sum_brute(nums, 9) == two_sum(nums, 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2] and two_sum([1, 2], 99) == []
    assert sorted(sorted(g) for g in group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == [
        ["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert first_unique_char("leetcode") == 0 and first_unique_char("aabb") == -1

    assert two_sum_sorted([1, 2, 4, 7, 11], 9) == [1, 3]
    assert is_palindrome("A man, a plan, a canal: Panama") and not is_palindrome("hello")
    data = [1, 1, 2, 2, 2, 3]
    assert remove_duplicates_sorted(data) == 3 and data[:3] == [1, 2, 3]

    assert max_sum_window([1, 4, 2, 10, 2, 3, 1, 0, 20], 4) == 24
    assert longest_unique_substring("abcabcbb") == 3 and longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0

    rs = RangeSum([3, 1, 4, 1, 5, 9])
    assert rs.query(0, 5) == 23 and rs.query(2, 3) == 5
    assert subarrays_with_sum([1, 1, 1], 2) == 2 and subarrays_with_sum([1, 2, 3], 3) == 2


EXERCISES = """
1. Contains Duplicate: return True if any value appears twice (use a set, then compare len).
2. Valid Anagram: do two strings contain the same letters with the same counts?
3. Container With Most Water (two pointers on heights).
4. Minimum Size Subarray Sum >= target (sliding window with a shrinking left edge).
5. Longest Consecutive Sequence in O(n) using a set.
6. Move zeroes to the end in place, keeping the order of the other items.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
