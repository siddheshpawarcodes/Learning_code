"""
PYTHON SOLUTIONS: Counting Sort and Radix Sort (all 50 practice problems)

JavaScript course, Phase 6, topic 7. The problems are in 06-searching-and-sorting/07-counting-sort/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (tallyScores -> tally_scores). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "low", "high", "size", "sorted", "passes" stay as written), a thrown RangeError -> a raised ValueError,
`Math.floor(a / b)` -> `a // b`.

Counting sort in one sentence: when the values are small whole numbers you do not need to COMPARE them: make one counter per possible value, TALLY the values (each adds 1 to its own counter),
then rebuild the sorted list from the counters. With PREFIX SUMS (running totals of the counters) and a right-to-left walk it is also STABLE, and a stable pass is the building block of RADIX sort
(one stable pass per digit, least significant digit first). Python has `collections.Counter`; the problems ask for the counters by hand.
"""


# ---- 01 Tally the scores -----------------------------------------------------------------------------
# Approach: the TALLY is the first step of counting sort and needs no comparison: make max_score + 1 counters, all 0, and let every score add 1 to the counter in its own slot. Slot i then holds how many scores equal i.
def tally_scores(scores, max_score):
    counts = [0] * (max_score + 1)
    for score in scores:
        counts[score] += 1
    return counts


assert tally_scores([2, 0, 2, 5], 5) == [1, 0, 2, 0, 0, 1] and tally_scores([], 3) == [0, 0, 0, 0] and tally_scores([0, 0], 0) == [2]


# ---- 02 Rebuild from counts ---------------------------------------------------------------------------
# Approach: the second half needs no comparisons either: walk the slots from 0 upwards and write the value `slot` as many times as its counter says. The result is a NEW sorted list.
def rebuild_from_counts(counts):
    values = []
    for slot in range(len(counts)):
        for _ in range(counts[slot]):
            values.append(slot)
    return values


assert rebuild_from_counts([1, 0, 2, 0, 0, 1]) == [0, 2, 2, 5] and rebuild_from_counts([0, 0, 0]) == [] and rebuild_from_counts([3]) == [0, 0, 0] and rebuild_from_counts([]) == []


# ---- 03 Counting sort for small numbers ------------------------------------------------------------------
# Approach: put the two halves together: one counter per possible value 0..max_value, tally every number, rebuild a NEW sorted list from the counters. No two numbers are ever compared and the original list is not changed. O(n + k) for n numbers and k = max_value + 1 counters.
def counting_sort_small(numbers, max_value):
    return rebuild_from_counts(tally_scores(numbers, max_value))


original = [3, 1, 3, 0]
assert counting_sort_small(original, 3) == [0, 1, 3, 3] and original == [3, 1, 3, 0] and counting_sort_small([], 4) == [] and counting_sort_small([2, 2, 2], 2) == [2, 2, 2]


# ---- 04 Highest score first -------------------------------------------------------------------------
# Approach: change only the direction of the rebuild: the tally stays the same, but the rebuild walks from the highest counter (max_value) down to slot 0.
def counting_sort_descending(numbers, max_value):
    counts = tally_scores(numbers, max_value)
    values = []
    for slot in range(max_value, -1, -1):
        for _ in range(counts[slot]):
            values.append(slot)
    return values


assert counting_sort_descending([3, 1, 3, 0], 3) == [3, 3, 1, 0] and counting_sort_descending([], 5) == [] and counting_sort_descending([0, 2], 2) == [2, 0]


# ---- 05 Fix the short counts array ---------------------------------------------------------------------
# Approach: the values run from 0 to max_value INCLUDING max_value, so there are max_value + 1 possible values and the counters need max_value + 1 slots. The starter made only max_value slots, so the biggest value had no counter (in Python the tally would even raise an IndexError instead of silently losing it, as JavaScript did).
def counting_sort_fixed(numbers, max_value):
    counts = [0] * (max_value + 1)  # fixed: one slot more
    for number in numbers:
        counts[number] += 1
    sorted_numbers = []
    for value in range(len(counts)):
        for _ in range(counts[value]):
            sorted_numbers.append(value)
    return sorted_numbers


assert counting_sort_fixed([2, 5, 1, 5], 5) == [1, 2, 5, 5] and counting_sort_fixed([0, 0], 0) == [0, 0] and counting_sort_fixed([], 3) == []


# ---- 06 Size of the range -------------------------------------------------------------------------------
# Approach: before counting sort allocates its counters it must know how many it needs: the number of whole numbers from the smallest value `low` to the biggest `high`, both ends included, size = high - low + 1. An empty list has no smallest value, so return None.
def range_of(numbers):
    if len(numbers) == 0:
        return None
    low = numbers[0]
    high = numbers[0]
    for number in numbers:
        if number < low:
            low = number
        if number > high:
            high = number
    return {"low": low, "high": high, "size": high - low + 1}


assert range_of([4, 9, 6]) == {"low": 4, "high": 9, "size": 6} and range_of([-3, -3]) == {"low": -3, "high": -3, "size": 1} and range_of([]) is None


# ---- 07 Sort with negatives -----------------------------------------------------------------------------
# Approach: an array has no slot -8, so shift: find low and high, give each value the slot value - low (low itself gets slot 0), tally, and write each value back as slot + low. Counters needed: high - low + 1. A NEW list is returned.
def counting_sort_with_offset(numbers):
    bounds = range_of(numbers)
    if bounds is None:
        return []
    low = bounds["low"]
    counts = [0] * bounds["size"]
    for number in numbers:
        counts[number - low] += 1
    sorted_numbers = []
    for slot in range(len(counts)):
        for _ in range(counts[slot]):
            sorted_numbers.append(slot + low)
    return sorted_numbers


assert counting_sort_with_offset([3, -2, 0, -2]) == [-2, -2, 0, 3] and counting_sort_with_offset([]) == [] and counting_sort_with_offset([7]) == [7] and counting_sort_with_offset([-8, -8, -1]) == [-8, -8, -1]


# ---- 08 Alphabet by counting --------------------------------------------------------------------------
# Approach: sort letters without comparing them: 26 counters, the slot of a letter is its character code minus 97 (ord('a') is 97), then rebuild the string from 'a' to 'z' with chr(slot + 97).
def sort_lowercase_letters(text):
    counts = [0] * 26
    for letter in text:
        counts[ord(letter) - 97] += 1
    letters = []
    for slot in range(26):
        for _ in range(counts[slot]):
            letters.append(chr(slot + 97))
    return "".join(letters)


assert sort_lowercase_letters("banana") == "aaabnn" and sort_lowercase_letters("zyx") == "xyz" and sort_lowercase_letters("") == ""


# ---- 09 Snapshots of the tally -------------------------------------------------------------------------
# Approach: to watch counting sort think, record the counters after EVERY number has been tallied. Each snapshot must be its OWN list (a copy made with list(...)), otherwise every snapshot would be the same list and show the final counters.
def tally_snapshots(numbers, max_value):
    counts = [0] * (max_value + 1)
    snapshots = []
    for number in numbers:
        counts[number] += 1
        snapshots.append(list(counts))
    return snapshots


assert tally_snapshots([1, 0, 1], 2) == [[0, 1, 0], [1, 1, 0], [1, 2, 0]] and tally_snapshots([], 1) == []
shots = tally_snapshots([1, 0, 1], 2)
assert shots[0] is not shots[1] and shots[0] == [0, 1, 0]


# ---- 10 Running totals of counts ------------------------------------------------------------------------
# Approach: a PREFIX SUM array holds in slot i the sum of the counters from slot 0 up to slot i: for a tally, how many items have a value LESS THAN OR EQUAL to i (the key to stable counting sort). Build a new list with a running total; counts is unchanged.
def running_totals(counts):
    totals = []
    total = 0
    for count in counts:
        total += count
        totals.append(total)
    return totals


assert running_totals([2, 3, 1]) == [2, 5, 6] and running_totals([0, 0]) == [0, 0] and running_totals([]) == []


# ---- 11 Where each block starts ------------------------------------------------------------------------
# Approach: in a sorted output all items with key 0 come first, then key 1, and so on: each key owns a BLOCK of slots. A block starts where the previous blocks end: slot i holds how many items have a key smaller than i (block 0 starts at 0). Push the current start, then move the start past that block.
def block_starts(counts):
    starts = []
    start = 0
    for count in counts:
        starts.append(start)
        start += count
    return starts


assert block_starts([2, 3, 1]) == [0, 2, 5] and block_starts([4]) == [0] and block_starts([]) == []


# ---- 12 Fix the missing shift back ----------------------------------------------------------------------
# Approach: the counting is right: the tally works on the shifted slots (value - low). The rebuild must shift BACK: write slot + low, not slot, or the output holds shifted numbers ([3, -2, 0, -2] came out as [0, 0, 2, 5]).
def counting_sort_offset_fixed(numbers):
    if len(numbers) == 0:
        return []
    low = numbers[0]
    high = numbers[0]
    for number in numbers:
        if number < low:
            low = number
        if number > high:
            high = number
    counts = [0] * (high - low + 1)
    for number in numbers:
        counts[number - low] += 1
    sorted_numbers = []
    for slot in range(len(counts)):
        for _ in range(counts[slot]):
            sorted_numbers.append(slot + low)  # fixed: shift back
    return sorted_numbers


assert counting_sort_offset_fixed([3, -2, 0, -2]) == [-2, -2, 0, 3] and counting_sort_offset_fixed([10, 12, 10]) == [10, 10, 12] and counting_sort_offset_fixed([]) == []


# ---- 13 Letter grades in order ----------------------------------------------------------------------------
# Approach: a letter is not a number but it can be MAPPED to one: A to slot 0, B to 1, C to 2, D to 3, F to 4 (there is no E). Five counters, tally, then rebuild the grades from best to worst: no comparisons between grades.
def sort_letter_grades(grades):
    order = ["A", "B", "C", "D", "F"]
    slot_of = {"A": 0, "B": 1, "C": 2, "D": 3, "F": 4}
    counts = [0] * 5
    for grade in grades:
        counts[slot_of[grade]] += 1
    result = []
    for slot in range(5):
        for _ in range(counts[slot]):
            result.append(order[slot])
    return result


assert sort_letter_grades(["C", "A", "F", "B", "A"]) == ["A", "A", "B", "C", "F"] and sort_letter_grades([]) == [] and sort_letter_grades(["F", "D"]) == ["D", "F"]


# ---- 14 Pad with leading zeros ---------------------------------------------------------------------------
# Approach: radix sort treats every number as if it had the same number of digits: shorter numbers get LEADING ZEROS (45 is read as 045 next to 170). Find the widest number, then write each number in decimal padded on the left with '0' to that width (str(...).zfill(width) does the padding). The input list is not changed.
def pad_to_same_width(numbers):
    width = 0
    for number in numbers:
        if len(str(number)) > width:
            width = len(str(number))
    return [str(number).zfill(width) for number in numbers]


assert pad_to_same_width([170, 45, 802]) == ["170", "045", "802"] and pad_to_same_width([7, 12, 100]) == ["007", "012", "100"] and pad_to_same_width([]) == [] and pad_to_same_width([0, 5]) == ["0", "5"]


# ---- 15 Passes for the biggest ----------------------------------------------------------------------------
# Approach: radix sort needs ONE PASS FOR EVERY DIGIT OF THE BIGGEST number (smaller numbers just have leading zeros). Find the largest value and count its decimal digits (0 has one digit, so any non-empty list needs at least one pass); an empty list needs none.
def radix_pass_count(numbers):
    if len(numbers) == 0:
        return 0
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return len(str(biggest))


assert radix_pass_count([170, 45, 802]) == 3 and radix_pass_count([7, 9]) == 1 and radix_pass_count([]) == 0 and radix_pass_count([0]) == 1 and radix_pass_count([1000000000]) == 10


# ---- 16 Is counting worth it ------------------------------------------------------------------------------
# Approach: as a rough guide counting sort takes about n + k steps (n items, k counters = the range size) and a comparison sort about n * log2(n). Return True only when n + k is STRICTLY smaller than n * log2(n). With 0 or 1 items there is nothing to sort (log2 of 0 is not even defined), so return False.
import math


def counting_is_cheaper(item_count, range_size):
    if item_count <= 1:
        return False
    return item_count + range_size < item_count * math.log2(item_count)


assert counting_is_cheaper(1000000, 101) is True and counting_is_cheaper(1000, 1000000) is False and counting_is_cheaper(4, 4) is False and counting_is_cheaper(1, 3) is False and counting_is_cheaper(0, 1) is False and counting_is_cheaper(1024, 1000) is True


# ---- 17 Each value once, in order ---------------------------------------------------------------------
# Approach: after the tally a value occurs in the input exactly when its counter is greater than 0, so walking the slots in order and keeping each slot with a non-zero counter gives the distinct values ascending, with no two numbers compared.
def distinct_in_order(numbers, max_value):
    counts = tally_scores(numbers, max_value)
    return [slot for slot in range(len(counts)) if counts[slot] > 0]


assert distinct_in_order([5, 3, 5, 1, 3], 5) == [1, 3, 5] and distinct_in_order([2, 2, 2], 2) == [2] and distinct_in_order([], 4) == []


# ---- 18 Missing from the range ----------------------------------------------------------------------------
# Approach: tickets are numbered low..high and some were never sold. Use one counter per ticket number, with the slot value - low, tally the sold numbers, then report the slots whose counter is STILL ZERO as slot + low: ascending, and no sorting needed.
def missing_from_range(sold, low, high):
    counts = [0] * (high - low + 1)
    for number in sold:
        counts[number - low] += 1
    return [slot + low for slot in range(len(counts)) if counts[slot] == 0]


assert missing_from_range([4, 6, 6, 9], 4, 9) == [5, 7, 8] and missing_from_range([], 1, 3) == [1, 2, 3] and missing_from_range([-2, -1, 0], -2, 0) == []


# ---- 19 Biggest number from digits --------------------------------------------------------------------
# Approach: the biggest number from digit tiles uses the biggest digits first, so tally the digits in ten counters and read them from 9 DOWN to 0. Return a STRING (a long number loses precision as a float in some languages, a string keeps every digit); if every tile is 0 return '0', not '000'; for no tiles return ''.
def biggest_from_digits(digits):
    counts = [0] * 10
    for digit in digits:
        counts[digit] += 1
    pieces = []
    for digit in range(9, -1, -1):
        pieces.append(str(digit) * counts[digit])
    text = "".join(pieces)
    if len(text) > 0 and counts[0] == len(digits):
        return "0"
    return text


assert biggest_from_digits([3, 0, 9, 3]) == "9330" and biggest_from_digits([0, 0, 0]) == "0" and biggest_from_digits([]) == "" and biggest_from_digits([1]) == "1"


# ---- 20 Ages by decade ---------------------------------------------------------------------------------
# Approach: a slot can stand for a RANGE of values instead of a single value (an idea that returns in bucket sort): slot d counts the ages from 10 * d to 10 * d + 9, so the slot of an age is age // 10. Twelve counters cover ages 0 to 119.
def count_by_decade(ages):
    counts = [0] * 12
    for age in ages:
        counts[age // 10] += 1
    return counts


assert count_by_decade([3, 12, 19, 25, 29, 31, 119]) == [1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1] and count_by_decade([9, 10]) == [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] and count_by_decade([]) == [0] * 12


# ---- 21 Stable grades sort ------------------------------------------------------------------------------
# Approach: counting sort with PREFIX SUMS is STABLE (equal keys keep their input order). Tally the keys, turn the counters into prefix sums (counts[key] = how many items have a key <= this one, i.e. where the block of this key ENDS), then walk the items from LAST to FIRST: counts[key] -= 1 gives the slot of that item in the output. Going backwards puts the last equal item in the last slot of
# its block, so equal items keep their order. No two keys are compared. `stable_counting_pass` is the reusable version used by later problems (here, for each student, the key is the grade).
def stable_counting_pass(items, key_of, max_key):
    counts = [0] * (max_key + 1)
    for item in items:
        counts[key_of(item)] += 1
    for key in range(1, max_key + 1):
        counts[key] += counts[key - 1]
    output = [None] * len(items)
    for index in range(len(items) - 1, -1, -1):
        key = key_of(items[index])
        counts[key] -= 1
        output[counts[key]] = items[index]
    return output


def sort_students_by_grade(students):
    return stable_counting_pass(students, lambda student: student["grade"], 10)


roster = [{"name": "Ana", "grade": 7}, {"name": "Ben", "grade": 3}, {"name": "Cy", "grade": 7}, {"name": "Dee", "grade": 10}, {"name": "Eli", "grade": 3}]
assert [student["name"] for student in sort_students_by_grade(roster)] == ["Ben", "Eli", "Ana", "Cy", "Dee"] and sort_students_by_grade([]) == [] and sort_students_by_grade(roster)[0] is roster[1] and [s["name"] for s in roster] == ["Ana", "Ben", "Cy", "Dee", "Eli"]


# ---- 22 Fix the stale counters ----------------------------------------------------------------------
# Approach: the counters were created ONCE, outside the function, so the second call started with the digits of the first call still counted ([2] came back as [1, 2, 3]). The counters belong INSIDE the function: a fresh list of ten zeros at the start of every call.
def sort_digits_fixed(digits):
    counts = [0] * 10  # fixed: created on every call
    for digit in digits:
        counts[digit] += 1
    sorted_digits = []
    for digit in range(10):
        for _ in range(counts[digit]):
            sorted_digits.append(digit)
    return sorted_digits


assert sort_digits_fixed([3, 1]) == [1, 3] and sort_digits_fixed([2]) == [2] and sort_digits_fixed([]) == [] and sort_digits_fixed([9, 9, 0]) == [0, 9, 9]


# ---- 23 Fix the backward walk ----------------------------------------------------------------------------
# Approach: with prefix sums, counts[key] says where the block of that key ENDS and each placement moves the end back by one, so the items must be walked from LAST to FIRST: then the last item of a key takes the last slot of its block and equal items keep their order. The starter walked first to last, which reverses every group of equal keys (b, d, c, a instead of b, a, c, d).
def stable_sort_by_key_fixed(items, max_key):
    counts = [0] * (max_key + 1)
    for item in items:
        counts[item["key"]] += 1
    for key in range(1, max_key + 1):
        counts[key] += counts[key - 1]
    output = [None] * len(items)
    for index in range(len(items) - 1, -1, -1):  # fixed: walk backwards
        key = items[index]["key"]
        counts[key] -= 1
        output[counts[key]] = items[index]
    return output


assert [item["label"] for item in stable_sort_by_key_fixed([{"label": "a", "key": 1}, {"label": "b", "key": 0}, {"label": "c", "key": 1}, {"label": "d", "key": 1}], 1)] == ["b", "a", "c", "d"] and [item["label"] for item in stable_sort_by_key_fixed([{"label": "x", "key": 2}, {"label": "y", "key": 2}], 2)] == ["x", "y"] and stable_sort_by_key_fixed([], 3) == []


# ---- 24 Descending but stable -------------------------------------------------------------------------
# Approach: sorting ascending and then reversing would also reverse every group of ties. Change the KEY instead: the highest score gets the smallest key (10 - score), then run the same stable ascending placement. Players with equal scores have equal keys and keep their joining order.
def sort_players_by_score_descending(players):
    return stable_counting_pass(players, lambda player: 10 - player["score"], 10)


players = [{"name": "Ana", "score": 3}, {"name": "Ben", "score": 5}, {"name": "Cy", "score": 3}, {"name": "Dee", "score": 5}]
assert [p["name"] for p in sort_players_by_score_descending(players)] == ["Ben", "Dee", "Ana", "Cy"] and [p["name"] for p in sort_players_by_score_descending([{"name": "Zed", "score": 0}, {"name": "Amy", "score": 10}])] == ["Amy", "Zed"] and sort_players_by_score_descending([]) == []


# ---- 25 Sort records by a small key ---------------------------------------------------------------------
# Approach: one reusable sorter: counting_sort_by(items, key_of, max_key) returns a NEW list ordered by the whole number key_of(item), smallest first, equal keys in their original order (the key function tells the sorter what to sort by, e.g. the length of a word). A key that is not a whole number from 0 to max_key would silently disappear (or hit a wrong counter), so refuse it:
# validate EVERY key first and raise an error (a ValueError here, a RangeError in JavaScript). Then the stable placement of Problem 21.
def counting_sort_by(items, key_of, max_key):
    for item in items:
        key = key_of(item)
        whole = (isinstance(key, int) and not isinstance(key, bool)) or (isinstance(key, float) and key.is_integer())
        if not whole or key < 0 or key > max_key:
            raise ValueError("key out of range: " + str(key))
    return stable_counting_pass(items, lambda item: int(key_of(item)), max_key)


def raises_value_error(function):
    try:
        function()
    except ValueError:
        return True
    return False


assert counting_sort_by(["pear", "fig", "plum", "kiwi", "apple"], lambda word: len(word), 5) == ["fig", "pear", "plum", "kiwi", "apple"] and counting_sort_by([], lambda value: value, 3) == [] and raises_value_error(lambda: counting_sort_by([4], lambda value: value, 3)) and raises_value_error(lambda: counting_sort_by([-1], lambda value: value, 3)) and raises_value_error(lambda: counting_sort_by([1.5], lambda value: value, 3)) and raises_value_error(lambda: counting_sort_by(["x"], lambda value: value, 3))

# ---- 26 Sort text by character code --------------------------------------------------------------------
# Approach: Problem 08 sorted lowercase letters with 26 counters and a shift by 97. Real text also holds capitals, spaces and punctuation, but plain English text uses character codes below 128, so 128 counters cover EVERY character: the character code (ord) is the slot, with no shift at all. Rebuild from code 0 up with chr(slot): the space comes before the capitals and the capitals before the lowercase letters.
def sort_by_character_code(text):
    counts = [0] * 128
    for character in text:
        counts[ord(character)] += 1
    characters = []
    for code in range(128):
        characters.append(chr(code) * counts[code])
    return "".join(characters)


assert sort_by_character_code("Hello, World") == " ,HWdellloor" and sort_by_character_code("aB") == "Ba" and sort_by_character_code("") == ""


# ---- 27 Kth smallest from tallies -----------------------------------------------------------------------
# Approach: to find the k-th smallest number you do not need the sorted list, only to know which counter the k-th item falls into. Tally, then walk the counters from slot 0 keeping a running total of how many numbers lie at or below the current slot, and return the slot where that total first reaches k. Counting starts at 1 (k = 1 is the smallest). Return None when k is below 1 or above the number of items.
def kth_smallest_by_counting(numbers, max_value, k):
    if k < 1 or k > len(numbers):
        return None
    counts = tally_scores(numbers, max_value)
    running = 0
    for slot in range(len(counts)):
        running += counts[slot]
        if running >= k:
            return slot
    return None


assert kth_smallest_by_counting([5, 1, 5, 3, 1], 5, 3) == 3 and kth_smallest_by_counting([5, 1, 5, 3, 1], 5, 5) == 5 and kth_smallest_by_counting([5, 1, 5, 3, 1], 5, 6) is None and kth_smallest_by_counting([5, 1, 5, 3, 1], 5, 0) is None and kth_smallest_by_counting([5, 1, 5, 3, 1], 5, 1) == 1 and kth_smallest_by_counting([], 3, 1) is None


# ---- 28 Many rank queries -------------------------------------------------------------------------------
# Approach: "how many marks are at most q?" asked many times: recounting for every question is slow. Build the tally and its PREFIX SUMS once, then answer every query by one lookup: prefix[q]. Queries can lie outside the range: a query below 0 has no marks at or below it (0), a query above max_value has all of them (the total).
def counts_at_most(numbers, max_value, queries):
    prefix = running_totals(tally_scores(numbers, max_value))
    answers = []
    for query in queries:
        if query < 0:
            answers.append(0)
        elif query > max_value:
            answers.append(len(numbers))
        else:
            answers.append(prefix[query])
    return answers


assert counts_at_most([4, 1, 4, 2, 0], 5, [0, 2, 3, 5, 9, -1]) == [1, 3, 3, 5, 5, 0] and counts_at_most([], 3, [1, 2]) == [0, 0] and counts_at_most([1], 1, []) == []


# ---- 29 Refuse a huge range --------------------------------------------------------------------------
# Approach: counting sort on [5, 1000000000] would need a billion counters to sort two numbers. Find the smallest and the biggest number FIRST, compute the range size high - low + 1, and only then decide: if it is at most max_range_size return a new list made with counting sort (with an offset, so negatives work), otherwise return None WITHOUT creating any counters. An empty list gives [].
def sort_if_range_allows(numbers, max_range_size):
    bounds = range_of(numbers)
    if bounds is None:
        return []
    if bounds["size"] > max_range_size:
        return None
    return counting_sort_with_offset(numbers)


assert sort_if_range_allows([3, -2, 0, -2], 100) == [-2, -2, 0, 3] and sort_if_range_allows([5, 1000000000], 1000) is None and sort_if_range_allows([4, 8], 5) == [4, 8] and sort_if_range_allows([4, 9], 5) is None and sort_if_range_allows([], 0) == []


# ---- 30 One digit pass ----------------------------------------------------------------------------------
# Approach: one pass of radix sort orders the numbers by ONE DIGIT ONLY and leaves numbers with equal digits in their original order: a stable counting pass with ten counters whose key is the digit at `place` (1 for the ones, 10 for the tens...): digit = (number // place) % 10, then prefix sums and the right-to-left walk (the shared stable_counting_pass).
def sort_by_digit(numbers, place):
    return stable_counting_pass(numbers, lambda number: (number // place) % 10, 9)


assert sort_by_digit([170, 45, 75, 90, 802, 24, 2, 66], 1) == [170, 90, 802, 2, 24, 45, 75, 66] and sort_by_digit([170, 45, 75, 90, 802, 24, 2, 66], 10) == [802, 2, 24, 45, 66, 170, 75, 90] and sort_by_digit([], 1) == []


# ---- 31 LSD radix sort -------------------------------------------------------------------------------------
# Approach: sort big whole numbers without comparing them and without a counter per number: one stable digit pass (Problem 30) for the ones, then the tens, then the hundreds, and so on, LEAST SIGNIFICANT DIGIT FIRST, until every digit of the largest number has had its pass. After the pass for place p the list is sorted by the digits at place p and below (stability keeps the earlier work). The input is not changed.
def radix_sort_numbers(numbers):
    result = list(numbers)
    biggest = max(result) if len(result) > 0 else 0
    place = 1
    while place <= biggest:
        result = sort_by_digit(result, place)
        place *= 10
    return result


assert radix_sort_numbers([31, 7, 22, 9, 40, 15]) == [7, 9, 15, 22, 31, 40] and radix_sort_numbers([1000, 5, 999, 10]) == [5, 10, 999, 1000] and radix_sort_numbers([]) == [] and radix_sort_numbers([0, 0]) == [0, 0] and radix_sort_numbers([1000000000, 1, 999999999]) == [1, 999999999, 1000000000]
radix_input = [31, 7, 22]
radix_sort_numbers(radix_input)
assert radix_input == [31, 7, 22]


# ---- 32 Radix sort on equal-length words ------------------------------------------------------------------
# Approach: words of the same length behave like numbers whose "digits" are letters, with 26 possible values per position. One stable counting pass per letter position, starting with the LAST position and moving to the first; the slot of a letter is its character code minus 97.
def radix_sort_equal_words(words):
    result = list(words)
    if len(result) == 0:
        return result
    for position in range(len(result[0]) - 1, -1, -1):
        result = stable_counting_pass(result, lambda word, p=position: ord(word[p]) - 97, 25)
    return result


assert radix_sort_equal_words(["tab", "bat", "cat", "act", "tac", "abc"]) == ["abc", "act", "bat", "cat", "tab", "tac"] and radix_sort_equal_words(["b", "a"]) == ["a", "b"] and radix_sort_equal_words([]) == []


# ---- 33 Fix the wrong starting digit -----------------------------------------------------------------------
# Approach: digit_pass is a correct stable pass and must stay as it is. The bug is the ORDER of the passes: radix sort must start with the LEAST significant digit (the ones) and finish with the most significant. The starter went from the highest place down to 1, so the last pass (the ones) decided everything ([21, 12, 22, 11] came out as [11, 21, 12, 22]). Fix: place = 1, 10, 100... upwards.
def digit_pass(numbers, place):
    counts = [0] * 10
    for number in numbers:
        counts[(number // place) % 10] += 1
    for digit in range(1, 10):
        counts[digit] += counts[digit - 1]
    output = [0] * len(numbers)
    for index in range(len(numbers) - 1, -1, -1):
        digit = (numbers[index] // place) % 10
        counts[digit] -= 1
        output[counts[digit]] = numbers[index]
    return output


def radix_sort_fixed(numbers):
    biggest = 0
    for number in numbers:
        if number > biggest:
            biggest = number
    current = numbers
    place = 1  # fixed: start with the ones digit and go up
    while place <= biggest:
        current = digit_pass(current, place)
        place *= 10
    return list(current)


assert radix_sort_fixed([21, 12, 22, 11]) == [11, 12, 21, 22] and radix_sort_fixed([31, 7, 22, 9, 40, 15]) == [7, 9, 15, 22, 31, 40] and radix_sort_fixed([]) == [] and radix_sort_fixed([5]) == [5]


# ---- 34 Radix in any base -------------------------------------------------------------------------------
# Approach: base 10 is a choice, not a rule. In base b a digit has b values, so a pass needs b counters, and a number below b ** d has at most d digits. The digit at `place` is (number // place) % base and `place` is multiplied by base after every pass: a bigger base means fewer passes. A non-empty list always makes at least one pass (even [0]); an empty list makes none.
# Return the sorted new list and the number of passes.
def radix_sort_in_base(numbers, base):
    if len(numbers) == 0:
        return {"sorted": [], "passes": 0}
    result = list(numbers)
    biggest = max(result)
    place = 1
    passes = 0
    while True:
        result = stable_counting_pass(result, lambda number, p=place: (number // p) % base, base - 1)
        passes += 1
        place *= base
        if place > biggest:
            break
    return {"sorted": result, "passes": passes}


values = [170, 45, 75, 90, 802, 24, 2, 66]
assert radix_sort_in_base(values, 10) == {"sorted": [2, 24, 45, 66, 75, 90, 170, 802], "passes": 3} and radix_sort_in_base(values, 256) == {"sorted": [2, 24, 45, 66, 75, 90, 170, 802], "passes": 2} and radix_sort_in_base(values, 2) == {"sorted": [2, 24, 45, 66, 75, 90, 170, 802], "passes": 10} and radix_sort_in_base([], 10) == {"sorted": [], "passes": 0} and radix_sort_in_base([0, 0], 10) == {"sorted": [0, 0], "passes": 1}


# ---- 35 Negatives before radix ---------------------------------------------------------------------------
# Approach: radix sort reads digits, and the digits of a negative number are not what you want. Counting sort with an offset would work for [-5, 3] but not for [-500000000, 500000000], whose range needs a billion counters. So: subtract the smallest number from every number (all values become 0 or more), radix sort the shifted numbers, then add the smallest number back.
def radix_sort_with_negatives(numbers):
    if len(numbers) == 0:
        return []
    smallest = min(numbers)
    shifted = [number - smallest for number in numbers]
    return [number + smallest for number in radix_sort_numbers(shifted)]


assert radix_sort_with_negatives([4, -7, 12, -3]) == [-7, -3, 4, 12] and radix_sort_with_negatives([-500000000, 500000000, 3]) == [-500000000, 3, 500000000] and radix_sort_with_negatives([]) == [] and radix_sort_with_negatives([-1, -1]) == [-1, -1]


# ---- 36 Group letters by how often ---------------------------------------------------------------------
# Approach: counting sort can be applied to the COUNTS themselves. After tallying the letters of a text, every count is a whole number from 1 to the text length, so it can be used as a bucket number: bucket c holds the letters that occur EXACTLY c times, in alphabetical order. Fill the buckets while walking the alphabet from a to z, so no comparison is needed for the order. There are len(text) + 1 buckets
# and bucket 0 is always empty.
def letters_by_count(text):
    counts = [0] * 26
    for letter in text:
        counts[ord(letter) - 97] += 1
    buckets = [[] for _ in range(len(text) + 1)]
    for slot in range(26):
        if counts[slot] > 0:
            buckets[counts[slot]].append(chr(slot + 97))
    return buckets


assert letters_by_count("banana") == [[], ["b"], ["n"], ["a"], [], [], []] and letters_by_count("aab") == [[], ["b"], ["a"], []] and letters_by_count("") == [[]]


# ---- 37 Frequency then value ----------------------------------------------------------------------------
# Approach: sort numbers so that the number that occurs MOST OFTEN comes first, copies together; equal frequencies: the smaller number first. Two stable counting passes, the most important key LAST (the same trick radix sort relies on): first a pass keyed by the number itself (the secondary key), then a pass keyed by total - frequency (the primary key: the most frequent number gets the smallest key).
def sort_by_frequency_then_value(numbers, max_value):
    counts = tally_scores(numbers, max_value)
    total = len(numbers)
    by_value = stable_counting_pass(numbers, lambda number: number, max_value)
    return stable_counting_pass(by_value, lambda number: total - counts[number], total)


assert sort_by_frequency_then_value([4, 6, 2, 6, 4, 4, 1], 6) == [4, 4, 4, 6, 6, 1, 2] and sort_by_frequency_then_value([3, 1, 2], 3) == [1, 2, 3] and sort_by_frequency_then_value([], 5) == [] and sort_by_frequency_then_value([2, 2, 1, 1, 3], 3) == [1, 1, 2, 2, 3]


# ---- 38 Bucket sort for fractions -----------------------------------------------------------------------
# Approach: fractions such as 0.42 have no counter slot, but they can be spread over equal slices of the range [0, 1). SCATTER each value into the bucket int(value * bucket_count), sort each (short) bucket by hand with insertion sort, and join the buckets from the first to the last: no value is compared with a value of another bucket. Fast when the values are spread evenly, quadratic when they all land in one
# bucket. (The min() only guards against a product that rounds up to bucket_count.)
def bucket_sort_fractions(values, bucket_count):
    buckets = [[] for _ in range(bucket_count)]
    for value in values:
        buckets[min(int(value * bucket_count), bucket_count - 1)].append(value)
    result = []
    for bucket in buckets:
        for next_place in range(1, len(bucket)):
            value = bucket[next_place]
            slot = next_place
            while slot > 0 and bucket[slot - 1] > value:
                bucket[slot] = bucket[slot - 1]
                slot -= 1
            bucket[slot] = value
        result.extend(bucket)
    return result


assert bucket_sort_fractions([0.42, 0.07, 0.99, 0.5, 0.45, 0.01], 4) == [0.01, 0.07, 0.42, 0.45, 0.5, 0.99] and bucket_sort_fractions([0.3, 0.3, 0.1], 1) == [0.1, 0.3, 0.3] and bucket_sort_fractions([], 5) == []


# ---- 39 Fullest bucket --------------------------------------------------------------------------------
# Approach: bucket sort is fast only when the values are spread evenly; to see the spread count the values per bucket. The range low..high is cut into bucket_count slices of equal width and the bucket of a value is int((value - low) * bucket_count / (high - low)); the value `high` itself would give bucket_count, which does not exist, so it belongs to the LAST bucket. Return the index of the bucket
# holding the most values (the smallest index if several are tied), or -1 when there are no values.
def fullest_bucket(values, low, high, bucket_count):
    if len(values) == 0:
        return -1
    counts = [0] * bucket_count
    for value in values:
        bucket = int((value - low) * bucket_count / (high - low))
        if bucket >= bucket_count:
            bucket = bucket_count - 1
        counts[bucket] += 1
    best = 0
    for index in range(1, bucket_count):
        if counts[index] > counts[best]:
            best = index
    return best


assert fullest_bucket([12, 18, 15, 3, 14, 19], 0, 20, 4) == 3 and fullest_bucket([1, 2, 3, 9, 10], 0, 10, 5) == 1 and fullest_bucket([10, 10], 0, 10, 5) == 4 and fullest_bucket([], 0, 10, 5) == -1


# ---- 40 Relative order sort -------------------------------------------------------------------------------
# Approach: a shop shows its best sellers in a fixed order and all other products after them in ascending order. Counters indexed by value: first write the TEMPLATE values in template order, each repeated as often as it occurs (clearing its counter so it is not written again; a template value that does not occur adds nothing), then walk the counters from 0 up and write everything that is left.
def relative_order_sort(numbers, template):
    counts = [0] * 1001
    for number in numbers:
        counts[number] += 1
    result = []
    for value in template:
        for _ in range(counts[value]):
            result.append(value)
        counts[value] = 0
    for value in range(1001):
        for _ in range(counts[value]):
            result.append(value)
    return result


assert relative_order_sort([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]) == [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19] and relative_order_sort([5, 1, 5], []) == [1, 5, 5] and relative_order_sort([4, 4], [9, 4]) == [4, 4] and relative_order_sort([], [1, 2]) == []


# ---- 41 Radix sort for words of any length -------------------------------------------------------------
# Approach: real word lists mix short and long words, and in dictionary order 'ba' comes before 'bat': a word that ends early comes before any longer word that starts the same way. One stable pass per letter position, STARTING AT THE LAST POSITION OF THE LONGEST WORD and moving left. In a pass, a word too short to have a letter at that position gets the digit 0 ("nothing", so it comes first), and the letters a to z get 1 to 26: 27 counters.
def radix_sort_words(words):
    result = list(words)
    longest = 0
    for word in result:
        if len(word) > longest:
            longest = len(word)
    for position in range(longest - 1, -1, -1):
        result = stable_counting_pass(result, lambda word, p=position: 0 if p >= len(word) else ord(word[p]) - 96, 26)
    return result


assert radix_sort_words(["bat", "ba", "apple", "a", "b"]) == ["a", "apple", "b", "ba", "bat"] and radix_sort_words(["dog", "do", "door", "d"]) == ["d", "do", "dog", "door"] and radix_sort_words([]) == [] and radix_sort_words(["b", "", "a"]) == ["", "a", "b"]


# ---- 42 Linear sort up to n squared ---------------------------------------------------------------------
# Approach: a bigger base means fewer passes (Problem 34). Choose the base cleverly: with n numbers each from 0 to n * n - 1, base n turns every number into EXACTLY TWO digits: low = number % n and high = number // n, both from 0 to n - 1. Two stable counting passes with n counters each (first by low, then by high) sort in O(n), although the numbers can be as large as a million when n is 1000.
def sort_up_to_n_squared(numbers):
    n = len(numbers)
    if n == 0:
        return []
    by_low = stable_counting_pass(numbers, lambda number: number % n, n - 1)
    return stable_counting_pass(by_low, lambda number: number // n, n - 1)


assert sort_up_to_n_squared([15, 3, 8, 0, 12, 7]) == [0, 3, 7, 8, 12, 15] and sort_up_to_n_squared([8, 0, 3, 8]) == [0, 3, 8, 8] and sort_up_to_n_squared([0]) == [0] and sort_up_to_n_squared([]) == []
squares = [(index * 7919) % 1000000 for index in range(1000)]
assert sort_up_to_n_squared(squares) == sorted(squares)


# ---- 43 Sort a permutation in place -------------------------------------------------------------------
# Approach: when the list holds exactly 1, 2, ..., n in some order (a permutation) the sorted list is known in advance: the value v belongs at index v - 1, so the list can be its own table, with no counters. For each index, while the value there is not index + 1, swap it into its own slot value - 1; every swap puts one value in its final place for good, so there are at most n - 1 swaps in all.
# Return the number of swaps; the list is changed in place. Valid input is promised.
def sort_permutation_in_place(numbers):
    swaps = 0
    for index in range(len(numbers)):
        while numbers[index] != index + 1:
            target = numbers[index] - 1
            numbers[index], numbers[target] = numbers[target], numbers[index]
            swaps += 1
    return swaps


a = [3, 1, 4, 2]
assert sort_permutation_in_place(a) == 3 and a == [1, 2, 3, 4]
b = [5, 4, 3, 2, 1]
assert sort_permutation_in_place(b) == 2 and b == [1, 2, 3, 4, 5]
c = [1, 2, 3]
assert sort_permutation_in_place(c) == 0 and c == [1, 2, 3] and sort_permutation_in_place([]) == 0
d = list(range(100000, 0, -1))
assert sort_permutation_in_place(d) == 50000 and d == list(range(1, 100001))


# ---- 44 Maximum gap by buckets -----------------------------------------------------------------------
# Approach: the maximum gap is the biggest difference between two neighbours of the sorted list. Sorting finds it in n log n, buckets in O(n): with n numbers from low to high there are n - 1 gaps that add up to high - low, so the biggest gap is at least bucket_size = max(1, (high - low) // (n - 1)). Cut the range into buckets of that width (bucket of a number: (number - low) // bucket_size) and remember only the
# smallest and largest number of each bucket: two numbers in the SAME bucket are closer than bucket_size, so the answer is the biggest difference between a bucket's minimum and the maximum of the previous NON-EMPTY bucket. Fewer than two numbers: 0. Nothing is sorted.
def maximum_gap(numbers):
    if len(numbers) < 2:
        return 0
    low = min(numbers)
    high = max(numbers)
    bucket_size = max(1, (high - low) // (len(numbers) - 1))
    bucket_count = (high - low) // bucket_size + 1
    smallest = [None] * bucket_count
    largest = [None] * bucket_count
    for number in numbers:
        bucket = (number - low) // bucket_size
        if smallest[bucket] is None or number < smallest[bucket]:
            smallest[bucket] = number
        if largest[bucket] is None or number > largest[bucket]:
            largest[bucket] = number
    best = 0
    previous_largest = None
    for bucket in range(bucket_count):
        if smallest[bucket] is None:
            continue
        if previous_largest is not None and smallest[bucket] - previous_largest > best:
            best = smallest[bucket] - previous_largest
        previous_largest = largest[bucket]
    return best


assert maximum_gap([3, 6, 9, 1]) == 3 and maximum_gap([100, 3, 2, 3, 40, 50]) == 50 and maximum_gap([5, 5, 5]) == 0 and maximum_gap([10]) == 0 and maximum_gap([]) == 0
gap_data = [(index * 7919) % 100003 for index in range(1000)]
gap_sorted = sorted(gap_data)
assert maximum_gap(gap_data) == max(gap_sorted[i + 1] - gap_sorted[i] for i in range(999))


# ---- 45 H-index by counting --------------------------------------------------------------------------
# Approach: the h-index is the largest h such that at least h papers have at least h citations each. The list is unsorted and counting does the job in O(n): no paper can help an h larger than the number of papers n, so first CAP every citation count at n (a paper with a billion citations then needs no billion counters), tally the capped counts in n + 1 counters, then walk h from n down to 1 keeping a running
# total of the papers with at least h citations, and return the first h whose total is at least h (or 0).
def h_index_by_counting(citations):
    n = len(citations)
    counts = [0] * (n + 1)
    for citation in citations:
        counts[min(citation, n)] += 1
    papers = 0
    for h in range(n, 0, -1):
        papers += counts[h]
        if papers >= h:
            return h
    return 0


assert h_index_by_counting([3, 0, 6, 1, 5]) == 3 and h_index_by_counting([1, 3, 1]) == 1 and h_index_by_counting([100]) == 1 and h_index_by_counting([0, 0]) == 0 and h_index_by_counting([]) == 0 and h_index_by_counting([1000000000] * 5) == 5


# ---- 46 Live score board -----------------------------------------------------------------------------
# Approach: a game records finished scores from 0 to max_score while players keep arriving, and the board must answer at any moment. Keep the TALLY in a counter list inside a class: no list of scores and no sorting. add refuses a score that is not a whole number from 0 to max_score (a bad slot would hit the wrong counter) with an error (ValueError; RangeError in JavaScript). kth_best(rank) walks the counters
# from the TOP score down until the running total reaches the rank (rank 1 is the best, repeats count, -1 when the rank is below 1 or above the number of scores); count_at_least(score) adds up the counters from `score` up to max_score.
class ScoreBoard:
    def __init__(self, max_score):
        self.max_score = max_score
        self.counts = [0] * (max_score + 1)
        self.total = 0

    def add(self, score):
        whole = (isinstance(score, int) and not isinstance(score, bool)) or (isinstance(score, float) and score.is_integer())
        if not whole or score < 0 or score > self.max_score:
            raise ValueError("score out of range: " + str(score))
        self.counts[int(score)] += 1
        self.total += 1

    def kth_best(self, rank):
        if rank < 1 or rank > self.total:
            return -1
        running = 0
        for score in range(self.max_score, -1, -1):
            running += self.counts[score]
            if running >= rank:
                return score
        return -1

    def count_at_least(self, score):
        count = 0
        for slot in range(max(score, 0), self.max_score + 1):
            count += self.counts[slot]
        return count


board = ScoreBoard(100)
for score in (70, 95, 70, 88):
    board.add(score)
assert board.kth_best(3) == 70 and board.kth_best(5) == -1 and board.kth_best(0) == -1 and board.kth_best(1) == 95 and board.count_at_least(80) == 2 and board.count_at_least(0) == 4 and board.count_at_least(101) == 0 and raises_value_error(lambda: board.add(101)) and raises_value_error(lambda: board.add(-1)) and raises_value_error(lambda: board.add(2.5)) and board.total == 4


# ---- 47 Sort IPv4 addresses ------------------------------------------------------------------------------
# Approach: sorted as plain text '192.168.1.10' comes before '192.168.1.2' (the character '1' is smaller than '2'); as addresses it must come after. Think of an address as a four-digit number whose digits are in BASE 256: split each address into four numbers (split('.') and int), then four stable passes with 256 counters each: the LAST part first, the first part last. Equal addresses stay together.
def sort_ip_addresses(addresses):
    entries = [{"parts": [int(part) for part in address.split(".")], "text": address} for address in addresses]
    for position in range(3, -1, -1):
        entries = stable_counting_pass(entries, lambda entry, p=position: entry["parts"][p], 255)
    return [entry["text"] for entry in entries]


assert sort_ip_addresses(["10.0.0.9", "10.0.0.10", "9.255.0.1", "10.0.0.2"]) == ["9.255.0.1", "10.0.0.2", "10.0.0.9", "10.0.0.10"] and sort_ip_addresses(["192.168.1.20", "192.168.1.3", "192.168.1.20"]) == ["192.168.1.3", "192.168.1.20", "192.168.1.20"] and sort_ip_addresses([]) == []


# ---- 48 Radix exchange sort ---------------------------------------------------------------------------
# Approach: LSD radix sort needs an output list in every pass. The binary MOST-significant-bit-first version, RADIX EXCHANGE SORT, works in place: look at one bit at a time from the top: partition the range with two pointers so that numbers whose current bit is 0 come first and those with bit 1 after (no two numbers are ever compared), then sort each part by the next lower bit. The bit with value
# `place` of a number is (number // place) % 2; start with place = 2 ** (bits - 1) and halve it at each deeper level. Stop when a range has fewer than two numbers or `place` is below 1.
def radix_exchange_sort(numbers, bits):
    def sort_range(low, high, place):
        if high - low + 1 < 2 or place < 1:
            return
        left = low
        right = high
        while left <= right:
            if (numbers[left] // place) % 2 == 0:
                left += 1
            elif (numbers[right] // place) % 2 == 1:
                right -= 1
            else:
                numbers[left], numbers[right] = numbers[right], numbers[left]
                left += 1
                right -= 1
        sort_range(low, left - 1, place // 2)
        sort_range(left, high, place // 2)

    sort_range(0, len(numbers) - 1, 2 ** (bits - 1))
    return numbers


a = [5, 3, 7, 0, 6, 1]
assert radix_exchange_sort(a, 3) == [0, 1, 3, 5, 6, 7] and a == [0, 1, 3, 5, 6, 7] and radix_exchange_sort([1, 0, 1, 0], 1) == [0, 0, 1, 1] and radix_exchange_sort([], 4) == []
exchange_data = [(index * 7919) % 4096 for index in range(1000)]
assert radix_exchange_sort(list(exchange_data), 12) == sorted(exchange_data)


# ---- 49 Which strategy is cheaper ---------------------------------------------------------------------
# Approach: estimate the cost of each option before sorting a big batch of n numbers between low and high. COUNTING costs n + k with k = high - low + 1. RADIX (base 10, after shifting by low) costs d * (n + 10) with d the number of decimal digits of high - low (at least 1). COMPARISON costs n * L, where L is the smallest whole number with 2 ** L >= n (0 when n is 1). Return the name of the
# cheapest; on a tie prefer counting, then radix. d and L come from small loops.
def cheapest_sort(item_count, low, high):
    counting = item_count + (high - low + 1)
    digits = 1
    span = (high - low) // 10
    while span > 0:
        digits += 1
        span //= 10
    radix = digits * (item_count + 10)
    levels = 0
    while 2 ** levels < item_count:
        levels += 1
    comparison = item_count * levels
    if counting <= radix and counting <= comparison:
        return "counting"
    if radix <= comparison:
        return "radix"
    return "comparison"


assert cheapest_sort(1000, 0, 100) == "counting" and cheapest_sort(100000, 0, 1000000) == "radix" and cheapest_sort(1000, 0, 1000000000) == "comparison" and cheapest_sort(10, 0, 9) == "counting" and cheapest_sort(1, 5, 5) == "comparison"  # one item needs no comparisons at all


# ---- 50 Adaptive number sorter ----------------------------------------------------------------------------
# Approach: the whole topic in one tool. sort_numbers finds low, high and the range size high - low + 1, then picks the method BEFORE allocating anything: 'counting' (counters with the offset number - low, then rebuild) when the range size is at most 2 * len(numbers), otherwise 'radix' (subtract low from every number, LSD passes in base 10, add low back). It returns the sorted new list and the method used;
# an empty list returns method 'none' and is not counted. stats() says how many sorts used each method so far.
class AdaptiveSorter:
    def __init__(self):
        self.counting_runs = 0
        self.radix_runs = 0

    def sort_numbers(self, numbers):
        bounds = range_of(numbers)
        if bounds is None:
            return {"sorted": [], "method": "none"}
        if bounds["size"] <= 2 * len(numbers):
            self.counting_runs += 1
            return {"sorted": counting_sort_with_offset(numbers), "method": "counting"}
        self.radix_runs += 1
        shifted = [number - bounds["low"] for number in numbers]
        return {"sorted": [number + bounds["low"] for number in radix_sort_numbers(shifted)], "method": "radix"}

    def stats(self):
        return {"counting": self.counting_runs, "radix": self.radix_runs}


sorter = AdaptiveSorter()
assert sorter.sort_numbers([5, -2, 3, 5, 0]) == {"sorted": [-2, 0, 3, 5, 5], "method": "counting"} and sorter.sort_numbers([1000000, -5, 42]) == {"sorted": [-5, 42, 1000000], "method": "radix"} and sorter.sort_numbers([]) == {"sorted": [], "method": "none"} and sorter.stats() == {"counting": 1, "radix": 1}
assert sorter.sort_numbers([7]) == {"sorted": [7], "method": "counting"} and sorter.stats() == {"counting": 2, "radix": 1} and AdaptiveSorter().stats() == {"counting": 0, "radix": 0}

print("OK")
