"""
PYTHON SOLUTIONS: Linear Search (all 50 practice problems)

JavaScript course, Phase 6, topic 1. The problems are in 06-searching-and-sorting/01-linear-search/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (searchReport -> search_report). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "found", "index", "comparisons", "minWeight" stay as written), `===` on numbers
and strings -> `==`. A function passed in (getKey, isSame, readNext) is just a Python function or lambda.

Python already has `list.index`, `in` and `any`; the problems ask for the loop itself, so the loop comes first and a comment
names the built-in you would normally use.
"""


def make_stream(items):
    """Test helper: a readNext() function that returns the items one by one and then None, like a file being read."""
    position = [0]

    def read_next():
        if position[0] >= len(items):
            return None
        position[0] += 1
        return items[position[0] - 1]

    return read_next


# ---- 01 Search report ---------------------------------------------------------------------------------
# Approach: scan from the front, count one comparison per item tested, and stop at the first match (so a hit at index i costs i + 1 comparisons and a miss
# costs all n). The answer is one object: found, the index of the first occurrence, and the comparisons made.
def search_report(items, target):
    comparisons = 0
    for index in range(len(items)):
        comparisons += 1
        if items[index] == target:
            return {"found": True, "index": index, "comparisons": comparisons}
    return {"found": False, "index": -1, "comparisons": comparisons}


assert search_report([7, 3, 9, 3], 9) == {"found": True, "index": 2, "comparisons": 3}
assert search_report([7, 3, 9, 3], 5) == {"found": False, "index": -1, "comparisons": 4} and search_report([], 5) == {"found": False, "index": -1, "comparisons": 0}
assert search_report([7, 3, 9, 3], 3) == {"found": True, "index": 1, "comparisons": 2}


# ---- 02 First capital letter -----------------------------------------------------------------------------
# Approach: a string is a row of characters, so scan it like a list. A character is one of the plain English capitals when 'A' <= c <= 'Z' (str.isupper()
# would also accept capitals of other alphabets). Return the first index that qualifies.
def first_capital_index(text):
    for index in range(len(text)):
        if "A" <= text[index] <= "Z":
            return index
    return -1


assert first_capital_index("hello World") == 6 and first_capital_index("all lower 123") == -1 and first_capital_index("") == -1 and first_capital_index("Abc") == 0


# ---- 03 Last sighting ------------------------------------------------------------------------------
# Approach: to find the LAST occurrence, scan from the back: the first hit seen from the back is the last occurrence. Start at the last index, count one comparison
# per item tested, stop at the first match.
def last_sighting(items, target):
    comparisons = 0
    for index in range(len(items) - 1, -1, -1):
        comparisons += 1
        if items[index] == target:
            return {"index": index, "comparisons": comparisons}
    return {"index": -1, "comparisons": comparisons}


assert last_sighting([5, 9, 5, 9, 5, 2], 9) == {"index": 3, "comparisons": 3} and last_sighting([1, 2, 3], 7) == {"index": -1, "comparisons": 3} and last_sighting([], 7) == {"index": -1, "comparisons": 0}


# ---- 04 Occurrence summary -------------------------------------------------------------------------
# Approach: it needs the count and the LAST position, so the scan has to test every item (one loop, no early exit): count every match, remember the first index
# the first time, and overwrite `last` every time.
def occurrence_summary(items, target):
    count = 0
    first = -1
    last = -1
    for index in range(len(items)):
        if items[index] == target:
            count += 1
            if first == -1:
                first = index
            last = index
    return {"count": count, "first": first, "last": last}


assert occurrence_summary([4, 8, 4, 1, 4], 4) == {"count": 3, "first": 0, "last": 4} and occurrence_summary([4, 8], 5) == {"count": 0, "first": -1, "last": -1}
assert occurrence_summary([9, 4, 9], 4) == {"count": 1, "first": 1, "last": 1} and occurrence_summary([], 1) == {"count": 0, "first": -1, "last": -1}


# ---- 05 Which comes first ----------------------------------------------------------------------------
# Approach: one scan that stops at the first item equal to a or b (they are different values, so an item cannot be both). Whichever is met first wins; a value that
# is present always beats one that is absent, and reaching the end means neither is there.
def which_comes_first(items, a, b):
    for item in items:
        if item == a:
            return "a"
        if item == b:
            return "b"
    return "neither"


assert which_comes_first(["x", "y", "z"], "z", "y") == "b" and which_comes_first([1, 2, 3], 3, 9) == "a" and which_comes_first([1, 2], 8, 9) == "neither" and which_comes_first([], 1, 2) == "neither"


# ---- 06 Fixed point seat -----------------------------------------------------------------------------
# Approach: a fixed point is a slot whose value equals its own index. The array is not sorted, so scan from the front and return the first index i with numbers[i] == i.
def first_fixed_point(numbers):
    for index in range(len(numbers)):
        if numbers[index] == index:
            return index
    return -1


assert first_fixed_point([4, 1, 7, 3]) == 1 and first_fixed_point([5, 6, 7]) == -1 and first_fixed_point([0, 9]) == 0 and first_fixed_point([]) == -1 and first_fixed_point([-1, 1]) == 1


# ---- 07 Time-boxed search ------------------------------------------------------------------------------
# Approach: never test more than `budget` items. Scan, counting comparisons; a match within the budget is 'found'. When the loop ends without a match, the answer
# depends on WHY it ended: if every item was tested the target is 'missing', otherwise the budget ran out first: 'gave up'.
def search_with_budget(items, target, budget):
    comparisons = 0
    for index in range(len(items)):
        if comparisons == budget:
            return {"status": "gave up", "index": -1, "comparisons": comparisons}
        comparisons += 1
        if items[index] == target:
            return {"status": "found", "index": index, "comparisons": comparisons}
    return {"status": "missing", "index": -1, "comparisons": comparisons}


assert search_with_budget([4, 8, 15, 16], 15, 3) == {"status": "found", "index": 2, "comparisons": 3}
assert search_with_budget([4, 8, 15, 16], 16, 3) == {"status": "gave up", "index": -1, "comparisons": 3}
assert search_with_budget([4, 8, 15, 16], 99, 4) == {"status": "missing", "index": -1, "comparisons": 4}
assert search_with_budget([4], 4, 0) == {"status": "gave up", "index": -1, "comparisons": 0} and search_with_budget([], 4, 0) == {"status": "missing", "index": -1, "comparisons": 0}
assert search_with_budget([4, 8], 99, 1000) == {"status": "missing", "index": -1, "comparisons": 2}


# ---- 08 Neighbours of a value -------------------------------------------------------------------------
# Approach: find the first occurrence, then read the item just before it and the item just after it, with None on a side that has no neighbour (the first item has no
# left neighbour, the last has no right one). A missing target gives None for the whole answer.
def seat_neighbours(items, target):
    for index in range(len(items)):
        if items[index] == target:
            before = items[index - 1] if index > 0 else None
            after = items[index + 1] if index + 1 < len(items) else None
            return {"before": before, "after": after}
    return None


assert seat_neighbours(["a", "b", "c"], "b") == {"before": "a", "after": "c"} and seat_neighbours(["a", "b", "c"], "a") == {"before": None, "after": "b"} and seat_neighbours(["a"], "z") is None
assert seat_neighbours(["a", "b", "c"], "c") == {"before": "b", "after": None} and seat_neighbours(["a"], "a") == {"before": None, "after": None} and seat_neighbours(["a", "b", "a", "c"], "a") == {"before": None, "after": "b"}


# ---- 09 Close enough reading ---------------------------------------------------------------------------
# Approach: decimals carry tiny errors (0.1 + 0.2 is not == 0.3 in Python either), so do not test for an exact match: a reading is close enough when its DISTANCE from the
# target, abs(reading - target), is at most the tolerance (exactly `tolerance` away counts). Return the first such index. (Built in: math.isclose.)
def first_within_tolerance(readings, target, tolerance):
    for index in range(len(readings)):
        if abs(readings[index] - target) <= tolerance:
            return index
    return -1


assert first_within_tolerance([10.5, 9.8, 10.04], 10, 0.1) == 2 and first_within_tolerance([0.5, 0.1 + 0.2], 0.3, 0.000001) == 1 and first_within_tolerance([1, 2], 5, 0.5) == -1
assert 0.1 + 0.2 != 0.3 and first_within_tolerance([1, 2], 2, 0) == 1 and first_within_tolerance([], 1, 1) == -1 and first_within_tolerance([4, 6], 5, 1) == 0


# ---- 10 Search a ragged table ----------------------------------------------------------------------------
# Approach: read row by row and left to right inside each row. Rows have different lengths (some none), so the inner loop must use the length of THAT row, not of row 0.
# Stop as soon as the value is found and return its address {row, col}.
def find_in_ragged_rows(rows, target):
    for row in range(len(rows)):
        for col in range(len(rows[row])):
            if rows[row][col] == target:
                return {"row": row, "col": col}
    return None


assert find_in_ragged_rows([[4, 5], [], [7, 8, 9]], 8) == {"row": 2, "col": 1} and find_in_ragged_rows([[1], [2, 3]], 9) is None and find_in_ragged_rows([], 1) is None
assert find_in_ragged_rows([[], [], [5]], 5) == {"row": 2, "col": 0} and find_in_ragged_rows([[1, 1], [1]], 1) == {"row": 0, "col": 0}


# ---- 11 Column by column --------------------------------------------------------------------------------
# Approach: the booking system fills seats down the first column, then down the second, and so on, so make the COLUMN the outer loop and the row the inner one. The answer
# can differ from the row-by-row order when the value appears in several cells. Check for an empty grid before reading grid[0] (its width).
def first_hit_by_columns(grid, target):
    if len(grid) == 0:
        return None
    for col in range(len(grid[0])):
        for row in range(len(grid)):
            if grid[row][col] == target:
                return {"row": row, "col": col}
    return None


assert first_hit_by_columns([[1, 7], [7, 2]], 7) == {"row": 1, "col": 0} and first_hit_by_columns([[1, 2], [3, 4]], 9) is None and first_hit_by_columns([], 9) is None
assert first_hit_by_columns([[], []], 1) is None and find_in_ragged_rows([[1, 7], [7, 2]], 7) == {"row": 0, "col": 1}


# ---- 12 First empty row ---------------------------------------------------------------------------------
# Approach: a row is EMPTY when every one of its cells is 0 (a row with no cells counts as empty). Test each row: stop testing a row at its first non-zero cell, and stop the
# whole search at the first empty row.
def first_empty_row(grid):
    for row in range(len(grid)):
        empty = True
        for col in range(len(grid[row])):
            if grid[row][col] != 0:
                empty = False
                break
        if empty:
            return row
    return -1


assert first_empty_row([[0, 3], [0, 0], [5, 0]]) == 1 and first_empty_row([[1], [2]]) == -1 and first_empty_row([[]]) == 0 and first_empty_row([]) == -1 and first_empty_row([[1, 2], [3], []]) == 2


# ---- 13 Fix the grid search ------------------------------------------------------------------------------
# Approach: the buggy version used `break`, which only leaves the INNER loop, so the outer loop went on and a later match overwrote the answer (it reported the last match
# of a row-major scan of the rows, not the first). The fix: return the address the moment a match is found, which leaves both loops at once.
def find_first_in_grid(grid, target):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == target:
                return {"row": row, "col": col}
    return None


assert find_first_in_grid([[1, 7, 3], [4, 5, 7]], 7) == {"row": 0, "col": 1} and find_first_in_grid([[1, 2]], 9) is None and find_first_in_grid([], 1) is None and find_first_in_grid([[4, 5, 7]], 7) == {"row": 0, "col": 2}


# ---- 14 Fix the early give-up ---------------------------------------------------------------------------
# Approach: two bugs. (1) The loop stopped one item early (`index < len - 1`), so the LAST word was never tested: it must run to the end. (2) The function returned nothing
# (undefined in JavaScript, None in Python) when the loop finished without a match, instead of -1: the "not found" answer belongs AFTER the loop.
def index_of_word(words, wanted):
    for index in range(len(words)):
        if words[index] == wanted:
            return index
    return -1


assert index_of_word(["red", "green", "blue"], "blue") == 2 and index_of_word(["red"], "pink") == -1 and index_of_word([], "red") == -1 and index_of_word(["red", "green"], "red") == 0


# ---- 15 Find by key function -------------------------------------------------------------------------------
# Approach: instead of a new loop for each kind of search, take a function that extracts the key: call get_key(item) once per item, in order, and return the first ITEM (the very
# same object or value) whose key equals the wanted one, or None.
def find_by_key(items, get_key, wanted):
    for item in items:
        if get_key(item) == wanted:
            return item
    return None


orders = [{"id": "A1"}, {"id": "B7"}]
assert find_by_key(orders, lambda order: order["id"], "B7") is orders[1] and find_by_key(["pear", "fig", "plum"], lambda word: len(word), 3) == "fig" and find_by_key(["pear"], lambda word: len(word), 9) is None
calls = []
find_by_key([1, 2, 3], lambda item: calls.append(item) or item, 2)
assert calls == [1, 2]  # one call per item, stopped at the match


# ---- 16 Pluggable equality ------------------------------------------------------------------------------
# Approach: == is not always the right test (names differ in capitals, measurements by a tiny amount, NaN never equals anything). Make the test a PARAMETER: a linear search that
# decides a match by calling is_same(item, target), item first and target second.
def index_with_equality(items, target, is_same):
    for index in range(len(items)):
        if is_same(items[index], target):
            return index
    return -1


assert index_with_equality(["Ana", "BEN", "cy"], "ben", lambda a, b: a.lower() == b.lower()) == 1 and index_with_equality([1, 2.04, 3], 2, lambda a, b: abs(a - b) < 0.1) == 1
assert index_with_equality([1, 2], 9, lambda a, b: a == b) == -1 and index_with_equality([float("nan")], float("nan"), lambda a, b: a != a and b != b) == 0 and index_with_equality([], 1, lambda a, b: True) == -1


# ---- 17 Record high days -----------------------------------------------------------------------------
# Approach: a record high is a day strictly higher than every earlier day (day 0 always is). Do not look back at all earlier days: remember the highest price so far and compare
# each day with it; a price equal to the highest is not a new record. Start with "nothing yet" so that day 0 qualifies even when prices are negative.
def record_high_days(prices):
    records = []
    highest = None
    for index in range(len(prices)):
        if highest is None or prices[index] > highest:
            records.append(index)
            highest = prices[index]
    return records


assert record_high_days([5, 3, 5, 8, 2, 9]) == [0, 3, 5] and record_high_days([4, 4, 4]) == [0] and record_high_days([]) == [] and record_high_days([-5, -9, -2]) == [0, 2]


# ---- 18 Both ends of a letter ---------------------------------------------------------------------------
# Approach: find `first` with a forward scan that stops at the first hit. Only if that found something, find `last` with a backward scan that stops at the first hit (if the forward scan
# found nothing, the answer is already -1 and -1, with no second scan). Count one look per character tested over both scans together.
def first_and_last_position(text, letter):
    looks = 0
    first = -1
    for index in range(len(text)):
        looks += 1
        if text[index] == letter:
            first = index
            break
    if first == -1:
        return {"first": -1, "last": -1, "looks": looks}
    last = first
    for index in range(len(text) - 1, -1, -1):
        looks += 1
        if text[index] == letter:
            last = index
            break
    return {"first": first, "last": last, "looks": looks}


assert first_and_last_position("banana", "a") == {"first": 1, "last": 5, "looks": 3} and first_and_last_position("banana", "x") == {"first": -1, "last": -1, "looks": 6} and first_and_last_position("b", "b") == {"first": 0, "last": 0, "looks": 2}
assert first_and_last_position("", "a") == {"first": -1, "last": -1, "looks": 0}


# ---- 19 First difference -------------------------------------------------------------------------------
# Approach: walk both arrays together; the first index where the numbers disagree is the answer. If one array is a prefix of the other (it matches as far as it goes), the first
# difference is at the index where the shorter one ends. Equal arrays give -1.
def first_difference(first, second):
    shortest = min(len(first), len(second))
    for index in range(shortest):
        if first[index] != second[index]:
            return index
    if len(first) != len(second):
        return shortest
    return -1


assert first_difference([1, 2, 3], [1, 2, 4]) == 2 and first_difference([1, 2], [1, 2, 3]) == 2 and first_difference([5], [5]) == -1 and first_difference([], []) == -1 and first_difference([], [1]) == 0 and first_difference([2, 9, 3], [2]) == 1


# ---- 20 Contains both ---------------------------------------------------------------------------------
# Approach: a single scan with two flags. Stopping at the first hit would be wrong (the other value may still be missing), so keep going until BOTH have been seen, then stop. If a
# and b are equal one occurrence sets both flags.
def contains_both(items, a, b):
    seen_a = False
    seen_b = False
    for item in items:
        if item == a:
            seen_a = True
        if item == b:
            seen_b = True
        if seen_a and seen_b:
            return True
    return False


assert contains_both([3, 8, 1, 5], 8, 5) is True and contains_both([3, 8, 1], 8, 5) is False and contains_both([4], 4, 4) is True and contains_both([], 1, 1) is False and contains_both([5, 5], 5, 6) is False


# ---- 21 Upsert by name ---------------------------------------------------------------------------------
# Approach: UPdate or inSERT. Search the contacts for the exact name; if found change its phone in place and answer 'updated'; if the search ends without a match add a new contact at the
# end and answer 'added'. The list is changed itself and never holds two contacts of one name.
def upsert_contact(contacts, name, phone):
    for contact in contacts:
        if contact["name"] == name:
            contact["phone"] = phone
            return "updated"
    contacts.append({"name": name, "phone": phone})
    return "added"


book = [{"name": "Ana", "phone": "111"}]
assert upsert_contact(book, "Ana", "999") == "updated" and book == [{"name": "Ana", "phone": "999"}]
assert upsert_contact(book, "Ben", "222") == "added" and book == [{"name": "Ana", "phone": "999"}, {"name": "Ben", "phone": "222"}] and upsert_contact(book, "ana", "1") == "added" and len(book) == 3


# ---- 22 First matching rule --------------------------------------------------------------------------
# Approach: rules may overlap, which is why their ORDER decides: scan the rules in order and return the label of the first one whose range contains the weight (both ends included).
def first_matching_rule(rules, weight):
    for rule in rules:
        if rule["minWeight"] <= weight <= rule["maxWeight"]:
            return rule["label"]
    return None


parcel_rules = [
    {"label": "letter", "minWeight": 0, "maxWeight": 50},
    {"label": "small", "minWeight": 0, "maxWeight": 500},
    {"label": "large", "minWeight": 400, "maxWeight": 5000},
]
assert first_matching_rule(parcel_rules, 450) == "small" and first_matching_rule(parcel_rules, 6000) is None and first_matching_rule(parcel_rules, 50) == "letter" and first_matching_rule(parcel_rules, 501) == "large" and first_matching_rule([], 1) is None


# ---- 23 Weighted expected comparisons -------------------------------------------------------------------
# Approach: a hit at position p (1-based) costs p comparisons, and the percent says how often the target is there. Add up cost * percent for every position, and divide by 100 ONCE at the end
# (to keep the arithmetic exact). Putting the popular items first makes the average smaller.
def expected_comparisons(percentages):
    total = 0
    for index in range(len(percentages)):
        total += (index + 1) * percentages[index]
    return total / 100


assert expected_comparisons([50, 30, 20]) == 1.7 and expected_comparisons([20, 30, 50]) == 2.3 and expected_comparisons([100]) == 1 and expected_comparisons([0, 100]) == 2


# ---- 24 Hit rate and average cost ----------------------------------------------------------------------
# Approach: a hit (each of the n positions equally likely) costs (n + 1) / 2 comparisons on average, a miss always costs n. The average is
# (hit% * (n + 1) / 2 + (100 - hit%) * n) / 100. Multiply first and divide only once at the very end: (hit% * (n + 1) + 2 * (100 - hit%) * n) / 200.
def average_cost_with_misses(n, hit_percent):
    return (hit_percent * (n + 1) + 2 * (100 - hit_percent) * n) / 200


assert average_cost_with_misses(9, 50) == 7 and average_cost_with_misses(10, 100) == 5.5 and average_cost_with_misses(10, 0) == 10 and average_cost_with_misses(1, 50) == 1


# ---- 25 Search a stream --------------------------------------------------------------------------------
# Approach: some data cannot be indexed (lines read from a file, sensor readings): you can only ask for "the next item". Call read_next() one item at a time, keep a position counter,
# and return {item, position} at the first match; a None from read_next means the stream is finished. Never call read_next again after a match, and call it once per item.
def find_in_stream(read_next, is_match):
    position = 0
    while True:
        item = read_next()
        if item is None:
            return None
        if is_match(item):
            return {"item": item, "position": position}
        position += 1


assert find_in_stream(make_stream([4, 9, 12, 5]), lambda n: n > 10) == {"item": 12, "position": 2} and find_in_stream(make_stream([1, 2]), lambda n: n > 10) is None and find_in_stream(make_stream([]), lambda n: True) is None
reads = []
stream = make_stream([4, 9, 12, 5])
find_in_stream(lambda: reads.append(1) or stream(), lambda n: n > 10)
assert len(reads) == 3  # stopped reading right after the match

# ---- 26 Closest value to a target ----------------------------------------------------------------------
# Approach: scan once and keep the best value so far. A value replaces it only when it is STRICTLY closer (smaller abs difference), so on a tie the earlier value stays: the first
# in the list wins. An empty list gives None; the answer is always an element of the list.
def closest_preset(values, target):
    best = None
    for value in values:
        if best is None or abs(value - target) < abs(best - target):
            best = value
    return best


assert closest_preset([10, 4, 7, 20], 8) == 7 and closest_preset([9, 5], 7) == 9 and closest_preset([], 3) is None and closest_preset([5, 8], 8) == 8 and closest_preset([-3, 3], 0) == -3


# ---- 27 Sentinel for the last occurrence --------------------------------------------------------------------
# Approach: plant the target in the FIRST slot, then scan backward testing only `items[index] != target`: the planted copy guarantees the loop stops at index 0 at the latest, so there is no
# `index >= 0` test on every step. Restore slot 0 afterwards. A stop at index > 0 is always a real hit; a stop at index 0 is real only if the ORIGINAL first item equals the target.
def sentinel_last_index(items, target):
    if len(items) == 0:
        return -1
    original_first = items[0]
    items[0] = target
    index = len(items) - 1
    while items[index] != target:
        index -= 1
    items[0] = original_first
    if index > 0 or original_first == target:
        return index
    return -1


sentinel_items = [5, 9, 5, 9, 5]
assert sentinel_last_index(sentinel_items, 9) == 3 and sentinel_items == [5, 9, 5, 9, 5] and sentinel_last_index([1, 2, 3], 7) == -1 and sentinel_last_index([7, 1, 2], 7) == 0
assert sentinel_last_index([], 1) == -1 and sentinel_last_index([1], 1) == 0 and sentinel_last_index([1], 2) == -1
untouched = [1, 2, 3]
sentinel_last_index(untouched, 9)
assert untouched == [1, 2, 3]  # the array is restored even when only the guard matched


# ---- 28 Floor and ceiling by scan -----------------------------------------------------------------------
# Approach: one pass with two best-so-far values. The floor is the largest value that is <= target, the ceiling the smallest value that is >= target; None stands for "no such value".
# A value equal to the target is both at once.
def floor_and_ceiling(values, target):
    floor = None
    ceiling = None
    for value in values:
        if value <= target and (floor is None or value > floor):
            floor = value
        if value >= target and (ceiling is None or value < ceiling):
            ceiling = value
    return {"floor": floor, "ceiling": ceiling}


assert floor_and_ceiling([8, 3, 12, 5], 6) == {"floor": 5, "ceiling": 8} and floor_and_ceiling([8, 3, 12, 5], 12) == {"floor": 12, "ceiling": 12} and floor_and_ceiling([8, 3], 1) == {"floor": None, "ceiling": 3}
assert floor_and_ceiling([], 4) == {"floor": None, "ceiling": None} and floor_and_ceiling([8, 3], 20) == {"floor": 8, "ceiling": None}


# ---- 29 Parallel arrays lookup --------------------------------------------------------------------------
# Approach: phones[i] belongs to names[i]. Find the first position of the name, then read the phone at the SAME position, but only if there is one (the phones list may be shorter): otherwise None.
def phone_for_name(names, phones, name):
    for index in range(len(names)):
        if names[index] == name:
            return phones[index] if index < len(phones) else None
    return None


assert phone_for_name(["Ana", "Ben"], ["111", "222"], "Ben") == "222" and phone_for_name(["Ana"], ["111"], "Zed") is None and phone_for_name(["Ana", "Ben"], ["111"], "Ben") is None and phone_for_name([], [], "Ana") is None


# ---- 30 Search inside a range ----------------------------------------------------------------------
# Approach: search only positions start (included) up to end (not included). Clamp the range to the array first (a start below 0 counts as 0, an end past the length as the length), so
# the loop never reads outside it, and return the index in the WHOLE array.
def index_in_range(items, target, start, end):
    first = max(start, 0)
    stop = min(end, len(items))
    for index in range(first, stop):
        if items[index] == target:
            return index
    return -1


assert index_in_range([4, 8, 15, 8, 16], 8, 2, 5) == 3 and index_in_range([4, 8, 15], 8, 2, 3) == -1 and index_in_range([4, 8, 15], 4, -5, 100) == 0
assert index_in_range([4, 8], 8, 5, 9) == -1 and index_in_range([4, 8], 4, 1, 0) == -1 and index_in_range([], 1, 0, 5) == -1 and index_in_range([4, 8], 8, 0, 1) == -1


# ---- 31 Fix the sentinel --------------------------------------------------------------------------
# Approach: the guard (a copy of the target appended at the end) makes the loop stop with ONE test and no bounds check. Two bugs: the guard was never removed (the caller's list grew on
# every call), and a stop AT the guard (index == original length) was reported as a hit though it does not exist in the original list. Fix: pop the guard, then report
# the index only if it lies inside the original list.
def fixed_sentinel_search(items, target):
    items.append(target)
    index = 0
    while items[index] != target:
        index += 1
    items.pop()
    return index if index < len(items) else -1


guarded = [4, 8, 15, 16]
assert fixed_sentinel_search(guarded, 15) == 2 and fixed_sentinel_search(guarded, 99) == -1 and guarded == [4, 8, 15, 16] and fixed_sentinel_search([], 5) == -1 and fixed_sentinel_search([5], 5) == 0 and fixed_sentinel_search([4, 8, 15, 16], 16) == 3


# ---- 32 Guard value for a rule --------------------------------------------------------------------------
# Approach: a sentinel only has to make the loop stop, not copy the target. Append limit + 1 (certain to be over the limit for whole numbers), scan with the single test
# `numbers[index] <= limit`, remove the guard, and report a hit only if the index lies inside the original list.
def first_over_with_guard(numbers, limit):
    numbers.append(limit + 1)
    index = 0
    while numbers[index] <= limit:
        index += 1
    numbers.pop()
    return index if index < len(numbers) else -1


rule_numbers = [3, 9, 4, 12]
assert first_over_with_guard(rule_numbers, 8) == 1 and rule_numbers == [3, 9, 4, 12] and first_over_with_guard([3, 4], 8) == -1 and first_over_with_guard([], 8) == -1 and first_over_with_guard([9], 8) == 0


# ---- 33 Stop at a perfect score ----------------------------------------------------------------------
# Approach: the highest score normally needs every score looked at. But no score can beat the perfect one, so as soon as the best so far equals `perfect` stop. Count one look per score
# examined; an empty list gives best None and 0 looks.
def best_score_with_ceiling(scores, perfect):
    best = None
    looks = 0
    for score in scores:
        looks += 1
        if best is None or score > best:
            best = score
        if best == perfect:
            break
    return {"best": best, "looks": looks}


assert best_score_with_ceiling([70, 100, 55, 90], 100) == {"best": 100, "looks": 2} and best_score_with_ceiling([70, 85, 60], 100) == {"best": 85, "looks": 3} and best_score_with_ceiling([], 100) == {"best": None, "looks": 0}
assert best_score_with_ceiling([100, 5], 100) == {"best": 100, "looks": 1}


# ---- 34 Search from both ends --------------------------------------------------------------------------
# Approach: work inwards from both ends. Each round tests the LEFT item (stop on a match), then the RIGHT item only if it is a different position (stop on a match), then both
# pointers move one step inward. With several matches the answer is the one this order meets first; the middle item of an odd-length list is tested once.
def search_from_both_ends(items, target):
    left = 0
    right = len(items) - 1
    comparisons = 0
    while left <= right:
        comparisons += 1
        if items[left] == target:
            return {"index": left, "comparisons": comparisons}
        if right != left:
            comparisons += 1
            if items[right] == target:
                return {"index": right, "comparisons": comparisons}
        left += 1
        right -= 1
    return {"index": -1, "comparisons": comparisons}


assert search_from_both_ends([1, 2, 3, 4, 5], 5) == {"index": 4, "comparisons": 2} and search_from_both_ends([1, 2, 3, 4, 5], 3) == {"index": 2, "comparisons": 5} and search_from_both_ends([1, 2, 3, 4], 9) == {"index": -1, "comparisons": 4}
assert search_from_both_ends([], 1) == {"index": -1, "comparisons": 0} and search_from_both_ends([7], 7) == {"index": 0, "comparisons": 1} and search_from_both_ends([2, 2], 2) == {"index": 0, "comparisons": 1}


# ---- 35 Counting searcher ------------------------------------------------------------------------------
# Approach: a class with state. It keeps the list (neither copied nor changed) and four counters that only ever grow. search scans front to back counting one comparison per item tested; every call
# is a search and a call that finds the target is also a hit (misses = searches - hits). average_comparisons divides the total by the number of searches (0 before any search).
class CountingSearcher:
    def __init__(self, items):
        self.items = items
        self.searches = 0
        self.hits = 0
        self.comparisons = 0

    def search(self, target):
        self.searches += 1
        for index in range(len(self.items)):
            self.comparisons += 1
            if self.items[index] == target:
                self.hits += 1
                return index
        return -1

    def stats(self):
        return {"searches": self.searches, "hits": self.hits, "misses": self.searches - self.hits, "comparisons": self.comparisons}

    def average_comparisons(self):
        return self.comparisons / self.searches if self.searches > 0 else 0


searcher = CountingSearcher([4, 8, 15])
assert searcher.average_comparisons() == 0 and searcher.search(8) == 1 and searcher.search(99) == -1
assert searcher.stats() == {"searches": 2, "hits": 1, "misses": 1, "comparisons": 5} and searcher.average_comparisons() == 2.5 and CountingSearcher([]).search(1) == -1


# ---- 36 Slot average versus value average ----------------------------------------------------------------
# Approach: a search for a value costs its FIRST index + 1 comparisons. bySlot: every SLOT is equally likely to be the one asked about, so a value that fills many slots counts
# once per slot: average the cost over all n slots. byValue: every DISTINCT value is equally likely: average the cost over the distinct values only. Find each first index with your own scan
# (one pass here, remembering the first index of each value).
def hit_averages(items):
    first_index = {}
    for index in range(len(items)):
        if items[index] not in first_index:
            first_index[items[index]] = index
    by_slot_total = 0
    for item in items:
        by_slot_total += first_index[item] + 1
    by_value_total = 0
    for item in first_index:
        by_value_total += first_index[item] + 1
    return {"bySlot": by_slot_total / len(items), "byValue": by_value_total / len(first_index)}


assert hit_averages([5, 5, 5, 9]) == {"bySlot": 1.75, "byValue": 2.5} and hit_averages([1, 2, 3, 4]) == {"bySlot": 2.5, "byValue": 2.5} and hit_averages([7]) == {"bySlot": 1, "byValue": 1}
assert hit_averages([3, 3]) == {"bySlot": 1, "byValue": 1}


# ---- 37 Find next button ------------------------------------------------------------------------------
# Approach: a class that remembers where the last scan stopped, so each call to next() scans only the items AFTER the previous match. On a match it stores index + 1 as the resume point.
# When nothing more is found it returns -1 and starts over (position 0), so the following call begins at the front again. reset() starts over immediately.
class FindCursor:
    def __init__(self, items, target):
        self.items = items
        self.target = target
        self.position = 0

    def next(self):
        for index in range(self.position, len(self.items)):
            if self.items[index] == self.target:
                self.position = index + 1
                return index
        self.position = 0
        return -1

    def reset(self):
        self.position = 0


cursor = FindCursor(["a", "b", "a", "c", "a"], "a")
assert [cursor.next() for _ in range(5)] == [0, 2, 4, -1, 0]
cursor.reset()
assert cursor.next() == 0 and FindCursor([], 1).next() == -1 and FindCursor([1], 2).next() == -1
once = FindCursor(["x"], "x")
assert once.next() == 0 and once.next() == -1 and once.next() == 0


# ---- 38 First outside the quotes --------------------------------------------------------------------------
# Approach: keep a flag `inside` that every double-quote character switches on and off; the quote characters themselves are never matches. Return the first index of the target while the flag is off.
def first_outside_quotes(text, target):
    inside = False
    for index in range(len(text)):
        character = text[index]
        if character == '"':
            inside = not inside
        elif not inside and character == target:
            return index
    return -1


assert first_outside_quotes('say "a,b", c,d', ",") == 9 and first_outside_quotes('"x,y"', ",") == -1 and first_outside_quotes("a;b", ";") == 1 and first_outside_quotes("", ",") == -1
assert first_outside_quotes('"a" , ""', ",") == 4 and first_outside_quotes('",', ",") == -1


# ---- 39 First repeated character ----------------------------------------------------------------------
# Approach: for each position i, run a linear search over the positions BEFORE it (0 to i - 1) and stop at the first one that holds the same character: the first i that finds a partner is
# the answer. Count one comparison each time two characters are compared. No set or built-in search, which is the quadratic cost the problem wants you to see.
def first_repeated_character(text):
    comparisons = 0
    for index in range(len(text)):
        for earlier in range(index):
            comparisons += 1
            if text[earlier] == text[index]:
                return {"character": text[index], "index": index, "comparisons": comparisons}
    return {"character": None, "index": -1, "comparisons": comparisons}


assert first_repeated_character("abcba") == {"character": "b", "index": 3, "comparisons": 5} and first_repeated_character("abc") == {"character": None, "index": -1, "comparisons": 3} and first_repeated_character("") == {"character": None, "index": -1, "comparisons": 0}
assert first_repeated_character("aa") == {"character": "a", "index": 1, "comparisons": 1}


# ---- 40 Nearest cell to a start ---------------------------------------------------------------------------
# Approach: scan every cell in reading order and keep the best match so far. The distance is |row - start_row| + |col - start_col|. A cell replaces the best only when STRICTLY closer, so
# among equally close cells the first in reading order stays.
def nearest_cell(grid, target, start_row, start_col):
    best = None
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == target:
                distance = abs(row - start_row) + abs(col - start_col)
                if best is None or distance < best["distance"]:
                    best = {"row": row, "col": col, "distance": distance}
    return best


assert nearest_cell([[1, 0, 1], [0, 0, 0], [1, 0, 1]], 1, 1, 1) == {"row": 0, "col": 0, "distance": 2} and nearest_cell([[0, 0], [0, 1]], 1, 0, 0) == {"row": 1, "col": 1, "distance": 2} and nearest_cell([[0, 0]], 9, 0, 0) is None
assert nearest_cell([[5]], 5, 0, 0) == {"row": 0, "col": 0, "distance": 0} and nearest_cell([], 1, 0, 0) is None


# ---- 41 Min and max in fewer comparisons --------------------------------------------------------------------
# Approach: two separate scans cost about 2(n - 1) comparisons; scanning in PAIRS costs about 3n / 2. Odd length: start with min = max = the first number and take the rest in pairs. Even length:
# compare the first two (1 comparison) to set min and max, then take the rest in pairs. Per pair: compare the two numbers (1), the larger with max (1), the smaller with min (1). Only
# comparisons between two numbers are counted.
def min_max_with_count(numbers):
    comparisons = 0
    if len(numbers) % 2 == 1:
        smallest = numbers[0]
        largest = numbers[0]
        index = 1
    else:
        comparisons += 1
        if numbers[0] < numbers[1]:
            smallest = numbers[0]
            largest = numbers[1]
        else:
            smallest = numbers[1]
            largest = numbers[0]
        index = 2
    while index + 1 < len(numbers):
        first = numbers[index]
        second = numbers[index + 1]
        comparisons += 1
        if first < second:
            small = first
            large = second
        else:
            small = second
            large = first
        comparisons += 1
        if large > largest:
            largest = large
        comparisons += 1
        if small < smallest:
            smallest = small
        index += 2
    return {"min": smallest, "max": largest, "comparisons": comparisons}


assert min_max_with_count([3, 9, 1, 7]) == {"min": 1, "max": 9, "comparisons": 4} and min_max_with_count([4, 2, 8]) == {"min": 2, "max": 8, "comparisons": 3} and min_max_with_count([5]) == {"min": 5, "max": 5, "comparisons": 0}
assert min_max_with_count([2, 1]) == {"min": 1, "max": 2, "comparisons": 1} and min_max_with_count([-3, -3, -3, -3]) == {"min": -3, "max": -3, "comparisons": 4}
assert min_max_with_count(list(range(100)))["comparisons"] == 1 + 49 * 3  # about 3n / 2


# ---- 42 Word search in a letter grid ---------------------------------------------------------------------
# Approach: try every start cell in reading order and, at each, 'right' before 'down'. A direction is possible only if the whole word fits inside the grid from there; then compare letter by
# letter and give up at the first mismatch. Return the first start and direction that spell the word.
def find_word_in_grid(grid, word):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if col + len(word) <= len(grid[row]):
                matches = True
                for step in range(len(word)):
                    if grid[row][col + step] != word[step]:
                        matches = False
                        break
                if matches:
                    return {"row": row, "col": col, "direction": "right"}
            if row + len(word) <= len(grid):
                matches = True
                for step in range(len(word)):
                    if grid[row + step][col] != word[step]:
                        matches = False
                        break
                if matches:
                    return {"row": row, "col": col, "direction": "down"}
    return None


word_grid = [["c", "a", "t"], ["o", "x", "a"], ["w", "x", "p"]]
assert find_word_in_grid(word_grid, "cat") == {"row": 0, "col": 0, "direction": "right"} and find_word_in_grid(word_grid, "tap") == {"row": 0, "col": 2, "direction": "down"} and find_word_in_grid(word_grid, "dog") is None
assert find_word_in_grid(word_grid, "cow") == {"row": 0, "col": 0, "direction": "down"} and find_word_in_grid(word_grid, "x") == {"row": 1, "col": 1, "direction": "right"} and find_word_in_grid([], "a") is None and find_word_in_grid(word_grid, "catx") is None


# ---- 43 Skip ahead using what you know ----------------------------------------------------------------------
# Approach: neighbouring items differ by at most max_step, so if the item at i is `gap` away from the target, the target needs at least ceil(gap / max_step) steps to appear and every
# position in between is impossible. Test the item at i, return on a match, otherwise jump ahead by ceil(gap / max_step). The worst case is still n comparisons (a gap of 1 jumps by 1).
# The result equals that of a plain linear search; only the comparison count is lower. Integer ceiling: -(-gap // max_step).
def step_search(items, target, max_step):
    index = 0
    comparisons = 0
    while index < len(items):
        comparisons += 1
        if items[index] == target:
            return {"index": index, "comparisons": comparisons}
        gap = abs(items[index] - target)
        index += max(1, -(-gap // max_step))
    return {"index": -1, "comparisons": comparisons}


assert step_search([4, 5, 6, 7, 8, 7, 6], 8, 1) == {"index": 4, "comparisons": 2} and step_search([4, 5, 6, 7, 8, 7, 6], 9, 1) == {"index": -1, "comparisons": 2} and step_search([10, 12, 11, 9, 7, 8], 7, 2) == {"index": 4, "comparisons": 3}
assert step_search([], 1, 1) == {"index": -1, "comparisons": 0} and step_search([5, 6, 5, 6], 6, 1) == {"index": 1, "comparisons": 2}
smooth = [0, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3]
for wanted in range(-1, 6):
    assert step_search(smooth, wanted, 1)["index"] == (smooth.index(wanted) if wanted in smooth else -1)  # same answer as a plain linear search


# ---- 44 Transpose on hit ------------------------------------------------------------------------------
# Approach: a self-organising list. It stores a COPY of the items (the caller's array is never changed). search scans front to back counting one comparison per item tested; on a hit at index
# i > 0 the item swaps places with the one before it, so popular items drift towards the front one step at a time. A missing target changes nothing. total_comparisons adds up all searches.
class TransposeList:
    def __init__(self, items):
        self.items = list(items)
        self.total = 0

    def search(self, target):
        comparisons = 0
        for index in range(len(self.items)):
            comparisons += 1
            if self.items[index] == target:
                if index > 0:
                    self.items[index - 1], self.items[index] = self.items[index], self.items[index - 1]
                self.total += comparisons
                return {"found": True, "comparisons": comparisons}
        self.total += comparisons
        return {"found": False, "comparisons": comparisons}

    def to_array(self):
        return list(self.items)

    def total_comparisons(self):
        return self.total


given = ["a", "b", "c", "d"]
transposed = TransposeList(given)
assert transposed.search("d") == {"found": True, "comparisons": 4} and transposed.to_array() == ["a", "b", "d", "c"] and transposed.search("d") == {"found": True, "comparisons": 3}
assert transposed.search("d") == {"found": True, "comparisons": 2} and transposed.to_array() == ["d", "a", "b", "c"] and given == ["a", "b", "c", "d"] and transposed.total_comparisons() == 9
assert transposed.search("d") == {"found": True, "comparisons": 1} and transposed.search("zz") == {"found": False, "comparisons": 4} and transposed.to_array() == ["d", "a", "b", "c"]


# ---- 45 Unsorted set from scratch ------------------------------------------------------------------------
# Approach: a set built on a plain list and linear search. locate counts one comparison per item tested (a scan that finds the value stops there). add appends only if the value is absent; remove
# moves the LAST item into the freed slot and drops the last slot, so nothing shifts (the set is unordered anyway). `comparisons()` is the running total of all add, has and remove calls.
class UnsortedSet:
    def __init__(self):
        self.items = []
        self.compared = 0

    def locate(self, value):
        for index in range(len(self.items)):
            self.compared += 1
            if self.items[index] == value:
                return index
        return -1

    def add(self, value):
        if self.locate(value) != -1:
            return False
        self.items.append(value)
        return True

    def has(self, value):
        return self.locate(value) != -1

    def remove(self, value):
        index = self.locate(value)
        if index == -1:
            return False
        self.items[index] = self.items[-1]
        self.items.pop()
        return True

    def size(self):
        return len(self.items)

    def to_array(self):
        return list(self.items)

    def comparisons(self):
        return self.compared


unsorted_set = UnsortedSet()
assert unsorted_set.add(5) is True and unsorted_set.add(7) is True and unsorted_set.add(5) is False and unsorted_set.has(7) is True and unsorted_set.remove(5) is True
assert unsorted_set.to_array() == [7] and unsorted_set.comparisons() == 5 and unsorted_set.size() == 1 and unsorted_set.remove(5) is False and unsorted_set.has(99) is False and unsorted_set.comparisons() == 7


# ---- 46 Find the failing case ------------------------------------------------------------------------
# Approach: a tester for a teammate's search function. For each case compute the correct answer with your OWN hand-written linear search, call candidate(list(items), target) (a copy, so a
# candidate that changes its input cannot spoil later cases) and compare. A candidate that raises an error fails that case. Return the index of the first failing case, or -1.
def first_failing_case(candidate, cases):
    for case_index in range(len(cases)):
        items = cases[case_index]["items"]
        target = cases[case_index]["target"]
        expected = -1
        for index in range(len(items)):
            if items[index] == target:
                expected = index
                break
        try:
            actual = candidate(list(items), target)
        except Exception:
            return case_index
        if isinstance(actual, bool) or actual != expected:
            return case_index
    return -1


test_cases = [{"items": [4, 8, 15], "target": 15}, {"items": [], "target": 1}, {"items": [7, 7], "target": 7}]


def correct_candidate(items, target):
    for index in range(len(items)):
        if items[index] == target:
            return index
    return -1


def first_item_only(items, target):
    return 0 if len(items) > 0 and items[0] == target else -1


def last_index_candidate(items, target):
    for index in range(len(items) - 1, -1, -1):
        if items[index] == target:
            return index
    return -1


def raising_candidate(items, target):
    if len(items) == 0:
        raise ValueError("empty")
    return correct_candidate(items, target)


def destroying_candidate(items, target):
    answer = correct_candidate(items, target)
    items.clear()
    return answer


assert first_failing_case(first_item_only, test_cases) == 0 and first_failing_case(correct_candidate, test_cases) == -1 and first_failing_case(last_index_candidate, test_cases) == 2
assert first_failing_case(raising_candidate, test_cases) == 1 and first_failing_case(destroying_candidate, test_cases) == -1 and first_failing_case(first_item_only, []) == -1 and test_cases[0]["items"] == [4, 8, 15]


# ---- 47 Count-ordered list ---------------------------------------------------------------------------
# Approach: the *count* rule keeps a list ordered by how often each item was found, most popular first. Each entry holds a value and a hit count (0 at the start). search scans front to back
# counting one comparison per item tested; on a hit the count goes up by 1 and the entry moves FORWARD past every entry with a strictly smaller count (equal counts stay behind it), so counts
# stay non-increasing from front to back. A missing target changes nothing.
class FrequencyList:
    def __init__(self, items):
        self.entries = [{"value": item, "count": 0} for item in items]

    def search(self, target):
        comparisons = 0
        for index in range(len(self.entries)):
            comparisons += 1
            if self.entries[index]["value"] == target:
                entry = self.entries[index]
                entry["count"] += 1
                position = index
                while position > 0 and self.entries[position - 1]["count"] < entry["count"]:
                    self.entries[position] = self.entries[position - 1]
                    position -= 1
                self.entries[position] = entry
                return {"found": True, "comparisons": comparisons}
        return {"found": False, "comparisons": comparisons}

    def to_array(self):
        return [entry["value"] for entry in self.entries]

    def counts_array(self):
        return [entry["count"] for entry in self.entries]


frequency = FrequencyList(["a", "b", "c", "d"])
assert frequency.search("c") == {"found": True, "comparisons": 3} and frequency.to_array() == ["c", "a", "b", "d"] and frequency.search("d") == {"found": True, "comparisons": 4} and frequency.to_array() == ["c", "d", "a", "b"]
assert frequency.search("d") == {"found": True, "comparisons": 2} and frequency.to_array() == ["d", "c", "a", "b"] and frequency.counts_array() == [2, 1, 0, 0]
assert frequency.search("zz") == {"found": False, "comparisons": 4} and frequency.to_array() == ["d", "c", "a", "b"] and FrequencyList([]).search(1) == {"found": False, "comparisons": 0}


# ---- 48 Many targets, one pass -----------------------------------------------------------------------
# Approach: m separate searches over one list are wasteful; scan the items ONCE. A dict from each target to its answer slot answers "is this item one of the targets?" in one step. Record the first
# index for a slot only once, count how many targets are still unfound, and stop as soon as that reaches 0. With no targets there is nothing to find and no item is looked at.
def first_positions_of_all(items, targets):
    positions = [-1] * len(targets)
    slot_of = {}
    for slot in range(len(targets)):
        slot_of[targets[slot]] = slot
    remaining = len(targets)
    looks = 0
    for index in range(len(items)):
        if remaining == 0:
            break
        looks += 1
        slot = slot_of.get(items[index])
        if slot is not None and positions[slot] == -1:
            positions[slot] = index
            remaining -= 1
    return {"positions": positions, "looks": looks}


assert first_positions_of_all([5, 3, 8, 3, 9], [8, 3, 7]) == {"positions": [2, 1, -1], "looks": 5} and first_positions_of_all([5, 3, 8, 3, 9], [3, 8]) == {"positions": [1, 2], "looks": 3} and first_positions_of_all([1, 2], []) == {"positions": [], "looks": 0}
assert first_positions_of_all([], [1]) == {"positions": [-1], "looks": 0} and first_positions_of_all([4, 4], [4]) == {"positions": [0], "looks": 1}


# ---- 49 Shortest gap between two values ------------------------------------------------------------------
# Approach: comparing every position of a with every position of b works but is quadratic. One pass is enough: remember the LAST index where a was seen and the LAST where b was seen. When an a
# appears, the closest b before it is the last b; when a b appears, the closest a before it is the last a. Keep the smallest distance; -1 if a pair never forms.
def shortest_gap(items, a, b):
    last_a = -1
    last_b = -1
    best = -1
    for index in range(len(items)):
        if items[index] == a:
            last_a = index
            if last_b != -1 and (best == -1 or index - last_b < best):
                best = index - last_b
        elif items[index] == b:
            last_b = index
            if last_a != -1 and (best == -1 or index - last_a < best):
                best = index - last_a
    return best


assert shortest_gap(["x", "a", "y", "b", "a", "b"], "a", "b") == 1 and shortest_gap(["b", "y", "y", "a"], "a", "b") == 3 and shortest_gap(["a", "a"], "a", "b") == -1 and shortest_gap([], "a", "b") == -1 and shortest_gap(["b", "a"], "a", "b") == 1


# ---- 50 Parking ledger -------------------------------------------------------------------------------
# Approach: a small system where every method is built on one hand-written linear search that counts the cars it tests. locate(plate) finds a car by plate; park adds only if locate fails; level_of reads
# the level; leave removes the car and keeps the others in order (the shifting is not counted); cars_on_level scans ALL cars for every one on that level; latest_on_level scans from the back and stops at the
# first car on the level. `comparisons()` is the running total of cars tested by all scans.
class ParkingLedger:
    def __init__(self):
        self.cars = []
        self.compared = 0

    def locate(self, plate):
        for index in range(len(self.cars)):
            self.compared += 1
            if self.cars[index]["plate"] == plate:
                return index
        return -1

    def park(self, plate, level):
        if self.locate(plate) != -1:
            return False
        self.cars.append({"plate": plate, "level": level})
        return True

    def level_of(self, plate):
        index = self.locate(plate)
        return self.cars[index]["level"] if index != -1 else None

    def leave(self, plate):
        index = self.locate(plate)
        if index == -1:
            return False
        del self.cars[index]
        return True

    def cars_on_level(self, level):
        plates = []
        for index in range(len(self.cars)):
            self.compared += 1
            if self.cars[index]["level"] == level:
                plates.append(self.cars[index]["plate"])
        return plates

    def latest_on_level(self, level):
        for index in range(len(self.cars) - 1, -1, -1):
            self.compared += 1
            if self.cars[index]["level"] == level:
                return self.cars[index]["plate"]
        return None

    def size(self):
        return len(self.cars)

    def comparisons(self):
        return self.compared


garage = ParkingLedger()
assert garage.park("AB1", 1) is True and garage.comparisons() == 0 and garage.park("CD2", 2) is True and garage.comparisons() == 1 and garage.park("EF3", 1) is True and garage.comparisons() == 3
assert garage.park("AB1", 3) is False and garage.comparisons() == 4 and garage.level_of("CD2") == 2 and garage.comparisons() == 6 and garage.cars_on_level(1) == ["AB1", "EF3"] and garage.comparisons() == 9
assert garage.latest_on_level(1) == "EF3" and garage.comparisons() == 10 and garage.leave("CD2") is True and garage.comparisons() == 12 and garage.cars_on_level(1) == ["AB1", "EF3"] and garage.comparisons() == 14
assert garage.size() == 2 and garage.leave("ZZ9") is False and garage.level_of("ZZ9") is None and garage.latest_on_level(7) is None and garage.cars_on_level(7) == []

print("OK")
