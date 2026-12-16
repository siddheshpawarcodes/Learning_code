"""
PYTHON SOLUTIONS: Elementary Sorts (all 50 practice problems)

JavaScript course, Phase 6, topic 4. The problems are in 06-searching-and-sorting/04-elementary-sorts/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (bubbleSortAscending -> bubble_sort_ascending). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "comparisons", "swaps", "score", "grade" stay as written).

The three elementary sorts, in one line each:
  BUBBLE     walk the array, swap every neighbouring pair that is out of order; the biggest item sinks to the end on each pass.
  SELECTION  for each place from the front, find the smallest waiting item and swap it into that place.
  INSERTION  pick up each item in turn, slide the bigger items on its left one place right, and put it down in the gap.
Python has `list.sort()` and `sorted()` (a fast stable sort called Timsort); the problems ask for the sorts themselves, so every solution here is hand-written
with no call to them (a few asserts use `sorted` only to CHECK a result). A swap is the one-line `items[i], items[j] = items[j], items[i]`.
"""


# ---- 01 One bubble pass --------------------------------------------------------------------------------
# Approach: one pass walks once from the front and compares every neighbouring pair (items[i], items[i + 1]), swapping the pair when the left item is bigger; so the biggest item of the array ends at the end. It changes the list in place and returns the number of swaps.
def bubble_one_pass(items):
    swaps = 0
    for index in range(len(items) - 1):
        if items[index] > items[index + 1]:
            items[index], items[index + 1] = items[index + 1], items[index]
            swaps += 1
    return swaps


one_pass = [5, 1, 4, 2, 8]
assert bubble_one_pass(one_pass) == 3 and one_pass == [1, 4, 2, 5, 8]
sorted_already = [1, 2, 3]
assert bubble_one_pass(sorted_already) == 0 and sorted_already == [1, 2, 3] and bubble_one_pass([]) == 0 and bubble_one_pass([7]) == 0


# ---- 02 Trace the passes ----------------------------------------------------------------------------
# Approach: a PLAIN bubble sort makes exactly n - 1 passes, and pass p (counting from 0) compares the pairs only up to index n - 2 - p, because the last p items are already in place. Work on a copy and append a COPY of it after every pass (a snapshot must not change when a later pass runs). Fewer than two items: no passes.
def bubble_pass_snapshots(items):
    work = list(items)
    snapshots = []
    for pass_number in range(len(work) - 1):
        for index in range(len(work) - 1 - pass_number):
            if work[index] > work[index + 1]:
                work[index], work[index + 1] = work[index + 1], work[index]
        snapshots.append(list(work))
    return snapshots


assert bubble_pass_snapshots([5, 1, 4, 2, 8]) == [[1, 4, 2, 5, 8], [1, 2, 4, 5, 8], [1, 2, 4, 5, 8], [1, 2, 4, 5, 8]] and bubble_pass_snapshots([2, 1]) == [[1, 2]] and bubble_pass_snapshots([7]) == [] and bubble_pass_snapshots([]) == []
snapshots = bubble_pass_snapshots([3, 2, 1])
assert snapshots == [[2, 1, 3], [1, 2, 3]] and snapshots[0] is not snapshots[1]


# ---- 03 Plain bubble sort ------------------------------------------------------------------------------
# Approach: n - 1 passes; each pass compares neighbours only up to the unfinished part, because every pass finishes one more item at the end. Work in place and return the same list.
def bubble_sort_ascending(items):
    for pass_number in range(len(items) - 1):
        for index in range(len(items) - 1 - pass_number):
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
    return items


array = [5, 1, 4, 2, 8]
assert bubble_sort_ascending(array) == [1, 2, 4, 5, 8] and bubble_sort_ascending(array) is array and bubble_sort_ascending([3, 3, 1]) == [1, 3, 3] and bubble_sort_ascending([]) == []
assert bubble_sort_ascending([9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == list(range(10))


# ---- 04 Largest first bubble ----------------------------------------------------------------------------
# Approach: the same passes with the test flipped: a pair is out of order when the LEFT item is SMALLER, so each pass now carries the smallest item of the unfinished part to the end. Swap only on a strict "smaller", so equal items keep their relative order.
def bubble_sort_descending(items):
    for pass_number in range(len(items) - 1):
        for index in range(len(items) - 1 - pass_number):
            if items[index] < items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
    return items


assert bubble_sort_descending([3, 9, 4]) == [9, 4, 3] and bubble_sort_descending([1, 2, 2, 1]) == [2, 2, 1, 1] and bubble_sort_descending([5]) == [5] and bubble_sort_descending([]) == []


# ---- 05 Fix the lost value -------------------------------------------------------------------------
# Approach: the learner's swap was `items[j] = items[j + 1]; items[j + 1] = items[j]`: the first line overwrites the left value, so the second line copies the NEW value back and the old left value is lost (3, 1, 2 became 1, 1, 2). A swap needs a spare variable that holds the left value first: temp = items[j]; items[j] = items[j + 1]; items[j + 1] = temp.
# (Python's tuple assignment does this for you in one line: it builds the pair of new values before assigning either.)
def repair_bubble_swap(items):
    for pass_number in range(len(items) - 1):
        for index in range(len(items) - 1 - pass_number):
            if items[index] > items[index + 1]:
                temp = items[index]
                items[index] = items[index + 1]
                items[index + 1] = temp
    return items


assert repair_bubble_swap([3, 1, 2]) == [1, 2, 3] and repair_bubble_swap([4, 2, 2, 1]) == [1, 2, 2, 4] and repair_bubble_swap([]) == []
lossy = [3, 1, 2]
lossy[0] = lossy[1]
lossy[1] = lossy[0]
assert lossy == [1, 1, 2]  # the broken swap loses the 3


# ---- 06 Index of the smallest -------------------------------------------------------------------------
# Approach: the key step of selection sort: where is the smallest WAITING item? Start with the item at `start` as the smallest so far, look at every later item and replace it only when an item is strictly smaller (so a tie keeps the FIRST). A start that is not a valid place gives -1. (Built in: min(range(start, n), key=items.__getitem__).)
def index_of_smallest(items, start):
    if start < 0 or start >= len(items):
        return -1
    smallest = start
    for index in range(start + 1, len(items)):
        if items[index] < items[smallest]:
            smallest = index
    return smallest


assert index_of_smallest([29, 10, 14, 37, 13], 0) == 1 and index_of_smallest([29, 10, 14, 37, 13], 2) == 4 and index_of_smallest([4, 2, 2, 5], 0) == 1 and index_of_smallest([1, 2], 2) == -1 and index_of_smallest([], 0) == -1 and index_of_smallest([5], 0) == 0


# ---- 07 Plain selection sort ---------------------------------------------------------------------------
# Approach: for each place from the front, find the smallest of the waiting items (the places from there to the end) and swap it into that place; after place p the first p + 1 items are final. Work in place and return the same list.
def selection_sort_ascending(items):
    for place in range(len(items) - 1):
        smallest = place
        for index in range(place + 1, len(items)):
            if items[index] < items[smallest]:
                smallest = index
        items[place], items[smallest] = items[smallest], items[place]
    return items


assert selection_sort_ascending([29, 10, 14, 37, 13]) == [10, 13, 14, 29, 37] and selection_sort_ascending([3, 1, 3, 1]) == [1, 1, 3, 3] and selection_sort_ascending([]) == [] and selection_sort_ascending([2]) == [2]


# ---- 08 Selection from the back -----------------------------------------------------------------------
# Approach: selection sort can also fill the array from the BACK: for each end place (from the last one down), find the LARGEST item in the unfinished front part 0..end and swap it into the end place.
def selection_sort_from_back(items):
    for end in range(len(items) - 1, 0, -1):
        largest = 0
        for index in range(1, end + 1):
            if items[index] > items[largest]:
                largest = index
        items[end], items[largest] = items[largest], items[end]
    return items


assert selection_sort_from_back([4, 1, 3, 2]) == [1, 2, 3, 4] and selection_sort_from_back([2, 2, 1]) == [1, 2, 2] and selection_sort_from_back([]) == [] and selection_sort_from_back([9, 1]) == [1, 9]


# ---- 09 Insert one value ------------------------------------------------------------------------------
# Approach: the list is already sorted; one new value arrives. Grow the list by one slot, then walk a gap from the end towards the front: while the item on the left of the gap is BIGGER than the value (strictly, so the new value lands AFTER equal ones), shift it one place right. Drop the value in the gap and return its index.
def insert_into_sorted(sorted_items, value):
    sorted_items.append(value)
    slot = len(sorted_items) - 1
    while slot > 0 and sorted_items[slot - 1] > value:
        sorted_items[slot] = sorted_items[slot - 1]
        slot -= 1
    sorted_items[slot] = value
    return slot


a = [2, 4, 6]
assert insert_into_sorted(a, 5) == 2 and a == [2, 4, 5, 6]
b = [2, 4, 6]
assert insert_into_sorted(b, 9) == 3 and b == [2, 4, 6, 9]
c = [2, 4]
assert insert_into_sorted(c, 2) == 1 and c == [2, 2, 4]
d = []
assert insert_into_sorted(d, 1) == 0 and d == [1] and insert_into_sorted([2, 4], 1) == 0


# ---- 10 Plain insertion sort ---------------------------------------------------------------------------
# Approach: pick up each item from place 1 onwards (place 0 alone is trivially sorted), slide the bigger items on its left one place right, and put the item down in the gap. After picking up place p the first p + 1 items are sorted (but not final: later items may belong between them).
def insertion_sort_ascending(items):
    for next_place in range(1, len(items)):
        value = items[next_place]
        slot = next_place
        while slot > 0 and items[slot - 1] > value:
            items[slot] = items[slot - 1]
            slot -= 1
        items[slot] = value
    return items


assert insertion_sort_ascending([12, 11, 13, 5, 6]) == [5, 6, 11, 12, 13] and insertion_sort_ascending([3, 3, 1]) == [1, 3, 3] and insertion_sort_ascending([]) == [] and insertion_sort_ascending([1]) == [1]


# ---- 11 Order checker -----------------------------------------------------------------------------
# Approach: before sorting, ask whether the array is already in order. Walk the neighbouring pairs and return the index of the left item of the FIRST pair with items[i] > items[i + 1]; equal neighbours are fine. Stop as soon as the answer is known; -1 means ascending. Do not change the list.
def first_bad_pair(items):
    for index in range(len(items) - 1):
        if items[index] > items[index + 1]:
            return index
    return -1


assert first_bad_pair([1, 3, 2, 4]) == 1 and first_bad_pair([1, 2, 2, 3]) == -1 and first_bad_pair([5, 1]) == 0 and first_bad_pair([]) == -1 and first_bad_pair([7]) == -1 and first_bad_pair([1, 2, 3, 2]) == 2


# ---- 12 Fix the wrong start ---------------------------------------------------------------------------
# Approach: the search for the smallest waiting item started at 0 (`smallest_index = 0`) on every step, so after the first step it kept finding the already placed items again and the swap undid the work. The search for place `start` must begin AT `start`: smallest_index = start.
def repair_selection_start(items):
    for start in range(len(items) - 1):
        smallest_index = start
        for index in range(start + 1, len(items)):
            if items[index] < items[smallest_index]:
                smallest_index = index
        items[start], items[smallest_index] = items[smallest_index], items[start]
    return items


assert repair_selection_start([3, 1, 2]) == [1, 2, 3] and repair_selection_start([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5] and repair_selection_start([]) == []


# ---- 13 Fix the missing placement -------------------------------------------------------------------
# Approach: the shifting loop opened a gap (slid bigger items right), but nothing put the picked-up item into it, so the slots kept the shifted copies: [3, 1, 2] became [3, 3, 3]. Add the missing line after the loop: items[slot] = value.
def repair_insertion_placement(items):
    for next_place in range(1, len(items)):
        value = items[next_place]
        slot = next_place
        while slot > 0 and items[slot - 1] > value:
            items[slot] = items[slot - 1]
            slot -= 1
        items[slot] = value
    return items


assert repair_insertion_placement([3, 1, 2]) == [1, 2, 3] and repair_insertion_placement([2, 1]) == [1, 2] and repair_insertion_placement([]) == []


# ---- 14 Words A to Z -------------------------------------------------------------------------------
# Approach: the sorts work on strings too, because < and > compare strings by character code: every capital letter comes before every small letter, which is the expected behaviour here. Insertion sort, in place, returning the same list.
def sort_words_alphabetically(words):
    for next_place in range(1, len(words)):
        word = words[next_place]
        slot = next_place
        while slot > 0 and words[slot - 1] > word:
            words[slot] = words[slot - 1]
            slot -= 1
        words[slot] = word
    return words


assert sort_words_alphabetically(["pear", "apple", "fig"]) == ["apple", "fig", "pear"] and sort_words_alphabetically(["b", "B", "a", "A"]) == ["A", "B", "a", "b"] and sort_words_alphabetically([]) == []


# ---- 15 Case-blind alphabet ----------------------------------------------------------------------------
# Approach: sort by the LOWER-case form but leave each word spelled as it was. Words that differ only in case must keep the order they had in the input, so use a STABLE sort: insertion sort with a strict > on the lower-case forms (an equal word is not shifted past). (Built in: words.sort(key=str.lower), also stable.)
def sort_words_case_blind(words):
    for next_place in range(1, len(words)):
        word = words[next_place]
        slot = next_place
        while slot > 0 and words[slot - 1].lower() > word.lower():
            words[slot] = words[slot - 1]
            slot -= 1
        words[slot] = word
    return words


assert sort_words_case_blind(["pear", "Apple", "fig", "apple"]) == ["Apple", "apple", "fig", "pear"] and sort_words_case_blind(["b", "B", "a"]) == ["a", "b", "B"] and sort_words_case_blind([]) == [] and sort_words_case_blind(["apple", "Apple"]) == ["apple", "Apple"]


# ---- 16 Scoreboard by score ---------------------------------------------------------------------------
# Approach: selection sort on the "score" field, highest first: for each place find the player with the highest score among the waiting players and swap the WHOLE player dict into place (never just the scores, or the names would stay with the wrong scores).
def rank_by_score(players):
    for place in range(len(players) - 1):
        best = place
        for index in range(place + 1, len(players)):
            if players[index]["score"] > players[best]["score"]:
                best = index
        players[place], players[best] = players[best], players[place]
    return players


assert rank_by_score([{"name": "Ana", "score": 30}, {"name": "Ben", "score": 50}, {"name": "Cy", "score": 40}]) == [{"name": "Ben", "score": 50}, {"name": "Cy", "score": 40}, {"name": "Ana", "score": 30}] and rank_by_score([{"name": "Dee", "score": 7}]) == [{"name": "Dee", "score": 7}] and rank_by_score([]) == []


# ---- 17 Plain bubble cost -----------------------------------------------------------------------------
# Approach: run the PLAIN bubble sort (n - 1 passes, each stopping before the finished tail, no early exit) on a copy, counting every test "is the left item bigger?" as a comparison and every exchange as a swap. The comparisons are always n * (n - 1) / 2; the swaps depend on how scrambled the input is (the number of inversions).
def plain_bubble_cost(items):
    work = list(items)
    comparisons = 0
    swaps = 0
    for pass_number in range(len(work) - 1):
        for index in range(len(work) - 1 - pass_number):
            comparisons += 1
            if work[index] > work[index + 1]:
                work[index], work[index + 1] = work[index + 1], work[index]
                swaps += 1
    return {"comparisons": comparisons, "swaps": swaps}


original = [3, 1, 2]
assert plain_bubble_cost(original) == {"comparisons": 3, "swaps": 2} and original == [3, 1, 2] and plain_bubble_cost([1, 2, 3, 4]) == {"comparisons": 6, "swaps": 0} and plain_bubble_cost([4, 3, 2, 1]) == {"comparisons": 6, "swaps": 6} and plain_bubble_cost([]) == {"comparisons": 0, "swaps": 0}


# ---- 18 Selection swap count ---------------------------------------------------------------------------
# Approach: selection sort on a copy. A comparison is one test "is items[index] smaller than the smallest so far?" (n * (n - 1) / 2 in all, whatever the input). Count a swap only when the smallest item is NOT already in its place: selection sort makes at most n - 1 swaps, far fewer than bubble sort.
def selection_cost(items):
    work = list(items)
    comparisons = 0
    swaps = 0
    for place in range(len(work) - 1):
        smallest = place
        for index in range(place + 1, len(work)):
            comparisons += 1
            if work[index] < work[smallest]:
                smallest = index
        if smallest != place:
            work[place], work[smallest] = work[smallest], work[place]
            swaps += 1
    return {"comparisons": comparisons, "swaps": swaps}


assert selection_cost([29, 10, 14, 37, 13]) == {"comparisons": 10, "swaps": 3} and selection_cost([1, 2, 3, 4, 5]) == {"comparisons": 10, "swaps": 0} and selection_cost([5, 4, 3, 2, 1]) == {"comparisons": 10, "swaps": 2} and selection_cost([2, 1]) == {"comparisons": 1, "swaps": 1} and selection_cost([]) == {"comparisons": 0, "swaps": 0}


# ---- 19 Landing spots ---------------------------------------------------------------------------------
# Approach: run insertion sort on a copy and, for next place = 1, 2, ..., record the place where the picked-up item LANDED (the slot where the sliding stopped). The first item is never picked up, so the result has n - 1 entries. A strict > when shifting stops the item behind an equal one.
def landing_spots(items):
    work = list(items)
    spots = []
    for next_place in range(1, len(work)):
        value = work[next_place]
        slot = next_place
        while slot > 0 and work[slot - 1] > value:
            work[slot] = work[slot - 1]
            slot -= 1
        work[slot] = value
        spots.append(slot)
    return spots


assert landing_spots([12, 11, 13, 5, 6]) == [0, 2, 0, 1] and landing_spots([1, 2, 3]) == [1, 2] and landing_spots([3, 2, 1]) == [0, 0] and landing_spots([]) == [] and landing_spots([2, 2, 2]) == [1, 2]


# ---- 20 Leave the input alone -------------------------------------------------------------------------
# Approach: copy the list first (list(items) makes a new list with the same numbers), insertion-sort the COPY and return it: the caller's list keeps its order and the result is a different list.
def sorted_copy_by_insertion(items):
    result = list(items)
    for next_place in range(1, len(result)):
        value = result[next_place]
        slot = next_place
        while slot > 0 and result[slot - 1] > value:
            result[slot] = result[slot - 1]
            slot -= 1
        result[slot] = value
    return result


given = [3, 1, 2]
assert sorted_copy_by_insertion(given) == [1, 2, 3] and given == [3, 1, 2] and sorted_copy_by_insertion([2, 2, 1]) == [1, 2, 2]
empty = []
assert sorted_copy_by_insertion(empty) == [] and sorted_copy_by_insertion(empty) is not empty


# ---- 21 Bubble with early exit ------------------------------------------------------------------------
# Approach: plain bubble sort keeps walking even when the array is already sorted. Remember whether a pass made any swap; a pass WITHOUT a swap means every neighbouring pair is in order, so stop. Each pass still stops before the finished tail, and there are never more than n - 1 passes. Return the number of passes made, INCLUDING the
# last pass that found nothing to swap (so an already sorted array of 2 or more items needs 1 pass; 0 or 1 items need none).
def bubble_sort_early_exit(items):
    passes = 0
    for pass_number in range(len(items) - 1):
        swapped = False
        for index in range(len(items) - 1 - pass_number):
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
                swapped = True
        passes += 1
        if not swapped:
            break
    return passes


assert bubble_sort_early_exit([1, 2, 3, 4]) == 1 and bubble_sort_early_exit([2, 1, 3, 4]) == 2 and bubble_sort_early_exit([4, 3, 2, 1]) == 3 and bubble_sort_early_exit([1]) == 0 and bubble_sort_early_exit([]) == 0
early = [5, 1, 4, 2, 8]
assert bubble_sort_early_exit(early) == 3 and early == [1, 2, 4, 5, 8]


# ---- 22 Shrinking passes ------------------------------------------------------------------------------
# Approach: run an early-exit bubble sort on a copy twice. fullWalk: every pass compares all n - 1 neighbouring pairs. shrinking: pass p compares only the first n - 1 - p pairs, because the last p items are already in place. Both stop after a pass with no swap (and make at most n - 1 passes); the difference is the saved comparisons.
def shrinking_savings(items):
    def comparisons_of(shrink):
        work = list(items)
        comparisons = 0
        for pass_number in range(len(work) - 1):
            swapped = False
            limit = len(work) - 1 - pass_number if shrink else len(work) - 1
            for index in range(limit):
                comparisons += 1
                if work[index] > work[index + 1]:
                    work[index], work[index + 1] = work[index + 1], work[index]
                    swapped = True
            if not swapped:
                break
        return comparisons

    return {"fullWalk": comparisons_of(False), "shrinking": comparisons_of(True)}


assert shrinking_savings([5, 1, 4, 2, 8]) == {"fullWalk": 12, "shrinking": 9} and shrinking_savings([3, 2, 1]) == {"fullWalk": 4, "shrinking": 3} and shrinking_savings([1, 2, 3]) == {"fullWalk": 2, "shrinking": 2} and shrinking_savings([]) == {"fullWalk": 0, "shrinking": 0}


# ---- 23 Selection sort reorders ties ---------------------------------------------------------------
# Approach: selection sort swaps an item over a LONG distance, so it can jump over an equal item and change the order of ties (it is not stable). Run plain selection sort on a copy by key ascending (a strict < so the first smallest wins, and swap the smallest into place `start`), then return the tags in the final order. With A2, B2, C1 the long swap
# C <-> A leaves B before A: the tags come out C, B, A.
def tags_after_selection(records):
    work = list(records)
    for start in range(len(work) - 1):
        smallest = start
        for index in range(start + 1, len(work)):
            if work[index]["key"] < work[smallest]["key"]:
                smallest = index
        work[start], work[smallest] = work[smallest], work[start]
    return [record["tag"] for record in work]


assert tags_after_selection([{"tag": "A", "key": 2}, {"tag": "B", "key": 2}, {"tag": "C", "key": 1}]) == ["C", "B", "A"] and tags_after_selection([{"tag": "X", "key": 1}, {"tag": "Y", "key": 2}, {"tag": "Z", "key": 2}]) == ["X", "Y", "Z"] and tags_after_selection([]) == []


# ---- 24 Fix the unstable insertion ----------------------------------------------------------------------
# Approach: the shifting test was `students[slot - 1]["grade"] >= student["grade"]`: with >= the picked-up student slides past an EQUAL grade, so ties end up in reverse order. Use a strict >: an equal grade is not shifted, so the new student stops behind it and ties keep their original order (insertion sort is stable with >).
def repair_stable_insertion(students):
    for next_place in range(1, len(students)):
        student = students[next_place]
        slot = next_place
        while slot > 0 and students[slot - 1]["grade"] > student["grade"]:
            students[slot] = students[slot - 1]
            slot -= 1
        students[slot] = student
    return students


assert [s["name"] for s in repair_stable_insertion([{"name": "Ana", "grade": 2}, {"name": "Cy", "grade": 2}, {"name": "Ben", "grade": 1}])] == ["Ben", "Ana", "Cy"] and [s["name"] for s in repair_stable_insertion([{"name": "A", "grade": 1}, {"name": "B", "grade": 1}])] == ["A", "B"] and repair_stable_insertion([]) == []


# ---- 25 Stability probe -----------------------------------------------------------------------------
# Approach: a sort is STABLE when equal keys keep their original order. Build a fixed array of 8 records with keys [3, 1, 3, 2, 1, 3, 2, 1], each tagged with its original index as `position`, run the function under test on it (in place), then check two things: the keys are in ascending order, and for every pair of equal keys the positions
# are in ascending order too. Also check that no record was lost or invented (the positions are still exactly 0..7), so a function that does nothing, or that drops records, gives False.
def is_stable_sort(sort_function):
    keys = [3, 1, 3, 2, 1, 3, 2, 1]
    records = [{"key": key, "position": position} for position, key in enumerate(keys)]
    sort_function(records)
    if len(records) != len(keys):
        return False
    if sorted(record["position"] for record in records) != list(range(len(keys))):
        return False
    for index in range(len(records) - 1):
        left = records[index]
        right = records[index + 1]
        if left["key"] > right["key"]:
            return False
        if left["key"] == right["key"] and left["position"] > right["position"]:
            return False
    return True


def insertion_sort_by_key(records):
    for next_place in range(1, len(records)):
        record = records[next_place]
        slot = next_place
        while slot > 0 and records[slot - 1]["key"] > record["key"]:
            records[slot] = records[slot - 1]
            slot -= 1
        records[slot] = record


def selection_sort_by_key(records):
    for start in range(len(records) - 1):
        smallest = start
        for index in range(start + 1, len(records)):
            if records[index]["key"] < records[smallest]["key"]:
                smallest = index
        records[start], records[smallest] = records[smallest], records[start]


def do_nothing(records):
    return None


def drops_a_record(records):
    insertion_sort_by_key(records)
    records.pop()


assert is_stable_sort(insertion_sort_by_key) is True and is_stable_sort(selection_sort_by_key) is False and is_stable_sort(do_nothing) is False and is_stable_sort(drops_a_record) is False and is_stable_sort(lambda records: records.sort(key=lambda record: record["key"])) is True

# ---- 26 Insertion sort with a comparator -------------------------------------------------------------------
# Approach: one insertion sort can order numbers, words and dicts if it asks a COMPARATOR which of two items belongs first. A left item (already in the sorted part) is out of order when compare(left, picked_up) > 0, so it is shifted right; the comparator is what changes between ascending, descending, by length... (Built in: sorted(items, key=functools.cmp_to_key(compare)).)
def insertion_sort_with(items, compare):
    for next_place in range(1, len(items)):
        value = items[next_place]
        slot = next_place
        while slot > 0 and compare(items[slot - 1], value) > 0:
            items[slot] = items[slot - 1]
            slot -= 1
        items[slot] = value
    return items


assert insertion_sort_with([3, 1, 2], lambda a, b: a - b) == [1, 2, 3] and insertion_sort_with([3, 1, 2], lambda a, b: b - a) == [3, 2, 1] and insertion_sort_with(["pear", "fig", "plum"], lambda a, b: len(a) - len(b)) == ["fig", "pear", "plum"] and insertion_sort_with([], lambda a, b: a - b) == []


# ---- 27 Sort by absolute value ---------------------------------------------------------------------------
# Approach: a STABLE insertion sort with abs(...) as the key: a strict > means a number with the same absolute value is not shifted past, so -3 stays before 3 if it came first.
def sort_by_absolute(numbers):
    for next_place in range(1, len(numbers)):
        value = numbers[next_place]
        slot = next_place
        while slot > 0 and abs(numbers[slot - 1]) > abs(value):
            numbers[slot] = numbers[slot - 1]
            slot -= 1
        numbers[slot] = value
    return numbers


assert sort_by_absolute([3, -1, -3, 2]) == [-1, 2, 3, -3] and sort_by_absolute([-2, 2, -2]) == [-2, 2, -2] and sort_by_absolute([0, -1, 1]) == [0, -1, 1] and sort_by_absolute([]) == [] and sort_by_absolute([-5, 4, -3, 2, -1]) == [-1, 2, -3, 4, -5]


# ---- 28 Keep the pair together ------------------------------------------------------------------------
# Approach: two parallel lists must stay aligned: names[i] belongs to scores[i]. Insertion-sort the scores and make EVERY move in the names list too (the shift and the placement). Nothing is returned: both lists are changed in place.
def sort_scores_with_names(scores, names):
    for next_place in range(1, len(scores)):
        score = scores[next_place]
        name = names[next_place]
        slot = next_place
        while slot > 0 and scores[slot - 1] > score:
            scores[slot] = scores[slot - 1]
            names[slot] = names[slot - 1]
            slot -= 1
        scores[slot] = score
        names[slot] = name


scores = [30, 10, 20]
names = ["Ana", "Ben", "Cy"]
assert sort_scores_with_names(scores, names) is None and scores == [10, 20, 30] and names == ["Ben", "Cy", "Ana"]
one_score = [5]
one_name = ["Dee"]
sort_scores_with_names(one_score, one_name)
empty_scores = []
empty_names = []
sort_scores_with_names(empty_scores, empty_names)
assert one_score == [5] and one_name == ["Dee"] and empty_scores == [] and empty_names == []


# ---- 29 k largest after k passes -------------------------------------------------------------------------
# Approach: after k passes of bubble sort the k biggest items are already home at the end of the array, in order. Run exactly k passes on a COPY (each pass stops before the finished tail) and read the last k items, largest first (the end of the list is the largest).
def k_largest_by_bubble(items, k):
    work = list(items)
    for pass_number in range(k):
        for index in range(len(work) - 1 - pass_number):
            if work[index] > work[index + 1]:
                work[index], work[index + 1] = work[index + 1], work[index]
    largest = []
    for index in range(len(work) - 1, len(work) - 1 - k, -1):
        largest.append(work[index])
    return largest


assert k_largest_by_bubble([3, 9, 4, 1, 7, 2], 2) == [9, 7] and k_largest_by_bubble([5, 1, 4], 3) == [5, 4, 1] and k_largest_by_bubble([5, 1, 4], 0) == [] and k_largest_by_bubble([], 0) == []
untouched = [3, 9, 4]
k_largest_by_bubble(untouched, 2)
assert untouched == [3, 9, 4] and k_largest_by_bubble([2, 2, 1], 2) == [2, 2]


# ---- 30 Prefix after k steps -----------------------------------------------------------------------
# Approach: after k steps of insertion sort (picking up the items at places 1 to k) the first k + 1 items are sorted among themselves and the rest have not been looked at. Do exactly k steps on a copy (strict > when shifting) and return the whole copy; the input is not changed.
def insertion_prefix(items, k):
    work = list(items)
    for next_place in range(1, k + 1):
        value = work[next_place]
        slot = next_place
        while slot > 0 and work[slot - 1] > value:
            work[slot] = work[slot - 1]
            slot -= 1
        work[slot] = value
    return work


assert insertion_prefix([5, 2, 9, 1, 7], 2) == [2, 5, 9, 1, 7] and insertion_prefix([5, 2, 9, 1, 7], 3) == [1, 2, 5, 9, 7] and insertion_prefix([5, 2, 9, 1, 7], 0) == [5, 2, 9, 1, 7] and insertion_prefix([], 0) == [] and insertion_prefix([5, 2, 9, 1, 7], 4) == [1, 2, 5, 7, 9]


# ---- 31 Cheapest k prices --------------------------------------------------------------------------
# Approach: a shop page shows only the k cheapest prices, so sorting everything would be wasted work. Selection sort finalises one place per step, so run only as many steps as needed to finish the first k places (and never more than n - 1 steps, because the last place is then automatic) on a copy, counting the comparisons.
# The first k items of the copy are the k smallest, in ascending order.
def k_smallest_by_selection(prices, k):
    work = list(prices)
    comparisons = 0
    steps = max(0, min(k, len(work) - 1))
    for place in range(steps):
        smallest = place
        for index in range(place + 1, len(work)):
            comparisons += 1
            if work[index] < work[smallest]:
                smallest = index
        work[place], work[smallest] = work[smallest], work[place]
    return {"smallest": work[:k], "comparisons": comparisons}


assert k_smallest_by_selection([8, 3, 5, 1, 9], 3) == {"smallest": [1, 3, 5], "comparisons": 9} and k_smallest_by_selection([8, 3, 5, 1, 9], 1) == {"smallest": [1], "comparisons": 4} and k_smallest_by_selection([4, 2], 2) == {"smallest": [2, 4], "comparisons": 1} and k_smallest_by_selection([], 0) == {"smallest": [], "comparisons": 0}
assert k_smallest_by_selection([8, 3, 5, 1, 9], 5) == {"smallest": [1, 3, 5, 8, 9], "comparisons": 10} and k_smallest_by_selection([8, 3, 5, 1, 9], 0) == {"smallest": [], "comparisons": 0}


# ---- 32 Last swap position ---------------------------------------------------------------------------
# Approach: after a bubble pass everything AFTER THE LAST SWAP is already in its final place (no pair there needed fixing). Keep `end`, the last index that is still unfinished (it starts at length - 1). Each pass compares the pairs (index, index + 1) for index from 0 while index < end and remembers `last_swap`,
# the index of the left item of the last swap (0 if none). After the pass set end = last_swap; stop when end is 0. Return the number of comparisons.
def bubble_sort_last_swap(items):
    comparisons = 0
    end = len(items) - 1
    while end > 0:
        last_swap = 0
        for index in range(end):
            comparisons += 1
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
                last_swap = index
        end = last_swap
    return comparisons


run = [3, 2, 1, 4, 5, 6]
assert bubble_sort_last_swap(run) == 6 and run == [1, 2, 3, 4, 5, 6] and bubble_sort_last_swap([2, 1, 3, 4, 5, 6, 7, 8]) == 7 and bubble_sort_last_swap([1, 2, 3]) == 2 and bubble_sort_last_swap([]) == 0
mixed = [9, 3, 7, 1, 8, 2, 6, 4, 5]
bubble_sort_last_swap(mixed)
assert mixed == sorted(mixed)


# ---- 33 Stable selection sort ------------------------------------------------------------------------
# Approach: selection sort is not stable because its swap throws an item far away, over equal ones. Instead of swapping: find the FIRST student with the smallest grade in the waiting part (strict <), take it out, shift the students between `start` and its place one place to the RIGHT, and put it into place `start`: the equal-grade students keep their order. No list.insert or pop.
def stable_selection_sort(students):
    for start in range(len(students) - 1):
        chosen = start
        for index in range(start + 1, len(students)):
            if students[index]["grade"] < students[chosen]["grade"]:
                chosen = index
        student = students[chosen]
        for index in range(chosen, start, -1):
            students[index] = students[index - 1]
        students[start] = student
    return students


ranked = stable_selection_sort([{"name": "Ana", "grade": 2}, {"name": "Ben", "grade": 1}, {"name": "Cy", "grade": 2}, {"name": "Dee", "grade": 1}])
assert [student["name"] for student in ranked] == ["Ben", "Dee", "Ana", "Cy"] and [s["name"] for s in stable_selection_sort([{"name": "A", "grade": 1}, {"name": "B", "grade": 1}])] == ["A", "B"] and stable_selection_sort([]) == []


# ---- 34 Add a batch to a sorted list ---------------------------------------------------------------------
# Approach: re-sorting everything would ignore the work already done. Insert each new value, in order, into the sorted list in place: grow the list by one, shift the bigger items one place right (strict >, so the new value goes AFTER equal ones) and drop the value in the gap. Count the shifts over the whole batch.
def add_batch(sorted_items, new_items):
    shifts = 0
    for value in new_items:
        sorted_items.append(value)
        slot = len(sorted_items) - 1
        while slot > 0 and sorted_items[slot - 1] > value:
            sorted_items[slot] = sorted_items[slot - 1]
            slot -= 1
            shifts += 1
        sorted_items[slot] = value
    return shifts


a = [10, 20, 30]
assert add_batch(a, [25, 5]) == 5 and a == [5, 10, 20, 25, 30]
b = [1, 2]
assert add_batch(b, []) == 0 and b == [1, 2]
c = []
assert add_batch(c, [3, 1, 2]) == 2 and c == [1, 2, 3] and add_batch([1, 1], [1]) == 0


# ---- 35 Insert unique ------------------------------------------------------------------------------
# Approach: the list must never hold a value twice. Find the place with a binary search (the first position whose item is >= the value): if that item equals the value it is already there, so return False and change nothing; otherwise grow the list, shift the later items right and put the value in the gap: True.
def insert_unique(sorted_items, value):
    low = 0
    high = len(sorted_items)
    while low < high:
        mid = low + (high - low) // 2
        if sorted_items[mid] < value:
            low = mid + 1
        else:
            high = mid
    if low < len(sorted_items) and sorted_items[low] == value:
        return False
    sorted_items.append(value)
    for index in range(len(sorted_items) - 1, low, -1):
        sorted_items[index] = sorted_items[index - 1]
    sorted_items[low] = value
    return True


a = [2, 4, 6]
assert insert_unique(a, 5) is True and a == [2, 4, 5, 6]
b = [2, 4, 6]
assert insert_unique(b, 4) is False and b == [2, 4, 6]
c = []
assert insert_unique(c, 3) is True and c == [3]
d = [5]
assert insert_unique(d, 5) is False and d == [5] and insert_unique(d, 1) is True and d == [1, 5] and insert_unique(d, 9) is True and d == [1, 5, 9]


# ---- 36 Sort the newcomers ----------------------------------------------------------------------------
# Approach: a log is sorted, then a few unsorted entries are appended. Insertion sort the whole array, but START PICKING UP items at place `sorted_count` (or at place 1 if that is smaller than 1), so the sorted part is not checked again. A comparison is one test "is the left neighbour bigger than the picked-up value?";
# return how many were made.
def sort_appended(items, sorted_count):
    comparisons = 0
    for next_place in range(max(sorted_count, 1), len(items)):
        value = items[next_place]
        slot = next_place
        while slot > 0:
            comparisons += 1
            if items[slot - 1] > value:
                items[slot] = items[slot - 1]
                slot -= 1
            else:
                break
        items[slot] = value
    return comparisons


a = [2, 5, 8, 3, 1]
assert sort_appended(a, 3) == 7 and a == [1, 2, 3, 5, 8] and sort_appended([1, 2, 3], 3) == 0
b = [5, 1]
assert sort_appended(b, 0) == 1 and b == [1, 5] and sort_appended([], 0) == 0


# ---- 37 Sort the indexes -----------------------------------------------------------------------------
# Approach: sometimes you must not move the data, only learn its order. Build [0, 1, ..., n - 1] and insertion-sort THAT list by the values the indexes point to (values[index]); a strict > keeps equal values in index order (the smaller index first). The result says: following these indexes visits the values from smallest to largest.
def sorted_order_of_indexes(values):
    order = list(range(len(values)))
    for next_place in range(1, len(order)):
        index = order[next_place]
        slot = next_place
        while slot > 0 and values[order[slot - 1]] > values[index]:
            order[slot] = order[slot - 1]
            slot -= 1
        order[slot] = index
    return order


assert sorted_order_of_indexes([30, 10, 20]) == [1, 2, 0] and sorted_order_of_indexes([5, 5, 1]) == [2, 0, 1] and sorted_order_of_indexes([4]) == [0] and sorted_order_of_indexes([]) == []
original_values = [30, 10, 20]
sorted_order_of_indexes(original_values)
assert original_values == [30, 10, 20]


# ---- 38 Three sorts, one input ---------------------------------------------------------------------------
# Approach: run all three sorts on separate COPIES and report the work of each as {comparisons, moves}. Bubble: early exit and a shrinking range, a move is a swap. Selection: swaps only when the smallest is not already in place, a move is a swap. Insertion: stops at the first neighbour that is not bigger; a
# comparison is one test of the left neighbour and a move is a shift. The result shows the trade-off: selection moves least, insertion compares least on nearly sorted data.
def bubble_work(items):
    work = list(items)
    comparisons = 0
    moves = 0
    for pass_number in range(len(work) - 1):
        swapped = False
        for index in range(len(work) - 1 - pass_number):
            comparisons += 1
            if work[index] > work[index + 1]:
                work[index], work[index + 1] = work[index + 1], work[index]
                moves += 1
                swapped = True
        if not swapped:
            break
    return {"comparisons": comparisons, "moves": moves}


def selection_work(items):
    cost = selection_cost(items)
    return {"comparisons": cost["comparisons"], "moves": cost["swaps"]}


def insertion_work(items):
    work = list(items)
    comparisons = 0
    moves = 0
    for next_place in range(1, len(work)):
        value = work[next_place]
        slot = next_place
        while slot > 0:
            comparisons += 1
            if work[slot - 1] > value:
                work[slot] = work[slot - 1]
                moves += 1
                slot -= 1
            else:
                break
        work[slot] = value
    return {"comparisons": comparisons, "moves": moves}


def compare_three_sorts(items):
    return {"bubble": bubble_work(items), "selection": selection_work(items), "insertion": insertion_work(items)}


assert compare_three_sorts([5, 1, 4, 2, 8]) == {"bubble": {"comparisons": 9, "moves": 4}, "selection": {"comparisons": 10, "moves": 2}, "insertion": {"comparisons": 7, "moves": 4}}
assert compare_three_sorts([1, 2, 3, 4]) == {"bubble": {"comparisons": 3, "moves": 0}, "selection": {"comparisons": 6, "moves": 0}, "insertion": {"comparisons": 3, "moves": 0}}
assert compare_three_sorts([]) == {"bubble": {"comparisons": 0, "moves": 0}, "selection": {"comparisons": 0, "moves": 0}, "insertion": {"comparisons": 0, "moves": 0}}


# ---- 39 Sort meter -----------------------------------------------------------------------------------
# Approach: instead of putting counters inside every sort, an OBJECT does the counting: SortMeter has two fields, comparisons and swaps, and the methods is_out_of_order (counts one comparison, returns left > right), swap (exchanges two places and counts one swap) and reset. metered_bubble_sort then uses ONLY the meter for its tests and
# its swaps, so any sort can be measured the same way.
class SortMeter:
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0

    def is_out_of_order(self, left, right):
        self.comparisons += 1
        return left > right

    def swap(self, items, i, j):
        items[i], items[j] = items[j], items[i]
        self.swaps += 1

    def reset(self):
        self.comparisons = 0
        self.swaps = 0


def metered_bubble_sort(items, meter):
    for pass_number in range(len(items) - 1):
        swapped = False
        for index in range(len(items) - 1 - pass_number):
            if meter.is_out_of_order(items[index], items[index + 1]):
                meter.swap(items, index, index + 1)
                swapped = True
        if not swapped:
            break
    return items


meter = SortMeter()
assert metered_bubble_sort([5, 1, 4, 2, 8], meter) == [1, 2, 4, 5, 8] and meter.comparisons == 9 and meter.swaps == 4
meter.reset()
assert meter.comparisons == 0 and meter.swaps == 0 and SortMeter().is_out_of_order(2, 2) is False


# ---- 40 Sorted bag -----------------------------------------------------------------------------------
# Approach: a bag that receives numbers one at a time and ALWAYS keeps them in ascending order, so the smallest, the largest and the middle need no sorting later. add inserts after equal values by shifting from the right (grow, shift bigger items right, store) and returns the landing index; min and max read the two ends (None when empty);
# median reads the middle, and for an even count the LOWER of the two middle values.
class SortedBag:
    def __init__(self):
        self.items = []

    def add(self, value):
        self.items.append(value)
        slot = len(self.items) - 1
        while slot > 0 and self.items[slot - 1] > value:
            self.items[slot] = self.items[slot - 1]
            slot -= 1
        self.items[slot] = value
        return slot

    def size(self):
        return len(self.items)

    def to_array(self):
        return list(self.items)

    def min(self):
        return self.items[0] if len(self.items) > 0 else None

    def max(self):
        return self.items[-1] if len(self.items) > 0 else None

    def median(self):
        return self.items[(len(self.items) - 1) // 2] if len(self.items) > 0 else None


bag = SortedBag()
bag.add(5)
bag.add(1)
bag.add(4)
assert bag.to_array() == [1, 4, 5] and bag.min() == 1 and bag.max() == 5 and bag.median() == 4 and bag.size() == 3
assert bag.add(2) == 1 and bag.to_array() == [1, 2, 4, 5] and bag.median() == 2 and bag.add(4) == 3 and bag.add(0) == 0 and SortedBag().min() is None and SortedBag().max() is None and SortedBag().median() is None


# ---- 41 Cocktail shaker sort ---------------------------------------------------------------------------
# Approach: plain bubble sort moves a small item left only one place per pass, so a small item at the far right is slow. The cocktail shaker sort ALTERNATES directions. lo = 0, hi = length - 1; while lo < hi: (1) a forward walk over the pairs (index, index + 1) for index from lo up to hi - 1 swaps out-of-order pairs (no swap: stop), then hi -= 1;
# (2) a backward walk over the same kind of pairs for index from hi - 1 down to lo (no swap: stop), then lo += 1. Return the comparisons.
def cocktail_shaker_sort(items):
    comparisons = 0
    lo = 0
    hi = len(items) - 1
    while lo < hi:
        swapped = False
        for index in range(lo, hi):
            comparisons += 1
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
                swapped = True
        if not swapped:
            break
        hi -= 1
        swapped = False
        for index in range(hi - 1, lo - 1, -1):
            comparisons += 1
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
                swapped = True
        if not swapped:
            break
        lo += 1
    return comparisons


shaker = [2, 3, 4, 5, 6, 7, 8, 1]
assert cocktail_shaker_sort(shaker) == 18 and shaker == [1, 2, 3, 4, 5, 6, 7, 8] and cocktail_shaker_sort([2, 3, 4, 5, 1]) == 9 and cocktail_shaker_sort([1, 2, 3]) == 2 and cocktail_shaker_sort([]) == 0
shaken = [5, 7, 1, 9, 3, 3, 8, 0]
cocktail_shaker_sort(shaken)
assert shaken == sorted(shaken)


# ---- 42 Double selection -----------------------------------------------------------------------------
# Approach: each step of selection sort can place TWO items: the smallest at the left end and the largest at the right end of the waiting part. One scan over places left..right finds both positions (the first of equal items wins each time). Swap the smallest into place `left`, then the largest into place `right`. Careful: if the largest
# item was sitting AT `left`, the first swap has just moved it to where the smallest used to be, so follow it there before the second swap. Then left += 1 and right -= 1.
def double_selection_sort(items):
    left = 0
    right = len(items) - 1
    while left < right:
        smallest = left
        largest = left
        for index in range(left, right + 1):
            if items[index] < items[smallest]:
                smallest = index
            if items[index] > items[largest]:
                largest = index
        items[left], items[smallest] = items[smallest], items[left]
        if largest == left:
            largest = smallest
        items[right], items[largest] = items[largest], items[right]
        left += 1
        right -= 1
    return items


assert double_selection_sort([4, 1, 3, 2]) == [1, 2, 3, 4] and double_selection_sort([9, 1, 5, 3]) == [1, 3, 5, 9] and double_selection_sort([5, 5, 5]) == [5, 5, 5] and double_selection_sort([]) == [] and double_selection_sort([9, 1]) == [1, 9] and double_selection_sort([2, 1, 3]) == [1, 2, 3]
assert all(double_selection_sort(list(p)) == sorted(p) for p in ((1, 2, 3, 4), (4, 3, 2, 1), (2, 4, 1, 3), (3, 1, 4, 1, 5, 9, 2, 6), (7, 7, 1, 7, 9, 9, 1)))


# ---- 43 Binary insertion sort ---------------------------------------------------------------------------
# Approach: the sorted part of insertion sort is sorted, so the place for the next item can be found by BINARY SEARCH instead of walking left: search the places 0 .. next - 1 for the first place whose item is strictly bigger than the picked-up value (lo = 0, hi = next; while lo < hi: one comparison tests items[mid] > value;
# true: hi = mid, else lo = mid + 1). The place is lo. Then shift the items from lo to next - 1 one place right and write the value at lo. Far fewer comparisons, but the same number of shifts.
def binary_insertion_sort(items):
    comparisons = 0
    shifts = 0
    for next_place in range(1, len(items)):
        value = items[next_place]
        lo = 0
        hi = next_place
        while lo < hi:
            mid = lo + (hi - lo) // 2
            comparisons += 1
            if items[mid] > value:
                hi = mid
            else:
                lo = mid + 1
        for index in range(next_place, lo, -1):
            items[index] = items[index - 1]
            shifts += 1
        items[lo] = value
    return {"comparisons": comparisons, "shifts": shifts}


two = [2, 1]
assert binary_insertion_sort(two) == {"comparisons": 1, "shifts": 1} and two == [1, 2] and binary_insertion_sort([1, 2, 3]) == {"comparisons": 2, "shifts": 0} and binary_insertion_sort([4, 3, 2, 1]) == {"comparisons": 5, "shifts": 6} and binary_insertion_sort([]) == {"comparisons": 0, "shifts": 0}
binary_list = [5, 2, 8, 2, 9, 1, 5, 5]
binary_insertion_sort(binary_list)
assert binary_list == sorted(binary_list)


# ---- 44 Minor key first -------------------------------------------------------------------------------
# Approach: to list people by last name and, within a last name, by first name, do not write one clever comparison: use STABILITY. Sort first by the LESS important key (the first name), then sort again by the MORE important key (the last name) with a stable sort: the second pass keeps people with the same last name in the order the first
# pass gave them, which is first-name order. (A strict > keeps the insertion sort stable.)
def stable_sort_by(items, key):
    for next_place in range(1, len(items)):
        item = items[next_place]
        slot = next_place
        while slot > 0 and items[slot - 1][key] > item[key]:
            items[slot] = items[slot - 1]
            slot -= 1
        items[slot] = item


def sort_by_last_then_first(people):
    stable_sort_by(people, "first")
    stable_sort_by(people, "last")
    return people


sorted_people = sort_by_last_then_first([{"first": "Bob", "last": "Smith"}, {"first": "Ann", "last": "Smith"}, {"first": "Cy", "last": "Jones"}])
assert [(person["first"], person["last"]) for person in sorted_people] == [("Cy", "Jones"), ("Ann", "Smith"), ("Bob", "Smith")] and sort_by_last_then_first([{"first": "Zed", "last": "Lee"}]) == [{"first": "Zed", "last": "Lee"}] and sort_by_last_then_first([]) == []


# ---- 45 Rabbits and turtles -----------------------------------------------------------------------------
# Approach: in bubble sort big items ("rabbits") jump far to the right in one pass, but a small item with bigger items on its left (a "turtle") moves exactly ONE place left per pass. So the number of passes is decided by the worst turtle: for each item count the items to its left that are strictly bigger, and let M be the largest such count.
# The early-exit sort needs M passes that move things plus one final pass that finds nothing to swap, but never more than n - 1 passes in all: min(M + 1, n - 1); 0 for fewer than two items. Nothing is sorted or copied.
def passes_needed(items):
    if len(items) < 2:
        return 0
    worst = 0
    for index in range(len(items)):
        bigger_on_left = 0
        for earlier in range(index):
            if items[earlier] > items[index]:
                bigger_on_left += 1
        if bigger_on_left > worst:
            worst = bigger_on_left
    return min(worst + 1, len(items) - 1)


assert passes_needed([5, 1, 4, 2, 8]) == 3 and passes_needed([2, 3, 4, 1]) == 3 and passes_needed([1, 2, 3, 4]) == 1 and passes_needed([7]) == 0 and passes_needed([]) == 0 and passes_needed([2, 1]) == 1
assert all(passes_needed(list(p)) == bubble_sort_early_exit(list(p)) for p in ((5, 1, 4, 2, 8), (2, 3, 4, 1), (4, 3, 2, 1), (1, 3, 2, 4, 6, 5), (9, 8, 7), (1, 1, 1), (3, 1, 2, 5, 4, 0)))  # agrees with really running the sort


# ---- 46 Swaps for the other direction ---------------------------------------------------------------------
# Approach: descending bubble sort swaps a neighbouring pair when the left item is strictly SMALLER. Each such swap removes exactly one pair (left before right) with items[left] < items[right], and a finished descending array has no such pair, so the number of swaps is simply the count of those pairs (inversions of the other direction). Equal items
# do not count, because bubble sort never swaps them. Quadratic to count, but nothing is sorted.
def swaps_to_descending(items):
    count = 0
    for left in range(len(items)):
        for right in range(left + 1, len(items)):
            if items[left] < items[right]:
                count += 1
    return count


def descending_bubble_swaps(items):
    work = list(items)
    swaps = 0
    for pass_number in range(len(work) - 1):
        for index in range(len(work) - 1 - pass_number):
            if work[index] < work[index + 1]:
                work[index], work[index + 1] = work[index + 1], work[index]
                swaps += 1
    return swaps


assert swaps_to_descending([1, 2, 3]) == 3 and swaps_to_descending([3, 2, 1]) == 0 and swaps_to_descending([2, 1, 3]) == 2 and swaps_to_descending([5, 5]) == 0 and swaps_to_descending([]) == 0
assert all(swaps_to_descending(list(p)) == descending_bubble_swaps(p) for p in ((1, 2, 3), (4, 1, 3, 3, 2), (2, 2, 1, 1, 3), (9, 1, 8, 2, 7)))


# ---- 47 Median by partial selection ------------------------------------------------------------------
# Approach: the median needs only the middle of a sorted array, so selection sort can stop once the middle places are final. Run it on a COPY for floor(n / 2) + 1 steps (never more than n - 1), counting the comparisons ("is this item smaller than the smallest so far?"). Then read the median: the middle number for an odd n, or the average
# of the two middle numbers for an even n. The input is not changed.
def median_by_selection(numbers):
    work = list(numbers)
    comparisons = 0
    steps = min(len(work) // 2 + 1, len(work) - 1)
    for place in range(steps):
        smallest = place
        for index in range(place + 1, len(work)):
            comparisons += 1
            if work[index] < work[smallest]:
                smallest = index
        work[place], work[smallest] = work[smallest], work[place]
    middle = len(work) // 2
    if len(work) % 2 == 1:
        median = work[middle]
    else:
        median = (work[middle - 1] + work[middle]) / 2
    return {"median": median, "comparisons": comparisons}


assert median_by_selection([7, 1, 5, 3, 9]) == {"median": 5, "comparisons": 9} and median_by_selection([4, 1, 3, 2]) == {"median": 2.5, "comparisons": 6} and median_by_selection([9, 2, 7, 4, 5, 6, 3, 8, 1]) == {"median": 5, "comparisons": 30} and median_by_selection([10]) == {"median": 10, "comparisons": 0}
assert median_by_selection([2, 1]) == {"median": 1.5, "comparisons": 1}


# ---- 48 Within k of home -------------------------------------------------------------------------------
# Approach: an array is "nearly sorted" if every item is at most k places away from the place it will have in the sorted array. Items with equal values keep their original order in the sorted array (a stable sort), so an array of equal items counts as sorted. Sort the INDEXES with a hand-written stable insertion sort (by the value at each
# index), then for every place p the index found there is where that item started: check |p - index| <= k. The input is not changed.
def is_within_k(items, k):
    order = list(range(len(items)))
    for next_place in range(1, len(order)):
        index = order[next_place]
        slot = next_place
        while slot > 0 and items[order[slot - 1]] > items[index]:
            order[slot] = order[slot - 1]
            slot -= 1
        order[slot] = index
    for place in range(len(order)):
        if abs(place - order[place]) > k:
            return False
    return True


assert is_within_k([2, 1, 3, 4], 1) is True and is_within_k([3, 1, 2], 1) is False and is_within_k([3, 1, 2], 2) is True and is_within_k([5, 5, 5], 0) is True and is_within_k([], 0) is True and is_within_k([1, 2, 3], 0) is True and is_within_k([2, 1], 0) is False


# ---- 49 Choose the cheapest sort ------------------------------------------------------------------------
# Approach: which sort is cheapest depends on what a comparison and a move cost. Measure all three on copies (as in "Three sorts, one input": early-exit shrinking bubble, selection that swaps only when needed, insertion that stops at the first neighbour that is not bigger), price each as comparisons + move_weight * moves, and pick the smallest.
# On a tie the winner is the first in the order insertion, selection, bubble. A cheap move favours insertion; an expensive move favours selection, which makes the fewest.
def cheapest_sort(items, move_weight):
    work = compare_three_sorts(items)
    costs = {}
    for name in ("bubble", "selection", "insertion"):
        costs[name] = work[name]["comparisons"] + move_weight * work[name]["moves"]
    winner = "insertion"
    for name in ("selection", "bubble"):
        if costs[name] < costs[winner]:
            winner = name
    return {"winner": winner, "costs": costs}


assert cheapest_sort([5, 1, 4, 2, 8], 1) == {"winner": "insertion", "costs": {"bubble": 13, "selection": 12, "insertion": 11}} and cheapest_sort([5, 1, 4, 2, 8], 10) == {"winner": "selection", "costs": {"bubble": 49, "selection": 30, "insertion": 47}} and cheapest_sort([1, 2, 3, 4], 5) == {"winner": "insertion", "costs": {"bubble": 3, "selection": 6, "insertion": 3}}
assert cheapest_sort([], 3) == {"winner": "insertion", "costs": {"bubble": 0, "selection": 0, "insertion": 0}}


# ---- 50 Race results board -----------------------------------------------------------------------------
# Approach: a board that lists each runner ONCE with their best (smallest) time, fastest first, kept in a sorted list of entries. record: a new runner is inserted in order AFTER any equal times (True); a known runner with a time that is not faster changes nothing (False); a faster time removes the old entry (shifting the later entries left) and inserts the new one in
# order (True). The two shifting helpers are written by hand (no insert or del). top(k) lists the first k names, rank_of is 1-based or -1.
class RaceBoard:
    def __init__(self):
        self.entries = []

    def find(self, runner):
        for index in range(len(self.entries)):
            if self.entries[index]["runner"] == runner:
                return index
        return -1

    def remove_at(self, index):
        for position in range(index, len(self.entries) - 1):
            self.entries[position] = self.entries[position + 1]
        self.entries.pop()

    def insert_in_order(self, runner, seconds):
        self.entries.append(None)
        slot = len(self.entries) - 1
        while slot > 0 and self.entries[slot - 1]["seconds"] > seconds:
            self.entries[slot] = self.entries[slot - 1]
            slot -= 1
        self.entries[slot] = {"runner": runner, "seconds": seconds}

    def record(self, runner, seconds):
        index = self.find(runner)
        if index == -1:
            self.insert_in_order(runner, seconds)
            return True
        if seconds >= self.entries[index]["seconds"]:
            return False
        self.remove_at(index)
        self.insert_in_order(runner, seconds)
        return True

    def top(self, k):
        names = []
        for index in range(min(k, len(self.entries))):
            names.append(self.entries[index]["runner"])
        return names

    def rank_of(self, runner):
        index = self.find(runner)
        return index + 1 if index != -1 else -1

    def size(self):
        return len(self.entries)


board = RaceBoard()
assert board.record("Ana", 12.5) is True and board.record("Ben", 11.9) is True and board.record("Cy", 12.5) is True and board.top(3) == ["Ben", "Ana", "Cy"]
assert board.record("Cy", 13) is False and board.record("Cy", 12.5) is False and board.record("Cy", 11) is True and board.top(3) == ["Cy", "Ben", "Ana"] and board.rank_of("Ana") == 3 and board.rank_of("Zed") == -1 and board.size() == 3 and board.top(10) == ["Cy", "Ben", "Ana"] and RaceBoard().top(2) == []

print("OK")
