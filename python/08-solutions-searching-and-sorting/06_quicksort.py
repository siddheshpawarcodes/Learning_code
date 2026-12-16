"""
PYTHON SOLUTIONS: Quicksort (all 50 practice problems)

JavaScript course, Phase 6, topic 6. The problems are in 06-searching-and-sorting/06-quicksort/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (partitionLast -> partition_last). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "left", "right", "comparisons", "swaps", "names" stay as written). A parameter called
`from` is a Python keyword, so it is `from_` (the site's Python stub uses the same name).

Quicksort in one sentence: PARTITION the range around a pivot so that smaller items stand to its left and the rest to its right (the pivot is then HOME: it is where it will be in the
sorted array), then quicksort the left side and the right side. The LOMUTO scheme used here takes the last item of the range as the pivot and keeps a `boundary`: the next
slot for an item smaller than the pivot. Python's `list.sort()` is Timsort, not quicksort; the problems ask for the partitioning by hand.
Recursion note: sorted input with the last item as pivot nests n calls deep, and Python stops at about 1000 by default, so this file raises the limit (the problems allow up to 1000 items).
"""
import sys

sys.setrecursionlimit(3000)


# ---- 01 Sizes of the two sides -----------------------------------------------------------------------------
# Approach: a range items[low..high] includes both ends, so it holds high - low + 1 items. After a Lomuto partition puts the pivot home at index p, quicksort continues on low..p-1 and p+1..high, so the sides hold p - low and high - p items (0 when the pivot is at that end).
def side_sizes(low, high, p):
    return {"left": p - low, "right": high - p}


assert side_sizes(0, 8, 3) == {"left": 3, "right": 5} and side_sizes(4, 4, 4) == {"left": 0, "right": 0} and side_sizes(2, 6, 2) == {"left": 0, "right": 4} and side_sizes(2, 6, 6) == {"left": 4, "right": 0}


# ---- 02 Is the pivot home --------------------------------------------------------------------------
# Approach: after a partition the pivot is HOME: nothing to its left is bigger and nothing to its right is smaller (items equal to the pivot may be on either side). Check the whole array around the index without changing it.
def is_pivot_home(items, index):
    pivot = items[index]
    for left in range(index):
        if items[left] > pivot:
            return False
    for right in range(index + 1, len(items)):
        if items[right] < pivot:
            return False
    return True


assert is_pivot_home([2, 4, 3, 5, 9, 8, 7], 3) is True and is_pivot_home([2, 4, 3, 5, 9, 8, 7], 2) is False and is_pivot_home([5], 0) is True and is_pivot_home([4, 4, 4], 1) is True and is_pivot_home([1, 2, 3], 0) is True


# ---- 03 Lomuto partition ----------------------------------------------------------------------------------
# Approach: partition the whole list around its LAST item (the pivot). A `boundary` marks where the next smaller item belongs: scan every item before the pivot and when it is strictly smaller than the pivot swap it into the boundary slot and move the boundary on. At the end swap the pivot into the boundary slot (it is home there) and return the boundary.
def partition_last(items):
    pivot = items[-1]
    boundary = 0
    for index in range(len(items) - 1):
        if items[index] < pivot:
            items[index], items[boundary] = items[boundary], items[index]
            boundary += 1
    items[boundary], items[-1] = items[-1], items[boundary]
    return boundary


a = [8, 3, 6, 1, 9, 2, 5]
assert partition_last(a) == 3 and a == [3, 1, 2, 5, 9, 6, 8]
b = [3, 2, 1]
assert partition_last(b) == 0 and b == [1, 2, 3]
c = [7]
assert partition_last(c) == 0 and c == [7]


# ---- 04 Where will the pivot land -----------------------------------------------------------------------
# Approach: you can tell where a pivot lands without partitioning at all: it lands after every item that is STRICTLY smaller than it (equal items end up on the right in the Lomuto partition, so they do not count). Count them; the array is not changed.
def landing_index(items, pivot_index):
    pivot = items[pivot_index]
    count = 0
    for item in items:
        if item < pivot:
            count += 1
    return count


assert landing_index([7, 2, 9, 4, 3, 8, 5], 6) == 3 and landing_index([4, 4, 4], 0) == 0 and landing_index([3, 1, 2], 0) == 2
sample = [8, 3, 6, 1, 9, 2, 5]
assert landing_index(sample, 6) == partition_last(sample)


# ---- 05 Partition a range --------------------------------------------------------------------------------
# Approach: quicksort partitions smaller and smaller stretches of ONE array, so the Lomuto partition takes a range items[low..high] (both ends included): the pivot is items[high] and the boundary starts at `low`. The returned index is in the WHOLE array and items outside the range never move.
def partition_range(items, low, high):
    pivot = items[high]
    boundary = low
    for index in range(low, high):
        if items[index] < pivot:
            items[index], items[boundary] = items[boundary], items[index]
            boundary += 1
    items[boundary], items[high] = items[high], items[boundary]
    return boundary


a = [9, 9, 4, 7, 2, 5, 9]
assert partition_range(a, 2, 5) == 4 and a == [9, 9, 4, 2, 5, 7, 9]
b = [6, 1, 8]
assert partition_range(b, 1, 1) == 1 and b == [6, 1, 8]


# ---- 06 Sort a stretch ------------------------------------------------------------------------------------
# Approach: quicksort only ever works on a stretch of the array. Sort items[from_..to] in place: a stretch of 0 or 1 items (to <= from_, this also covers to < from_) is already sorted; otherwise partition it (the helper above), then sort the two sides of the pivot. Items outside the stretch never move.
def quick_sort_stretch(items, from_, to):
    if from_ >= to:
        return items
    pivot_index = partition_range(items, from_, to)
    quick_sort_stretch(items, from_, pivot_index - 1)
    quick_sort_stretch(items, pivot_index + 1, to)
    return items


assert quick_sort_stretch([9, 8, 5, 3, 7, 2, 1], 2, 5) == [9, 8, 2, 3, 5, 7, 1] and quick_sort_stretch([3, 1, 2], 1, 0) == [3, 1, 2] and quick_sort_stretch([], 0, -1) == [] and quick_sort_stretch([3, 1, 2], 0, 2) == [1, 2, 3]


# ---- 07 Largest first ---------------------------------------------------------------------------------------
# Approach: only ONE comparison changes: an item goes to the front zone when it is strictly BIGGER than the pivot (items > pivot), so the pivot ends up home in a biggest-first array. Sort the whole list in place and return it.
def quick_sort_descending(items):
    def sort(low, high):
        if low >= high:
            return
        pivot = items[high]
        boundary = low
        for index in range(low, high):
            if items[index] > pivot:
                items[index], items[boundary] = items[boundary], items[index]
                boundary += 1
        items[boundary], items[high] = items[high], items[boundary]
        sort(low, boundary - 1)
        sort(boundary + 1, high)

    sort(0, len(items) - 1)
    return items


assert quick_sort_descending([4, 9, 1, 7, 7, 3]) == [9, 7, 7, 4, 3, 1] and quick_sort_descending([]) == [] and quick_sort_descending([-1, -5, 0, -5]) == [0, -1, -5, -5] and quick_sort_descending([2]) == [2]


# ---- 08 Pivot at any index ----------------------------------------------------------------------------------
# Approach: the Lomuto loop expects the pivot at the END of the range. To use another item as the pivot, swap it to items[high] first, then run the usual partition of low..high and return the pivot's final index. Items outside the range do not move.
def partition_at(items, low, high, pivot_index):
    items[pivot_index], items[high] = items[high], items[pivot_index]
    return partition_range(items, low, high)


a = [4, 9, 2, 7, 5, 1, 6]
assert partition_at(a, 0, 6, 3) == 5 and a == [4, 2, 6, 5, 1, 7, 9]
b = [1, 2, 3, 4, 5]
assert partition_at(b, 0, 4, 2) == 2 and is_pivot_home(b, 2) and sorted(b) == [1, 2, 3, 4, 5]


# ---- 09 Median of three values --------------------------------------------------------------------------
# Approach: the median of three numbers is the one in the middle. Use comparisons only: no list and no sort. For each value ask "is it between the other two (inclusive)?": exactly the middle one is, and when values repeat the repeated value is returned.
def median_of_three(a, b, c):
    if (a <= b <= c) or (c <= b <= a):
        return b
    if (b <= a <= c) or (c <= a <= b):
        return a
    return c


assert median_of_three(3, 9, 5) == 5 and median_of_three(2, 2, 7) == 2 and median_of_three(9, 1, 1) == 1 and median_of_three(4, 4, 4) == 4 and median_of_three(1, 2, 3) == 2 and median_of_three(3, 2, 1) == 2 and median_of_three(8, 3, 5) == 5 and median_of_three(-1, -9, 0) == -1


# ---- 10 Evens first, boundary style -------------------------------------------------------------------
# Approach: partitioning does not need a pivot. A `boundary` marks where the next even number belongs; scan once and swap each even number into that slot, then move the boundary on. At the end the boundary is the count of even numbers. `n % 2 == 0` also holds for negative evens and for 0 (Python's % never gives a negative remainder here, so odd numbers are simply the others).
def evens_first(numbers):
    boundary = 0
    for index in range(len(numbers)):
        if numbers[index] % 2 == 0:
            numbers[index], numbers[boundary] = numbers[boundary], numbers[index]
            boundary += 1
    return boundary


a = [3, 8, 5, 6, 1, 4]
assert evens_first(a) == 3 and a == [8, 6, 4, 3, 1, 5]
b = [7, 9]
assert evens_first(b) == 0 and b == [7, 9]
c = [-3, -4, 0, 5]
assert evens_first(c) == 2 and sorted(c[:2]) == [-4, 0] and evens_first([]) == 0


# ---- 11 Count the comparisons ---------------------------------------------------------------------------
# Approach: run the Lomuto partition around the last item and report what it cost: a comparison for each item tested against the pivot (always len - 1, whatever the data) and a swap only when it exchanges two DIFFERENT slots (the swap count depends on the data: a swap of a slot with itself changes nothing, so it is not counted).
def partition_counted(items):
    pivot = items[-1]
    boundary = 0
    comparisons = 0
    swaps = 0
    for index in range(len(items) - 1):
        comparisons += 1
        if items[index] < pivot:
            if index != boundary:
                items[index], items[boundary] = items[boundary], items[index]
                swaps += 1
            boundary += 1
    if boundary != len(items) - 1:
        items[boundary], items[-1] = items[-1], items[boundary]
        swaps += 1
    return {"pivotIndex": boundary, "comparisons": comparisons, "swaps": swaps}


assert partition_counted([8, 3, 6, 1, 9, 2, 5]) == {"pivotIndex": 3, "comparisons": 6, "swaps": 4} and partition_counted([1, 2, 3, 4]) == {"pivotIndex": 3, "comparisons": 3, "swaps": 0} and partition_counted([5]) == {"pivotIndex": 0, "comparisons": 0, "swaps": 0}


# ---- 12 Fix the missing final swap ------------------------------------------------------------------------
# Approach: the loop is correct: after it the small items fill the front and the boundary slot holds a bigger item, but the pivot still sits in the LAST slot. The missing step is to swap the pivot with the item at the boundary, so [1, 3, 2] becomes [1, 2, 3]; only then return the boundary.
def partition_home(items):
    high = len(items) - 1
    pivot = items[high]
    boundary = 0
    for index in range(high):
        if items[index] < pivot:
            items[index], items[boundary] = items[boundary], items[index]
            boundary += 1
    temp = items[boundary]  # the missing step: put the pivot home
    items[boundary] = items[high]
    items[high] = temp
    return boundary


a = [3, 1, 2]
assert partition_home(a) == 1 and a == [1, 2, 3]
b = [5, 1, 4, 2, 3]
assert partition_home(b) == 2 and b == [1, 2, 3, 5, 4] and is_pivot_home(b, 2)


# ---- 13 Fix the endless recursion -----------------------------------------------------------------------
# Approach: two bugs. (1) The base case must also stop on EMPTY ranges (high < low), because a pivot at either end of its range produces one: the test is low >= high. (2) The pivot is already home after the partition, so no recursive call may include it: the left call covers low..pivot_index - 1 and the right call must start at pivot_index + 1, not at
# pivot_index, otherwise a range can come back unchanged forever.
def partition_for_safe_sort(items, low, high):
    pivot = items[high]
    boundary = low
    for index in range(low, high):
        if items[index] < pivot:
            items[index], items[boundary] = items[boundary], items[index]
            boundary += 1
    items[boundary], items[high] = items[high], items[boundary]
    return boundary


def quick_sort_safe(items, low, high):
    if low >= high:
        return items
    pivot_index = partition_for_safe_sort(items, low, high)
    quick_sort_safe(items, low, pivot_index - 1)
    quick_sort_safe(items, pivot_index + 1, high)
    return items


assert quick_sort_safe([3, 1, 2], 0, 2) == [1, 2, 3] and quick_sort_safe([], 0, -1) == [] and quick_sort_safe([5], 0, 0) == [5] and quick_sort_safe([2, 2, 1, 3, 3], 0, 4) == [1, 2, 2, 3, 3] and quick_sort_safe(list(range(300, 0, -1)), 0, 299) == list(range(1, 301))


# ---- 14 Trace the partition ---------------------------------------------------------------------------
# Approach: partition around the last item and record a snapshot (the list as numbers separated by single spaces) right after every swap that exchanges TWO DIFFERENT slots, including the final swap that puts the pivot home. The result is empty when no real swap happens. The input list is partitioned IN PLACE (the snapshots are copies of it at that moment).
def partition_trace(items):
    work = items
    pivot = work[-1]
    boundary = 0
    snapshots = []
    for index in range(len(work) - 1):
        if work[index] < pivot:
            if index != boundary:
                work[index], work[boundary] = work[boundary], work[index]
                snapshots.append(" ".join(str(number) for number in work))
            boundary += 1
    if boundary != len(work) - 1:
        work[boundary], work[-1] = work[-1], work[boundary]
        snapshots.append(" ".join(str(number) for number in work))
    return snapshots


assert partition_trace([8, 3, 6, 1, 9, 2, 5]) == ["3 8 6 1 9 2 5", "3 1 6 8 9 2 5", "3 1 2 8 9 6 5", "3 1 2 5 9 6 8"] and partition_trace([1, 2, 3]) == [] and partition_trace([4]) == []
traced = [8, 3, 6, 1, 9, 2, 5]
partition_trace(traced)
assert traced == [3, 1, 2, 5, 9, 6, 8]  # partitioned in place


# ---- 15 Count the partition calls -------------------------------------------------------------------------
# Approach: quicksort calls itself many times, but only calls on ranges with TWO OR MORE items run a partition (empty and one-item ranges stop at the base case and are not counted). Run Lomuto quicksort on a copy and count the partitions.
def count_partition_calls(items):
    work = list(items)
    partitions = 0

    def sort(low, high):
        nonlocal partitions
        if low >= high:
            return
        partitions += 1
        pivot_index = partition_range(work, low, high)
        sort(low, pivot_index - 1)
        sort(pivot_index + 1, high)

    sort(0, len(work) - 1)
    return partitions


assert count_partition_calls([1, 2, 3, 4, 5]) == 4 and count_partition_calls([4, 6, 2, 7, 1, 3, 5]) == 4 and count_partition_calls([]) == 0 and count_partition_calls([9]) == 0 and count_partition_calls([2, 1]) == 1


# ---- 16 Fewer swaps for negatives first -----------------------------------------------------------------
# Approach: two ways to partition "negatives first". BOUNDARY style: a scan moves each negative number to a growing front zone (a swap with the boundary slot). TWO-ENDED style: a `left` pointer from the front finds a non-negative number, a `right` pointer from the back finds a negative one, and while left < right the two are swapped. Run each on its own copy and count only
# swaps of two different slots (zero is not negative). The two-ended style makes far fewer swaps when negatives are mostly already at the front.
def negatives_first_swap_counts(numbers):
    boundary_list = list(numbers)
    boundary = 0
    boundary_swaps = 0
    for index in range(len(boundary_list)):
        if boundary_list[index] < 0:
            if index != boundary:
                boundary_list[index], boundary_list[boundary] = boundary_list[boundary], boundary_list[index]
                boundary_swaps += 1
            boundary += 1
    two_ended = list(numbers)
    left = 0
    right = len(two_ended) - 1
    two_ended_swaps = 0
    while True:
        while left < len(two_ended) and two_ended[left] < 0:
            left += 1
        while right >= 0 and two_ended[right] >= 0:
            right -= 1
        if left >= right:
            break
        two_ended[left], two_ended[right] = two_ended[right], two_ended[left]
        two_ended_swaps += 1
    return {"boundary": boundary_swaps, "twoEnded": two_ended_swaps}


assert negatives_first_swap_counts([4, -1, 5, -2, 6, -3]) == {"boundary": 3, "twoEnded": 2} and negatives_first_swap_counts([5, -1, -2, -3, -4, 6]) == {"boundary": 4, "twoEnded": 1} and negatives_first_swap_counts([]) == {"boundary": 0, "twoEnded": 0} and negatives_first_swap_counts([0, 0]) == {"boundary": 0, "twoEnded": 0}


# ---- 17 Quicksort by key -------------------------------------------------------------------------------
# Approach: real data is rarely a list of plain numbers: sort ascending by the key that get_key(item) returns (a number or a string, compared with <). Compute the pivot's key ONCE per partition, not once per comparison. Sorts in place and returns the list; the order of items with equal keys is whatever the algorithm produces (quicksort is not stable).
def quick_sort_by_key(items, get_key):
    def sort(low, high):
        if low >= high:
            return
        pivot_key = get_key(items[high])
        boundary = low
        for index in range(low, high):
            if get_key(items[index]) < pivot_key:
                items[index], items[boundary] = items[boundary], items[index]
                boundary += 1
        items[boundary], items[high] = items[high], items[boundary]
        sort(low, boundary - 1)
        sort(boundary + 1, high)

    sort(0, len(items) - 1)
    return items


assert quick_sort_by_key(["pear", "fig", "banana", "apple"], lambda word: len(word)) == ["fig", "pear", "apple", "banana"] and quick_sort_by_key([{"name": "Cy", "age": 31}, {"name": "Ana", "age": 25}], lambda person: person["age"]) == [{"name": "Ana", "age": 25}, {"name": "Cy", "age": 31}] and quick_sort_by_key([], lambda item: item) == []


# ---- 18 Log the calls -------------------------------------------------------------------------------------
# Approach: quicksort finishes the WHOLE left side of a pivot before it starts on the right side. Run Lomuto quicksort on a copy and log one line per call that runs a partition (ranges of two or more items) in the order the calls START: `sort <low>..<high> pivot <value>`, where the value is the last item of that range when the call begins.
def quick_sort_call_log(items):
    work = list(items)
    log = []

    def sort(low, high):
        if low >= high:
            return
        log.append("sort " + str(low) + ".." + str(high) + " pivot " + str(work[high]))
        pivot_index = partition_range(work, low, high)
        sort(low, pivot_index - 1)
        sort(pivot_index + 1, high)

    sort(0, len(work) - 1)
    return log


assert quick_sort_call_log([2, 1]) == ["sort 0..1 pivot 1"] and quick_sort_call_log([9, 4, 7, 1, 8, 2, 6, 3, 5]) == ["sort 0..8 pivot 5", "sort 0..3 pivot 3", "sort 0..1 pivot 2", "sort 5..8 pivot 8", "sort 5..6 pivot 6"] and quick_sort_call_log([]) == [] and quick_sort_call_log([7]) == []


# ---- 19 Verify a sort result --------------------------------------------------------------------------
# Approach: how do you test a sorting function when the built-in sort is off limits? Check TWO facts: the result is in ascending order, and it holds exactly the items of the original (nothing lost, nothing invented, same repeat counts). Count the items of the original in a dict, then use them up while walking the result. Neither list is changed.
def verify_sort_result(original, result):
    if len(original) != len(result):
        return False
    for index in range(len(result) - 1):
        if result[index] > result[index + 1]:
            return False
    counts = {}
    for item in original:
        counts[item] = counts.get(item, 0) + 1
    for item in result:
        if counts.get(item, 0) == 0:
            return False
        counts[item] -= 1
    return True


assert verify_sort_result([3, 1, 2], [1, 2, 3]) is True and verify_sort_result([3, 1, 2], [1, 3, 2]) is False and verify_sort_result([3, 1, 2], [1, 2, 2]) is False and verify_sort_result([], []) is True and verify_sort_result([2, 2, 1], [1, 2, 2]) is True and verify_sort_result([1, 2], [1, 2, 3]) is False


# ---- 20 Most balanced pivot ------------------------------------------------------------------------------
# Approach: the best pivot splits the rest into two equal halves, because balanced splits keep quicksort fast. If an item has `smaller` items strictly smaller than it, a partition around it leaves `smaller` items on its left and n - 1 - smaller on its right. Count `smaller` for every item with two loops (no sorting, no partitioning) and return the index with the smallest difference between the
# two sides; on a tie the SMALLEST index wins (a strict < keeps the first).
def most_balanced_index(items):
    best_index = 0
    best_difference = None
    for index in range(len(items)):
        smaller = 0
        for other in items:
            if other < items[index]:
                smaller += 1
        difference = abs(smaller - (len(items) - 1 - smaller))
        if best_difference is None or difference < best_difference:
            best_difference = difference
            best_index = index
    return best_index


assert most_balanced_index([7, 2, 9, 4, 3, 8, 5]) == 6 and most_balanced_index([1, 2, 3, 4]) == 1 and most_balanced_index([5]) == 0 and most_balanced_index([4, 4, 4]) == 0


# ---- 21 Hoare partition -------------------------------------------------------------------------------
# Approach: the Hoare partition walks two pointers TOWARDS each other. Pivot VALUE = the middle item ((0 + last) // 2). left starts at -1 and right at len. Repeat: move left right while its item is smaller than the pivot, move right left while its item is bigger than the pivot (each pointer moves once before its first test: a `do ... while`, which Python
# writes as a `while True` with a break); if left >= right return right, otherwise swap the two items. The pivot is not moved to a final place, and the split index is not necessarily where the pivot ended.
def hoare_split(items):
    pivot = items[(len(items) - 1) // 2]
    left = -1
    right = len(items)
    while True:
        left += 1
        while items[left] < pivot:
            left += 1
        right -= 1
        while items[right] > pivot:
            right -= 1
        if left >= right:
            return right
        items[left], items[right] = items[right], items[left]


a = [3, 1, 2]
assert hoare_split(a) == 0 and a == [1, 3, 2]
b = [5, 4, 3, 2, 1]
assert hoare_split(b) == 2 and b == [1, 2, 3, 4, 5]
c = [4]
assert hoare_split(c) == 0 and c == [4]
d = [2, 2, 2, 2]
split = hoare_split(d)
assert 0 <= split < 3 and d == [2, 2, 2, 2]
e = [9, 1, 8, 2, 7, 3]
split = hoare_split(e)
assert all(x <= max(e[:split + 1]) for x in e[:split + 1]) and max(e[:split + 1]) <= min(e[split + 1:])


# ---- 22 Partition scrambles ties -----------------------------------------------------------------------
# Approach: partition a COPY of the records by `score < pivot_score` with the boundary method (swap each such record into the next front slot, as in Problem 10). The swap throws a record over other records, so records with the same score can change their order. Report the names in the new order and whether the partition was STABLE: for every score value, the students who share it
# appear in the same order as before.
def order_after_partition(records, pivot_score):
    work = list(records)
    boundary = 0
    for index in range(len(work)):
        if work[index]["score"] < pivot_score:
            work[index], work[boundary] = work[boundary], work[index]
            boundary += 1

    def names_by_score(order):
        groups = {}
        for record in order:
            groups.setdefault(record["score"], []).append(record["name"])
        return groups

    return {"names": [record["name"] for record in work], "stable": names_by_score(work) == names_by_score(records)}


people = [{"name": "Ana", "score": 3}, {"name": "Ben", "score": 8}, {"name": "Cy", "score": 3}, {"name": "Dee", "score": 8}, {"name": "Eli", "score": 1}]
assert order_after_partition(people, 5) == {"names": ["Ana", "Cy", "Eli", "Dee", "Ben"], "stable": False} and order_after_partition([{"name": "Al", "score": 1}, {"name": "Bo", "score": 9}], 5) == {"names": ["Al", "Bo"], "stable": True} and order_after_partition([], 5) == {"names": [], "stable": True} and [p["name"] for p in people] == ["Ana", "Ben", "Cy", "Dee", "Eli"]


# ---- 23 Stable partition with extra space -------------------------------------------------------------------
# Approach: when equal records must stay in order, the in-place swaps of Problem 22 are not allowed. Build a NEW list: first, in input order, every record with score >= pass_mark, then, in input order, all the others. The input list is not changed; the answer holds the same record dicts. Extra memory buys stability.
def stable_partition_records(records, pass_mark):
    passing = []
    others = []
    for record in records:
        if record["score"] >= pass_mark:
            passing.append(record)
        else:
            others.append(record)
    return passing + others


assert [r["name"] for r in stable_partition_records(people, 5)] == ["Ben", "Dee", "Ana", "Cy", "Eli"] and stable_partition_records([], 5) == [] and stable_partition_records(people, 5)[0] is people[1]


# ---- 24 Count every comparison -------------------------------------------------------------------------
# Approach: one partition of m items costs m - 1 comparisons, and quicksort runs many partitions. Sort a COPY with Lomuto quicksort and add up the comparisons of every partition (the range length minus one); the input is not changed.
def quick_sort_comparisons(items):
    work = list(items)
    comparisons = 0

    def sort(low, high):
        nonlocal comparisons
        if low >= high:
            return
        comparisons += high - low
        pivot_index = partition_range(work, low, high)
        sort(low, pivot_index - 1)
        sort(pivot_index + 1, high)

    sort(0, len(work) - 1)
    return comparisons


assert quick_sort_comparisons([9, 4, 7, 1, 8, 2, 6, 3, 5]) == 16 and quick_sort_comparisons([1, 2, 3, 4, 5]) == 10 and quick_sort_comparisons([]) == 0 and quick_sort_comparisons([4]) == 0 and quick_sort_comparisons([2, 1]) == 1


# ---- 25 Worst case on sorted input -------------------------------------------------------------------------
# Approach: with the LAST item as the pivot, an already sorted array is quicksort's worst case: every pivot is the biggest item of its range, so one side is empty and the other holds all the rest, the recursion goes n - 1 levels deep and the comparisons are (n - 1) + (n - 2) + ... + 1 = n * (n - 1) / 2. Sort [1..n], count the comparisons, track the deepest nesting of calls that run a
# partition (the first call is depth 1) and say whether the count matches the formula. n is at most 500 so that the recursion stays inside Python's default limit of about 1000.
def worst_case_report(n):
    work = list(range(1, n + 1))
    comparisons = 0
    deepest = 0

    def sort(low, high, depth):
        nonlocal comparisons, deepest
        if low >= high:
            return
        if depth > deepest:
            deepest = depth
        comparisons += high - low
        pivot_index = partition_range(work, low, high)
        sort(low, pivot_index - 1, depth + 1)
        sort(pivot_index + 1, high, depth + 1)

    sort(0, n - 1, 1)
    return {"comparisons": comparisons, "depth": deepest, "matchesFormula": comparisons == n * (n - 1) // 2}


assert worst_case_report(5) == {"comparisons": 10, "depth": 4, "matchesFormula": True} and worst_case_report(1) == {"comparisons": 0, "depth": 0, "matchesFormula": True} and worst_case_report(0) == {"comparisons": 0, "depth": 0, "matchesFormula": True} and worst_case_report(500) == {"comparisons": 124750, "depth": 499, "matchesFormula": True}

# ---- 26 Equal items make lopsided splits -----------------------------------------------------------------
# Approach: the Lomuto loop moves an item to the front zone only when items[scan] < pivot, so every item EQUAL to the pivot stays on the right. Would <= be better? Run one Lomuto partition of the whole list around its LAST item twice, once with < and once with <=, each on a fresh copy, and return the pivot's final index both times. With many equal items both tests make a lopsided split,
# one on each side (all equal items on the right with <, all on the left with <=), so neither helps and equal items need a three-way partition.
def strict_and_loose_split(items):
    def split(loose):
        work = list(items)
        pivot = work[-1]
        boundary = 0
        for index in range(len(work) - 1):
            if work[index] < pivot or (loose and work[index] == pivot):
                work[index], work[boundary] = work[boundary], work[index]
                boundary += 1
        return boundary

    return {"strict": split(False), "loose": split(True)}


assert strict_and_loose_split([5, 5, 5, 5]) == {"strict": 0, "loose": 3} and strict_and_loose_split([2, 9, 4, 7]) == {"strict": 2, "loose": 2} and strict_and_loose_split([6]) == {"strict": 0, "loose": 0}


# ---- 27 Middle pivot rescues sorted input -----------------------------------------------------------------
# Approach: with the last item as pivot a sorted array is the worst case; the MIDDLE item of each range is a far better pivot there. Sort [1..n] twice with Lomuto quicksort: once with the last item as pivot and once with the middle item items[(low + high) // 2] swapped to `high` first. Count one comparison per item tested against the pivot (high - low per partition) and return both totals.
def pivot_rule_costs(n):
    def cost(use_middle):
        work = list(range(1, n + 1))
        comparisons = 0

        def sort(low, high):
            nonlocal comparisons
            if low >= high:
                return
            if use_middle:
                middle = (low + high) // 2
                work[middle], work[high] = work[high], work[middle]
            comparisons += high - low
            pivot_index = partition_range(work, low, high)
            sort(low, pivot_index - 1)
            sort(pivot_index + 1, high)

        sort(0, n - 1)
        return comparisons

    return {"lastPivot": cost(False), "middlePivot": cost(True)}


assert pivot_rule_costs(7) == {"lastPivot": 21, "middlePivot": 10} and pivot_rule_costs(1) == {"lastPivot": 0, "middlePivot": 0} and pivot_rule_costs(0) == {"lastPivot": 0, "middlePivot": 0} and pivot_rule_costs(500)["middlePivot"] < 5000 and pivot_rule_costs(500)["lastPivot"] == 124750


# ---- 28 Median-of-three pivot ---------------------------------------------------------------------------
# Approach: a popular pivot rule looks at the first, middle and last items of a range and picks the MEDIAN of those three (neither the biggest nor the smallest). Return the INDEX: the middle (low + high) // 2 if the middle item is a median (between the other two, inclusive), otherwise `low` if the first item is, otherwise `high`. The tie rule makes equal values pick the middle.
def median_of_three_index(items, low, high):
    middle = (low + high) // 2

    def is_median(value, one, other):
        return min(one, other) <= value <= max(one, other)

    if is_median(items[middle], items[low], items[high]):
        return middle
    if is_median(items[low], items[middle], items[high]):
        return low
    return high


assert median_of_three_index([8, 1, 5, 9, 2, 7], 0, 5) == 5 and median_of_three_index([3, 3, 3], 0, 2) == 1 and median_of_three_index([1, 2, 3], 0, 2) == 1 and median_of_three_index([3, 1, 2], 0, 2) == 2 and median_of_three_index([2, 9, 1], 0, 2) == 0 and median_of_three_index([5, 9], 0, 1) == 0


# ---- 29 Which items are already home -----------------------------------------------------------------------
# Approach: an item is HOME when nothing to its left is bigger and nothing to its right is smaller (equal items count as home). Two loops per item would cost O(n squared). Instead record in two passes, for every slot, the biggest value to its LEFT and the smallest value to its RIGHT, then one more pass compares them with the item: O(n).
def home_indexes(items):
    count = len(items)
    biggest_on_left = [None] * count
    smallest_on_right = [None] * count
    biggest = None
    for index in range(count):
        biggest_on_left[index] = biggest
        if biggest is None or items[index] > biggest:
            biggest = items[index]
    smallest = None
    for index in range(count - 1, -1, -1):
        smallest_on_right[index] = smallest
        if smallest is None or items[index] < smallest:
            smallest = items[index]
    home = []
    for index in range(count):
        if (biggest_on_left[index] is None or biggest_on_left[index] <= items[index]) and (smallest_on_right[index] is None or smallest_on_right[index] >= items[index]):
            home.append(index)
    return home


assert home_indexes([2, 4, 3, 5, 9, 8, 7]) == [0, 3] and home_indexes([4, 3, 2, 1]) == [] and home_indexes([]) == [] and home_indexes([1, 2, 3]) == [0, 1, 2] and home_indexes([2, 2, 2]) == [0, 1, 2]
assert home_indexes([6, 1, 8, 3]) == [i for i in range(4) if is_pivot_home([6, 1, 8, 3], i)]


# ---- 30 Quickselect kth smallest ----------------------------------------------------------------------------
# Approach: to find the k-th smallest item you do not need a sorted array. Partition ONCE (Lomuto, last item as pivot); if the pivot landed at the wanted place (k - 1 counting from 0) you are done, otherwise continue on the one side that holds the place. The loop narrows low..high; a range of one item is never partitioned, that item is the answer. Work on a copy.
# `select_place` is shared by the next problems: it returns the value that belongs at `place` and how many partitions ran.
def select_place(work, place):
    low = 0
    high = len(work) - 1
    partitions = 0
    while low < high:
        pivot_index = partition_range(work, low, high)
        partitions += 1
        if pivot_index == place:
            return work[pivot_index], partitions
        if place < pivot_index:
            high = pivot_index - 1
        else:
            low = pivot_index + 1
    return work[low], partitions


def kth_smallest(items, k):
    return select_place(list(items), k - 1)[0]


assert kth_smallest([9, 4, 7, 1, 8, 2, 6], 3) == 4 and kth_smallest([5, 1, 5, 3, 5], 4) == 5 and kth_smallest([7], 1) == 7 and all(kth_smallest([9, 4, 7, 1, 8, 2, 6], k) == [1, 2, 4, 6, 7, 8, 9][k - 1] for k in range(1, 8))
keep = [9, 4, 7]
kth_smallest(keep, 2)
assert keep == [9, 4, 7]


# ---- 31 Hoare quicksort -------------------------------------------------------------------------------
# Approach: build the sort around the Hoare partition. hoare_split_range partitions items[low..high] around the VALUE of the middle item and returns the split index: low..split holds items at most the pivot, split + 1..high items at least the pivot. Unlike Lomuto, the pivot is not placed home, so the split index STAYS INSIDE the left call: sort low..split and split + 1..high.
def hoare_split_range(items, low, high):
    pivot = items[(low + high) // 2]
    left = low - 1
    right = high + 1
    while True:
        left += 1
        while items[left] < pivot:
            left += 1
        right -= 1
        while items[right] > pivot:
            right -= 1
        if left >= right:
            return right
        items[left], items[right] = items[right], items[left]


def hoare_quick_sort(items, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low >= high:
        return items
    split = hoare_split_range(items, low, high)
    hoare_quick_sort(items, low, split)
    hoare_quick_sort(items, split + 1, high)
    return items


assert hoare_quick_sort([6, 2, 9, 5, 8, 1, 7]) == [1, 2, 5, 6, 7, 8, 9] and hoare_quick_sort([]) == [] and hoare_quick_sort([3]) == [3] and hoare_quick_sort([2, 2, 2, 1, 1]) == [1, 1, 2, 2, 2] and hoare_quick_sort([9, 8, 7, 3, 2, 1, 0, 5], 2, 5) == [9, 8, 1, 2, 3, 7, 0, 5]


# ---- 32 Fix the Hoare recursion -------------------------------------------------------------------------
# Approach: the recursion in hoare_sort_range is correct; the bug is the pivot line `pivot = items[high]` in the helper. With the LAST item as the pivot value the split index can equal `high` (for [1, 2, 3]: the right pointer stops on the pivot at once), so the call on low..split receives the WHOLE range again and recurses forever. The Hoare partition needs the MIDDLE item
# as its pivot (items[(low + high) // 2]): then the split index is always smaller than high.
def split_range_hoare(items, low, high):
    pivot = items[(low + high) // 2]  # fixed: the middle item, not items[high]
    left = low - 1
    right = high + 1
    while True:
        left += 1
        while items[left] < pivot:
            left += 1
        right -= 1
        while items[right] > pivot:
            right -= 1
        if left >= right:
            return right
        items[left], items[right] = items[right], items[left]


def hoare_sort_range(items, low, high):
    if low >= high:
        return items
    split = split_range_hoare(items, low, high)
    hoare_sort_range(items, low, split)
    hoare_sort_range(items, split + 1, high)
    return items


assert hoare_sort_range([3, 1, 2], 0, 2) == [1, 2, 3] and hoare_sort_range([1, 2, 3], 0, 2) == [1, 2, 3] and hoare_sort_range([1, 2], 0, 1) == [1, 2] and hoare_sort_range([4, 1, 3, 2], 0, 3) == [1, 2, 3, 4] and hoare_sort_range([], 0, -1) == []


# ---- 33 Lomuto versus Hoare swaps ------------------------------------------------------------------------
# Approach: Hoare is said to swap less than Lomuto: measure it. Sort one copy with Lomuto quicksort (last item as pivot, INCLUDING the final swap that puts the pivot home) and another copy with Hoare quicksort (the middle item's value as pivot) and count the swaps over the whole sort. A swap counts only when it exchanges two DIFFERENT slots.
def swap_counts(items):
    lomuto_work = list(items)
    lomuto_swaps = 0

    def lomuto(low, high):
        nonlocal lomuto_swaps
        if low >= high:
            return
        pivot = lomuto_work[high]
        boundary = low
        for scan in range(low, high):
            if lomuto_work[scan] < pivot:
                if scan != boundary:
                    lomuto_work[scan], lomuto_work[boundary] = lomuto_work[boundary], lomuto_work[scan]
                    lomuto_swaps += 1
                boundary += 1
        if boundary != high:
            lomuto_work[boundary], lomuto_work[high] = lomuto_work[high], lomuto_work[boundary]
            lomuto_swaps += 1
        lomuto(low, boundary - 1)
        lomuto(boundary + 1, high)

    hoare_work = list(items)
    hoare_swaps = 0

    def hoare(low, high):
        nonlocal hoare_swaps
        if low >= high:
            return
        pivot = hoare_work[(low + high) // 2]
        left = low - 1
        right = high + 1
        while True:
            left += 1
            while hoare_work[left] < pivot:
                left += 1
            right -= 1
            while hoare_work[right] > pivot:
                right -= 1
            if left >= right:
                break
            hoare_work[left], hoare_work[right] = hoare_work[right], hoare_work[left]
            hoare_swaps += 1
        hoare(low, right)
        hoare(right + 1, high)

    lomuto(0, len(lomuto_work) - 1)
    hoare(0, len(hoare_work) - 1)
    return {"lomuto": lomuto_swaps, "hoare": hoare_swaps}


assert swap_counts([9, 4, 7, 1, 8, 2, 6, 3, 5]) == {"lomuto": 10, "hoare": 8} and swap_counts([1, 2, 3, 4, 5]) == {"lomuto": 0, "hoare": 0} and swap_counts([]) == {"lomuto": 0, "hoare": 0}


# ---- 34 Dutch national flag partition ----------------------------------------------------------------------
# Approach: duplicates need a partition with THREE bands: smaller than the pivot value, equal to it, bigger than it. One pass with three markers: less_end (start 0), scan (start 0) and greater_start (start len - 1), looping while scan <= greater_start. A smaller item swaps with less_end and BOTH markers move on; an equal item moves only `scan`; a bigger item swaps with greater_start and only
# greater_start moves back (the item that arrives at `scan` has not been looked at yet). Afterwards items[:less_end] < pivot, items[less_end..greater_start] == pivot, the rest > pivot.
def three_way_range(items, low, high, pivot):
    less_end = low
    scan = low
    greater_start = high
    looks = 0
    while scan <= greater_start:
        looks += 1
        if items[scan] < pivot:
            items[scan], items[less_end] = items[less_end], items[scan]
            less_end += 1
            scan += 1
        elif items[scan] > pivot:
            items[scan], items[greater_start] = items[greater_start], items[scan]
            greater_start -= 1
        else:
            scan += 1
    return less_end, greater_start, looks


def flag_partition(items, pivot):
    less_end, greater_start, _ = three_way_range(items, 0, len(items) - 1, pivot)
    return {"lessEnd": less_end, "greaterStart": greater_start}


a = [2, 0, 2, 1, 1, 0]
assert flag_partition(a, 1) == {"lessEnd": 2, "greaterStart": 3} and a == [0, 0, 1, 1, 2, 2]
b = [4, 1, 3]
assert flag_partition(b, 2) == {"lessEnd": 1, "greaterStart": 0} and b == [1, 3, 4]
assert flag_partition([], 5) == {"lessEnd": 0, "greaterStart": -1}


# ---- 35 Three-way quicksort -------------------------------------------------------------------------------
# Approach: use the three-way partition inside a whole sort and equal items stop being a problem. For each range low..high of two or more items take the VALUE of items[high] as the pivot, run the three-way loop on that range, and then sort low..less_end - 1 and greater_start + 1..high only: the equal band is already in its final place. Count ONE comparison each time the loop looks at items[scan]
# and return the total; the list ends up sorted in place.
def three_way_quick_sort(items):
    comparisons = 0

    def sort(low, high):
        nonlocal comparisons
        if low >= high:
            return
        less_end, greater_start, looks = three_way_range(items, low, high, items[high])
        comparisons += looks
        sort(low, less_end - 1)
        sort(greater_start + 1, high)

    sort(0, len(items) - 1)
    return comparisons


a = [4, 4, 4, 4, 4, 4]
assert three_way_quick_sort(a) == 6 and a == [4, 4, 4, 4, 4, 4]
b = [3, 1, 2]
assert three_way_quick_sort(b) == 3 and b == [1, 2, 3] and three_way_quick_sort([]) == 0
c = [5, 1, 5, 2, 5, 3, 5, 1]
three_way_quick_sort(c)
assert c == [1, 1, 2, 3, 5, 5, 5, 5]


# ---- 36 Random pivot quicksort --------------------------------------------------------------------------
# Approach: a random pivot makes a bad input unlikely to hurt, and a SEEDED generator keeps every test repeatable. make_next_below(seed) is given: it returns next_below(limit), a whole number from 0 to limit - 1. Sort a COPY with Lomuto quicksort; for every range of two or more items call next_below(high - low + 1) EXACTLY once, take the item at index low + draw as the pivot, swap it to `high` and partition.
# Return the sorted copy and the number of comparisons.
def make_next_below(seed):
    state = seed

    def next_below(limit):
        nonlocal state
        state = (state * 16807) % 2147483647
        return state % limit

    return next_below


def random_pivot_sort(items, seed):
    sorted_items = list(items)
    next_below = make_next_below(seed)
    comparisons = 0

    def sort(low, high):
        nonlocal comparisons
        if low >= high:
            return
        chosen = low + next_below(high - low + 1)
        sorted_items[chosen], sorted_items[high] = sorted_items[high], sorted_items[chosen]
        comparisons += high - low
        pivot_index = partition_range(sorted_items, low, high)
        sort(low, pivot_index - 1)
        sort(pivot_index + 1, high)

    sort(0, len(sorted_items) - 1)
    return {"sorted": sorted_items, "comparisons": comparisons}


ten = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
assert random_pivot_sort(ten, 42) == {"sorted": ten, "comparisons": 22} and random_pivot_sort([], 5) == {"sorted": [], "comparisons": 0} and random_pivot_sort(ten, 2)["comparisons"] == 19 and random_pivot_sort(ten, 42) == random_pivot_sort(ten, 42)


# ---- 37 Median of any length -------------------------------------------------------------------------------
# Approach: the median is the middle value of the sorted order (the average of the two middle values when the count is even). Sorting everything just to read one or two places is wasteful, so use quickselect on a copy: for n items the upper middle sits at place n // 2 (from 0), and for an even n the lower middle at place n // 2 - 1. One selection function serves both places.
def median_by_quickselect(items):
    count = len(items)
    upper = select_place(list(items), count // 2)[0]
    if count % 2 == 1:
        return upper
    lower = select_place(list(items), count // 2 - 1)[0]
    return (lower + upper) / 2


assert median_by_quickselect([9, 2, 7]) == 7 and median_by_quickselect([7, 1, 5, 3]) == 4 and median_by_quickselect([5]) == 5 and median_by_quickselect([1, 2]) == 1.5
median_data = [(index * 37 + 5) % 101 for index in range(101)]
assert median_by_quickselect(median_data) == sorted(median_data)[50]


# ---- 38 Quickselect without recursion -----------------------------------------------------------------------
# Approach: quickselect visits only ONE side, so it needs no recursion: a loop narrows low and high instead (the shared select_place above is such a loop). The k-th LARGEST value (k = 1 is the biggest) sits at place n - k in ascending order, counting from 0. Partition with the last item as pivot and count how many partitions run (a range of one item is not partitioned).
def kth_largest_loop(items, k):
    value, partitions = select_place(list(items), len(items) - k)
    return {"value": value, "partitions": partitions}


assert kth_largest_loop([9, 4, 7, 1, 8, 2, 6], 2) == {"value": 8, "partitions": 3} and kth_largest_loop([5], 1) == {"value": 5, "partitions": 0} and all(kth_largest_loop([9, 4, 7, 1, 8, 2, 6], k)["value"] == [9, 8, 7, 6, 4, 2, 1][k - 1] for k in range(1, 8))


# ---- 39 Smallest k in any order -------------------------------------------------------------------------------
# Approach: to list the k smallest items you do not need them in order. Keep partitioning the side that contains index k - 1; when a pivot lands exactly on k - 1, everything before it is at most that pivot, so the first k slots hold the k smallest items. Work on a copy, return those first k items (k = 0 gives []). Tests should compare the items, not their order.
def smallest_k_any_order(items, k):
    work = list(items)
    if k == 0:
        return []
    low = 0
    high = len(work) - 1
    while low < high:
        pivot_index = partition_range(work, low, high)
        if pivot_index == k - 1:
            break
        if k - 1 < pivot_index:
            high = pivot_index - 1
        else:
            low = pivot_index + 1
    return work[:k]


assert sorted(smallest_k_any_order([9, 4, 7, 1, 8, 2, 6], 3)) == [1, 2, 4] and smallest_k_any_order([5, 2], 0) == [] and sorted(smallest_k_any_order([5, 2], 2)) == [2, 5] and sorted(smallest_k_any_order([3, 3, 1, 3], 2)) == [1, 3]
assert all(sorted(smallest_k_any_order([9, 4, 7, 1, 8, 2, 6], k)) == [1, 2, 4, 6, 7, 8, 9][:k] for k in range(0, 8))


# ---- 40 Split into three bands -----------------------------------------------------------------------------
# Approach: sort exam scores into three bands in this order: LOW (score < low_limit), MIDDLE (low_limit <= score < high_limit) and HIGH (score >= high_limit); the order inside a band does not matter. Use TWO boundary passes in place: the first moves every item below low_limit to the front; the second starts at the end of that front zone and moves every item below high_limit to follow it. Return the size
# of each band: O(n) time and O(1) extra space.
def split_into_bands(items, low_limit, high_limit):
    boundary = 0
    for index in range(len(items)):
        if items[index] < low_limit:
            items[index], items[boundary] = items[boundary], items[index]
            boundary += 1
    low_count = boundary
    for index in range(low_count, len(items)):
        if items[index] < high_limit:
            items[index], items[boundary] = items[boundary], items[index]
            boundary += 1
    return {"low": low_count, "middle": boundary - low_count, "high": len(items) - boundary}


a = [5, 12, 1, 9, 20, 3, 15]
assert split_into_bands(a, 4, 10) == {"low": 2, "middle": 2, "high": 3} and a == [1, 3, 5, 9, 20, 12, 15]
assert split_into_bands([], 1, 2) == {"low": 0, "middle": 0, "high": 0}
b = [7, 2, 9, 4, 4, 11]
bands = split_into_bands(b, 4, 9)
assert bands == {"low": 1, "middle": 3, "high": 2} and b[0] < 4 and all(4 <= x < 9 for x in b[1:4]) and all(x >= 9 for x in b[4:])


# ---- 41 Partial quicksort ----------------------------------------------------------------------------------
# Approach: a race page shows only the 3 fastest times, so sorting every time wastes work. After a Lomuto partition the right side holds only items bigger than the pivot; if the pivot's index is already k - 1 or more, none of the first k places lies on the right, so that side can be skipped. Sort a copy: always recurse into the LEFT side, and into the right side only when the pivot's index is smaller than k - 1.
# Return the first k items in ascending order and the number of partitions run (a range of fewer than two items runs none). For k = 0 return at once.
def sort_first_k(items, k):
    if k == 0:
        return {"prefix": [], "partitions": 0}
    work = list(items)
    partitions = 0

    def sort(low, high):
        nonlocal partitions
        if low >= high:
            return
        partitions += 1
        pivot_index = partition_range(work, low, high)
        sort(low, pivot_index - 1)
        if pivot_index < k - 1:
            sort(pivot_index + 1, high)

    sort(0, len(work) - 1)
    return {"prefix": work[:k], "partitions": partitions}


assert sort_first_k([9, 4, 7, 1, 8, 2, 6, 3, 5], 3) == {"prefix": [1, 2, 3], "partitions": 3} and sort_first_k([5, 2], 0) == {"prefix": [], "partitions": 0} and sort_first_k([5, 2], 2) == {"prefix": [2, 5], "partitions": 1}
assert all(sort_first_k([9, 4, 7, 1, 8, 2, 6, 3, 5], k)["prefix"] == list(range(1, k + 1)) for k in range(1, 10))


# ---- 42 Smaller side first ----------------------------------------------------------------------------------
# Approach: on a sorted array plain quicksort nests about n calls deep, and a deep enough stack ends in an error (RecursionError in Python, RangeError in JavaScript). A safeguard: after partitioning, RECURSE INTO THE SMALLER SIDE and let a `while` loop continue with the bigger side by updating low or high. The smaller side holds fewer than half of the items, so the nesting stays near log2 n.
# maxDepth: the first call has depth 1, each nested call is one deeper, and every call counts, even one on an empty range. When both sides are equally big recurse into the left side.
def quick_sort_small_first(items):
    sorted_items = list(items)
    max_depth = 0

    def sort_range(low, high, depth):
        nonlocal max_depth
        if depth > max_depth:
            max_depth = depth
        while low < high:
            pivot_index = partition_range(sorted_items, low, high)
            if pivot_index - low <= high - pivot_index:
                sort_range(low, pivot_index - 1, depth + 1)
                low = pivot_index + 1
            else:
                sort_range(pivot_index + 1, high, depth + 1)
                high = pivot_index - 1

    sort_range(0, len(sorted_items) - 1, 1)
    return {"sorted": sorted_items, "maxDepth": max_depth}


assert quick_sort_small_first([1, 2, 3, 4, 5, 6, 7]) == {"sorted": [1, 2, 3, 4, 5, 6, 7], "maxDepth": 2} and quick_sort_small_first([4]) == {"sorted": [4], "maxDepth": 1} and quick_sort_small_first([]) == {"sorted": [], "maxDepth": 1}
assert quick_sort_small_first(list(range(5000)))["maxDepth"] == 2 and quick_sort_small_first(list(range(5000, 0, -1)))["sorted"] == list(range(1, 5001))


# ---- 43 Quicksort without recursion --------------------------------------------------------------------------
# Approach: a recursive call remembers a low and a high on the call stack. Keep that to-do list yourself in a list used as a STACK (append adds at the end, pop removes from the end). Push (0, len - 1) first if it holds two or more items. Each round pops a range and partitions it, then pushes the RIGHT range and afterwards the LEFT range (so the left one is popped next), each only if it holds
# two or more items. maxPending is the most ranges that ever wait on the stack, measured after the first push and after each round's pushes.
def quick_sort_stack(items):
    sorted_items = list(items)
    pending = []
    if len(sorted_items) >= 2:
        pending.append((0, len(sorted_items) - 1))
    max_pending = len(pending)
    while len(pending) > 0:
        low, high = pending.pop()
        pivot_index = partition_range(sorted_items, low, high)
        if high - (pivot_index + 1) >= 1:
            pending.append((pivot_index + 1, high))
        if (pivot_index - 1) - low >= 1:
            pending.append((low, pivot_index - 1))
        if len(pending) > max_pending:
            max_pending = len(pending)
    return {"sorted": sorted_items, "maxPending": max_pending}


assert quick_sort_stack([9, 4, 7, 1, 8, 2, 6, 3, 5]) == {"sorted": [1, 2, 3, 4, 5, 6, 7, 8, 9], "maxPending": 2} and quick_sort_stack([]) == {"sorted": [], "maxPending": 0} and quick_sort_stack([3]) == {"sorted": [3], "maxPending": 0} and quick_sort_stack([2, 1]) == {"sorted": [1, 2], "maxPending": 1}
assert quick_sort_stack(list(range(3000, 0, -1)))["sorted"] == list(range(1, 3001))  # no recursion, so no depth limit


# ---- 44 Small range cutoff -------------------------------------------------------------------------------------
# Approach: partitioning a tiny range costs more bookkeeping than it saves, so many libraries stop at a small size and finish with insertion sort. For a range low..high work by its size: fewer than two items, nothing; from two up to `cutoff` items, an insertion sort of that range only (one insertion run); more than `cutoff` items, a Lomuto partition with the last item as pivot (one partition)
# and then both sides without the pivot. Sort a copy.
def hybrid_quick_sort(items, cutoff):
    work = list(items)
    partitions = 0
    insertion_runs = 0

    def sort(low, high):
        nonlocal partitions, insertion_runs
        size = high - low + 1
        if size < 2:
            return
        if size <= cutoff:
            insertion_runs += 1
            for next_place in range(low + 1, high + 1):
                value = work[next_place]
                slot = next_place
                while slot > low and work[slot - 1] > value:
                    work[slot] = work[slot - 1]
                    slot -= 1
                work[slot] = value
            return
        partitions += 1
        pivot_index = partition_range(work, low, high)
        sort(low, pivot_index - 1)
        sort(pivot_index + 1, high)

    sort(0, len(work) - 1)
    return {"sorted": work, "partitions": partitions, "insertionRuns": insertion_runs}


assert hybrid_quick_sort([9, 4, 7, 1, 8, 2, 6, 3, 5], 3) == {"sorted": [1, 2, 3, 4, 5, 6, 7, 8, 9], "partitions": 3, "insertionRuns": 2} and hybrid_quick_sort([9, 4, 7, 1, 8, 2, 6, 3, 5], 9) == {"sorted": [1, 2, 3, 4, 5, 6, 7, 8, 9], "partitions": 0, "insertionRuns": 1} and hybrid_quick_sort([], 4) == {"sorted": [], "partitions": 0, "insertionRuns": 0}
assert hybrid_quick_sort([5, 3, 8, 1, 9, 2], 1)["sorted"] == [1, 2, 3, 5, 8, 9] and hybrid_quick_sort([5, 3, 8, 1, 9, 2], 1)["insertionRuns"] == 0


# ---- 45 Comparisons from a recurrence -------------------------------------------------------------------------
# Approach: predict quicksort's cost without running it. cost(m) = (m - 1) + cost(left) + cost(m - 1 - left) with cost(0) = cost(1) = 0, where `left` is the size of one side. Fill a table for m = 0 up to n by a LOOP (no recursion) three times: BALANCED left = (m - 1) // 2; WORST left = m - 1; AVERAGE: every left from 0 to m - 1 is equally likely, so
# cost(m) = (m - 1) + (the sum of cost(left) + cost(m - 1 - left) for each left) / m. Round only the final average to two decimals (add 0.5 and truncate, JavaScript style: Python's round() rounds half to even).
import math


def recurrence_costs(n):
    balanced = [0]
    worst = [0]
    average = [0]
    for size in range(1, n + 1):
        left = (size - 1) // 2
        balanced.append(size - 1 + balanced[left] + balanced[size - 1 - left])
        worst.append(size - 1 + worst[size - 1])
        pair_total = 0
        for place in range(size):
            pair_total += average[place] + average[size - 1 - place]
        average.append(size - 1 + pair_total / size)
    return {"balanced": balanced[n], "worst": worst[n], "average": math.floor(average[n] * 100 + 0.5) / 100}


assert recurrence_costs(7) == {"balanced": 10, "worst": 21, "average": 13.49} and recurrence_costs(1) == {"balanced": 0, "worst": 0, "average": 0} and recurrence_costs(3) == {"balanced": 2, "worst": 3, "average": 2.67} and recurrence_costs(0) == {"balanced": 0, "worst": 0, "average": 0} and recurrence_costs(100) == {"balanced": 480, "worst": 4950, "average": 647.85}
big_costs = recurrence_costs(1000)
assert big_costs["balanced"] <= big_costs["average"] <= big_costs["worst"] and recurrence_costs(50)["worst"] == 50 * 49 // 2


# ---- 46 Worst order among all orders -----------------------------------------------------------------------
# Approach: which input order really is the worst for Lomuto quicksort with a last-item pivot? For tiny sizes try EVERY order. Build all n! orderings of 1..n with a recursive helper (a `used` list marks the placed values: try each unused value, place it, recurse, take it back), sort a copy of each while counting comparisons (one per item tested against the pivot, the quick_sort_comparisons of Problem 24)
# and report the number of orders, the fewest comparisons, the most, and how many orders reach the most. n = 0 has exactly one order, the empty one.
def explore_orders(n):
    orders = 0
    fewest = None
    most = None
    most_count = 0
    arrangement = []
    used = [False] * (n + 1)

    def build():
        nonlocal orders, fewest, most, most_count
        if len(arrangement) == n:
            count = quick_sort_comparisons(arrangement)
            orders += 1
            if fewest is None or count < fewest:
                fewest = count
            if most is None or count > most:
                most = count
                most_count = 1
            elif count == most:
                most_count += 1
            return
        for value in range(1, n + 1):
            if not used[value]:
                used[value] = True
                arrangement.append(value)
                build()
                arrangement.pop()
                used[value] = False

    build()
    return {"orders": orders, "fewest": fewest, "most": most, "mostCount": most_count}


assert explore_orders(3) == {"orders": 6, "fewest": 2, "most": 3, "mostCount": 4} and explore_orders(1) == {"orders": 1, "fewest": 0, "most": 0, "mostCount": 1} and explore_orders(0) == {"orders": 1, "fewest": 0, "most": 0, "mostCount": 1} and explore_orders(2) == {"orders": 2, "fewest": 1, "most": 1, "mostCount": 2}
assert all(explore_orders(size)["orders"] == math.factorial(size) and explore_orders(size)["most"] == size * (size - 1) // 2 for size in range(1, 7))


# ---- 47 Quickselect by distance ------------------------------------------------------------------------------
# Approach: the k-th closest number to `target`: closer means a smaller abs(value - target); when two numbers are equally far, the SMALLER number comes first. Run quickselect on a copy (Lomuto, last item as pivot, a loop narrowing low and high around place k - 1) but replace the test `work[scan] < pivot` with a helper comes_before(first, second) that applies the two rules.
def kth_closest(items, target, k):
    def comes_before(first, second):
        first_distance = abs(first - target)
        second_distance = abs(second - target)
        if first_distance != second_distance:
            return first_distance < second_distance
        return first < second

    work = list(items)
    place = k - 1
    low = 0
    high = len(work) - 1
    while low < high:
        pivot = work[high]
        boundary = low
        for scan in range(low, high):
            if comes_before(work[scan], pivot):
                work[scan], work[boundary] = work[boundary], work[scan]
                boundary += 1
        work[boundary], work[high] = work[high], work[boundary]
        if boundary == place:
            return work[boundary]
        if place < boundary:
            high = boundary - 1
        else:
            low = boundary + 1
    return work[low]


assert kth_closest([10, 4, 7, 15, 1, 9], 8, 3) == 10 and kth_closest([10, 4, 7, 15, 1, 9], 8, 5) == 1 and kth_closest([5], 100, 1) == 5 and [kth_closest([10, 4, 7, 15, 1, 9], 8, k) for k in range(1, 7)] == [7, 9, 10, 4, 1, 15]


# ---- 48 Instrumented sorter ----------------------------------------------------------------------------------
# Approach: a class that runs and measures every pivot rule. PivotLab keeps a copy of the items; measure(rule) sorts a FRESH copy with Lomuto quicksort where the pivot index of each range low..high comes from the rule, swapped to `high` first: 'first' (low), 'last' (high), 'middle' ((low + high) // 2) and 'median' (the index of the median of the first, middle and last items, Problem 28; the
# middle wins a tie, then the first). It returns the comparisons, maxDepth (the deepest nesting of calls on ranges of two or more items, the first such call is depth 1, 0 if none) and the sorted copy; an unknown rule raises ValueError. report() gives each rule's comparison count and best_rule() the rule with the fewest, ties going to the earlier rule in that order.
class PivotLab:
    RULES = ("first", "last", "middle", "median")

    def __init__(self, items):
        self.items = list(items)

    def measure(self, rule):
        if rule not in PivotLab.RULES:
            raise ValueError("Unknown pivot rule: " + str(rule))
        work = list(self.items)
        comparisons = 0
        max_depth = 0

        def sort(low, high, depth):
            nonlocal comparisons, max_depth
            if low >= high:
                return
            if depth > max_depth:
                max_depth = depth
            if rule == "first":
                chosen = low
            elif rule == "last":
                chosen = high
            elif rule == "middle":
                chosen = (low + high) // 2
            else:
                chosen = median_of_three_index(work, low, high)
            work[chosen], work[high] = work[high], work[chosen]
            comparisons += high - low
            pivot_index = partition_range(work, low, high)
            sort(low, pivot_index - 1, depth + 1)
            sort(pivot_index + 1, high, depth + 1)

        sort(0, len(work) - 1, 1)
        return {"comparisons": comparisons, "maxDepth": max_depth, "sorted": work}

    def report(self):
        return {rule: self.measure(rule)["comparisons"] for rule in PivotLab.RULES}

    def best_rule(self):
        best = PivotLab.RULES[0]
        counts = self.report()
        for rule in PivotLab.RULES:
            if counts[rule] < counts[best]:
                best = rule
        return best


assert PivotLab([1, 2, 3, 4, 5, 6, 7]).report() == {"first": 21, "last": 21, "middle": 10, "median": 10} and PivotLab([]).best_rule() == "first" and PivotLab([1, 2, 3, 4, 5, 6, 7]).best_rule() == "middle"
lab = PivotLab([4, 1, 3])
assert lab.measure("last") == {"comparisons": 2, "maxDepth": 1, "sorted": [1, 3, 4]} and lab.items == [4, 1, 3]
try:
    lab.measure("random")
    message = None
except ValueError as error:
    message = str(error)
assert message == "Unknown pivot rule: random"
assert PivotLab(list(range(1, 1001))).measure("last")["comparisons"] == 499500  # deep recursion needs the raised recursion limit


# ---- 49 Three-way quickselect ----------------------------------------------------------------------------------
# Approach: quickselect with the Lomuto loop is slow on many equal items, just as quicksort is. Find the k-th smallest value (k = 1 is the smallest) on a copy with a loop and the three-way partition of Problem 34 around the last item of the range low..high, counting partitions. After each partition the equal band less_end..greater_start is in its FINAL place: if place k - 1 lies inside the band the answer is the pivot;
# if it lies before less_end set high = less_end - 1; if after greater_start set low = greater_start + 1. A range of one item is never partitioned: that item is the answer.
def kth_smallest_three_way(items, k):
    work = list(items)
    place = k - 1
    low = 0
    high = len(work) - 1
    partitions = 0
    while low < high:
        pivot = work[high]
        less_end, greater_start, _ = three_way_range(work, low, high, pivot)
        partitions += 1
        if less_end <= place <= greater_start:
            return {"value": pivot, "partitions": partitions}
        if place < less_end:
            high = less_end - 1
        else:
            low = greater_start + 1
    return {"value": work[low], "partitions": partitions}


assert kth_smallest_three_way([5, 3, 5, 1, 5, 5, 2, 5], 2) == {"value": 2, "partitions": 2} and kth_smallest_three_way([7, 7, 7, 7, 7], 3) == {"value": 7, "partitions": 1} and kth_smallest_three_way([4], 1) == {"value": 4, "partitions": 0}
assert all(kth_smallest_three_way([5, 3, 5, 1, 5, 5, 2, 5], k)["value"] == [1, 2, 3, 5, 5, 5, 5, 5][k - 1] for k in range(1, 9))


# ---- 50 Score board analytics ---------------------------------------------------------------------------------
# Approach: a ScoreBoard for exam scores. add stores a score in self.scores. median uses quickselect on a COPY (the middle score, the mean of the two middle ones for an even count, and an error when empty). top_scores(k): place the cut at index n - k with quickselect (everything from there on is at least as big as the cut), then quicksort ONLY that top part and return it best first. count_at_least(limit) is one boundary pass on
# a copy. Every query works on a copy, so self.scores keeps its order; no sorting method is used.
class ScoreBoard:
    def __init__(self):
        self.scores = []

    def add(self, score):
        self.scores.append(score)

    def median(self):
        if len(self.scores) == 0:
            raise ValueError("No scores yet")
        return median_by_quickselect(self.scores)

    def top_scores(self, k):
        work = list(self.scores)
        k = min(k, len(work))
        if k <= 0:
            return []
        cut = len(work) - k
        select_place(work, cut)
        best = work[cut:]
        quick_sort_stretch(best, 0, len(best) - 1)
        return best[::-1]

    def count_at_least(self, limit):
        work = list(self.scores)
        boundary = 0
        for index in range(len(work)):
            if work[index] >= limit:
                work[index], work[boundary] = work[boundary], work[index]
                boundary += 1
        return boundary


board = ScoreBoard()
for score in (72, 90, 55, 90, 81, 67):
    board.add(score)
assert board.median() == 76.5 and board.top_scores(3) == [90, 90, 81] and board.count_at_least(70) == 4 and board.scores == [72, 90, 55, 90, 81, 67]
assert board.top_scores(0) == [] and board.top_scores(99) == [90, 90, 81, 72, 67, 55] and board.count_at_least(1000) == 0 and board.count_at_least(0) == 6 and board.top_scores(1) == [90]
empty_board = ScoreBoard()
try:
    empty_board.median()
    raised = False
except ValueError as error:
    raised = str(error) == "No scores yet"
assert raised and empty_board.top_scores(3) == [] and empty_board.count_at_least(5) == 0

print("OK")
