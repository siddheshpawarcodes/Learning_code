"""
PYTHON SOLUTIONS: Binary Search (all 50 practice problems)

JavaScript course, Phase 6, topic 2. The problems are in 06-searching-and-sorting/02-binary-search/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (binarySearch -> binary_search). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "low", "high", "linear", "binary" stay as written), `Math.floor(x / y)` -> `x // y`.

The loop everywhere is the one from the lesson: an INCLUSIVE range low..high, the middle `low + (high - low) // 2` (in Python
integers never overflow, but the habit is worth keeping), and every pass moves past `mid`, so the range always shrinks.
Python has the `bisect` module, `list.index` and `in`; the problems ask for the loop itself, so the loop comes first.
"""


# ---- 01 Which way from the middle -----------------------------------------------------------------------
# Approach: one pass of binary search is a single decision. Look at ONLY the middle item (no loop): equal means 'found', a target smaller than the middle means the search goes left,
# larger means right, and an empty list has no middle at all.
def direction_from_middle(sorted_numbers, target):
    if len(sorted_numbers) == 0:
        return "empty"
    middle = sorted_numbers[(len(sorted_numbers) - 1) // 2]
    if target == middle:
        return "found"
    if target < middle:
        return "go left"
    return "go right"


assert direction_from_middle([10, 20, 30, 40, 50], 30) == "found" and direction_from_middle([10, 20, 30, 40, 50], 20) == "go left" and direction_from_middle([10, 20, 30, 40], 40) == "go right" and direction_from_middle([], 5) == "empty"
assert direction_from_middle([10, 20, 30, 40], 20) == "found" and direction_from_middle([7], 8) == "go right"


# ---- 02 Two middles of an even range -------------------------------------------------------------------------
# Approach: positions low..high hold high - low + 1 positions. Work from the DISTANCE high - low and never add low + high (in JavaScript that sum can pass the largest safe whole number;
# in Python integers never overflow, but the distance form is the habit that carries over). Lower middle = low + distance // 2, upper middle = low + (distance + 1) // 2: the same position when the
# count is odd, neighbouring positions when it is even.
def middle_positions(low, high):
    distance = high - low
    return [low + distance // 2, low + (distance + 1) // 2]


assert middle_positions(0, 3) == [1, 2] and middle_positions(0, 4) == [2, 2] and middle_positions(7, 7) == [7, 7] and middle_positions(9007199254740980, 9007199254740989) == [9007199254740984, 9007199254740985]


# ---- 03 How many candidates remain ---------------------------------------------------------------------------
# Approach: the range low..high includes both ends, so high - low + 1 positions are still in play. When low has passed high the range is empty and the answer is 0, however far apart they are
# (hence the max with 0). Binary search stops exactly when this count reaches 0.
def candidates_left(low, high):
    return max(high - low + 1, 0)


assert candidates_left(0, 9) == 10 and candidates_left(4, 4) == 1 and candidates_left(5, 4) == 0 and candidates_left(7, 2) == 0 and candidates_left(0, -1) == 0


# ---- 04 Shrink the range --------------------------------------------------------------------------
# Approach: after probing mid, throw away the probed position AND the side that cannot hold the target. 'too small' (the item at mid is smaller than the target) means the target is to the right: low = mid + 1.
# 'too big' means it is to the left: high = mid - 1. mid never stays inside the new range; a one-position range ends up empty (low > high).
def shrink_range(low, high, mid, verdict):
    if verdict == "too small":
        return {"low": mid + 1, "high": high}
    return {"low": low, "high": mid - 1}


assert shrink_range(0, 10, 5, "too small") == {"low": 6, "high": 10} and shrink_range(0, 10, 5, "too big") == {"low": 0, "high": 4} and shrink_range(3, 3, 3, "too big") == {"low": 3, "high": 2} and shrink_range(3, 3, 3, "too small") == {"low": 4, "high": 3}


# ---- 05 Find a number in a sorted list ------------------------------------------------------------------
# Approach: keep an inclusive range low..high. While it is not empty (low <= high): probe the middle; equal means found; a middle that is too small throws away everything up to and including mid
# (low = mid + 1); too big throws away mid and everything after it (high = mid - 1). When the range is empty the target is not there. (Built in: bisect.bisect_left plus one check.)
def binary_search(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


nine = [2, 5, 9, 14, 20, 27, 35, 44, 54]
assert binary_search(nine, 27) == 5 and binary_search(nine, 54) == 8 and binary_search(nine, 10) == -1 and binary_search([], 3) == -1 and binary_search(nine, 2) == 0 and binary_search([7], 7) == 0 and binary_search([7], 8) == -1
assert all(binary_search(nine, value) == index for index, value in enumerate(nine)) and binary_search(list(range(0, 200000, 2)), 199998) == 99999


# ---- 06 Trace the probes ---------------------------------------------------------------------------
# Approach: a dry run of binary search is the list of positions it probes. Run the same loop and record every mid before looking at it. It stops after the probe that finds the target, or when the range is empty.
def probed_indexes(sorted_numbers, target):
    probes = []
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        probes.append(mid)
        if sorted_numbers[mid] == target:
            break
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return probes


assert probed_indexes(nine, 35) == [4, 6] and probed_indexes(nine, 10) == [4, 1, 2, 3] and probed_indexes(nine, 2) == [4, 1, 0] and probed_indexes([], 3) == [] and probed_indexes(nine, 20) == [4]


# ---- 07 Recursive halving search -----------------------------------------------------------------------
# Approach: the same idea as a function that calls itself on a smaller range. The wrapper starts on the whole list; search_between does the work on positions low..high. Base case: low > high means an empty range, so -1.
# Otherwise probe the middle and recurse on ONE side. Pass low and high instead of cutting the list into slices (a slice copies). Depth is at most floor(log2 n) + 1, far below Python's recursion limit.
def search_recursive(sorted_numbers, target):
    return search_between(sorted_numbers, target, 0, len(sorted_numbers) - 1)


def search_between(sorted_numbers, target, low, high):
    if low > high:
        return -1
    mid = low + (high - low) // 2
    if sorted_numbers[mid] == target:
        return mid
    if sorted_numbers[mid] < target:
        return search_between(sorted_numbers, target, mid + 1, high)
    return search_between(sorted_numbers, target, low, mid - 1)


assert search_recursive(nine, 35) == 6 and search_recursive(nine, 2) == 0 and search_recursive(nine, 10) == -1 and search_recursive([], 3) == -1 and search_recursive(list(range(100000)), 99999) == 99999


# ---- 08 Is it listed -------------------------------------------------------------------------------
# Approach: binary search, then turn the POSITION into a yes/no by comparing with -1. Do not ask "is the position truthy?": the first item sits at position 0, which is falsy.
def is_member_listed(sorted_numbers, target):
    return binary_search(sorted_numbers, target) != -1


assert is_member_listed([4, 9, 12], 4) is True and is_member_listed([4, 9, 12], 5) is False and is_member_listed([4, 9, 12], 12) is True and is_member_listed([], 1) is False


# ---- 09 Which copy do you get ------------------------------------------------------------------------
# Approach: with repeated values the standard loop (return mid as soon as the middle item equals the target) returns ONE position holding the target: whichever copy the probes meet first, not necessarily the first or
# the last. Finding a particular copy needs the boundary versions of a later topic. Note how the answer depends on the exact middle formula.
def find_any_copy(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_any_copy([1, 2, 2, 2, 3], 2) == 2 and find_any_copy([5, 5, 5, 5], 5) == 1 and find_any_copy([4, 7, 7, 7, 7, 9], 7) == 2 and find_any_copy([1, 2, 2, 3], 5) == -1 and find_any_copy([], 5) == -1


# ---- 10 Find a name in an alphabetical list ---------------------------------------------------------------
# Approach: the same loop works on strings, because < and > compare strings letter by letter by their character codes (Python compares by code point, which for ordinary text agrees with the JavaScript comparison).
# Capital letters have smaller codes than lowercase, so 'Bob' < 'alice'. The match must be exact, case included.
def find_name(sorted_names, name):
    low = 0
    high = len(sorted_names) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_names[mid] == name:
            return mid
        if sorted_names[mid] < name:
            low = mid + 1
        else:
            high = mid - 1
    return -1


class_list = ["Asha", "Bilal", "Chen", "Dara", "Elif"]
assert find_name(class_list, "Chen") == 2 and find_name(class_list, "Aaron") == -1 and find_name(["Bob", "alice"], "alice") == 1 and find_name([], "Zed") == -1 and find_name(class_list, "chen") == -1 and "Bob" < "alice"


# ---- 11 Fix the short-sighted loop ---------------------------------------------------------------------
# Approach: the buggy loop ran `while low < high`, which stops while ONE position is still in the range, so that last candidate is never examined (a one-item list, or a target that is the last candidate, gave -1).
# The range low..high is inclusive, so it must run while low <= high. Change only that condition.
def find_short_sighted(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_short_sighted([10, 20, 30, 40, 50], 50) == 4 and find_short_sighted([10, 20, 30, 40, 50], 20) == 1 and find_short_sighted([7], 7) == 0 and find_short_sighted([10, 20, 30], 25) == -1 and find_short_sighted([], 1) == -1


# ---- 12 Fix the stuck loop ----------------------------------------------------------------------------
# Approach: one range update kept the probed position INSIDE the range: `low = mid`. When high = low + 1, mid equals low, so low = mid changes nothing and the loop repeats forever (a safety net in the original stopped it
# after 100 passes). A probed position has been ruled out, so move PAST it: low = mid + 1. The same must hold for high = mid - 1.
def find_stuck(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers) - 1
    passes = 0
    while low <= high:
        passes += 1
        if passes > 100:
            raise RuntimeError("the loop made no progress")
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_stuck([10, 20], 20) == 1 and find_stuck([10, 20, 30, 40], 40) == 3 and find_stuck([5], 5) == 0 and find_stuck([10, 20], 15) == -1 and find_stuck([], 1) == -1 and find_stuck(list(range(100000)), 99999) == 99999


# ---- 13 Fix the fractional middle ------------------------------------------------------------------------
# Approach: `(low + high) / 2` is a FLOAT in Python (and in JavaScript a fraction when low + high is odd): there is no position 1.5 (in Python it is a TypeError when used as an index, in JavaScript it quietly reads undefined). Fix: the middle must always be a whole position
# between low and high: use floor division, `low + (high - low) // 2`.
def find_fractional(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_fractional([10, 20, 30, 40], 30) == 2 and find_fractional([10, 20, 30, 40], 10) == 0 and find_fractional([10, 20, 30, 40, 50], 50) == 4 and find_fractional([10, 20, 30, 40], 25) == -1 and find_fractional([], 1) == -1
assert isinstance((0 + 3) / 2, float) and (0 + 3) // 2 == 1  # the bug and the fix in one line


# ---- 14 Alphabetical slot for a new word -----------------------------------------------------------------
# Approach: run the search; if a probe finds the word, that is its position. When the loop ends without a hit, `low` is exactly the position where the word would be inserted to keep the list in order: every item before it is smaller, every item
# from it on is larger. The result runs from 0 to len inclusive. (Built in: bisect.bisect_left.)
def slot_for_word(sorted_words, word):
    low = 0
    high = len(sorted_words) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_words[mid] == word:
            return mid
        if sorted_words[mid] < word:
            low = mid + 1
        else:
            high = mid - 1
    return low


fruits = ["apple", "cherry", "grape", "mango"]
assert slot_for_word(fruits, "banana") == 1 and slot_for_word(fruits, "grape") == 2 and slot_for_word(fruits, "zebra") == 4 and slot_for_word(fruits, "aardvark") == 0 and slot_for_word([], "kiwi") == 0 and fruits == ["apple", "cherry", "grape", "mango"]


# ---- 15 Open a slot in place --------------------------------------------------------------------------
# Approach: find the position with binary search (the insertion slot). Then make room: grow the list by one and move every item from that slot onward ONE step to the right, STARTING WITH THE LAST ITEM (starting from the front would copy the
# same value over everything). Write the value into the freed slot and return the slot. (Built in: list.insert, which does exactly this shifting.)
def insert_in_place(sorted_numbers, value):
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] < value:
            low = mid + 1
        else:
            high = mid - 1
    slot = low
    sorted_numbers.append(None)
    for index in range(len(sorted_numbers) - 1, slot, -1):
        sorted_numbers[index] = sorted_numbers[index - 1]
    sorted_numbers[slot] = value
    return slot


to_fill = [10, 20, 40]
assert insert_in_place(to_fill, 30) == 2 and to_fill == [10, 20, 30, 40] and insert_in_place(to_fill, 5) == 0 and to_fill == [5, 10, 20, 30, 40] and insert_in_place(to_fill, 50) == 5 and to_fill == [5, 10, 20, 30, 40, 50]
empty_fill = []
assert insert_in_place(empty_fill, 7) == 0 and empty_fill == [7]


# ---- 16 Biggest list for a probe budget -------------------------------------------------------------------
# Approach: turn the question around. Each probe either hits or throws away one side; with p probes you can cover 1 + 2 + 4 + ... + 2^(p-1) = 2^p - 1 items (the middle, then both halves of p - 1 probes each).
# So the largest list is 2^p - 1, and 0 probes handle 0 items. In Python `1 << p` is 2^p, with no overflow even for large p.
def largest_list_for(probes):
    return (1 << probes) - 1


assert largest_list_for(0) == 0 and largest_list_for(1) == 1 and largest_list_for(3) == 7 and largest_list_for(10) == 1023 and largest_list_for(20) == 1048575 and largest_list_for(40) == 2 ** 40 - 1


# ---- 17 Linear versus halving count -------------------------------------------------------------------
# Approach: search the same sorted list twice and count the looks. linear: a left-to-right scan stops at the first match and, for a missing target, looks at every item (it does not use the sorting). binary: one probe per pass of the halving loop.
def compare_search_costs(sorted_numbers, target):
    linear = 0
    for number in sorted_numbers:
        linear += 1
        if number == target:
            break
    binary = 0
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        binary += 1
        if sorted_numbers[mid] == target:
            break
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return {"linear": linear, "binary": binary}


assert compare_search_costs(nine, 54) == {"linear": 9, "binary": 4} and compare_search_costs(nine, 2) == {"linear": 1, "binary": 3} and compare_search_costs(nine, 20) == {"linear": 5, "binary": 1}
assert compare_search_costs(nine, 10) == {"linear": 9, "binary": 4} and compare_search_costs([], 3) == {"linear": 0, "binary": 0}


# ---- 18 Search a descending list -----------------------------------------------------------------------
# Approach: the list runs from largest to smallest, so the comparisons flip. A middle item that is SMALLER than the target means the target is on the LEFT, where the larger values are (high = mid - 1); a middle item that is BIGGER means go right (low = mid + 1).
def find_in_descending(descending_numbers, target):
    low = 0
    high = len(descending_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if descending_numbers[mid] == target:
            return mid
        if descending_numbers[mid] < target:
            high = mid - 1
        else:
            low = mid + 1
    return -1


scores = [90, 70, 55, 40, 25, 10]
assert find_in_descending(scores, 40) == 3 and find_in_descending(scores, 90) == 0 and find_in_descending(scores, 60) == -1 and find_in_descending([], 1) == -1 and find_in_descending(scores, 10) == 5 and find_in_descending(scores, 100) == -1


# ---- 19 Find an order by id -------------------------------------------------------------------------
# Approach: the orders are sorted by id, so compare orders[mid]["id"] with the id (never the whole order dict) and return the very same dict that is in the list, not a copy. No match gives None.
def find_order_by_id(orders, order_id):
    low = 0
    high = len(orders) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if orders[mid]["id"] == order_id:
            return orders[mid]
        if orders[mid]["id"] < order_id:
            low = mid + 1
        else:
            high = mid - 1
    return None


orders = [
    {"id": 1004, "customer": "Mia", "total": 20},
    {"id": 1011, "customer": "Noor", "total": 75},
    {"id": 1020, "customer": "Omar", "total": 12},
    {"id": 1033, "customer": "Pia", "total": 48},
    {"id": 1051, "customer": "Quinn", "total": 99},
]
assert find_order_by_id(orders, 1020) == {"id": 1020, "customer": "Omar", "total": 12} and find_order_by_id(orders, 1020) is orders[2] and find_order_by_id(orders, 1021) is None and find_order_by_id([], 5) is None and find_order_by_id(orders, 1004) is orders[0]


# ---- 20 Which values does the search miss -------------------------------------------------------------------
# Approach: binary search gives wrong answers on data that is NOT sorted, with no error. For every value that is in the list run the standard search and collect the values for which it answered -1, in the order they appear. On a sorted list
# the result is empty.
def missed_values(numbers):
    missed = []
    for value in numbers:
        low = 0
        high = len(numbers) - 1
        found = -1
        while low <= high:
            mid = low + (high - low) // 2
            if numbers[mid] == value:
                found = mid
                break
            if numbers[mid] < value:
                low = mid + 1
            else:
                high = mid - 1
        if found == -1:
            missed.append(value)
    return missed


assert missed_values([40, 10, 30, 20, 50]) == [40, 10, 20] and missed_values([10, 20, 30, 40, 50]) == [] and missed_values([3, 1, 2]) == [3] and missed_values([5, 4, 3, 2, 1]) == [5, 4, 2, 1] and missed_values([]) == []


# ---- 21 Verify an insertion claim -------------------------------------------------------------------
# Approach: when a search fails, the final `low` is the slot where the target would be inserted. To CHECK such a claim with O(1) comparisons: the slot must be a whole number from 0 to the list length, the item just before it (if any) must be smaller
# than the target and the item AT it (if any) must be bigger. Because the list is sorted, checking those two neighbours covers every item before and after. A target already in the list has no valid slot.
def is_correct_slot(sorted_numbers, target, slot):
    if isinstance(slot, bool) or not isinstance(slot, (int, float)):
        return False
    if slot != slot or slot in (float("inf"), float("-inf")) or slot != int(slot):
        return False
    slot = int(slot)
    if slot < 0 or slot > len(sorted_numbers):
        return False
    if slot > 0 and not sorted_numbers[slot - 1] < target:
        return False
    if slot < len(sorted_numbers) and not sorted_numbers[slot] > target:
        return False
    return True


assert is_correct_slot([10, 20, 40], 30, 2) is True and is_correct_slot([10, 20, 40], 30, 1) is False and is_correct_slot([10, 20, 40], 20, 1) is False and is_correct_slot([10, 20, 40], 30, 7) is False and is_correct_slot([], 8, 0) is True
assert is_correct_slot([10, 20, 40], 5, 0) is True and is_correct_slot([10, 20, 40], 50, 3) is True and is_correct_slot([10, 20, 40], 30, -1) is False and is_correct_slot([10, 20, 40], 30, 2.5) is False and is_correct_slot([10, 20, 40], 30, float("nan")) is False


# ---- 22 Case-blind word lookup ------------------------------------------------------------------------
# Approach: the glossary is sorted by the lower-case forms, so compare lower-case forms: lower-case the word once and the item at mid on every probe. Comparing the raw strings with < would be wrong, because a capital B sorts before every lowercase letter.
# The answer is the position in the original list.
def find_ignoring_case(sorted_words, word):
    wanted = word.lower()
    low = 0
    high = len(sorted_words) - 1
    while low <= high:
        mid = low + (high - low) // 2
        candidate = sorted_words[mid].lower()
        if candidate == wanted:
            return mid
        if candidate < wanted:
            low = mid + 1
        else:
            high = mid - 1
    return -1


glossary = ["apple", "Banana", "cherry", "Date", "elder"]
assert find_ignoring_case(glossary, "BANANA") == 1 and find_ignoring_case(glossary, "date") == 3 and find_ignoring_case(glossary, "fig") == -1 and find_ignoring_case([], "x") == -1 and find_ignoring_case(glossary, "Apple") == 0 and find_name(glossary, "Banana") == -1  # raw < gets it wrong


# ---- 23 Worst case in this array --------------------------------------------------------------------
# Approach: the lesson says n items need at most floor(log2 n) + 1 probes. Check it by running: search for EVERY item, count the probes of each search (one probe per look at the middle item) and keep the largest count. An empty list needs 0.
def worst_case_probes(sorted_numbers):
    worst = 0
    for target in sorted_numbers:
        probes = 0
        low = 0
        high = len(sorted_numbers) - 1
        while low <= high:
            mid = low + (high - low) // 2
            probes += 1
            if sorted_numbers[mid] == target:
                break
            if sorted_numbers[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        if probes > worst:
            worst = probes
    return worst


assert worst_case_probes([]) == 0 and worst_case_probes([5]) == 1 and worst_case_probes([1, 2, 3]) == 2 and worst_case_probes([1, 2, 3, 4, 5, 6, 7]) == 3 and worst_case_probes([1, 2, 3, 4, 5, 6, 7, 8]) == 4
assert all(worst_case_probes(list(range(size))) == size.bit_length() for size in range(1, 70))  # floor(log2 n) + 1 is exactly n.bit_length()


# ---- 24 Recursive insertion position -----------------------------------------------------------------------
# Approach: the insertion-position search as a recursive function: slot_between(low, high). Base case: an empty range (low > high) returns `low`, which is the slot where the target belongs. Otherwise probe the middle and recurse on one side; a hit returns
# its own position. In the recursive version the range is passed in, so `low` at the base case plays the role of the loop's final low.
def insertion_position_recursive(sorted_numbers, target):
    return slot_between(sorted_numbers, target, 0, len(sorted_numbers) - 1)


def slot_between(sorted_numbers, target, low, high):
    if low > high:
        return low
    mid = low + (high - low) // 2
    if sorted_numbers[mid] == target:
        return mid
    if sorted_numbers[mid] < target:
        return slot_between(sorted_numbers, target, mid + 1, high)
    return slot_between(sorted_numbers, target, low, mid - 1)


assert insertion_position_recursive([10, 20, 40, 50], 30) == 2 and insertion_position_recursive([10, 20, 40, 50], 10) == 0 and insertion_position_recursive([10, 20, 40, 50], 60) == 4 and insertion_position_recursive([10, 20, 40, 50], 5) == 0 and insertion_position_recursive([], 8) == 0


# ---- 25 Find a letter in a sorted string --------------------------------------------------------------------
# Approach: a string can be searched like a list, because text[position] reads one character and letters compare by their codes. Same loop, no `in`, `find` or `index`.
def find_letter(sorted_letters, letter):
    low = 0
    high = len(sorted_letters) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_letters[mid] == letter:
            return mid
        if sorted_letters[mid] < letter:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_letter("acefhkmpt", "h") == 4 and find_letter("acefhkmpt", "a") == 0 and find_letter("acefhkmpt", "z") == -1 and find_letter("", "a") == -1 and find_letter("a", "a") == 0 and find_letter("acefhkmpt", "t") == 8 and find_letter("acefhkmpt", "b") == -1

# ---- 26 Search within given positions ----------------------------------------------------------------------
# Approach: restrict the range, not the data: start with low = start and high = end instead of the whole list, so nothing is copied. The answer is a position in the WHOLE list, which comes for free because the positions are never shifted.
# An empty section (start > end) gives -1; the end is clamped so it never reads past the last item.
def search_between_positions(sorted_numbers, target, start, end):
    low = start
    high = min(end, len(sorted_numbers) - 1)
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert search_between_positions(nine, 27, 0, 8) == 5 and search_between_positions(nine, 27, 6, 8) == -1 and search_between_positions(nine, 35, 4, 6) == 6 and search_between_positions(nine, 9, 3, 2) == -1 and search_between_positions([], 1, 0, -1) == -1


# ---- 27 Search either order -----------------------------------------------------------------------
# Approach: decide the direction with O(1) work: with different values the list is ascending when its first item is smaller than its last item, descending otherwise. Then run the matching search (or one loop with the comparison flipped when descending).
def find_in_either_order(numbers, target):
    if len(numbers) == 0:
        return -1
    ascending = numbers[0] < numbers[-1]
    low = 0
    high = len(numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if numbers[mid] == target:
            return mid
        too_small = numbers[mid] < target
        if too_small == ascending:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_in_either_order([2, 5, 9, 14], 9) == 2 and find_in_either_order([14, 9, 5, 2], 9) == 1 and find_in_either_order([9, 5, 2], 4) == -1 and find_in_either_order([7], 7) == 0 and find_in_either_order([], 3) == -1 and find_in_either_order([14, 9, 5, 2], 2) == 3 and find_in_either_order([7], 8) == -1


# ---- 28 Remove by search -------------------------------------------------------------------------
# Approach: find the position with binary search; if the value is missing return False and touch nothing. Otherwise move every later item one step to the LEFT, starting with the item right after the gap (starting from the end would overwrite items you still need),
# then drop the last slot (pop) and return True. (Built in: del list[position], which does the shifting.)
def remove_sorted(sorted_numbers, value):
    position = binary_search(sorted_numbers, value)
    if position == -1:
        return False
    for index in range(position + 1, len(sorted_numbers)):
        sorted_numbers[index - 1] = sorted_numbers[index]
    sorted_numbers.pop()
    return True


to_trim = [10, 20, 30, 40]
assert remove_sorted(to_trim, 20) is True and to_trim == [10, 30, 40] and remove_sorted(to_trim, 25) is False and to_trim == [10, 30, 40] and remove_sorted(to_trim, 40) is True and to_trim == [10, 30]
assert remove_sorted([], 5) is False and remove_sorted(to_trim, 10) is True and remove_sorted(to_trim, 30) is True and to_trim == []


# ---- 29 Fix the falsy zero ----------------------------------------------------------------------------
# Approach: `if position:` is the bug: position 0 is falsy (so a value at the very front was reported "not found") and -1 is truthy (so a missing value was reported "found at position -1"). A result of -1 means "missing", so compare with it explicitly.
def search_position(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def describe_find(sorted_numbers, target):
    position = search_position(sorted_numbers, target)
    if position != -1:
        return "found at position " + str(position)
    return "not found"


assert describe_find([5, 10, 15], 5) == "found at position 0" and describe_find([5, 10, 15], 15) == "found at position 2" and describe_find([5, 10, 15], 7) == "not found" and describe_find([], 1) == "not found" and describe_find([5, 10, 15], 10) == "found at position 1"
assert not 0 and bool(-1)  # the two faulty cases of `if position:`


# ---- 30 Batch lookups --------------------------------------------------------------------------
# Approach: one binary search per target, collecting the results in the order of `targets` (targets may repeat and come in any order). Cost: m searches of about log2 n probes each.
def lookup_many(sorted_numbers, targets):
    results = []
    for target in targets:
        results.append(binary_search(sorted_numbers, target))
    return results


assert lookup_many([2, 5, 9, 14, 20], [9, 2, 7, 20, 9]) == [2, 0, -1, 4, 2] and lookup_many([], [1, 2]) == [-1, -1] and lookup_many([2, 5], []) == []


# ---- 31 Find by full name --------------------------------------------------------------------------
# Approach: the directory is sorted by last name, then first name. Each probe compares the LAST names first and compares the first names only when the last names are equal. Return the same person dict, or None.
def find_by_full_name(people, last_name, first_name):
    low = 0
    high = len(people) - 1
    while low <= high:
        mid = low + (high - low) // 2
        person = people[mid]
        if person["lastName"] == last_name and person["firstName"] == first_name:
            return person
        if person["lastName"] < last_name or (person["lastName"] == last_name and person["firstName"] < first_name):
            low = mid + 1
        else:
            high = mid - 1
    return None


directory = [
    {"lastName": "Adams", "firstName": "Zoe", "phone": "555-0101"},
    {"lastName": "Brown", "firstName": "Ana", "phone": "555-0102"},
    {"lastName": "Brown", "firstName": "Raj", "phone": "555-0103"},
    {"lastName": "Cruz", "firstName": "Eli", "phone": "555-0104"},
    {"lastName": "Diaz", "firstName": "Kim", "phone": "555-0105"},
]
assert find_by_full_name(directory, "Brown", "Raj") is directory[2] and find_by_full_name(directory, "Brown", "Ana") is directory[1] and find_by_full_name(directory, "Brown", "Bea") is None and find_by_full_name(directory, "Eve", "Kim") is None and find_by_full_name([], "A", "B") is None
assert find_by_full_name(directory, "Adams", "Zoe") is directory[0] and find_by_full_name(directory, "Diaz", "Kim") is directory[4] and find_by_full_name(directory, "Cruz", "Zed") is None


# ---- 32 Search with a comparator -------------------------------------------------------------------------
# Approach: sorting uses compare(a, b): negative when a sorts before b, zero when equal for ordering, positive when a sorts after b. The same function drives the search: c = compare(items[mid], target); zero is the match, negative means the item at mid sorts
# BEFORE the target (go right), positive means after (go left). The comparator hides the order (ascending, descending, by length...) from the loop.
def search_with_comparator(items, target, compare):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = low + (high - low) // 2
        result = compare(items[mid], target)
        if result == 0:
            return mid
        if result < 0:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def by_length_then_alphabet(a, b):
    if len(a) != len(b):
        return len(a) - len(b)
    if a < b:
        return -1
    return 1 if a > b else 0


assert search_with_comparator([2, 5, 9, 14], 9, lambda a, b: a - b) == 2 and search_with_comparator([90, 70, 55], 70, lambda a, b: b - a) == 1
assert search_with_comparator(["go", "to", "sea", "tea", "door"], "tea", by_length_then_alphabet) == 3 and search_with_comparator(["go", "to", "sea", "tea", "door"], "zoo", by_length_then_alphabet) == -1 and search_with_comparator([], 1, lambda a, b: a - b) == -1


# ---- 33 Common items by binary search ------------------------------------------------------------------
# Approach: take each code of the SMALLER list and binary-search for it in the larger one; count the hits. Cost: with s items in the small list and l in the large one that is about s * log2(l) steps, far less than s * l when s is small. (Two sorted lists can also
# be walked together in s + l steps: a later topic.) The arrays are not changed.
def count_common_items(small_sorted, large_sorted):
    count = 0
    for code in small_sorted:
        if binary_search(large_sorted, code) != -1:
            count += 1
    return count


assert count_common_items([3, 8, 20], [1, 3, 5, 8, 13, 20, 21, 34]) == 3 and count_common_items([4, 6], [1, 2, 3]) == 0 and count_common_items([], [1]) == 0 and count_common_items([2, 4, 6], []) == 0


# ---- 34 Pair sum by binary search -----------------------------------------------------------------------
# Approach: for each position i, the partner must be target - numbers[i], and it must sit AFTER i (so an item is never paired with itself and each pair is looked at once): binary-search it only among positions i + 1 .. end. About n * log2(n) steps.
def has_pair_by_search(sorted_numbers, target):
    for i in range(len(sorted_numbers)):
        wanted = target - sorted_numbers[i]
        low = i + 1
        high = len(sorted_numbers) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if sorted_numbers[mid] == wanted:
                return True
            if sorted_numbers[mid] < wanted:
                low = mid + 1
            else:
                high = mid - 1
    return False


assert has_pair_by_search([2, 5, 8, 11, 15, 20], 19) is True and has_pair_by_search([2, 5, 8, 11, 15, 20], 4) is False and has_pair_by_search([1, 4, 6], 8) is False and has_pair_by_search([5], 10) is False and has_pair_by_search([], 0) is False and has_pair_by_search([1, 4, 6], 10) is True


# ---- 35 Same search, exclusive high end ----------------------------------------------------------------
# Approach: the half-open style: the range is low..high with high EXCLUDED, so high starts at len (one past the last possible position) and the loop runs while low < high. A middle item that is too small gives low = mid + 1; a middle item that is too big gives
# high = mid (NOT mid - 1: mid itself is already outside the half-open range). It agrees with the inclusive search on every input.
def search_half_open(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers)
    while low < high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid
    return -1


assert search_half_open(nine, 27) == 5 and search_half_open(nine, 54) == 8 and search_half_open(nine, 10) == -1 and search_half_open([8], 9) == -1 and search_half_open([], 3) == -1
assert all(search_half_open(nine, value) == binary_search(nine, value) for value in range(0, 60)) and search_half_open([8], 8) == 0


# ---- 36 Sorted number list class -------------------------------------------------------------------------
# Approach: the list is never sorted: it is sorted from the start because every add inserts at the right place. A helper does the search and returns the slot (position, or where it belongs). add: a hit means "already present" (False, nothing changes); otherwise
# insert at the slot (True). has and position_of use the same search.
class SortedNumberList:
    def __init__(self):
        self.items = []

    def slot_of(self, value):
        low = 0
        high = len(self.items) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if self.items[mid] == value:
                return mid, True
            if self.items[mid] < value:
                low = mid + 1
            else:
                high = mid - 1
        return low, False

    def add(self, value):
        slot, found = self.slot_of(value)
        if found:
            return False
        self.items.insert(slot, value)
        return True

    def has(self, value):
        return self.slot_of(value)[1]

    def position_of(self, value):
        slot, found = self.slot_of(value)
        return slot if found else -1

    def size(self):
        return len(self.items)

    def to_array(self):
        return list(self.items)


number_list = SortedNumberList()
assert number_list.add(30) is True and number_list.add(10) is True and number_list.add(20) is True and number_list.add(20) is False and number_list.to_array() == [10, 20, 30]
assert number_list.has(25) is False and number_list.has(10) is True and number_list.position_of(30) == 2 and number_list.position_of(5) == -1 and number_list.size() == 3
copy = number_list.to_array()
copy.append(99)
assert number_list.to_array() == [10, 20, 30] and SortedNumberList().position_of(1) == -1


# ---- 37 Watch the range shrink ------------------------------------------------------------------------
# Approach: the number of candidates, high - low + 1, gets smaller on every pass and at least halves, which is why the search always stops. Run the search and record that count at the START of each pass (before probing). The search stops on a hit or when the range is empty.
def range_sizes(sorted_numbers, target):
    sizes = []
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        sizes.append(high - low + 1)
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            break
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return sizes


eleven = [3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84]
assert range_sizes(eleven, 42) == [11, 5, 2] and range_sizes(eleven, 50) == [11, 5, 2, 1] and range_sizes([9], 9) == [1] and range_sizes([], 5) == []
sizes = range_sizes(list(range(1000)), 999)
assert all(sizes[i + 1] <= sizes[i] // 2 for i in range(len(sizes) - 1))  # at least halves every pass


# ---- 38 Check the promise on every pass -------------------------------------------------------------------
# Approach: the invariant behind binary search: NO position outside low..high may hold the target. Test it on every pass with a slow, obviously correct check (a loop over the whole list). The search has a pluggable "too big" move, high = next_high(mid); the correct
# rule is mid - 1. Run the search and return False as soon as the promise breaks (for example with mid - 2, which can jump past the target).
def promise_kept(sorted_numbers, target, low, high):
    for index in range(len(sorted_numbers)):
        is_outside = index < low or index > high
        if is_outside and sorted_numbers[index] == target:
            return False
    return True


def promise_holds(sorted_numbers, target, next_high):
    low = 0
    high = len(sorted_numbers) - 1
    if not promise_kept(sorted_numbers, target, low, high):
        return False
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == target:
            return True
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = next_high(mid)
        if not promise_kept(sorted_numbers, target, low, high):
            return False
    return True


seven = [10, 20, 30, 40, 50, 60, 70]
assert promise_holds(seven, 30, lambda mid: mid - 1) is True and promise_holds(seven, 30, lambda mid: mid - 2) is False and promise_holds(seven, 10, lambda mid: mid - 2) is True and promise_holds(seven, 35, lambda mid: mid - 2) is True and promise_holds([], 5, lambda mid: mid - 1) is True
assert all(promise_holds(seven, target, lambda mid: mid - 1) for target in range(0, 81))  # the correct rule never breaks the promise


# ---- 39 Which booking covers this time -----------------------------------------------------------------
# Approach: bookings never overlap and are sorted by start. A booking covers a time when start <= time < end (the start counts, the end does not). At each probe there are three outcomes: the time is BEFORE the booking (time < start: go left), AT or AFTER its end
# (time >= end: go right), or inside it (return it). An empty range means the room is free: None.
def find_covering_booking(bookings, time):
    low = 0
    high = len(bookings) - 1
    while low <= high:
        mid = low + (high - low) // 2
        booking = bookings[mid]
        if time < booking["start"]:
            high = mid - 1
        elif time >= booking["end"]:
            low = mid + 1
        else:
            return booking
    return None


bookings = [
    {"start": 9, "end": 10, "guest": "Ana"},
    {"start": 10, "end": 12, "guest": "Ben"},
    {"start": 14, "end": 15, "guest": "Cy"},
    {"start": 16, "end": 18, "guest": "Dee"},
]
assert find_covering_booking(bookings, 11) is bookings[1] and find_covering_booking(bookings, 10) is bookings[1] and find_covering_booking(bookings, 12) is None and find_covering_booking(bookings, 13) is None and find_covering_booking(bookings, 17) is bookings[3]
assert find_covering_booking(bookings, 8) is None and find_covering_booking(bookings, 18) is None and find_covering_booking(bookings, 9) is bookings[0] and find_covering_booking([], 5) is None


# ---- 40 Lower or upper middle -------------------------------------------------------------------------
# Approach: an even-sized range has two middles and the search works with either. Search for EVERY item twice: with the lower middle low + (high - low) // 2 and with the upper middle high - (high - low) // 2 (the updates mid + 1 and mid - 1 stay the same).
# Sum the probes of each variant, and count the items for which each variant needed strictly fewer probes.
def middle_choice_report(sorted_numbers):
    lower_total = 0
    upper_total = 0
    lower_faster = 0
    upper_faster = 0
    for target in sorted_numbers:
        lower_probes = 0
        low = 0
        high = len(sorted_numbers) - 1
        while low <= high:
            mid = low + (high - low) // 2
            lower_probes += 1
            if sorted_numbers[mid] == target:
                break
            if sorted_numbers[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        upper_probes = 0
        low = 0
        high = len(sorted_numbers) - 1
        while low <= high:
            mid = high - (high - low) // 2
            upper_probes += 1
            if sorted_numbers[mid] == target:
                break
            if sorted_numbers[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        lower_total += lower_probes
        upper_total += upper_probes
        if lower_probes < upper_probes:
            lower_faster += 1
        elif upper_probes < lower_probes:
            upper_faster += 1
    return {"lowerTotal": lower_total, "upperTotal": upper_total, "lowerFaster": lower_faster, "upperFaster": upper_faster}


assert middle_choice_report([10, 20, 30, 40]) == {"lowerTotal": 8, "upperTotal": 8, "lowerFaster": 2, "upperFaster": 2} and middle_choice_report([10, 20]) == {"lowerTotal": 3, "upperTotal": 3, "lowerFaster": 1, "upperFaster": 1}
assert middle_choice_report([10, 20, 30, 40, 50, 60, 70]) == {"lowerTotal": 17, "upperTotal": 17, "lowerFaster": 0, "upperFaster": 0} and middle_choice_report([]) == {"lowerTotal": 0, "upperTotal": 0, "lowerFaster": 0, "upperFaster": 0}


# ---- 41 Search an endless sorted feed ------------------------------------------------------------------
# Approach: with no known length there is no `high` to start from. Find one by DOUBLING: keep `high` growing (1, 2, 4, 8...) until read_at(high) >= target (reads past the end give infinity, which is bigger than any target), remembering the last position known to be too
# small as `low`. Then binary search low..high, treating infinity as "too big". About 2 * log2(position) reads in all.
def find_in_feed(read_at, target):
    low = 0
    high = 1
    while read_at(high) < target:
        low = high + 1
        high *= 2
    while low <= high:
        mid = low + (high - low) // 2
        value = read_at(mid)
        if value == target:
            return mid
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


feed_values = [3, 8, 15, 21, 27, 34, 42]


def read_feed(position):
    return feed_values[position] if position < 7 else float("inf")


assert find_in_feed(read_feed, 27) == 4 and find_in_feed(read_feed, 3) == 0 and find_in_feed(read_feed, 20) == -1 and find_in_feed(read_feed, 100) == -1 and find_in_feed(lambda position: float("inf"), 5) == -1 and find_in_feed(read_feed, 42) == 6
reads = []
big_feed = list(range(0, 2000000, 2))
assert find_in_feed(lambda position: reads.append(position) or (big_feed[position] if position < len(big_feed) else float("inf")), 1000000) == 500000 and len(reads) < 60  # about 2 * log2(position) reads, not 500000


# ---- 42 Could this be a search trace -------------------------------------------------------------------
# Approach: replay the range. Before each probe the range low..high must not be empty and the probe must equal that range's middle. The NEXT probe says which way the search went: smaller than this probe means the left part (high = mid - 1), bigger means the right part
# (low = mid + 1), the same means it is impossible. After the last probe nothing more is needed (the target can be the item there). An empty log is possible only for an empty list.
def is_possible_trace(length, probes):
    low = 0
    high = length - 1
    if len(probes) == 0:
        return low > high
    for index in range(len(probes)):
        if low > high:
            return False
        mid = low + (high - low) // 2
        if probes[index] != mid:
            return False
        if index + 1 < len(probes):
            following = probes[index + 1]
            if following < mid:
                high = mid - 1
            elif following > mid:
                low = mid + 1
            else:
                return False
    return True


assert is_possible_trace(9, [4, 6]) is True and is_possible_trace(9, [4, 1, 2, 3]) is True and is_possible_trace(9, [4, 2]) is False and is_possible_trace(4, [1, 3]) is False and is_possible_trace(0, []) is True and is_possible_trace(3, []) is False
assert is_possible_trace(9, [4, 4]) is False and is_possible_trace(1, [0, 0]) is False and is_possible_trace(0, [0]) is False and is_possible_trace(9, [4, 1, 0]) is True
assert all(is_possible_trace(9, probed_indexes(nine, value)) for value in (2, 5, 9, 14, 20, 27, 35, 44, 54, 1, 10, 99))  # every real trace is accepted


# ---- 43 Find the magic index -----------------------------------------------------------------------
# Approach: the numbers are different whole numbers in ascending order, so each is at least one bigger than the one before and numbers[i] - i never decreases. Binary search on that difference: at mid, if numbers[mid] == mid it is magic; if numbers[mid] < mid the difference is
# negative, so any magic position is to the RIGHT; if numbers[mid] > mid it is to the LEFT. At most one position is magic.
def find_magic_index(sorted_numbers):
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] == mid:
            return mid
        if sorted_numbers[mid] < mid:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_magic_index([-10, -3, 2, 5, 9]) == 2 and find_magic_index([-5, -1, 1, 3, 10]) == 3 and find_magic_index([0, 3, 8]) == 0 and find_magic_index([1, 2, 5, 8]) == -1 and find_magic_index([]) == -1 and find_magic_index([-3, -2, -1, 0, 5, 6, 7]) == -1 and find_magic_index([-9, 2, 3, 9]) == -1


# ---- 44 Search across two pages -----------------------------------------------------------------------
# Approach: the two pages form one sorted list, but they must not be joined (no concatenation, spread or slice: that copies). Do binary search over the COMBINED positions 0 .. n1 + n2 - 1 and read the item at position p from where it lives: first_page[p] when
# p < len(first_page), otherwise second_page[p - len(first_page)]. O(1) extra space.
def find_across_pages(first_page, second_page, target):
    split = len(first_page)
    low = 0
    high = split + len(second_page) - 1
    while low <= high:
        mid = low + (high - low) // 2
        value = first_page[mid] if mid < split else second_page[mid - split]
        if value == target:
            return mid
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


assert find_across_pages([2, 5, 9], [14, 20, 27, 35], 20) == 4 and find_across_pages([2, 5, 9], [14, 20, 27, 35], 9) == 2 and find_across_pages([2, 5, 9], [14, 20, 27, 35], 35) == 6 and find_across_pages([2, 5, 9], [14, 20, 27, 35], 10) == -1
assert find_across_pages([], [4, 6], 6) == 1 and find_across_pages([1, 2], [], 2) == 1 and find_across_pages([], [], 1) == -1 and find_across_pages([2, 5, 9], [14, 20, 27, 35], 14) == 3


# ---- 45 Search a sorted list with blank slots --------------------------------------------------------------
# Approach: deleted records left blank slots ('') in an otherwise alphabetical list. When the probe lands on a blank, look OUTWARD from it for the nearest filled slot inside low..high (right first, then left, one step further each time) and use that slot as the probe. If every slot in
# low..high is blank, the word is not there. Then the normal three-way decision (found, go right, go left) applies to the filled slot.
def find_in_sparse_list(sparse_words, word):
    low = 0
    high = len(sparse_words) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if sparse_words[mid] == "":
            left = mid - 1
            right = mid + 1
            found = False
            while not found and (left >= low or right <= high):
                if right <= high and sparse_words[right] != "":
                    mid = right
                    found = True
                elif left >= low and sparse_words[left] != "":
                    mid = left
                    found = True
                else:
                    left -= 1
                    right += 1
            if not found:
                return -1
        if sparse_words[mid] == word:
            return mid
        if sparse_words[mid] < word:
            low = mid + 1
        else:
            high = mid - 1
    return -1


archive = ["apple", "", "", "dog", "", "fig", "", "ice"]
assert find_in_sparse_list(archive, "fig") == 5 and find_in_sparse_list(archive, "ice") == 7 and find_in_sparse_list(archive, "cat") == -1 and find_in_sparse_list(["", "b", ""], "b") == 1 and find_in_sparse_list(["", "", ""], "a") == -1 and find_in_sparse_list([], "a") == -1
assert find_in_sparse_list(archive, "apple") == 0 and find_in_sparse_list(archive, "zebra") == -1 and find_in_sparse_list(archive, "dog") == 3


# ---- 46 Average probes for a hit ------------------------------------------------------------------------
# Approach: the worst case is floor(log2 n) + 1 probes, but a typical successful search is cheaper: about half of the items sit at the deepest level, a quarter one level up, and so on. Build the list 0..size - 1, search for EVERY value (inclusive range, lower middle),
# add up the probes and divide by the size, rounded to two decimals (rounded half up with floor(x * 100 + 0.5): Python's round() rounds halves to the even digit, which would turn 2.625 into 2.62). Size 0 gives total 0 and average 0.
def average_probes_for_hits(size):
    numbers = list(range(size))
    total = 0
    for target in numbers:
        low = 0
        high = size - 1
        while low <= high:
            mid = low + (high - low) // 2
            total += 1
            if numbers[mid] == target:
                break
            if numbers[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
    average = 0 if size == 0 else int((total / size) * 100 + 0.5) / 100
    return {"total": total, "average": average}


assert average_probes_for_hits(0) == {"total": 0, "average": 0} and average_probes_for_hits(1) == {"total": 1, "average": 1} and average_probes_for_hits(3) == {"total": 5, "average": 1.67} and average_probes_for_hits(7) == {"total": 17, "average": 2.43} and average_probes_for_hits(8) == {"total": 21, "average": 2.63}
assert average_probes_for_hits(7)["total"] == 1 * 1 + 2 * 2 + 4 * 3  # 1 item at depth 1, 2 at depth 2, 4 at depth 3


# ---- 47 Find a release by version number ----------------------------------------------------------------
# Approach: as plain strings '1.10.0' < '1.9.3' is true (the character '1' comes before '9'), so ordinary string comparison sends the search the wrong way. Compare part by part as NUMBERS: split on '.', convert each part to an int and compare major, then minor, then patch.
# The search then uses this comparison instead of < and ==.
def compare_versions(a, b):
    parts_a = a.split(".")
    parts_b = b.split(".")
    for index in range(max(len(parts_a), len(parts_b))):
        number_a = int(parts_a[index]) if index < len(parts_a) else 0
        number_b = int(parts_b[index]) if index < len(parts_b) else 0
        if number_a != number_b:
            return -1 if number_a < number_b else 1
    return 0


def find_release(releases, version):
    low = 0
    high = len(releases) - 1
    while low <= high:
        mid = low + (high - low) // 2
        order = compare_versions(releases[mid], version)
        if order == 0:
            return mid
        if order < 0:
            low = mid + 1
        else:
            high = mid - 1
    return -1


release_list = ["1.0.0", "1.2.0", "1.9.3", "1.10.0", "2.0.1"]
assert find_release(release_list, "1.10.0") == 3 and find_release(release_list, "1.9.3") == 2 and find_release(release_list, "1.3.0") == -1 and find_release(release_list, "2.0.1") == 4 and find_release([], "1.0.0") == -1 and find_release(release_list, "1.0.0") == 0
assert "1.10.0" < "1.9.3" and compare_versions("1.10.0", "1.9.3") == 1  # plain strings get it wrong, the numeric comparison does not


# ---- 48 Reuse the range for sorted queries --------------------------------------------------------------
# Approach: queries arrive in ascending order with no repeats, so everything before the previous answer is smaller than every later query: searching it again is wasted work. Keep a `start`: each search begins at low = start. After a hit the next search can start just past it (position + 1);
# after a miss the loop's final `low` is the insertion slot, also a safe start. The high end stays at the end of the list. Count the probes over all the queries.
def lookup_sorted_queries(sorted_numbers, sorted_queries):
    positions = []
    probes = 0
    start = 0
    for query in sorted_queries:
        low = start
        high = len(sorted_numbers) - 1
        found_at = -1
        while low <= high and found_at == -1:
            mid = low + (high - low) // 2
            probes += 1
            if sorted_numbers[mid] == query:
                found_at = mid
            elif sorted_numbers[mid] < query:
                low = mid + 1
            else:
                high = mid - 1
        positions.append(found_at)
        start = low if found_at == -1 else found_at + 1
    return {"positions": positions, "probes": probes}


assert lookup_sorted_queries(nine, [5, 14, 30, 54]) == {"positions": [1, 3, -1, 8], "probes": 9} and lookup_sorted_queries([2, 5], [5, 9, 12]) == {"positions": [1, -1, -1], "probes": 2} and lookup_sorted_queries([], [1]) == {"positions": [-1], "probes": 0}
assert lookup_sorted_queries(nine, []) == {"positions": [], "probes": 0} and lookup_sorted_queries(nine, [1, 3]) == {"positions": [-1, -1], "probes": 6}


# ---- 49 A search you can step through --------------------------------------------------------------------
# Approach: a visualiser wants to run binary search one pass at a time, so the state of the search becomes the fields of an object: low, high, probes, position (-1 until found) and status ('searching', 'found' or 'missing'; an empty list is 'missing' at once). step() does ONE pass
# if the status is still 'searching' (otherwise nothing changes) and returns the status; run_to_end() steps until finished and returns the position.
class SearchStepper:
    def __init__(self, sorted_numbers, target):
        self.sorted_numbers = sorted_numbers
        self.target = target
        self.low = 0
        self.high = len(sorted_numbers) - 1
        self.probes = 0
        self.position = -1
        self.status = "searching" if len(sorted_numbers) > 0 else "missing"

    def step(self):
        if self.status != "searching":
            return self.status
        mid = self.low + (self.high - self.low) // 2
        self.probes += 1
        if self.sorted_numbers[mid] == self.target:
            self.position = mid
            self.status = "found"
        elif self.sorted_numbers[mid] < self.target:
            self.low = mid + 1
        else:
            self.high = mid - 1
        if self.status == "searching" and self.low > self.high:
            self.status = "missing"
        return self.status

    def run_to_end(self):
        while self.status == "searching":
            self.step()
        return self.position


stepper = SearchStepper([2, 5, 9, 14, 20], 14)
assert stepper.step() == "searching" and stepper.low == 3 and stepper.high == 4 and stepper.step() == "found" and stepper.position == 3 and stepper.probes == 2 and stepper.step() == "found" and stepper.probes == 2
missing_stepper = SearchStepper([2, 5, 9], 6)
assert missing_stepper.run_to_end() == -1 and missing_stepper.status == "missing" and missing_stepper.probes == 2 and SearchStepper([], 1).status == "missing" and SearchStepper([], 1).run_to_end() == -1 and SearchStepper([2, 5, 9], 2).run_to_end() == 0


# ---- 50 Sorted contact book ---------------------------------------------------------------------------
# Approach: keep the contacts sorted by name and find names with binary search. One helper returns the slot (position, or the insertion position) and whether the name was found. save: found means update the phone ('updated'), otherwise insert at the slot ('added'). lookup reads
# the phone or None; remove deletes the entry (False if it was not there); count and names read the sorted entries. Names are compared with < and == (case matters).
class ContactBook:
    def __init__(self):
        self.entries = []

    def slot_of(self, name):
        low = 0
        high = len(self.entries) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if self.entries[mid]["name"] == name:
                return mid, True
            if self.entries[mid]["name"] < name:
                low = mid + 1
            else:
                high = mid - 1
        return low, False

    def save(self, name, phone):
        slot, found = self.slot_of(name)
        if found:
            self.entries[slot]["phone"] = phone
            return "updated"
        self.entries.insert(slot, {"name": name, "phone": phone})
        return "added"

    def lookup(self, name):
        slot, found = self.slot_of(name)
        return self.entries[slot]["phone"] if found else None

    def remove(self, name):
        slot, found = self.slot_of(name)
        if not found:
            return False
        del self.entries[slot]
        return True

    def count(self):
        return len(self.entries)

    def names(self):
        return [entry["name"] for entry in self.entries]


book = ContactBook()
assert book.save("Mira", "555-0102") == "added" and book.save("Asha", "555-0101") == "added" and book.save("Zed", "555-0109") == "added" and book.save("Mira", "555-0199") == "updated"
assert book.lookup("Mira") == "555-0199" and book.lookup("Bob") is None and book.names() == ["Asha", "Mira", "Zed"] and book.remove("Asha") is True and book.remove("Asha") is False and book.count() == 2
assert ContactBook().lookup("x") is None and ContactBook().remove("x") is False and book.save("Bob", "1") == "added" and book.names() == ["Bob", "Mira", "Zed"] and book.save("alice", "2") == "added" and book.names() == ["Bob", "Mira", "Zed", "alice"]

print("OK")
