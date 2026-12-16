"""
PYTHON SOLUTIONS: Binary Search Variations (all 50 practice problems)

JavaScript course, Phase 6, topic 3. The problems are in 06-searching-and-sorting/03-binary-search-variations/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (lowerBound -> lower_bound). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "smaller", "larger", "below", "tied" stay as written).

The idea of the whole topic is ONE loop, the "border loop": the list answers "no, no, no, yes, yes, yes" to a question, and you want the first
"yes". The range is half-open, low = 0 and high = length (one past the end, which means "no yes at all"); while low < high, probe mid; a "yes"
keeps mid in the range (high = mid), a "no" throws it away (low = mid + 1). It stops with low == high == the border. Every bound, floor, ceiling, count
and insertion point in this topic is that loop with a different question. Python has the `bisect` module (bisect_left is the lower bound, bisect_right
the upper bound); the problems ask for the loop itself, so the loop comes first.
"""


# ---- 01 Lower bound position --------------------------------------------------------------------------
# Approach: the lower bound is the first position whose value is >= target (the length if every value is smaller). The question "is items[mid] < target?" answers yes, yes, yes, no, no, no, so the border loop finds where it turns:
# a "yes" (too small) means the border is to the right (low = mid + 1), a "no" keeps mid as a candidate (high = mid). (Built in: bisect.bisect_left.)
def lower_bound(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers)
    while low < high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


assert lower_bound([10, 20, 20, 30, 40], 20) == 1 and lower_bound([10, 20, 20, 30, 40], 25) == 3 and lower_bound([10, 20, 20, 30, 40], 50) == 5 and lower_bound([], 7) == 0 and lower_bound([10, 20, 20, 30, 40], 5) == 0 and lower_bound([5, 5, 5], 5) == 0


# ---- 02 Upper bound position ----------------------------------------------------------------------------
# Approach: the upper bound is the first position whose value is STRICTLY greater than target (the length if none is). The only difference from Problem 01 is what happens to items equal to the target: here they count as "not yet past the target", so the "go right" test becomes
# items[mid] <= target. (Built in: bisect.bisect_right.)
def upper_bound(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers)
    while low < high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] <= target:
            low = mid + 1
        else:
            high = mid
    return low


assert upper_bound([10, 20, 20, 30, 40], 20) == 3 and upper_bound([10, 20, 20, 30, 40], 25) == 3 and upper_bound([10, 20, 20, 30, 40], 40) == 5 and upper_bound([10, 20, 20, 30, 40], 5) == 0 and upper_bound([], 1) == 0 and upper_bound([5, 5, 5], 5) == 3


# ---- 03 First occurrence of a word ------------------------------------------------------------------
# Approach: do not stop at the first copy you meet. Take the lower bound of the word (the first position with a word >= it), then check that it is really the word: the position must exist (< length) and hold exactly that word. Otherwise -1.
def first_index_of_word(sorted_words, word):
    position = lower_bound(sorted_words, word)
    if position < len(sorted_words) and sorted_words[position] == word:
        return position
    return -1


assert first_index_of_word(["ant", "bee", "bee", "bee", "cat"], "bee") == 1 and first_index_of_word(["ant", "bee", "bee", "bee", "cat"], "cow") == -1 and first_index_of_word(["ant", "bee", "cat"], "zebra") == -1 and first_index_of_word([], "ant") == -1 and first_index_of_word(["ant", "bee"], "ant") == 0


# ---- 04 Last occurrence of a value ---------------------------------------------------------------------
# Approach: the last copy sits just before the first item that is larger than the target. Take the upper bound, step back one, and check that the position exists (>= 0) and holds the target. Otherwise -1.
def last_index_of_value(sorted_numbers, target):
    position = upper_bound(sorted_numbers, target) - 1
    if position >= 0 and sorted_numbers[position] == target:
        return position
    return -1


assert last_index_of_value([1, 3, 3, 3, 5, 8], 3) == 3 and last_index_of_value([1, 3, 3, 3, 5, 8], 8) == 5 and last_index_of_value([1, 3, 3, 3, 5, 8], 4) == -1 and last_index_of_value([1, 3, 3, 3, 5, 8], 0) == -1 and last_index_of_value([], 1) == -1 and last_index_of_value([2, 2], 2) == 1


# ---- 05 Count a value quickly --------------------------------------------------------------------
# Approach: the copies of a value stand in one block that starts at the lower bound and ends just before the upper bound, so the count is upper bound - lower bound: two boundary searches, no matter how many copies there are (ten million equal readings cost the same as five).
def count_value(sorted_numbers, target):
    return upper_bound(sorted_numbers, target) - lower_bound(sorted_numbers, target)


assert count_value([4, 4, 4, 4, 4], 4) == 5 and count_value([1, 2, 2, 3], 2) == 2 and count_value([1, 2, 2, 3], 7) == 0 and count_value([], 1) == 0 and count_value([1, 2, 2, 3], 0) == 0 and count_value([4] * 1000000, 4) == 1000000


# ---- 06 Largest value not above ---------------------------------------------------------------------
# Approach: the FLOOR of the target: the largest value that is <= target. Items <= target stand in front of the upper bound, so the floor is the item just before it, if there is one (an upper bound of 0 means every value is bigger: None).
def largest_not_above(sorted_numbers, target):
    position = upper_bound(sorted_numbers, target)
    if position == 0:
        return None
    return sorted_numbers[position - 1]


assert largest_not_above([10, 20, 30, 40], 25) == 20 and largest_not_above([10, 20, 30, 40], 30) == 30 and largest_not_above([10, 20, 30, 40], 5) is None and largest_not_above([10, 20, 30, 40], 100) == 40 and largest_not_above([], 1) is None


# ---- 07 Smallest value not below ---------------------------------------------------------------------
# Approach: the CEILING: the smallest value that is >= target. That is the item at the lower bound, if that position exists (a lower bound equal to the length means every value is smaller: None).
def smallest_not_below(sorted_numbers, target):
    position = lower_bound(sorted_numbers, target)
    if position == len(sorted_numbers):
        return None
    return sorted_numbers[position]


assert smallest_not_below([10, 20, 30, 40], 25) == 30 and smallest_not_below([10, 20, 30, 40], 30) == 30 and smallest_not_below([10, 20, 30, 40], 45) is None and smallest_not_below([10, 20, 30, 40], 5) == 10 and smallest_not_below([], 1) is None


# ---- 08 Where could it go ----------------------------------------------------------------------------
# Approach: when the list already holds copies of the value, every position from the start of the block (lower bound) to just after it (upper bound) keeps the list sorted. Return [earliest, latest] = [lower bound, upper bound].
def insertion_range(sorted_numbers, value):
    return [lower_bound(sorted_numbers, value), upper_bound(sorted_numbers, value)]


assert insertion_range([10, 20, 20, 30, 40], 20) == [1, 3] and insertion_range([10, 20, 20, 30, 40], 25) == [3, 3] and insertion_range([10, 20, 20, 30, 40], 5) == [0, 0] and insertion_range([], 8) == [0, 0]


# ---- 09 Insert after equals --------------------------------------------------------------------------
# Approach: the new player must stand AFTER every player with the same score: find the upper bound BY SCORE (the first player whose score is greater), then make room (grow the list by one, move later items one place right starting from the last), and store the entry there. This is
# what keeps equal scores in arrival order (a "stable" insert). No sort, no second list. (Built in: bisect.insort_right with a key.)
def insert_after_equals(board, entry):
    low = 0
    high = len(board)
    while low < high:
        mid = low + (high - low) // 2
        if board[mid]["score"] <= entry["score"]:
            low = mid + 1
        else:
            high = mid
    board.append(None)
    for index in range(len(board) - 1, low, -1):
        board[index] = board[index - 1]
    board[low] = entry
    return low


leaderboard = [{"name": "Ana", "score": 10}, {"name": "Bo", "score": 20}, {"name": "Cy", "score": 20}, {"name": "Di", "score": 30}]
assert insert_after_equals(leaderboard, {"name": "Eve", "score": 20}) == 3 and [player["name"] for player in leaderboard] == ["Ana", "Bo", "Cy", "Eve", "Di"]
short_board = [{"name": "Ana", "score": 10}, {"name": "Bo", "score": 20}]
assert insert_after_equals(short_board, {"name": "Eve", "score": 5}) == 0 and [player["name"] for player in short_board] == ["Eve", "Ana", "Bo"]
empty_board = []
assert insert_after_equals(empty_board, {"name": "Eve", "score": 7}) == 0 and empty_board == [{"name": "Eve", "score": 7}] and insert_after_equals(short_board, {"name": "Zed", "score": 99}) == 3


# ---- 10 Count in a range ------------------------------------------------------------------------------
# Approach: the items v with range_start <= v <= range_end (both ends included) stand between the lower bound of range_start and the upper bound of range_end, so the count is upper_bound(end) - lower_bound(start). Watch an INVERTED range (start > end): the two bounds can
# then give a negative number, so answer 0 first.
def count_in_range(sorted_numbers, range_start, range_end):
    if range_start > range_end:
        return 0
    return upper_bound(sorted_numbers, range_end) - lower_bound(sorted_numbers, range_start)


timings = [1, 3, 3, 5, 8, 8, 8, 12]
assert count_in_range(timings, 3, 8) == 6 and count_in_range(timings, 4, 8) == 4 and count_in_range(timings, 9, 11) == 0 and count_in_range(timings, 8, 3) == 0 and count_in_range(timings, 0, 100) == 8 and count_in_range([], 1, 5) == 0


# ---- 11 Fix the missing last slot ----------------------------------------------------------------------
# Approach: the border loop must be able to answer "length" (every value is smaller, no "yes" at all), so the half-open range starts with high = len, not len - 1. With high = len - 1 the answer can never be the length: for [1, 3, 5] and target 9 it returned 2. Keep the loop `while low < high`.
def lower_bound_fixed(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers)
    while low < high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


assert lower_bound_fixed([1, 3, 5], 9) == 3 and lower_bound_fixed([1, 3, 5], 3) == 1 and lower_bound_fixed([7], 8) == 1 and lower_bound_fixed([], 4) == 0 and lower_bound_fixed([1, 3, 5], 0) == 0


# ---- 12 Fix the endless search ------------------------------------------------------------------------
# Approach: with high = mid in the "yes" branch the range can stop shrinking: for `while low <= high`, once low == high the middle is that same position, a "yes" sets high = mid (no change) and the loop runs forever. Trace [1, 2, 2, 3] with target 2: after a few passes low = high = 3 and nothing changes any more.
# The condition must be `low < high` (the half-open loop stops when the range is empty). Keep high = mid.
def upper_bound_fixed(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers)
    while low < high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] <= target:
            low = mid + 1
        else:
            high = mid
    return low


assert upper_bound_fixed([1, 2, 2, 3], 2) == 3 and upper_bound_fixed([1, 2, 2, 3], 3) == 4 and upper_bound_fixed([1, 2, 2, 3], 0) == 0 and upper_bound_fixed([], 5) == 0


# ---- 13 Strict neighbours ------------------------------------------------------------------------------
# Approach: `smaller` is the largest value LESS than the target: the item just before the lower bound (if any). `larger` is the smallest value GREATER than the target: the item at the upper bound (if it exists). Equal values are neither.
def strict_neighbours(sorted_numbers, target):
    before = lower_bound(sorted_numbers, target)
    after = upper_bound(sorted_numbers, target)
    return {"smaller": sorted_numbers[before - 1] if before > 0 else None, "larger": sorted_numbers[after] if after < len(sorted_numbers) else None}


assert strict_neighbours([10, 20, 20, 30], 20) == {"smaller": 10, "larger": 30} and strict_neighbours([10, 20, 20, 30], 25) == {"smaller": 20, "larger": 30} and strict_neighbours([10, 20, 20, 30], 5) == {"smaller": None, "larger": 10}
assert strict_neighbours([10, 20, 20, 30], 30) == {"smaller": 20, "larger": None} and strict_neighbours([], 1) == {"smaller": None, "larger": None}


# ---- 14 Descending lower bound --------------------------------------------------------------------------
# Approach: the same border idea on a list sorted the other way round. The question is "is this item <= limit?": in a descending list it answers no, no, no, yes, yes, yes, so the first yes is the answer; a "yes" keeps mid (high = mid), a "no" throws it away (low = mid + 1). If every item is above the
# limit the answer is the length.
def first_at_or_below(descending_numbers, limit):
    low = 0
    high = len(descending_numbers)
    while low < high:
        mid = low + (high - low) // 2
        if descending_numbers[mid] <= limit:
            high = mid
        else:
            low = mid + 1
    return low


assert first_at_or_below([90, 70, 70, 50, 20], 70) == 1 and first_at_or_below([90, 70, 70, 50, 20], 60) == 3 and first_at_or_below([90, 70, 70, 50, 20], 100) == 0 and first_at_or_below([90, 70, 70, 50, 20], 10) == 5 and first_at_or_below([], 5) == 0


# ---- 15 Words with a prefix -----------------------------------------------------------------------------
# Approach: all words that start with a prefix stand in ONE block of the sorted list. The block starts at the lower bound of the prefix itself (every word of the block is >= it) and ends at the lower bound of prefix + '{' (the character '{' comes right after 'z' in the character table, so every
# word that starts with the prefix is smaller than prefix + '{', while any word after the block is bigger). The count is the difference: two lower bounds on strings.
def count_with_prefix(sorted_words, prefix):
    return lower_bound(sorted_words, prefix + "{") - lower_bound(sorted_words, prefix)


prefix_words = ["ape", "apple", "apply", "bat", "bath", "batman", "cat"]
assert count_with_prefix(prefix_words, "ap") == 3 and count_with_prefix(prefix_words, "bat") == 3 and count_with_prefix(prefix_words, "z") == 0 and count_with_prefix(prefix_words, "") == 7 and count_with_prefix([], "a") == 0 and count_with_prefix(prefix_words, "apple") == 1
assert all(count_with_prefix(prefix_words, p) == sum(1 for w in prefix_words if w.startswith(p)) for p in ("", "a", "ap", "app", "b", "ba", "c", "ca", "cat", "d"))


# ---- 16 Events in a time window ----------------------------------------------------------------------
# Approach: a HALF-OPEN window start_time <= time < end_time: its first event is at the lower bound of start_time (first time >= start) and it ends at the lower bound of end_time (first time >= end, which is excluded). Two lower bounds on the `time` field, then slice (a slice is a new list holding the
# same event dicts); an inverted window gives an empty slice. Finding the window costs O(log n), copying the k results O(k).
def lower_bound_by_time(events, time):
    low = 0
    high = len(events)
    while low < high:
        mid = low + (high - low) // 2
        if events[mid]["time"] < time:
            low = mid + 1
        else:
            high = mid
    return low


def events_in_window(events, start_time, end_time):
    first = lower_bound_by_time(events, start_time)
    last = lower_bound_by_time(events, end_time)
    return events[first:last] if first < last else []


feed = [{"time": 5, "label": "a"}, {"time": 10, "label": "b"}, {"time": 10, "label": "c"}, {"time": 15, "label": "d"}, {"time": 20, "label": "e"}]
assert [event["label"] for event in events_in_window(feed, 10, 20)] == ["b", "c", "d"] and events_in_window(feed, 0, 5) == [] and [event["label"] for event in events_in_window(feed, 20, 100)] == ["e"] and events_in_window(feed, 20, 10) == []
window = events_in_window(feed, 5, 11)
assert window[0] is feed[0] and window is not feed and len(window) == 3 and events_in_window([], 0, 5) == []


# ---- 17 Write the template once ------------------------------------------------------------------------
# Approach: the border loop written ONCE, for any yes/no question: first_true_index(length, is_true_at). is_true_at(index) answers False for the first part of the positions and True for the rest (never back to False). Return the first True position, or `length` when there is none, with
# about log2(length + 1) calls. Every later problem is this function with a different is_true_at.
def first_true_index(length, is_true_at):
    low = 0
    high = length
    while low < high:
        mid = low + (high - low) // 2
        if is_true_at(mid):
            high = mid
        else:
            low = mid + 1
    return low


calls = []
assert first_true_index(10, lambda i: i * i >= 30) == 6 and first_true_index(5, lambda i: [1, 3, 5, 7, 9][i] >= 6) == 3 and first_true_index(5, lambda i: False) == 5 and first_true_index(0, lambda i: True) == 0
assert first_true_index(1000, lambda i: calls.append(i) or i >= 700) == 700 and len(calls) <= 10 and first_true_index(1000000, lambda i: i >= 999999) == 999999 and first_true_index(3, lambda i: True) == 0


# ---- 18 Pick the tax bracket --------------------------------------------------------------------------
# Approach: thresholds[0] is always 0, so some bracket always applies. The bracket of an income is the one with the LARGEST threshold that is not above it: that is the item just before the upper bound of the income. Read the rate at that same position.
def tax_rate_for(thresholds, rates, income):
    position = upper_bound(thresholds, income) - 1
    return rates[position]


thresholds = [0, 10000, 40000, 90000]
rates = [0, 10, 20, 30]
assert tax_rate_for(thresholds, rates, 5000) == 0 and tax_rate_for(thresholds, rates, 10000) == 10 and tax_rate_for(thresholds, rates, 39999) == 10 and tax_rate_for(thresholds, rates, 1000000) == 30 and tax_rate_for(thresholds, rates, 0) == 0 and tax_rate_for(thresholds, rates, 40000) == 20


# ---- 19 Fix the arbitrary duplicate --------------------------------------------------------------------
# Approach: the exact-match loop returns the position of SOME copy (whichever the probes meet first): for [1, 2, 2, 2, 2, 3] and target 2 it returns 2, not 1. For the first (leftmost) copy do not stop at a match: take the lower bound and then verify that it holds the target.
def first_index_fixed(sorted_numbers, target):
    position = lower_bound(sorted_numbers, target)
    if position < len(sorted_numbers) and sorted_numbers[position] == target:
        return position
    return -1


assert first_index_fixed([1, 2, 2, 2, 2, 3], 2) == 1 and first_index_fixed([5, 5, 5, 5], 5) == 0 and first_index_fixed([1, 2, 3], 4) == -1 and first_index_fixed([], 4) == -1 and first_index_fixed([1, 2, 3], 0) == -1


# ---- 20 Where do you stand -----------------------------------------------------------------------------
# Approach: scores below stand in front of the lower bound, tied scores fill the block from the lower to the upper bound, and scores above start at the upper bound. So below = lower bound, tied = upper - lower, above = length - upper. The three always add up to the list length.
def standing_of(sorted_scores, score):
    below = lower_bound(sorted_scores, score)
    upper = upper_bound(sorted_scores, score)
    return {"below": below, "tied": upper - below, "above": len(sorted_scores) - upper}


assert standing_of([50, 60, 60, 70, 90], 60) == {"below": 1, "tied": 2, "above": 2} and standing_of([50, 60, 60, 70, 90], 65) == {"below": 3, "tied": 0, "above": 2} and standing_of([50, 60, 60, 70, 90], 100) == {"below": 5, "tied": 0, "above": 0} and standing_of([], 5) == {"below": 0, "tied": 0, "above": 0}


# ---- 21 Closest in a sorted list --------------------------------------------------------------------------
# Approach: the closest value is one of the two items next to the lower bound: the one just before it (smaller than the target) or the one at it (>= the target). At the edges there is only one candidate. Compare the two distances; on a tie return the smaller value (the one before).
def closest_value(sorted_numbers, target):
    position = lower_bound(sorted_numbers, target)
    if position == 0:
        return sorted_numbers[0]
    if position == len(sorted_numbers):
        return sorted_numbers[-1]
    before = sorted_numbers[position - 1]
    at = sorted_numbers[position]
    return before if target - before <= at - target else at


assert closest_value([1, 4, 9, 16], 6) == 4 and closest_value([1, 4, 9, 16], 7) == 9 and closest_value([10, 20], 15) == 10 and closest_value([1, 4, 9, 16], 100) == 16 and closest_value([1, 4, 9, 16], -5) == 1 and closest_value([1, 4, 9, 16], 9) == 9 and closest_value([5], 5) == 5


# ---- 22 Nearest perfect square -----------------------------------------------------------------------
# Approach: the squares 0, 1, 4, 9... are a sorted list you never write down. Border loop over the whole numbers n: "is n * n > number?" answers no, no, yes, yes; the first yes minus one is the integer square root r (the largest n with n * n <= number). The nearest square is r * r or (r + 1) * (r + 1):
# compare the two distances (two squares are never equally close to a whole number: their distance from it differs in parity). Python integers are exact, so no floating-point square root is needed.
def nearest_perfect_square(number):
    low = 0
    high = number + 1
    while low < high:
        mid = low + (high - low) // 2
        if mid * mid > number:
            high = mid
        else:
            low = mid + 1
    root = low - 1
    below = root * root
    above = (root + 1) * (root + 1)
    return below if number - below < above - number else above


assert nearest_perfect_square(10) == 9 and nearest_perfect_square(13) == 16 and nearest_perfect_square(0) == 0 and nearest_perfect_square(999999999999) == 1000000000000 and nearest_perfect_square(1) == 1 and nearest_perfect_square(2) == 1 and nearest_perfect_square(3) == 4 and nearest_perfect_square(16) == 16
assert all(abs(nearest_perfect_square(n) - n) == min(abs(k * k - n) for k in range(0, 40)) for n in range(0, 1000))


# ---- 23 Next greatest letter ----------------------------------------------------------------------------
# Approach: the smallest letter STRICTLY greater than the target is the item at the upper bound. The list is treated as circular: when no letter is greater (the upper bound is the length) wrap around and return the first letter.
def next_greatest_letter(sorted_letters, target):
    position = upper_bound(sorted_letters, target)
    if position == len(sorted_letters):
        return sorted_letters[0]
    return sorted_letters[position]


assert next_greatest_letter(["c", "f", "j"], "a") == "c" and next_greatest_letter(["c", "f", "j"], "c") == "f" and next_greatest_letter(["c", "f", "j"], "j") == "c" and next_greatest_letter(["c", "f", "j"], "k") == "c" and next_greatest_letter(["a", "a", "b"], "a") == "b" and next_greatest_letter(["z"], "z") == "z"


# ---- 24 Last cell holding a value ---------------------------------------------------------------------
# Approach: read row after row, the matrix is ONE long sorted list of rows * columns items. Binary search over flat positions 0 .. rows * columns - 1; position p lives at row p // columns, column p % columns. Take the upper bound (first flat position with a value greater than the target), step back one, and check that it holds the target.
def last_cell_of(matrix, target):
    if len(matrix) == 0:
        return None
    columns = len(matrix[0])
    low = 0
    high = len(matrix) * columns
    while low < high:
        mid = low + (high - low) // 2
        if matrix[mid // columns][mid % columns] <= target:
            low = mid + 1
        else:
            high = mid
    position = low - 1
    if position < 0 or matrix[position // columns][position % columns] != target:
        return None
    return [position // columns, position % columns]


seats = [[1, 3, 3], [3, 5, 7], [7, 7, 9]]
assert last_cell_of(seats, 3) == [1, 0] and last_cell_of(seats, 7) == [2, 1] and last_cell_of(seats, 4) is None and last_cell_of([], 4) is None and last_cell_of(seats, 9) == [2, 2] and last_cell_of(seats, 1) == [0, 0] and last_cell_of(seats, 0) is None


# ---- 25 Oldest entry in a ring buffer ----------------------------------------------------------------------
# Approach: walked from the oldest entry (wrapping around) the times increase, so the array is a ROTATED ascending sequence and the oldest entry is its minimum. Border loop with the question "is this entry's time <= the LAST entry's time?": entries at or after the oldest one answer yes (they are all
# not above the last), entries before it (the newest, wrapped-around part) answer no, because their times are greater than the last one's. The first yes is the oldest entry; the last entry always answers yes, so the answer exists. Compare `time` fields, never whole dicts.
def oldest_entry(ring):
    if len(ring) == 0:
        return None
    last_time = ring[-1]["time"]
    low = 0
    high = len(ring) - 1
    while low < high:
        mid = low + (high - low) // 2
        if ring[mid]["time"] <= last_time:
            high = mid
        else:
            low = mid + 1
    return ring[low]


ring = [{"id": "d", "time": 40}, {"id": "e", "time": 50}, {"id": "a", "time": 10}, {"id": "b", "time": 20}, {"id": "c", "time": 30}]
assert oldest_entry(ring)["id"] == "a" and oldest_entry(ring) is ring[2] and oldest_entry([{"id": "a", "time": 10}, {"id": "b", "time": 20}])["id"] == "a" and oldest_entry([{"id": "c", "time": 30}, {"id": "a", "time": 10}, {"id": "b", "time": 20}])["id"] == "a" and oldest_entry([]) is None
assert oldest_entry([{"id": "z", "time": 7}])["id"] == "z" and oldest_entry([{"id": "b", "time": 20}, {"id": "a", "time": 10}])["id"] == "a"

# ---- 26 Peak with a flat top ------------------------------------------------------------------------
# Approach: the profile climbs strictly, may stay flat at the top, then descends strictly. Ask "is heights[i] >= heights[i + 1]?": it answers no while climbing and yes from the first top item onward (flat or falling), so the border loop finds the FIRST index of the top. The last item has no right
# neighbour, so the range is 0 .. n - 1 and the answer can always be n - 1.
def flat_top_peak(heights):
    low = 0
    high = len(heights) - 1
    while low < high:
        mid = low + (high - low) // 2
        if heights[mid] >= heights[mid + 1]:
            high = mid
        else:
            low = mid + 1
    return low


assert flat_top_peak([1, 3, 5, 5, 5, 2]) == 2 and flat_top_peak([1, 2, 3]) == 2 and flat_top_peak([4, 2, 1]) == 0 and flat_top_peak([6]) == 0 and flat_top_peak([7, 7, 7]) == 0 and flat_top_peak([1, 4, 4, 2]) == 1


# ---- 27 One helper for both bounds ---------------------------------------------------------------------
# Approach: lower bound and upper bound differ only in what happens to items EQUAL to the target. Write the border loop once, with a flag include_equal: True means "equal items still say go right" (the upper bound), False means "equal items say stop" (the lower bound). first = lower bound, which must hold
# the target (else the value is missing); last = upper bound - 1.
def border(sorted_numbers, target, include_equal):
    low = 0
    high = len(sorted_numbers)
    while low < high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] < target or (include_equal and sorted_numbers[mid] == target):
            low = mid + 1
        else:
            high = mid
    return low


def search_range(sorted_numbers, target):
    first = border(sorted_numbers, target, False)
    if first == len(sorted_numbers) or sorted_numbers[first] != target:
        return [-1, -1]
    return [first, border(sorted_numbers, target, True) - 1]


assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4] and search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1] and search_range([2, 2], 2) == [0, 1] and search_range([], 0) == [-1, -1] and search_range([5, 7, 7, 8, 8, 10], 10) == [5, 5] and search_range([5, 7, 7, 8, 8, 10], 4) == [-1, -1]


# ---- 28 First gap in a run -----------------------------------------------------------------------------
# Approach: with no ticket missing, numbers[i] - i would stay equal to numbers[0] for every i; each missing ticket makes it jump up and it never goes back down (strictly increasing integers). So "numbers[mid] - mid > numbers[0]?" answers no, no, yes, yes: the first yes is the index of the first number that comes
# after a gap (the length when there is none).
def first_gap_index(numbers):
    low = 0
    high = len(numbers)
    while low < high:
        mid = low + (high - low) // 2
        if numbers[mid] - mid > numbers[0]:
            high = mid
        else:
            low = mid + 1
    return low


assert first_gap_index([4, 5, 6, 8, 9]) == 3 and first_gap_index([1, 2, 3]) == 3 and first_gap_index([10, 12]) == 1 and first_gap_index([]) == 0 and first_gap_index([-3, -2, 0]) == 2 and first_gap_index([7]) == 1


# ---- 29 Index equals value -------------------------------------------------------------------------
# Approach: strictly increasing integers mean numbers[i] - i never decreases. So "numbers[mid] - mid >= 0?" answers no, no, yes, yes. The first yes is the only place a fixed point can be (before it the value is below its index; after it the value is above, or the first yes itself): check that position.
def fixed_point_index(numbers):
    low = 0
    high = len(numbers)
    while low < high:
        mid = low + (high - low) // 2
        if numbers[mid] - mid >= 0:
            high = mid
        else:
            low = mid + 1
    if low < len(numbers) and numbers[low] == low:
        return low
    return -1


assert fixed_point_index([-3, 0, 2, 5, 9]) == 2 and fixed_point_index([0, 1, 2, 3]) == 0 and fixed_point_index([1, 2, 3]) == -1 and fixed_point_index([-5, -3, -1]) == -1 and fixed_point_index([]) == -1 and fixed_point_index([-1, 1, 3]) == 1


# ---- 30 Count the reads ------------------------------------------------------------------------------
# Approach: run BOTH loops on the array and count one read each time a pass looks at sorted_numbers[mid] (copied into a variable once per pass). The exact-match loop (inclusive range) can stop at the first hit, so a lucky target costs 1 read. The border loop (lower bound) never stops early: it always narrows to
# the border, and then needs ONE more read to check that the item at the border really is the target (when the border is the length there is nothing to read).
def compare_reads(sorted_numbers, target):
    exact_reads = 0
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        mid = low + (high - low) // 2
        value = sorted_numbers[mid]
        exact_reads += 1
        if value == target:
            break
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    border_reads = 0
    low = 0
    high = len(sorted_numbers)
    while low < high:
        mid = low + (high - low) // 2
        value = sorted_numbers[mid]
        border_reads += 1
        if value < target:
            low = mid + 1
        else:
            high = mid
    if low < len(sorted_numbers):
        border_reads += 1
    return {"exactReads": exact_reads, "borderReads": border_reads}


fifteen = list(range(1, 16))
assert compare_reads(fifteen, 8) == {"exactReads": 1, "borderReads": 5} and compare_reads(fifteen, 1) == {"exactReads": 4, "borderReads": 5} and compare_reads(fifteen, 100) == {"exactReads": 4, "borderReads": 4} and compare_reads([], 5) == {"exactReads": 0, "borderReads": 0}


# ---- 31 Rotated search in one pass -------------------------------------------------------------------
# Approach: a rotated sorted array (distinct values), searched in ONE loop without locating the minimum. At every step one of the two halves around mid is sorted in the ordinary way: the left half low..mid is sorted when rotated[low] <= rotated[mid], otherwise the right half mid..high is. Decide which, test whether the
# target lies inside that sorted half's value range, and keep that half or throw it away.
def find_in_rotated_one_pass(rotated, target):
    low = 0
    high = len(rotated) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if rotated[mid] == target:
            return mid
        if rotated[low] <= rotated[mid]:
            if rotated[low] <= target < rotated[mid]:
                high = mid - 1
            else:
                low = mid + 1
        else:
            if rotated[mid] < target <= rotated[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1


assert find_in_rotated_one_pass([4, 5, 6, 7, 0, 1, 2], 0) == 4 and find_in_rotated_one_pass([4, 5, 6, 7, 0, 1, 2], 3) == -1 and find_in_rotated_one_pass([3, 1], 1) == 1 and find_in_rotated_one_pass([], 5) == -1
rotation_base = [1, 3, 5, 7, 9, 11, 13]
for shift in range(len(rotation_base)):
    turned = rotation_base[shift:] + rotation_base[:shift]
    assert all(find_in_rotated_one_pass(turned, value) == turned.index(value) for value in rotation_base) and all(find_in_rotated_one_pass(turned, value) == -1 for value in (0, 2, 4, 14))


# ---- 32 Find any peak ------------------------------------------------------------------------------------
# Approach: a peak is larger than both neighbours (the imaginary items beyond the ends are smaller than everything). Follow the UPHILL side: if numbers[mid] < numbers[mid + 1] a peak must exist to the right (keep climbing until the list ends or turns down), otherwise one exists at mid or to the left.
# Shrink the window until it holds one position. Any valid peak is accepted, so a list with several peaks has several correct answers.
def find_any_peak(numbers):
    low = 0
    high = len(numbers) - 1
    while low < high:
        mid = low + (high - low) // 2
        if numbers[mid] < numbers[mid + 1]:
            low = mid + 1
        else:
            high = mid
    return low


def is_peak(numbers, index):
    left = numbers[index - 1] if index > 0 else float("-inf")
    right = numbers[index + 1] if index + 1 < len(numbers) else float("-inf")
    return numbers[index] > left and numbers[index] > right


assert find_any_peak([1, 2, 3, 1]) == 2 and is_peak([1, 2, 1, 3, 5, 6, 4], find_any_peak([1, 2, 1, 3, 5, 6, 4])) and find_any_peak([5]) == 0 and find_any_peak([2, 1]) == 0 and find_any_peak([1, 2]) == 1
assert all(is_peak(zigzag, find_any_peak(zigzag)) for zigzag in ([1, 3, 2, 4, 3, 5], [6, 5, 4, 3, 2, 1], [1, 2, 3, 4, 5], [3, 1, 3, 1, 3], [1, 5, 1, 5, 1, 5, 1]))


# ---- 33 Count negatives row by row -------------------------------------------------------------------
# Approach: inside every row the numbers run from largest to smallest, so "is this number negative?" answers no, no, yes, yes: one border search per row finds the first negative, and everything from there to the end of the row is negative (row length - border). Rows may have different lengths and nothing is known between rows,
# so each row gets its own search: rows * log(columns) in all.
def count_negatives(grid):
    total = 0
    for row in grid:
        low = 0
        high = len(row)
        while low < high:
            mid = low + (high - low) // 2
            if row[mid] < 0:
                high = mid
            else:
                low = mid + 1
        total += len(row) - low
    return total


assert count_negatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]) == 8 and count_negatives([[3, 2], [1, 0]]) == 0 and count_negatives([[-1]]) == 1 and count_negatives([]) == 0 and count_negatives([[], [5, -5, -6], []]) == 2


# ---- 34 Single element in sorted pairs ------------------------------------------------------------------
# Approach: every value appears twice except one, so the array has an odd length. Group the items into units: unit p holds the indexes 2p and 2p + 1. Before the single element every unit is an intact pair (equal values); from the unit that contains the single element on, the pairs are shifted by one and every unit is
# broken. "Is unit p broken?" answers no, no, yes, yes (a last unit with only one item counts as broken). The first broken unit starts with the single value.
def single_in_pairs(numbers):
    low = 0
    high = (len(numbers) - 1) // 2
    while low < high:
        mid = low + (high - low) // 2
        broken = 2 * mid + 1 >= len(numbers) or numbers[2 * mid] != numbers[2 * mid + 1]
        if broken:
            high = mid
        else:
            low = mid + 1
    return numbers[2 * low]


assert single_in_pairs([1, 1, 2, 3, 3, 4, 4, 8, 8]) == 2 and single_in_pairs([3, 3, 7, 7, 10, 11, 11]) == 10 and single_in_pairs([1, 2, 2]) == 1 and single_in_pairs([5]) == 5 and single_in_pairs([1, 1, 2]) == 2 and single_in_pairs([1, 1, 2, 2, 3]) == 3


# ---- 35 Kth missing positive ---------------------------------------------------------------------------
# Approach: before position i (counting the item there) exactly numbers[i] - (i + 1) positive integers are missing, and that count never decreases. So "numbers[mid] - (mid + 1) >= k?" answers no, no, yes, yes. The first yes is `low`: exactly low items of the list lie before the k-th missing number, so the answer is k + low
# (the k-th missing number if none were in the list, pushed up by one for every list item below it).
def kth_missing_positive(numbers, k):
    low = 0
    high = len(numbers)
    while low < high:
        mid = low + (high - low) // 2
        if numbers[mid] - (mid + 1) >= k:
            high = mid
        else:
            low = mid + 1
    return k + low


assert kth_missing_positive([2, 3, 4, 7, 11], 5) == 9 and kth_missing_positive([1, 2, 3, 4], 2) == 6 and kth_missing_positive([5], 5) == 6 and kth_missing_positive([], 3) == 3 and kth_missing_positive([2, 3, 4, 7, 11], 1) == 1


# ---- 36 Common values by probing ----------------------------------------------------------------------
# Approach: for each value of the SMALL list, binary-search the large list and count the hits: about small * log2(large) steps, not small * large. Neither list has repeats, so each common value is counted once.
def count_common_by_probing(small_sorted, large_sorted):
    count = 0
    for value in small_sorted:
        low = 0
        high = len(large_sorted) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if large_sorted[mid] == value:
                count += 1
                break
            if large_sorted[mid] < value:
                low = mid + 1
            else:
                high = mid - 1
    return count


assert count_common_by_probing([3, 8, 20], [1, 3, 5, 7, 9, 11, 13, 15, 17, 20, 22]) == 2 and count_common_by_probing([1, 2, 3], [1, 2, 3]) == 3 and count_common_by_probing([100], [1, 2, 3]) == 0 and count_common_by_probing([], [1, 2]) == 0


# ---- 37 Search an unknown-length list ------------------------------------------------------------------
# Approach: the reader has only get(index), which returns infinity past the end, and no length. Find a window by DOUBLING an index (1, 2, 4, 8...) until get(index) >= target (a position past the end counts as "big"), remembering the last known-too-small position as `low`; then binary search low..high, with infinity
# meaning "too big". About 2 * log2(position) calls, and never a negative index.
class ArrayReader:
    def __init__(self, items):
        self.items = items
        self.calls = 0

    def get(self, index):
        self.calls += 1
        if index < 0:
            raise IndexError("negative index")
        return self.items[index] if index < len(self.items) else float("inf")


def search_unknown_length(reader, target):
    low = 0
    high = 1
    while reader.get(high) < target:
        low = high + 1
        high *= 2
    while low <= high:
        mid = low + (high - low) // 2
        value = reader.get(mid)
        if value == target:
            return mid
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


unknown = ArrayReader([2, 5, 9, 14, 20, 31, 40])
assert search_unknown_length(unknown, 20) == 4 and search_unknown_length(ArrayReader([2, 5, 9, 14, 20, 31, 40]), 3) == -1 and search_unknown_length(ArrayReader([2, 5, 9, 14, 20, 31, 40]), 100) == -1 and search_unknown_length(ArrayReader([]), 5) == -1 and search_unknown_length(ArrayReader([2, 5]), 2) == 0
huge = ArrayReader(list(range(0, 2000000, 2)))
assert search_unknown_length(huge, 1000000) == 500000 and huge.calls < 60


# ---- 38 Setting history lookup --------------------------------------------------------------------------
# Approach: two parallel lists, times (strictly increasing) and values. record appends to both in O(1). value_at(time) needs the LAST change at or before the time: that is the FLOOR search, the item just before the upper bound of the time in `times` (position -1 means the time is before the first record: None).
# One binary search, O(log n).
class SettingHistory:
    def __init__(self):
        self.times = []
        self.values = []

    def record(self, time, value):
        self.times.append(time)
        self.values.append(value)

    def value_at(self, time):
        low = 0
        high = len(self.times)
        while low < high:
            mid = low + (high - low) // 2
            if self.times[mid] <= time:
                low = mid + 1
            else:
                high = mid
        if low == 0:
            return None
        return self.values[low - 1]


history = SettingHistory()
history.record(10, "light")
history.record(20, "dark")
history.record(35, "auto")
assert history.value_at(5) is None and history.value_at(10) == "light" and history.value_at(19) == "light" and history.value_at(100) == "auto" and history.value_at(20) == "dark" and history.value_at(34) == "dark" and SettingHistory().value_at(1) is None


# ---- 39 Rotated minimum with duplicates --------------------------------------------------------------
# Approach: compare rotated[mid] with rotated[high]. Greater: the minimum is to the right of mid (low = mid + 1). Smaller: mid could be the minimum, so keep it (high = mid). EQUAL: you cannot tell which side the minimum is on ([3, 3, 1, 3] and [3, 1, 3, 3] look the same at mid), so discard only the last item (high -= 1):
# it is safe because an equal copy of it remains at mid. Typical inputs stay O(log n); a list of all equal values degrades to O(n).
def rotated_minimum_with_duplicates(rotated):
    low = 0
    high = len(rotated) - 1
    while low < high:
        mid = low + (high - low) // 2
        if rotated[mid] > rotated[high]:
            low = mid + 1
        elif rotated[mid] < rotated[high]:
            high = mid
        else:
            high -= 1
    return rotated[low]


assert rotated_minimum_with_duplicates([2, 2, 2, 0, 1]) == 0 and rotated_minimum_with_duplicates([3, 3, 1, 3]) == 1 and rotated_minimum_with_duplicates([10, 1, 10, 10, 10]) == 1 and rotated_minimum_with_duplicates([2, 2, 2, 2]) == 2 and rotated_minimum_with_duplicates([5]) == 5
dup_base = [1, 1, 2, 2, 2, 3, 3]
for shift in range(len(dup_base)):
    assert rotated_minimum_with_duplicates(dup_base[shift:] + dup_base[:shift]) == 1


# ---- 40 Rows and columns both sorted ----------------------------------------------------------------------
# Approach: every row and every column is ascending, but a row does not continue where the row above ended, so the grid is not one long sorted list. Search each row with its own binary search, and skip rows whose range cannot hold the target (first item bigger than the target, or last item smaller):
# rows * log(columns) instead of rows * columns.
def has_value_in_grid(grid, target):
    for row in grid:
        if len(row) == 0 or target < row[0] or target > row[-1]:
            continue
        low = 0
        high = len(row) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if row[mid] == target:
                return True
            if row[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
    return False


sorted_grid = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
assert has_value_in_grid(sorted_grid, 5) is True and has_value_in_grid(sorted_grid, 15) is False and has_value_in_grid(sorted_grid, 10) is True and has_value_in_grid([], 1) is False and has_value_in_grid([[]], 1) is False and has_value_in_grid(sorted_grid, 17) is True and has_value_in_grid(sorted_grid, 0) is False


# ---- 41 Raffle tickets ----------------------------------------------------------------------------------
# Approach: person 0 holds tickets 0 .. c0 - 1, person 1 the next c1 tickets, and so on: build the RUNNING TOTALS (totals[i] = tickets held by persons 0 .. i). The owner of the drawn ticket is the first person whose running total is GREATER than the ticket number (ticket t belongs to the first i with t < totals[i]). A person with zero tickets
# has the same total as the person before, so they are never the first to pass the number. A ticket that does not exist (negative, or at least the grand total) has no owner: -1.
def raffle_winner(ticket_counts, drawn_ticket):
    totals = []
    running = 0
    for count in ticket_counts:
        running += count
        totals.append(running)
    if drawn_ticket < 0 or len(totals) == 0 or drawn_ticket >= totals[-1]:
        return -1
    low = 0
    high = len(totals)
    while low < high:
        mid = low + (high - low) // 2
        if totals[mid] > drawn_ticket:
            high = mid
        else:
            low = mid + 1
    return low


tickets = [3, 0, 2, 4]
assert raffle_winner(tickets, 0) == 0 and raffle_winner(tickets, 3) == 2 and raffle_winner(tickets, 8) == 3 and raffle_winner(tickets, 9) == -1 and raffle_winner(tickets, 2) == 0 and raffle_winner(tickets, 4) == 2 and raffle_winner(tickets, -1) == -1 and raffle_winner([], 0) == -1 and raffle_winner([0, 0], 0) == -1


# ---- 42 H-index of a sorted list --------------------------------------------------------------------------
# Approach: with the citations ascending, the paper at position i and every later paper (n - i papers in all) have at least citations[i] citations, so h = n - i works as soon as citations[i] >= n - i. "Is citations[i] >= n - i?" answers no, no, yes, yes (the left side grows, the right side shrinks). The first yes
# gives the LARGEST h, n - i; if there is no yes the h-index is 0.
def h_index_sorted(citations):
    n = len(citations)
    low = 0
    high = n
    while low < high:
        mid = low + (high - low) // 2
        if citations[mid] >= n - mid:
            high = mid
        else:
            low = mid + 1
    return n - low


assert h_index_sorted([0, 1, 3, 5, 6]) == 3 and h_index_sorted([1, 2, 100]) == 2 and h_index_sorted([0, 0]) == 0 and h_index_sorted([5, 5, 5, 5, 5]) == 5 and h_index_sorted([]) == 0 and h_index_sorted([100]) == 1


# ---- 43 Next meeting for each meeting ---------------------------------------------------------------------
# Approach: the meetings are sorted by start, so for each meeting the first meeting that starts at or after ITS end is a lower bound on the start field for the value meeting.end: the lower bound is the answer index, or -1 when it equals the length (nothing starts that late). n searches of log n each: O(n log n).
def next_meeting_indexes(meetings):
    result = []
    for meeting in meetings:
        low = 0
        high = len(meetings)
        while low < high:
            mid = low + (high - low) // 2
            if meetings[mid]["start"] < meeting["end"]:
                low = mid + 1
            else:
                high = mid
        result.append(low if low < len(meetings) else -1)
    return result


def meetings_of(pairs):
    return [{"start": start, "end": end} for start, end in pairs]


assert next_meeting_indexes(meetings_of([(1, 3), (2, 4), (3, 5), (6, 8)])) == [2, 3, 3, -1] and next_meeting_indexes(meetings_of([(1, 2), (1, 3), (2, 5)])) == [2, -1, -1] and next_meeting_indexes([]) == []


# ---- 44 Count smaller after self -----------------------------------------------------------------------
# Approach: scan from the RIGHT end and keep the items already passed in a separate list that is always sorted. For the current item, the number of strictly smaller items to its right is the LOWER BOUND of the item in that sorted list (everything before the lower bound is smaller). Then insert the item at that
# position so the list stays sorted. The comparisons total O(n log n); the shifting done by list.insert can cost more in the worst case, which is the cost this problem accepts.
def count_smaller_after(numbers):
    result = [0] * len(numbers)
    seen = []
    for index in range(len(numbers) - 1, -1, -1):
        low = 0
        high = len(seen)
        while low < high:
            mid = low + (high - low) // 2
            if seen[mid] < numbers[index]:
                low = mid + 1
            else:
                high = mid
        result[index] = low
        seen.insert(low, numbers[index])
    return result


assert count_smaller_after([5, 2, 6, 1]) == [2, 1, 1, 0] and count_smaller_after([3, 2, 1]) == [2, 1, 0] and count_smaller_after([2, 2, 2]) == [0, 0, 0] and count_smaller_after([]) == [] and count_smaller_after([1, 2, 3]) == [0, 0, 0]
sample = [4, 1, 3, 3, 9, 0, 2, 2, 8]
assert count_smaller_after(sample) == [sum(1 for later in sample[i + 1:] if later < sample[i]) for i in range(len(sample))]


# ---- 45 Patience tails ------------------------------------------------------------------------------------
# Approach: keep a sorted list `tails`, where tails[L] is the smallest number that can END an increasing subsequence of length L + 1. For each number, the lower bound in `tails` says where it goes: at the end (it extends the longest subsequence, so the answer grows) or in place of the first tail that is >= it (a smaller
# ending is never worse). STRICT increase is why the lower bound is used (an equal tail is replaced, not extended). The length of `tails` at the end is the answer; O(n log n).
def longest_increasing_length(numbers):
    tails = []
    for number in numbers:
        low = 0
        high = len(tails)
        while low < high:
            mid = low + (high - low) // 2
            if tails[mid] < number:
                low = mid + 1
            else:
                high = mid
        if low == len(tails):
            tails.append(number)
        else:
            tails[low] = number
    return len(tails)


assert longest_increasing_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4 and longest_increasing_length([0, 1, 0, 3, 2, 3]) == 4 and longest_increasing_length([7, 7, 7]) == 1 and longest_increasing_length([]) == 0 and longest_increasing_length([1, 2, 3, 4]) == 4 and longest_increasing_length([4, 3, 2, 1]) == 1


# ---- 46 Search in a mountain ----------------------------------------------------------------------------
# Approach: three steps. (1) Find the PEAK: the first index i where mountain[i] > mountain[i + 1] (or the last index): "is it falling here?" answers no, no, yes, yes. (2) Binary search the rising part 0 .. peak (ascending). (3) Only if the target is not there, binary search the falling part peak + 1 .. end (descending, so the
# comparison flips). The smallest index wins because the rising side comes first.
def find_in_mountain(mountain, target):
    low = 0
    high = len(mountain) - 1
    while low < high:
        mid = low + (high - low) // 2
        if mountain[mid] > mountain[mid + 1]:
            high = mid
        else:
            low = mid + 1
    peak = low
    left = 0
    right = peak
    while left <= right:
        mid = left + (right - left) // 2
        if mountain[mid] == target:
            return mid
        if mountain[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    left = peak + 1
    right = len(mountain) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if mountain[mid] == target:
            return mid
        if mountain[mid] > target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


assert find_in_mountain([1, 3, 5, 7, 4, 2, 0], 3) == 1 and find_in_mountain([1, 3, 5, 7, 4, 2, 0], 4) == 4 and find_in_mountain([1, 4, 6, 4, 1], 4) == 1 and find_in_mountain([1, 3, 5, 7, 4, 2, 0], 9) == -1 and find_in_mountain([5], 5) == 0 and find_in_mountain([1, 2, 3], 3) == 2 and find_in_mountain([3, 2, 1], 1) == 2 and find_in_mountain([1, 4, 6, 4, 1], 1) == 0


# ---- 47 Rotated search with duplicates -----------------------------------------------------------------
# Approach: as Problem 31, deciding which half is sorted, plus ONE more case. When rotated[low], rotated[mid] and rotated[high] are all equal you cannot tell which half is sorted ([1, 0, 1, 1, 1] and [1, 1, 1, 0, 1] look the same at those three places), so shrink both ends by one (the target is not at the ends: mid was
# already tested and the ends equal it). Typical inputs stay O(log n); the worst case is O(n).
def contains_in_rotated_with_duplicates(rotated, target):
    low = 0
    high = len(rotated) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if rotated[mid] == target:
            return True
        if rotated[low] == rotated[mid] and rotated[mid] == rotated[high]:
            low += 1
            high -= 1
        elif rotated[low] <= rotated[mid]:
            if rotated[low] <= target < rotated[mid]:
                high = mid - 1
            else:
                low = mid + 1
        else:
            if rotated[mid] < target <= rotated[high]:
                low = mid + 1
            else:
                high = mid - 1
    return False


assert contains_in_rotated_with_duplicates([2, 5, 6, 0, 0, 1, 2], 0) is True and contains_in_rotated_with_duplicates([2, 5, 6, 0, 0, 1, 2], 3) is False and contains_in_rotated_with_duplicates([1, 0, 1, 1, 1], 0) is True and contains_in_rotated_with_duplicates([1, 1, 1, 1], 2) is False and contains_in_rotated_with_duplicates([], 1) is False
dup_rotation = [0, 0, 1, 1, 1, 2, 3]
for shift in range(len(dup_rotation)):
    turned = dup_rotation[shift:] + dup_rotation[:shift]
    assert all(contains_in_rotated_with_duplicates(turned, value) for value in (0, 1, 2, 3)) and not any(contains_in_rotated_with_duplicates(turned, value) for value in (-1, 4))


# ---- 48 Exhaustive boundary check --------------------------------------------------------------------
# Approach: boundary bugs show up on tiny inputs, so try ALL of them. Every sorted array of length 0 to 4 over the values 0, 1, 2 (35 arrays) and every target from -1 to 3: ask candidate for the lower bound and compare with a counting loop (the lower bound is exactly the number of items smaller than the
# target). Give the candidate a copy of the array. Return False at the first disagreement; True if it passes all 175 cases. (Here itertools.combinations_with_replacement lists the sorted arrays.)
def is_lower_bound_correct(candidate):
    from itertools import combinations_with_replacement
    for length in range(0, 5):
        for combination in combinations_with_replacement(range(3), length):
            sorted_numbers = list(combination)
            for target in range(-1, 4):
                expected = 0
                for number in sorted_numbers:
                    if number < target:
                        expected += 1
                if candidate(list(sorted_numbers), target) != expected:
                    return False
    return True


def too_short_lower_bound(sorted_numbers, target):
    low = 0
    high = len(sorted_numbers) - 1
    while low < high:
        mid = low + (high - low) // 2
        if sorted_numbers[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


assert is_lower_bound_correct(lower_bound) is True and is_lower_bound_correct(too_short_lower_bound) is False and is_lower_bound_correct(upper_bound) is False and is_lower_bound_correct(lambda numbers, target: 0) is False


# ---- 49 Kth smallest in two sorted arrays -----------------------------------------------------------------
# Approach: the k smallest items of both arrays together are some i items from the FRONT of `first` and k - i from the front of `second`. Binary search on i, between max(0, k - len(second)) and min(k, len(first)): "is first[i] >= second[k - i - 1]?" (the next unused item of first is not smaller than the last used
# item of second) answers no, no, yes, yes as i grows; the first yes is the right split. The k-th smallest is then the larger of the last used item of each array. Searches only the smaller range: O(log(min(n, m))).
def kth_smallest_of_two(first, second, k):
    low = max(0, k - len(second))
    high = min(k, len(first))
    while low < high:
        i = low + (high - low) // 2
        if first[i] >= second[k - i - 1]:
            high = i
        else:
            low = i + 1
    from_first = low
    from_second = k - low
    candidates = []
    if from_first > 0:
        candidates.append(first[from_first - 1])
    if from_second > 0:
        candidates.append(second[from_second - 1])
    return max(candidates)


assert kth_smallest_of_two([1, 3, 5], [2, 4, 6], 4) == 4 and kth_smallest_of_two([1, 2], [3, 4, 5], 3) == 3 and kth_smallest_of_two([], [7, 8], 2) == 8 and kth_smallest_of_two([1], [1], 2) == 1 and kth_smallest_of_two([5], [], 1) == 5
first_list = [1, 4, 4, 9, 12]
second_list = [0, 4, 5, 5, 20, 21, 22]
merged = sorted(first_list + second_list)
assert all(kth_smallest_of_two(first_list, second_list, k) == merged[k - 1] and kth_smallest_of_two(second_list, first_list, k) == merged[k - 1] for k in range(1, len(merged) + 1))


# ---- 50 Median of two sorted arrays --------------------------------------------------------------------
# Approach: without merging, ask for the k-th smallest (Problem 49). With an odd total the median is the item with k = total // 2 + 1; with an even total it is the average of the items with k = total // 2 and k = total // 2 + 1. One or two searches, O(log(min(n, m))).
def median_of_two_sorted(first, second):
    total = len(first) + len(second)
    if total % 2 == 1:
        return kth_smallest_of_two(first, second, total // 2 + 1)
    return (kth_smallest_of_two(first, second, total // 2) + kth_smallest_of_two(first, second, total // 2 + 1)) / 2


assert median_of_two_sorted([1, 3], [2]) == 2 and median_of_two_sorted([1, 2], [3, 4]) == 2.5 and median_of_two_sorted([], [5]) == 5 and median_of_two_sorted([], [1, 2, 3, 4]) == 2.5 and median_of_two_sorted([2], []) == 2 and median_of_two_sorted([1, 1], [1, 1]) == 1
assert all(median_of_two_sorted(first_list[:a], second_list[:b]) == (sorted(first_list[:a] + second_list[:b])[(a + b) // 2] if (a + b) % 2 == 1 else (sorted(first_list[:a] + second_list[:b])[(a + b) // 2 - 1] + sorted(first_list[:a] + second_list[:b])[(a + b) // 2]) / 2) for a in range(0, 6) for b in range(0, 8) if a + b > 0)

print("OK")
