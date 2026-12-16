"""
PYTHON SOLUTIONS: Merge Sort (all 50 practice problems)

JavaScript course, Phase 6, topic 5. The problems are in 06-searching-and-sorting/05-merge-sort/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (mergeTwoPiles -> merge_two_piles). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "left", "right", "calls", "merges", "day" stay as written), a thrown Error -> a raised ValueError,
`Math.floor(a / b)` -> `a // b`.

Merge sort in one sentence: cut the pile in two, sort each half by calling yourself, then MERGE the two sorted halves by keeping one finger on each pile and always taking
the smaller top item (the left one on a tie, which makes the sort STABLE). Python has `heapq.merge` and `sorted` (Timsort, itself a merge sort); the problems ask for the merge by hand.
"""


# ---- 01 Zip two sorted piles ---------------------------------------------------------------------------
# Approach: keep one finger on the top of each pile, take the smaller top number (the left one on a tie), and when one pile runs out copy the rest of the other. The result is a NEW list of length len(left) + len(right); the inputs are not changed. O(n + m).
def merge_two_piles(left, right):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if right[right_index] < left[left_index]:
            merged.append(right[right_index])
            right_index += 1
        else:
            merged.append(left[left_index])
            left_index += 1
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1
    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1
    return merged


assert merge_two_piles([2, 7, 9], [1, 8]) == [1, 2, 7, 8, 9] and merge_two_piles([], [4, 6]) == [4, 6] and merge_two_piles([5, 5], [5]) == [5, 5, 5] and merge_two_piles([], []) == [] and merge_two_piles([1, 2], [3, 4]) == [1, 2, 3, 4]
left_pile = [2, 7]
merge_two_piles(left_pile, [1])
assert left_pile == [2, 7]


# ---- 02 Cut the pile in two -----------------------------------------------------------------------
# Approach: the first half of merge sort is cutting a pile in two at len // 2: `left` holds the first len // 2 items and `right` all the others, so for an odd length the RIGHT half is bigger by one. A slice makes a new list, so both halves are new and the input is not changed.
def split_in_half(items):
    middle = len(items) // 2
    return {"left": items[:middle], "right": items[middle:]}


assert split_in_half([1, 2, 3, 4, 5]) == {"left": [1, 2], "right": [3, 4, 5]} and split_in_half([9, 8]) == {"left": [9], "right": [8]} and split_in_half([7]) == {"left": [], "right": [7]} and split_in_half([]) == {"left": [], "right": []}
halves = split_in_half([1, 2, 3])
assert halves["left"] is not halves["right"]


# ---- 03 Merge two name lists -----------------------------------------------------------------------
# Approach: the numeric merge also works for strings, because <= and < compare strings letter by letter (every name starts with one capital letter followed by lower case, so dictionary order is the plain comparison). A name in both lists appears twice.
def merge_name_lists(first_names, second_names):
    merged = []
    first_index = 0
    second_index = 0
    while first_index < len(first_names) and second_index < len(second_names):
        if first_names[first_index] <= second_names[second_index]:
            merged.append(first_names[first_index])
            first_index += 1
        else:
            merged.append(second_names[second_index])
            second_index += 1
    merged.extend(first_names[first_index:])
    merged.extend(second_names[second_index:])
    return merged


assert merge_name_lists(["Ada", "Cy", "Eve"], ["Ben", "Dan"]) == ["Ada", "Ben", "Cy", "Dan", "Eve"] and merge_name_lists(["Sam"], ["Sam"]) == ["Sam", "Sam"] and merge_name_lists([], ["Zed"]) == ["Zed"]


# ---- 04 One step of the zipper -------------------------------------------------------------------------
# Approach: a merge is a loop that repeats one small step; write the step alone. The fingers sit at left_index and right_index (an index equal to a pile's length means "that pile is used up"). Take the smaller of the two fronts (the left one on a tie), or the only pile that still has items; return the value taken and the new finger positions.
def zipper_step(left, right, left_index, right_index):
    left_used_up = left_index >= len(left)
    right_used_up = right_index >= len(right)
    if right_used_up or (not left_used_up and left[left_index] <= right[right_index]):
        return {"value": left[left_index], "leftIndex": left_index + 1, "rightIndex": right_index}
    return {"value": right[right_index], "leftIndex": left_index, "rightIndex": right_index + 1}


assert zipper_step([3, 6], [1, 8], 0, 0) == {"value": 1, "leftIndex": 0, "rightIndex": 1} and zipper_step([3, 6], [1, 8], 0, 1) == {"value": 3, "leftIndex": 1, "rightIndex": 1} and zipper_step([3], [8], 1, 0) == {"value": 8, "leftIndex": 1, "rightIndex": 1}
assert zipper_step([5], [5], 0, 0) == {"value": 5, "leftIndex": 1, "rightIndex": 0} and zipper_step([3], [8], 0, 1) == {"value": 3, "leftIndex": 1, "rightIndex": 1}


# ---- 05 Merge descending scores -------------------------------------------------------------------------
# Approach: the same merge as Problem 01 with one comparison turned around: the BIGGER front goes first, and on a tie the left one is taken first.
def merge_descending(left, right):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if right[right_index] > left[left_index]:
            merged.append(right[right_index])
            right_index += 1
        else:
            merged.append(left[left_index])
            left_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


assert merge_descending([90, 70, 70], [85, 70, 60]) == [90, 85, 70, 70, 70, 60] and merge_descending([], [3, 1]) == [3, 1] and merge_descending([5], [5]) == [5, 5]


# ---- 06 Top-down merge sort ----------------------------------------------------------------------------
# Approach: a pile of 0 or 1 items is already sorted (the base case). Otherwise cut at len // 2, sort each half by calling merge_sort on it, and merge the two sorted halves. Returns a NEW list. The recursion is only about log2(n) deep, so Python's recursion limit is never a problem. O(n log n).
def merge_sort(items):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    return merge_two_piles(merge_sort(items[:middle]), merge_sort(items[middle:]))


assert merge_sort([6, 3, 8, 1, 5, 2, 7, 4]) == [1, 2, 3, 4, 5, 6, 7, 8] and merge_sort([3, 1, 3, 2, 1]) == [1, 1, 2, 3, 3] and merge_sort([4]) == [4] and merge_sort([]) == [] and merge_sort([-2, 5, -9, 0]) == [-9, -2, 0, 5]
big = [(index * 7919) % 10007 for index in range(10000)]
assert merge_sort(big) == sorted(big)


# ---- 07 Merge sort with a compare function ---------------------------------------------------------------
# Approach: the sorting rule comes from the caller: compare(a, b) is negative when a must come first, 0 when tied and positive when b must come first. Every comparison in the merge goes through it, and an item from the LEFT half is taken first unless compare(left, right) > 0, so tied items keep their original order (the merge is stable). Returns a new list.
def merge_sort_with(items, compare):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort_with(items[:middle], compare)
    right = merge_sort_with(items[middle:], compare)
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if compare(left[left_index], right[right_index]) <= 0:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


assert merge_sort_with([3, 9, 1], lambda a, b: b - a) == [9, 3, 1] and merge_sort_with([15, 22, 31, 42, 11], lambda a, b: (a % 10) - (b % 10)) == [31, 11, 22, 42, 15] and merge_sort_with([], lambda a, b: a - b) == []


# ---- 08 Depth of the split tree ---------------------------------------------------------------------
# Approach: merge sort cuts n items into a left half of n // 2 and a right half of the rest, and keeps cutting until single items remain. The longest path always goes through the LARGER half (the right half, n - n // 2 items): depth(1) = 0, otherwise 1 + depth(n - n // 2). That equals ceil(log2 n); it takes about 30 cuts for a billion items.
def split_depth(pile_size):
    if pile_size <= 1:
        return 0
    return 1 + split_depth(pile_size - pile_size // 2)


assert split_depth(1) == 0 and split_depth(8) == 3 and split_depth(7) == 3 and split_depth(1000000) == 20 and split_depth(2) == 1 and split_depth(3) == 2 and split_depth(1000000000) == 30 and all(split_depth(n) == (n - 1).bit_length() for n in range(1, 300))


# ---- 09 Count merges and calls -----------------------------------------------------------------------
# Approach: count by running the same recursion without sorting anything: a call on n items makes two calls (on n // 2 and n - n // 2 items) and one merge, unless n is 0 or 1, which is a base case with no merge. The first call counts as a call. Sorting n items makes n - 1 merges (for n >= 1) and 2n - 1 calls.
def count_sort_calls(n):
    if n <= 1:
        return {"calls": 1, "merges": 0}
    left = count_sort_calls(n // 2)
    right = count_sort_calls(n - n // 2)
    return {"calls": 1 + left["calls"] + right["calls"], "merges": 1 + left["merges"] + right["merges"]}


assert count_sort_calls(1) == {"calls": 1, "merges": 0} and count_sort_calls(2) == {"calls": 3, "merges": 1} and count_sort_calls(8) == {"calls": 15, "merges": 7} and count_sort_calls(5) == {"calls": 9, "merges": 4} and count_sort_calls(0) == {"calls": 1, "merges": 0}
assert all(count_sort_calls(n) == {"calls": 2 * n - 1, "merges": n - 1} for n in range(1, 200)) and count_sort_calls(100000)["merges"] == 99999


# ---- 10 Refuse unsorted input ---------------------------------------------------------------------
# Approach: merge only gives a sorted result when both inputs are sorted, and a careful function checks that and says so. Check `left` first (a pair of neighbours with left > right means it is not sorted) and raise an error if not, then check `right`; when both are fine merge them. (The JavaScript version throws an Error; Python raises a ValueError.)
def is_sorted_ascending(items):
    for index in range(len(items) - 1):
        if items[index] > items[index + 1]:
            return False
    return True


def merge_checked(left, right):
    if not is_sorted_ascending(left):
        raise ValueError("left is not sorted")
    if not is_sorted_ascending(right):
        raise ValueError("right is not sorted")
    return merge_two_piles(left, right)


def raised_message(function, *arguments):
    try:
        function(*arguments)
    except ValueError as error:
        return str(error)
    return None


assert merge_checked([1, 3], [2, 4]) == [1, 2, 3, 4] and raised_message(merge_checked, [3, 1], [2]) == "left is not sorted" and raised_message(merge_checked, [1], [5, 2]) == "right is not sorted" and merge_checked([2, 2], []) == [2, 2] and raised_message(merge_checked, [3, 1], [5, 2]) == "left is not sorted"


# ---- 11 Fix the lost leftovers ------------------------------------------------------------------------
# Approach: the student's merge stopped as soon as ONE pile ran out and returned, so the other pile's remaining items were never copied (for [1, 2] and [3, 4, 5] the result was just [1, 2]). Between the main loop and the return, copy whatever is left of BOTH piles: only one of them has items, and they are already in order.
def merge_with_leftovers(left, right):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1
    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1
    return merged


assert merge_with_leftovers([1, 2], [3, 4, 5]) == [1, 2, 3, 4, 5] and merge_with_leftovers([5], [1, 2]) == [1, 2, 5] and merge_with_leftovers([], []) == [] and len(merge_with_leftovers([1, 9, 10], [2])) == 4


# ---- 12 Where did each item come from ----------------------------------------------------------------
# Approach: run the merge but record 'L' or 'R' instead of the number: which pile won each step. When two fronts are equal the left one wins. The leftovers of the pile that is not used up come last, each recorded with its own letter. For [1, 4] and [2, 3] the winners are L (1), R (2), R (3), L (4).
def merge_sources(left, right):
    sources = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            sources.append("L")
            left_index += 1
        else:
            sources.append("R")
            right_index += 1
    while left_index < len(left):
        sources.append("L")
        left_index += 1
    while right_index < len(right):
        sources.append("R")
        right_index += 1
    return sources


assert merge_sources([1, 4], [2, 3]) == ["L", "R", "R", "L"] and merge_sources([2], [2]) == ["L", "R"] and merge_sources([], [9, 9]) == ["R", "R"] and merge_sources([1, 2], []) == ["L", "L"]


# ---- 13 Fix the lost middle --------------------------------------------------------------------------
# Approach: the merge is correct; the DIVIDE step lost an item. The left half is items[:middle] and the right half must be items[middle:], so every item belongs to exactly one half. The broken line used items[middle + 1:], which skips the item at `middle` (and with two items it also made one half empty). Only that slice needs repair.
def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def merge_sort_fixed(items):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort_fixed(items[:middle])
    right = merge_sort_fixed(items[middle:])
    return merge(left, right)


assert merge_sort_fixed([4, 1, 3, 2]) == [1, 2, 3, 4] and merge_sort_fixed([5, 3, 1]) == [1, 3, 5] and merge_sort_fixed([9]) == [9] and merge_sort_fixed([]) == [] and merge_sort_fixed([2, 1]) == [1, 2]


# ---- 14 List the subarrays --------------------------------------------------------------------------
# Approach: list every pile the divide step looks at, in the order the calls happen (a "pre-order" walk of the split tree): this pile first, then everything from its left half (recursively, in the same order), then everything from its right half. Each pile is a new list; the cut is at len // 2, and a pile of one item is not cut further.
def split_pieces(items):
    pieces = [list(items)]
    if len(items) > 1:
        middle = len(items) // 2
        pieces.extend(split_pieces(items[:middle]))
        pieces.extend(split_pieces(items[middle:]))
    return pieces


assert split_pieces([5, 2, 4, 1]) == [[5, 2, 4, 1], [5, 2], [5], [2], [4, 1], [4], [1]] and split_pieces([3, 1, 2]) == [[3, 1, 2], [3], [1, 2], [1], [2]] and split_pieces([7]) == [[7]] and split_pieces([]) == [[]]


# ---- 15 Three piles, two merges -----------------------------------------------------------------------
# Approach: merge `first` with `second`, then merge that result with `third`: two ordinary two-pile merges, here by the "day" field (the left pile wins a tie). Because the merged result of the first two stays on the LEFT of the second merge, orders with the same day come out in warehouse order: first, then second, then third.
def merge_by_day(left, right):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index]["day"] <= right[right_index]["day"]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def merge_three_piles(first, second, third):
    return merge_by_day(merge_by_day(first, second), third)


first_pile = [{"day": 1, "from": "A"}, {"day": 3, "from": "A"}]
second_pile = [{"day": 3, "from": "B"}]
third_pile = [{"day": 2, "from": "C"}, {"day": 3, "from": "C"}]
assert [(order["day"], order["from"]) for order in merge_three_piles(first_pile, second_pile, third_pile)] == [(1, "A"), (2, "C"), (3, "A"), (3, "B"), (3, "C")] and merge_three_piles([], [], []) == [] and merge_three_piles(first_pile, [], [])[0] is first_pile[0]


# ---- 16 Merge with a limit --------------------------------------------------------------------------
# Approach: a page shows only the first k entries of two combined sorted lists, so do not build the whole merge. Run the merge loop but stop as soon as k numbers have been taken (or both piles are used up): the result has min(k, len(left) + len(right)) items.
def merge_first_k(left, right, k):
    taken = []
    left_index = 0
    right_index = 0
    while len(taken) < k and (left_index < len(left) or right_index < len(right)):
        if right_index >= len(right) or (left_index < len(left) and left[left_index] <= right[right_index]):
            taken.append(left[left_index])
            left_index += 1
        else:
            taken.append(right[right_index])
            right_index += 1
    return taken


assert merge_first_k([1, 4, 9], [2, 3, 10, 11], 4) == [1, 2, 3, 4] and merge_first_k([1, 4, 9], [2, 3, 10, 11], 0) == [] and merge_first_k([1], [2], 5) == [1, 2] and merge_first_k([], [], 3) == [] and merge_first_k([5, 6], [], 1) == [5]


# ---- 17 Final positions in a merge -------------------------------------------------------------------
# Approach: for left[i] the final position is i (the left items before it) plus the number of RIGHT items that go before it: those strictly smaller than left[i] (on a tie the left item goes first). Both lists are sorted, so one finger over `right` only ever moves forward: for each left item advance it past the right items that are smaller. O(n + m), and the merged list is never built.
def positions_of_left_items(left, right):
    positions = []
    right_index = 0
    for left_index in range(len(left)):
        while right_index < len(right) and right[right_index] < left[left_index]:
            right_index += 1
        positions.append(left_index + right_index)
    return positions


assert positions_of_left_items([1, 4, 4], [2, 4, 5]) == [0, 2, 3] and positions_of_left_items([5], [1, 2]) == [2] and positions_of_left_items([], [1]) == []
left_demo = [1, 4, 4, 7]
right_demo = [2, 4, 5, 7, 9]
merged_demo = merge_two_piles(left_demo, right_demo)
assert positions_of_left_items(left_demo, right_demo) == [0, 2, 3, 6] and [merged_demo[p] for p in positions_of_left_items(left_demo, right_demo)] == left_demo


# ---- 18 Merges in the order they happen ----------------------------------------------------------------
# Approach: in top-down merge sort the merges do not all happen at once: the whole LEFT half is sorted (its merges included) before the right half is even started, and a merge runs only after both its halves are sorted. Run merge sort and record each merge as {left, right} (the two sorted halves, copies) at the moment it happens; one item or none gives [].
def merge_order(items):
    merges = []

    def sort(pile):
        if len(pile) <= 1:
            return list(pile)
        middle = len(pile) // 2
        left = sort(pile[:middle])
        right = sort(pile[middle:])
        merges.append({"left": list(left), "right": list(right)})
        return merge_two_piles(left, right)

    sort(items)
    return merges


assert merge_order([4, 1, 3, 2]) == [{"left": [4], "right": [1]}, {"left": [3], "right": [2]}, {"left": [1, 4], "right": [2, 3]}] and merge_order([5, 9, 1]) == [{"left": [9], "right": [1]}, {"left": [5], "right": [1, 9]}] and merge_order([7]) == [] and merge_order([]) == []


# ---- 19 Largest by halving ---------------------------------------------------------------------------
# Approach: divide and conquer is not only for sorting. Cut the list in two halves at len // 2, find the largest of each half by calling the function itself, and return the bigger of the two answers: recursion and no loop. An empty list has no largest number (None); one item is its own answer.
def largest_by_halving(numbers):
    if len(numbers) == 0:
        return None
    if len(numbers) == 1:
        return numbers[0]
    middle = len(numbers) // 2
    left = largest_by_halving(numbers[:middle])
    right = largest_by_halving(numbers[middle:])
    return left if left >= right else right


assert largest_by_halving([3, 9, 2, 7]) == 9 and largest_by_halving([5]) == 5 and largest_by_halving([]) is None and largest_by_halving([-4, -9]) == -4 and largest_by_halving(list(range(10000))) == 9999


# ---- 20 Count the merge rounds --------------------------------------------------------------------------
# Approach: in each round the lists are paired up neighbour by neighbour and each pair is merged; an odd list out waits for the next round, so the number of lists goes from c to ceil(c / 2) = (c + 1) // 2. Count the rounds until one list remains (0 rounds for 0 or 1 lists): about log2(c).
def merge_rounds_needed(list_count):
    rounds = 0
    while list_count > 1:
        list_count = (list_count + 1) // 2
        rounds += 1
    return rounds


assert merge_rounds_needed(1) == 0 and merge_rounds_needed(5) == 3 and merge_rounds_needed(8) == 3 and merge_rounds_needed(9) == 4 and merge_rounds_needed(0) == 0 and merge_rounds_needed(2) == 1 and merge_rounds_needed(1000000000) == 30


# ---- 21 Bottom-up merge sort ----------------------------------------------------------------------------
# Approach: no recursion. Start with every item as its own sorted pile of width 1. In each round merge neighbouring piles (the first two, the next two...) into piles of twice the width, and keep doubling the width until one pile covers the whole array. A last pile with no partner is simply carried over. Work on a copy.
def merge_sort_bottom_up(items):
    work = list(items)
    width = 1
    while width < len(work):
        merged_round = []
        for start in range(0, len(work), 2 * width):
            left = work[start:start + width]
            right = work[start + width:start + 2 * width]
            merged_round.extend(merge_two_piles(left, right))
        work = merged_round
        width *= 2
    return work


assert merge_sort_bottom_up([4, 3, 2, 1, 0]) == [0, 1, 2, 3, 4] and merge_sort_bottom_up([4, 4, 1]) == [1, 4, 4] and merge_sort_bottom_up([3]) == [3] and merge_sort_bottom_up([]) == [] and merge_sort_bottom_up(big) == sorted(big)


# ---- 22 Snapshot after each pass ---------------------------------------------------------------------
# Approach: watch the array after every round of bottom-up merge sort: after width 1 every pair is sorted, after width 2 every group of four, and so on. Return a copy of the whole working array after each width has been processed; an array of length 0 or 1 needs no round, so [].
def bottom_up_snapshots(items):
    work = list(items)
    snapshots = []
    width = 1
    while width < len(work):
        merged_round = []
        for start in range(0, len(work), 2 * width):
            merged_round.extend(merge_two_piles(work[start:start + width], work[start + width:start + 2 * width]))
        work = merged_round
        snapshots.append(list(work))
        width *= 2
    return snapshots


assert bottom_up_snapshots([5, 2, 9, 1, 7]) == [[2, 5, 1, 9, 7], [1, 2, 5, 9, 7], [1, 2, 5, 7, 9]] and bottom_up_snapshots([2, 1]) == [[1, 2]] and bottom_up_snapshots([4]) == [] and bottom_up_snapshots([]) == []


# ---- 23 Sorted union without duplicates ------------------------------------------------------------------
# Approach: a single merge pass: take the smaller front as usual, but skip a number that equals the one just written (both lists may repeat a number, also across the two lists). Because the output is sorted, a duplicate can only be equal to the LAST item written; no sorting afterwards and no set.
def sorted_union(first, second):
    union = []
    first_index = 0
    second_index = 0
    while first_index < len(first) or second_index < len(second):
        if second_index >= len(second) or (first_index < len(first) and first[first_index] <= second[second_index]):
            value = first[first_index]
            first_index += 1
        else:
            value = second[second_index]
            second_index += 1
        if len(union) == 0 or union[-1] != value:
            union.append(value)
    return union


assert sorted_union([1, 1, 3, 5], [1, 2, 3, 3, 6]) == [1, 2, 3, 5, 6] and sorted_union([4, 4], []) == [4] and sorted_union([], []) == [] and sorted_union([], [2, 2, 3]) == [2, 3]


# ---- 24 Median of two sorted piles -----------------------------------------------------------------------
# Approach: walk the merge only as far as the middle position instead of building the whole list: take total // 2 + 1 merge steps and remember the last two values taken (the value at position total // 2 is the upper middle, the one before it the lower middle). Odd total: the upper middle is the median; even total: the average of the two middle values.
def median_of_two_sorted(first, second):
    total = len(first) + len(second)
    steps = total // 2 + 1
    first_index = 0
    second_index = 0
    previous = None
    current = None
    for _ in range(steps):
        previous = current
        if second_index >= len(second) or (first_index < len(first) and first[first_index] <= second[second_index]):
            current = first[first_index]
            first_index += 1
        else:
            current = second[second_index]
            second_index += 1
    if total % 2 == 1:
        return current
    return (previous + current) / 2


assert median_of_two_sorted([1, 3], [2]) == 2 and median_of_two_sorted([1, 2], [3, 4]) == 2.5 and median_of_two_sorted([], [5]) == 5 and median_of_two_sorted([7, 9], []) == 8 and median_of_two_sorted([1, 1, 1], [1]) == 1


# ---- 25 Cross inversions in one merge ----------------------------------------------------------------------
# Approach: count the pairs (a, b) with a from `left`, b from `right` and a > b, both lists sorted, in ONE pass without checking every pair. Walk the merge: when the front of `right` wins (it is STRICTLY smaller than the front of `left`), it is smaller than ALL the left numbers still waiting, so add that many (len(left) - left_index) to the count. On a tie the left number is
# taken first, so equal numbers are not counted.
def count_cross_inversions(left, right):
    count = 0
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if right[right_index] < left[left_index]:
            count += len(left) - left_index
            right_index += 1
        else:
            left_index += 1
    return count


assert count_cross_inversions([2, 5, 9], [1, 6, 7]) == 5 and count_cross_inversions([1, 2], [3, 4]) == 0 and count_cross_inversions([5, 6], [1, 2]) == 4 and count_cross_inversions([2], [2]) == 0 and count_cross_inversions([], [1]) == 0
assert count_cross_inversions([2, 5, 9, 9], [1, 6, 7, 9]) == sum(1 for a in [2, 5, 9, 9] for b in [1, 6, 7, 9] if a > b)

# ---- 26 Contacts by last name -----------------------------------------------------------------------------
# Approach: a STABLE merge sort that compares the `last` field: the left item is taken on a tie, so contacts with the same last name keep their input order. It returns a NEW list holding the SAME dict objects (nothing is copied). Capitalised last names compare in dictionary order with <=.
def merge_sort_by_key(items, get_key):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort_by_key(items[:middle], get_key)
    right = merge_sort_by_key(items[middle:], get_key)
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if get_key(left[left_index]) <= get_key(right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def sort_contacts_by_last_name(contacts):
    return merge_sort_by_key(contacts, lambda contact: contact["last"])


zoe = {"first": "Zoe", "last": "Lee"}
al = {"first": "Al", "last": "Cho"}
bo = {"first": "Bo", "last": "Lee"}
by_last = sort_contacts_by_last_name([zoe, al, bo])
assert by_last == [al, zoe, bo] and by_last[1] is zoe and by_last[2] is bo and sort_contacts_by_last_name([]) == []


# ---- 27 Tally the comparisons -------------------------------------------------------------------------
# Approach: top-down merge sort with a counter: one comparison is one test `left[i] <= right[j]` inside a merge loop (copying leftovers does not count). Cut at len // 2. Returns the sorted list and the count.
def tally_comparisons(items):
    comparisons = 0

    def sort(pile):
        nonlocal comparisons
        if len(pile) <= 1:
            return list(pile)
        middle = len(pile) // 2
        left = sort(pile[:middle])
        right = sort(pile[middle:])
        merged = []
        left_index = 0
        right_index = 0
        while left_index < len(left) and right_index < len(right):
            comparisons += 1
            if left[left_index] <= right[right_index]:
                merged.append(left[left_index])
                left_index += 1
            else:
                merged.append(right[right_index])
                right_index += 1
        merged.extend(left[left_index:])
        merged.extend(right[right_index:])
        return merged

    sorted_items = sort(items)
    return {"sorted": sorted_items, "comparisons": comparisons}


assert tally_comparisons([6, 3, 8, 1, 5, 2, 7, 4]) == {"sorted": [1, 2, 3, 4, 5, 6, 7, 8], "comparisons": 17} and tally_comparisons([1, 2, 3, 4, 5, 6, 7, 8]) == {"sorted": [1, 2, 3, 4, 5, 6, 7, 8], "comparisons": 12} and tally_comparisons([2, 1]) == {"sorted": [1, 2], "comparisons": 1} and tally_comparisons([9]) == {"sorted": [9], "comparisons": 0} and tally_comparisons([]) == {"sorted": [], "comparisons": 0}


# ---- 28 Sizes at each level -------------------------------------------------------------------------------
# Approach: describe the recursion tree level by level. Level 0 is [n]. To build the next level cut every pile of size 2 or more into size // 2 and size - size // 2 (left size first); piles of size 1 are not cut and do not appear in the next level. Stop when no pile can be cut.
def sizes_at_each_level(n):
    levels = [[n]]
    while True:
        next_level = []
        for size in levels[-1]:
            if size >= 2:
                next_level.append(size // 2)
                next_level.append(size - size // 2)
        if len(next_level) == 0:
            return levels
        levels.append(next_level)


assert sizes_at_each_level(7) == [[7], [3, 4], [1, 2, 2, 2], [1, 1, 1, 1, 1, 1]] and sizes_at_each_level(8) == [[8], [4, 4], [2, 2, 2, 2], [1, 1, 1, 1, 1, 1, 1, 1]] and sizes_at_each_level(1) == [[1]] and len(sizes_at_each_level(1000000 // 10)) == split_depth(100000) + 1


# ---- 29 Bottom-up against top-down ------------------------------------------------------------------------
# Approach: both versions give the same sorted result but may make different merges when the length is not a power of two (top-down cuts at len // 2, bottom-up merges neighbouring piles of width 1, 2, 4... and carries an unpaired last pile along). Give each its own comparison counter that counts only the tests inside merge loops, then report both.
def merge_counted(left, right):
    merged = []
    comparisons = 0
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        comparisons += 1
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged, comparisons


def top_down_counted(items):
    if len(items) <= 1:
        return list(items), 0
    middle = len(items) // 2
    left, left_count = top_down_counted(items[:middle])
    right, right_count = top_down_counted(items[middle:])
    merged, count = merge_counted(left, right)
    return merged, left_count + right_count + count


def bottom_up_counted(items):
    work = list(items)
    comparisons = 0
    width = 1
    while width < len(work):
        next_round = []
        for start in range(0, len(work), 2 * width):
            merged, count = merge_counted(work[start:start + width], work[start + width:start + 2 * width])
            next_round.extend(merged)
            comparisons += count
        work = next_round
        width *= 2
    return work, comparisons


def compare_sort_versions(items):
    top_down_sorted, top_down_comparisons = top_down_counted(items)
    bottom_up_sorted, bottom_up_comparisons = bottom_up_counted(items)
    return {"sameResult": top_down_sorted == bottom_up_sorted, "topDownComparisons": top_down_comparisons, "bottomUpComparisons": bottom_up_comparisons}


assert compare_sort_versions([5, 4, 3, 2, 1]) == {"sameResult": True, "topDownComparisons": 7, "bottomUpComparisons": 5} and compare_sort_versions([1, 2, 3, 4, 5]) == {"sameResult": True, "topDownComparisons": 5, "bottomUpComparisons": 8} and compare_sort_versions([8, 7, 6, 5, 4, 3, 2, 1]) == {"sameResult": True, "topDownComparisons": 12, "bottomUpComparisons": 12} and compare_sort_versions([]) == {"sameResult": True, "topDownComparisons": 0, "bottomUpComparisons": 0}


# ---- 30 Two-pass stable sort ----------------------------------------------------------------------------
# Approach: order by city and, inside a city, by age, comparing only ONE field per pass. Because the merge sort is stable, sort first by the less important key (age), then sort that result by the more important key (city): the second pass leaves people of the same city in the age order the first pass produced.
def sort_by_city_then_age(people):
    by_age = merge_sort_by_key(people, lambda person: person["age"])
    return merge_sort_by_key(by_age, lambda person: person["city"])


crowd = [{"name": "Ann", "city": "Oslo", "age": 30}, {"name": "Bob", "city": "Rome", "age": 25}, {"name": "Cy", "city": "Oslo", "age": 22}, {"name": "Di", "city": "Rome", "age": 25}]
assert [person["name"] for person in sort_by_city_then_age(crowd)] == ["Cy", "Ann", "Bob", "Di"] and [person["name"] for person in crowd] == ["Ann", "Bob", "Cy", "Di"] and sort_by_city_then_age([]) == []


# ---- 31 Inversions while merging ---------------------------------------------------------------------------
# Approach: an inversion is a pair of positions i < j with items[i] > items[j]. Testing every pair is about n * n / 2 steps, too slow for 100000 numbers. Merge sort counts them for free: every pair is split between two halves at exactly one level of the recursion, and when a RIGHT item is taken before the front of the left pile (it is strictly smaller),
# it is smaller than ALL len(left) - left_index items still waiting on the left, so add that number. Ties go left first, so equal items add nothing. O(n log n).
def inversions_by_merging(items):
    def sort(pile):
        if len(pile) <= 1:
            return list(pile), 0
        middle = len(pile) // 2
        left, left_count = sort(pile[:middle])
        right, right_count = sort(pile[middle:])
        merged = []
        count = left_count + right_count
        left_index = 0
        right_index = 0
        while left_index < len(left) and right_index < len(right):
            if left[left_index] <= right[right_index]:
                merged.append(left[left_index])
                left_index += 1
            else:
                count += len(left) - left_index
                merged.append(right[right_index])
                right_index += 1
        merged.extend(left[left_index:])
        merged.extend(right[right_index:])
        return merged, count

    return sort(items)[1]


assert inversions_by_merging([2, 4, 1, 3, 5]) == 3 and inversions_by_merging([5, 4, 3, 2, 1]) == 10 and inversions_by_merging([2, 2]) == 0 and inversions_by_merging([]) == 0 and inversions_by_merging([7]) == 0
mixed_values = [(index * 7919 + 13) % 101 for index in range(300)]
assert inversions_by_merging(mixed_values) == sum(1 for i in range(300) for j in range(i + 1, 300) if mixed_values[i] > mixed_values[j])
assert inversions_by_merging(list(range(100000, 0, -1))) == 100000 * 99999 // 2


# ---- 32 Merge with sentinels ---------------------------------------------------------------------------
# Approach: a SENTINEL is a guard value after the last real item, so a pile that is used up can never win a comparison. Copy each pile and put infinity after its last item, then run ONE loop of len(left) + len(right) steps: take left when the left front <= the right front, else right. The two extra leftover loops disappear.
# (The guard is never reached: the loop stops after the last real item has been written. Both piles must hold finite numbers.)
def merge_with_guards(left, right):
    guarded_left = left + [float("inf")]
    guarded_right = right + [float("inf")]
    merged = []
    left_index = 0
    right_index = 0
    for _ in range(len(left) + len(right)):
        if guarded_left[left_index] <= guarded_right[right_index]:
            merged.append(guarded_left[left_index])
            left_index += 1
        else:
            merged.append(guarded_right[right_index])
            right_index += 1
    return merged


assert merge_with_guards([1, 4, 9], [2, 3, 10]) == [1, 2, 3, 4, 9, 10] and merge_with_guards([], [5]) == [5] and merge_with_guards([], []) == [] and merge_with_guards([2, 2], [2]) == [2, 2, 2]
guard_input = [1, 4]
merge_with_guards(guard_input, [2])
assert guard_input == [1, 4]


# ---- 33 Skip the merge when ordered -------------------------------------------------------------------
# Approach: if the largest item of the left pile is not bigger than the smallest of the right pile, the two piles are already in order: join them without merging. Test `left[-1] <= right[0]` before every merge; every test of two items counts, so the boundary check (one per merge call) and each comparison inside a merge loop. On sorted input only the n - 1 boundary checks remain.
def merge_sort_skipping(items):
    comparisons = 0

    def sort(pile):
        nonlocal comparisons
        if len(pile) <= 1:
            return list(pile)
        middle = len(pile) // 2
        left = sort(pile[:middle])
        right = sort(pile[middle:])
        comparisons += 1
        if left[-1] <= right[0]:
            return left + right
        merged = []
        left_index = 0
        right_index = 0
        while left_index < len(left) and right_index < len(right):
            comparisons += 1
            if left[left_index] <= right[right_index]:
                merged.append(left[left_index])
                left_index += 1
            else:
                merged.append(right[right_index])
                right_index += 1
        merged.extend(left[left_index:])
        merged.extend(right[right_index:])
        return merged

    sorted_items = sort(items)
    return {"sorted": sorted_items, "comparisons": comparisons}


assert merge_sort_skipping([1, 2, 3, 4, 5, 6, 7, 8]) == {"sorted": [1, 2, 3, 4, 5, 6, 7, 8], "comparisons": 7} and merge_sort_skipping([6, 3, 8, 1, 5, 2, 7, 4]) == {"sorted": [1, 2, 3, 4, 5, 6, 7, 8], "comparisons": 24} and merge_sort_skipping([9]) == {"sorted": [9], "comparisons": 0} and merge_sort_skipping([]) == {"sorted": [], "comparisons": 0}


# ---- 34 Merge sort that drops duplicates --------------------------------------------------------------
# Approach: the merge drops duplicates: because both halves have already had their duplicates removed, an equal pair can only be one item from each pile. When the two fronts are equal write that value ONCE and move both fingers; otherwise take the smaller front as usual. A pile of 0 or 1 items has no repeats.
def sorted_distinct(items):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = sorted_distinct(items[:middle])
    right = sorted_distinct(items[middle:])
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] == right[right_index]:
            merged.append(left[left_index])
            left_index += 1
            right_index += 1
        elif left[left_index] < right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


assert sorted_distinct([4, 1, 4, 2, 1]) == [1, 2, 4] and sorted_distinct([7, 7, 7]) == [7] and sorted_distinct([]) == [] and sorted_distinct([3, 2, 1, 3, 2, 1, 0]) == [0, 1, 2, 3]


# ---- 35 Pairwise rounds of merging ---------------------------------------------------------------------
# Approach: a search engine receives k sorted result lists. Use rounds: pair the lists neighbour by neighbour (first with second, third with fourth...), merge every pair with the two-pile merge and let an unpaired last list wait; repeat until one list is left. Zero lists give []. Copy the lists first so that the input is never changed and
# the answer is a NEW list even when there is only one list. About log2(k) rounds, each touching every number once.
def merge_many_lists(lists):
    current = [list(one_list) for one_list in lists]
    if len(current) == 0:
        return []
    while len(current) > 1:
        next_round = []
        for index in range(0, len(current) - 1, 2):
            next_round.append(merge_two_piles(current[index], current[index + 1]))
        if len(current) % 2 == 1:
            next_round.append(current[-1])
        current = next_round
    return current[0]


assert merge_many_lists([[1, 4], [2, 5], [3]]) == [1, 2, 3, 4, 5] and merge_many_lists([[7]]) == [7] and merge_many_lists([[], []]) == [] and merge_many_lists([]) == []
only_list = [7]
assert merge_many_lists([only_list]) is not only_list and merge_many_lists([[1, 9], [2], [3, 4], [0], [5]]) == [0, 1, 2, 3, 4, 5, 9]


# ---- 36 Compute each key once -----------------------------------------------------------------------------
# Approach: if get_key is slow (it parses text or looks up a price), a merge that calls it inside every comparison calls it about twice per comparison. Call it EXACTLY once per item: build a list of {item, key} pairs, merge sort the pairs by key (the left pair wins ties, so ties keep the input order), then return the items in the new order. The input is not changed.
# (This is what the key= argument of sorted() does for you.)
def sort_by_key_once(items, get_key):
    pairs = [{"item": item, "key": get_key(item)} for item in items]
    sorted_pairs = merge_sort_by_key(pairs, lambda pair: pair["key"])
    return [pair["item"] for pair in sorted_pairs]


key_calls = []


def counted_length(word):
    key_calls.append(word)
    return len(word)


assert sort_by_key_once(["pear", "fig", "apple", "kiwi"], counted_length) == ["fig", "pear", "kiwi", "apple"] and len(key_calls) == 4
key_calls.clear()
assert sort_by_key_once([], counted_length) == [] and len(key_calls) == 0


# ---- 37 Combine matching accounts ----------------------------------------------------------------------
# Approach: a three-case merge by id on two ledgers sorted by id (each id at most once per ledger): the smaller id is copied; an id that appears in both becomes ONE record whose balance is combine(first_balance, second_balance), the caller decides the rule (add, keep the larger...). Return NEW record dicts and never touch the inputs.
def combine_accounts(first, second, combine):
    ledger = []
    first_index = 0
    second_index = 0
    while first_index < len(first) and second_index < len(second):
        a = first[first_index]
        b = second[second_index]
        if a["id"] < b["id"]:
            ledger.append({"id": a["id"], "balance": a["balance"]})
            first_index += 1
        elif b["id"] < a["id"]:
            ledger.append({"id": b["id"], "balance": b["balance"]})
            second_index += 1
        else:
            ledger.append({"id": a["id"], "balance": combine(a["balance"], b["balance"])})
            first_index += 1
            second_index += 1
    for record in first[first_index:]:
        ledger.append({"id": record["id"], "balance": record["balance"]})
    for record in second[second_index:]:
        ledger.append({"id": record["id"], "balance": record["balance"]})
    return ledger


ledger_first = [{"id": 1, "balance": 50}, {"id": 4, "balance": 10}]
ledger_second = [{"id": 1, "balance": 25}, {"id": 3, "balance": 5}, {"id": 4, "balance": -10}]
assert combine_accounts(ledger_first, ledger_second, lambda a, b: a + b) == [{"id": 1, "balance": 75}, {"id": 3, "balance": 5}, {"id": 4, "balance": 0}] and combine_accounts(ledger_first, ledger_second, lambda a, b: b) == [{"id": 1, "balance": 25}, {"id": 3, "balance": 5}, {"id": 4, "balance": -10}] and combine_accounts([], [], lambda a, b: a) == []
assert ledger_first == [{"id": 1, "balance": 50}, {"id": 4, "balance": 10}] and combine_accounts(ledger_first, [], lambda a, b: a)[0] is not ledger_first[0]


# ---- 38 Descending without flipping the ties ----------------------------------------------------------
# Approach: sorting ascending with a stable sort and then REVERSING flips every group of ties. Instead make the merge itself descending: take the left record when left.score >= right.score (the left one on a tie), so equal scores keep the order in which the records were entered.
def sort_descending_stable(records):
    if len(records) <= 1:
        return list(records)
    middle = len(records) // 2
    left = sort_descending_stable(records[:middle])
    right = sort_descending_stable(records[middle:])
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index]["score"] >= right[right_index]["score"]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


board = [{"name": "Ann", "score": 90}, {"name": "Bo", "score": 85}, {"name": "Cy", "score": 90}, {"name": "Di", "score": 85}]
assert [record["name"] for record in sort_descending_stable(board)] == ["Ann", "Cy", "Bo", "Di"] and sort_descending_stable([]) == [] and [record["name"] for record in board] == ["Ann", "Bo", "Cy", "Di"]


# ---- 39 Cheapest order to merge piles --------------------------------------------------------------------
# Approach: merging piles of sizes a and b moves a + b items (the cost), any two piles may be merged, and the result can be merged again. Items in early merges get moved again and again, so keep the early merges small: ALWAYS MERGE THE TWO SMALLEST piles (the same greedy idea as a Huffman tree). A min-heap (heapq) hands out the two smallest piles quickly;
# zero or one pile costs 0.
import heapq


def cheapest_merge_cost(sizes):
    piles = list(sizes)
    heapq.heapify(piles)
    total = 0
    while len(piles) > 1:
        smallest = heapq.heappop(piles)
        second = heapq.heappop(piles)
        total += smallest + second
        heapq.heappush(piles, smallest + second)
    return total


assert cheapest_merge_cost([10, 1, 1, 1]) == 18 and cheapest_merge_cost([4, 3, 2]) == 14 and cheapest_merge_cost([7]) == 0 and cheapest_merge_cost([]) == 0 and cheapest_merge_cost([5, 5]) == 10
cost_input = [3, 1, 2]
cheapest_merge_cost(cost_input)
assert cost_input == [3, 1, 2]


# ---- 40 Comparisons saved at size n ----------------------------------------------------------------------
# Approach: merging two non-empty piles of t items in total needs at most t - 1 comparisons, so the worst case of merge sort is worst(n) = 0 for n <= 1 and otherwise worst(n // 2) + worst(n - n // 2) + (n - 1). A bubble or selection sort without early exit always makes n * (n - 1) / 2 comparisons. `saved` is the difference.
def merge_sort_worst(n):
    if n <= 1:
        return 0
    return merge_sort_worst(n // 2) + merge_sort_worst(n - n // 2) + (n - 1)


def comparisons_saved(n):
    merge_sort_worst_count = merge_sort_worst(n)
    quadratic_worst = n * (n - 1) // 2
    return {"mergeSortWorst": merge_sort_worst_count, "quadraticWorst": quadratic_worst, "saved": quadratic_worst - merge_sort_worst_count}


assert comparisons_saved(8) == {"mergeSortWorst": 17, "quadraticWorst": 28, "saved": 11} and comparisons_saved(5) == {"mergeSortWorst": 8, "quadraticWorst": 10, "saved": 2} and comparisons_saved(1) == {"mergeSortWorst": 0, "quadraticWorst": 0, "saved": 0} and comparisons_saved(4)["mergeSortWorst"] == 5 and comparisons_saved(100000)["saved"] > 4900000000


# ---- 41 Larger items on the left -------------------------------------------------------------------------
# Approach: for every person count how many people IN FRONT are strictly taller; checking every earlier person costs about n * n / 2 steps. Instead merge sort the POSITIONS: order the list of positions 0, 1, 2... by the values they point to. When a right position is taken before the left front (strictly smaller value), every left position still waiting is taller AND stood
# earlier, so add that number to the count kept for the right position.
def count_larger_on_left(items):
    counts = [0] * len(items)

    def sort(positions):
        if len(positions) <= 1:
            return list(positions)
        middle = len(positions) // 2
        left = sort(positions[:middle])
        right = sort(positions[middle:])
        merged = []
        left_index = 0
        right_index = 0
        while left_index < len(left) and right_index < len(right):
            if items[left[left_index]] <= items[right[right_index]]:
                merged.append(left[left_index])
                left_index += 1
            else:
                counts[right[right_index]] += len(left) - left_index
                merged.append(right[right_index])
                right_index += 1
        merged.extend(left[left_index:])
        merged.extend(right[right_index:])
        return merged

    sort(list(range(len(items))))
    return counts


assert count_larger_on_left([5, 2, 6, 1]) == [0, 1, 0, 3] and count_larger_on_left([3, 3]) == [0, 0] and count_larger_on_left([]) == []
heights = [(index * 37 + 11) % 23 for index in range(120)]
assert count_larger_on_left(heights) == [sum(1 for j in range(i) if heights[j] > heights[i]) for i in range(120)]


# ---- 42 Count the doubled pairs ---------------------------------------------------------------------------
# Approach: count pairs i < j with items[i] > 2 * items[j] by merge sort. After both halves are sorted, count the pairs between them in a SEPARATE pass BEFORE the merge, because the condition (> 2 *) is not the sorting condition (<=) and cannot be counted during the merge. For each right item in ascending order move a left finger forward while
# left[finger] <= 2 * right_item; every left item from the finger onward is more than double. The finger never moves back because the right items grow. Then merge normally.
def count_doubled_pairs(items):
    count = 0

    def sort(pile):
        nonlocal count
        if len(pile) <= 1:
            return list(pile)
        middle = len(pile) // 2
        left = sort(pile[:middle])
        right = sort(pile[middle:])
        finger = 0
        for value in right:
            while finger < len(left) and left[finger] <= 2 * value:
                finger += 1
            count += len(left) - finger
        return merge_two_piles(left, right)

    sort(items)
    return count


assert count_doubled_pairs([1, 3, 2, 3, 1]) == 2 and count_doubled_pairs([2, 4, 3, 5, 1]) == 3 and count_doubled_pairs([-5, -5]) == 1 and count_doubled_pairs([]) == 0
doubled_values = [(index * 53 + 7) % 41 - 20 for index in range(200)]
assert count_doubled_pairs(doubled_values) == sum(1 for i in range(200) for j in range(i + 1, 200) if doubled_values[i] > 2 * doubled_values[j])


# ---- 43 How different are two rankings ---------------------------------------------------------------------
# Approach: the distance of two rankings is the number of film pairs ranked in opposite order. Build a lookup dict from each film to its position in `yours`, rewrite `mine` as the list of those positions, then count the inversions of that list with the merge sort of Problem 31: a pair is in opposite order exactly when its positions are out of order.
def ranking_distance(mine, yours):
    position_in_yours = {}
    for index in range(len(yours)):
        position_in_yours[yours[index]] = index
    translated = [position_in_yours[film] for film in mine]
    return inversions_by_merging(translated)


assert ranking_distance(["Alien", "Brazil", "Casablanca", "Dune"], ["Brazil", "Alien", "Dune", "Casablanca"]) == 2 and ranking_distance(["A", "B", "C"], ["C", "B", "A"]) == 3 and ranking_distance([], []) == 0 and ranking_distance(["A", "B"], ["A", "B"]) == 0


# ---- 44 Build the worst case ---------------------------------------------------------------------------
# Approach: a merge of t items makes t - 1 comparisons exactly when neither pile runs out early, that is when the two largest items are in different piles. Build the input BACKWARDS: take the sorted items of a pile and deal them out so the two halves interleave perfectly: the LEFT pile (size t // 2) gets the items at odd positions, the RIGHT pile
# (the rest) gets the items at even positions, so the merge alternates R, L, R, L... Then arrange each pile by the same method. Many arrangements work; this one gives [4, 2, 3, 1] for 4 and [8, 4, 6, 2, 7, 3, 5, 1] for 8.
def worst_case_input(n):
    def arrange(sorted_pile):
        if len(sorted_pile) <= 1:
            return list(sorted_pile)
        return arrange(sorted_pile[1::2]) + arrange(sorted_pile[0::2])

    return arrange(list(range(1, n + 1)))


assert worst_case_input(1) == [1] and worst_case_input(4) == [4, 2, 3, 1] and worst_case_input(8) == [8, 4, 6, 2, 7, 3, 5, 1]
assert all(tally_comparisons(worst_case_input(n))["comparisons"] == comparisons_saved(n)["mergeSortWorst"] and sorted(worst_case_input(n)) == list(range(1, n + 1)) for n in list(range(1, 70)) + [100, 1000, 5000])


# ---- 45 Natural merge sort -----------------------------------------------------------------------------
# Approach: a RUN is a maximal stretch of neighbouring items that never goes down. Real data often arrives in long runs, and the usual merge sort cuts the array into single items anyway. A natural merge sort starts from the runs that are already there: an item starts a new run when it is smaller than the one before it; then in each round merge
# neighbouring runs in pairs (an odd run waits) until one run remains. `runs` is the number of runs found at the start (0 for an empty list); already sorted input is one run and needs no merge.
def split_into_runs(items):
    runs = []
    for item in items:
        if len(runs) > 0 and item >= runs[-1][-1]:
            runs[-1].append(item)
        else:
            runs.append([item])
    return runs


def natural_merge_sort(items):
    runs = split_into_runs(items)
    run_count = len(runs)
    current = runs
    while len(current) > 1:
        next_round = []
        for index in range(0, len(current) - 1, 2):
            next_round.append(merge_two_piles(current[index], current[index + 1]))
        if len(current) % 2 == 1:
            next_round.append(current[-1])
        current = next_round
    sorted_items = current[0] if len(current) == 1 else []
    return {"sorted": sorted_items, "runs": run_count}


assert natural_merge_sort([5, 6, 7, 1, 2, 9, 3]) == {"sorted": [1, 2, 3, 5, 6, 7, 9], "runs": 3} and natural_merge_sort([1, 2, 3]) == {"sorted": [1, 2, 3], "runs": 1} and natural_merge_sort([3, 2, 1]) == {"sorted": [1, 2, 3], "runs": 3} and natural_merge_sort([]) == {"sorted": [], "runs": 0} and natural_merge_sort([2, 2, 1, 1]) == {"sorted": [1, 1, 2, 2], "runs": 2}
natural_input = [4, 9, 1, 5, 2, 2, 8, 0]
natural_merge_sort(natural_input)
assert natural_input == [4, 9, 1, 5, 2, 2, 8, 0]


# ---- 46 Small pieces by insertion ------------------------------------------------------------------------
# Approach: for a tiny pile the cuts and merges of merge sort cost more than a plain insertion sort. A HYBRID sort stops cutting once a pile has at most `cutoff` items and sorts that pile by insertion (shift bigger items right while the item before is greater than the one being placed, with > so that ties stay in order). Count the two-pile merges. Cut at len // 2
# and never change the input.
def hybrid_merge_sort(items, cutoff):
    merges = 0

    def sort(pile):
        nonlocal merges
        if len(pile) <= cutoff:
            small = list(pile)
            for next_place in range(1, len(small)):
                value = small[next_place]
                slot = next_place
                while slot > 0 and small[slot - 1] > value:
                    small[slot] = small[slot - 1]
                    slot -= 1
                small[slot] = value
            return small
        middle = len(pile) // 2
        left = sort(pile[:middle])
        right = sort(pile[middle:])
        merges += 1
        return merge_two_piles(left, right)

    sorted_items = sort(items)
    return {"sorted": sorted_items, "merges": merges}


assert hybrid_merge_sort([5, 2, 9, 1, 7, 3, 8], 3) == {"sorted": [1, 2, 3, 5, 7, 8, 9], "merges": 2} and hybrid_merge_sort([5, 2, 9, 1, 7, 3, 8], 1) == {"sorted": [1, 2, 3, 5, 7, 8, 9], "merges": 6} and hybrid_merge_sort([5, 2, 9], 10) == {"sorted": [2, 5, 9], "merges": 0} and hybrid_merge_sort([], 2) == {"sorted": [], "merges": 0}


# ---- 47 Join two sorted tables -----------------------------------------------------------------------------
# Approach: two fingers walk the two tables sorted by key; the smaller key is skipped (no partner), and when the keys are EQUAL find the whole group of that key on each side and pair every left record of the group with every right record of the group (left record first, then right records in order). Then both fingers jump past their groups.
def join_sorted(left, right):
    joined = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        left_key = left[left_index]["key"]
        right_key = right[right_index]["key"]
        if left_key < right_key:
            left_index += 1
        elif right_key < left_key:
            right_index += 1
        else:
            left_end = left_index
            while left_end < len(left) and left[left_end]["key"] == left_key:
                left_end += 1
            right_end = right_index
            while right_end < len(right) and right[right_end]["key"] == left_key:
                right_end += 1
            for left_position in range(left_index, left_end):
                for right_position in range(right_index, right_end):
                    joined.append({"key": left_key, "a": left[left_position]["a"], "b": right[right_position]["b"]})
            left_index = left_end
            right_index = right_end
    return joined


customers = [{"key": 1, "a": "x1"}, {"key": 2, "a": "x2"}, {"key": 2, "a": "x3"}, {"key": 4, "a": "x4"}]
orders = [{"key": 2, "b": "y1"}, {"key": 2, "b": "y2"}, {"key": 3, "b": "y3"}, {"key": 4, "b": "y4"}]
assert join_sorted(customers, orders) == [{"key": 2, "a": "x2", "b": "y1"}, {"key": 2, "a": "x2", "b": "y2"}, {"key": 2, "a": "x3", "b": "y1"}, {"key": 2, "a": "x3", "b": "y2"}, {"key": 4, "a": "x4", "b": "y4"}] and join_sorted([], orders) == [] and join_sorted(customers, []) == []


# ---- 48 Merge inside one array ------------------------------------------------------------------------------
# Approach: the slice-based merge sort creates new lists at every call. Sort IN PLACE with exactly ONE extra list, the buffer, of the same length created at the start, and no slicing inside the recursion. sort_range(low, high) sorts the stretch from low up to, but not including, high: cut at middle = low + (high - low) // 2, sort both stretches, then copy
# the stretch into the buffer and write the merged result back into `items` (taking the left item on ties).
def merge_sort_with_buffer(items):
    buffer = [0] * len(items)

    def sort_range(low, high):
        if high - low <= 1:
            return
        middle = low + (high - low) // 2
        sort_range(low, middle)
        sort_range(middle, high)
        for index in range(low, high):
            buffer[index] = items[index]
        left_index = low
        right_index = middle
        for index in range(low, high):
            if left_index < middle and (right_index >= high or buffer[left_index] <= buffer[right_index]):
                items[index] = buffer[left_index]
                left_index += 1
            else:
                items[index] = buffer[right_index]
                right_index += 1

    sort_range(0, len(items))
    return items


data = [5, 2, 4, 1]
assert merge_sort_with_buffer(data) == [1, 2, 4, 5] and data == [1, 2, 4, 5] and merge_sort_with_buffer(data) is data and merge_sort_with_buffer([]) == [] and merge_sort_with_buffer([3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3]
big_data = [(index * 7919) % 50021 for index in range(50000)]
assert merge_sort_with_buffer(list(big_data)) == sorted(big_data)


# ---- 49 Sort a linked list by merging ------------------------------------------------------------------------
# Approach: sort a singly linked list by merge sort, relinking the nodes you have (no copying of values into a list, no new nodes). Cut the list with a SLOW pointer (one step at a time) and a FAST pointer (two steps at a time, starting one node ahead): when fast runs out, slow is the end of the first half (which may be one node longer); set slow.next to None to
# split. Sort both halves recursively, then merge them by relinking `next` pointers behind a dummy start node, taking from the first list on ties.
class ListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def merge_lists(first, second):
    dummy = ListNode(0)
    tail = dummy
    while first is not None and second is not None:
        if first.value <= second.value:
            tail.next = first
            first = first.next
        else:
            tail.next = second
            second = second.next
        tail = tail.next
    tail.next = first if first is not None else second
    return dummy.next


def sort_list(head):
    if head is None or head.next is None:
        return head
    slow = head
    fast = head.next
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    second_half = slow.next
    slow.next = None
    return merge_lists(sort_list(head), sort_list(second_half))


def nodes_from(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def values_of(head):
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


assert values_of(sort_list(nodes_from([4, 2, 1, 3]))) == [1, 2, 3, 4] and sort_list(None) is None and values_of(sort_list(nodes_from([7]))) == [7] and values_of(sort_list(nodes_from([3, 3, 1, 2, 2]))) == [1, 2, 2, 3, 3]
chain = nodes_from([4, 2, 1, 3])
nodes_before = set()
walker = chain
while walker is not None:
    nodes_before.add(id(walker))
    walker = walker.next
sorted_head = sort_list(chain)
nodes_after = set()
walker = sorted_head
while walker is not None:
    nodes_after.add(id(walker))
    walker = walker.next
assert nodes_before == nodes_after  # the same nodes, only relinked
assert values_of(sort_list(nodes_from(big))) == sorted(big)


# ---- 50 Merge runs like a binary counter -------------------------------------------------------------------
# Approach: numbers arrive one at a time and must always be listable in sorted order; re-sorting after every arrival is wasteful. Keep sorted RUNS where level i holds either nothing or a run of exactly 2 ** i numbers. add(value) starts a run of size 1 and CARRIES like binary addition: while the current level already holds a run, merge the two (the OLDER run on the left),
# empty that level and move up one; then store the run at the first empty level. run_sizes() lists the sizes of the non-empty levels, smallest first; to_array() merges all runs into one sorted list and leaves the runs as they are. Each number is merged O(log n) times in all.
class StreamSorter:
    def __init__(self):
        self.levels = []

    def add(self, value):
        run = [value]
        level = 0
        while level < len(self.levels) and self.levels[level] is not None:
            run = merge_two_piles(self.levels[level], run)
            self.levels[level] = None
            level += 1
        if level == len(self.levels):
            self.levels.append(run)
        else:
            self.levels[level] = run

    def run_sizes(self):
        return [len(run) for run in self.levels if run is not None]

    def to_array(self):
        result = []
        for run in self.levels:
            if run is not None:
                result = merge_two_piles(result, run)
        return result


stream = StreamSorter()
assert stream.run_sizes() == [] and stream.to_array() == []
for number in (5, 3, 8, 1, 9):
    stream.add(number)
assert stream.run_sizes() == [1, 4] and stream.to_array() == [1, 3, 5, 8, 9] and stream.run_sizes() == [1, 4]
stream_values = [(index * 31 + 5) % 97 for index in range(1000)]
many = StreamSorter()
for number in stream_values:
    many.add(number)
assert many.to_array() == sorted(stream_values) and many.run_sizes() == [1 << bit for bit in range(11) if (1000 >> bit) & 1]

print("OK")
