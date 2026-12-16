"""
PYTHON SOLUTIONS: Strings as Data Structures (all 50 practice problems)

JavaScript course, Phase 5, topic 2. The problems are in 05-data-structures/02-strings-as-data-structures/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (copyWithChange -> copy_with_change; the parameter `from`
becomes `from_` because it is a Python keyword). undefined -> None, null -> None, arrays -> lists, objects -> dicts,
Map -> dict, `throw new Error(...)` -> `raise ValueError(...)`.

Strings are immutable in Python too, so the lesson is the same: "changing" a string builds a new one, and `a + b` in a loop
copies. The problems ask you to write the searches by hand (no indexOf / includes / split); here too the hand-written version
comes first, and a comment names the built-in you would normally reach for (`text.find(pattern)`, `"".join(pieces)`).

One real difference: a JavaScript string is a sequence of 16-bit "code units" (an emoji counts as 2), a Python string is a sequence of
code points (an emoji counts as 1). Problem 2 shows both.
"""


def is_ascii_digit(character):
    """'0' to '9' only (Python's str.isdigit() also accepts other scripts' digits)."""
    return "0" <= character <= "9"


def is_ascii_letter(character):
    """'a' to 'z' or 'A' to 'Z' only (str.isalpha() accepts every alphabet)."""
    return "a" <= character <= "z" or "A" <= character <= "Z"


def is_whole_number(value):
    """True for 3 and 3.0, False for 3.5, True/False, NaN, text, None (the JavaScript Number.isInteger idea)."""
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and value.is_integer()


# ---- 01 Copy with one change ---------------------------------------------------------------------------
# Approach: a string cannot be edited in place, so "changing" a letter means building a new string. Loop over the indexes, taking the new
# letter at `index` and the old character everywhere else, and join the pieces once. A bad index changes nothing.
def copy_with_change(text, index, letter):
    pieces = []
    for position in range(len(text)):
        pieces.append(letter if position == index else text[position])
    return "".join(pieces)


assert copy_with_change("cat", 0, "b") == "bat" and copy_with_change("cat", 5, "x") == "cat"
assert copy_with_change("cat", -1, "x") == "cat" and copy_with_change("", 0, "x") == "" and copy_with_change("cat", 2, "p") == "cap"


# ---- 02 Units versus characters ------------------------------------------------------------------------
# Approach: JavaScript's `length` counts 16-bit code units: a letter is one unit, an emoji is two (a "surrogate pair"). A for...of loop hands
# out whole characters. Python's len() already counts characters (code points), so the number of UNITS has to be worked out: every character
# above U+FFFF takes two units. `len(text.encode("utf-16-le")) // 2` says the same in one line.
def count_units_and_characters(text):
    units = 0
    characters = 0
    for character in text:
        characters += 1
        units += 2 if ord(character) > 0xFFFF else 1
    return {"units": units, "characters": characters}


assert count_units_and_characters("cat") == {"units": 3, "characters": 3}
assert count_units_and_characters("a\U0001F600b") == {"units": 4, "characters": 3}
assert count_units_and_characters("") == {"units": 0, "characters": 0} and len("a\U0001F600b".encode("utf-16-le")) // 2 == 4


# ---- 03 Edit through an array ----------------------------------------------------------------------
# Approach: strings cannot change, but lists can. Turn the text into a list of characters, swap two slots, join it back. `text` stays untouched.
def swap_letters(text, i, j):
    characters = list(text)
    characters[i], characters[j] = characters[j], characters[i]
    return "".join(characters)


assert swap_letters("cat", 0, 2) == "tac" and swap_letters("abc", 1, 1) == "abc" and swap_letters("ab", 0, 1) == "ba"


# ---- 04 Equal by hand ------------------------------------------------------------------------------
# Approach: strings of different lengths cannot be equal, so check the lengths first; then compare character by character and stop at the first
# difference. (In real code you simply write `first == second`.)
def equal_by_hand(first, second):
    if len(first) != len(second):
        return False
    for index in range(len(first)):
        if first[index] != second[index]:
            return False
    return True


assert equal_by_hand("abc", "abc") is True and equal_by_hand("abc", "abd") is False and equal_by_hand("abc", "ab") is False and equal_by_hand("", "") is True


# ---- 05 Does the pattern match here -------------------------------------------------------------------
# Approach: the building block of every substring search. If the pattern would run past the end of the text the answer is False, so check that BEFORE
# reading characters. Otherwise compare pattern[k] with text[position + k] for every k. An empty pattern matches at every position 0 .. len(text).
def matches_at(text, pattern, position):
    if position + len(pattern) > len(text):
        return False
    for offset in range(len(pattern)):
        if text[position + offset] != pattern[offset]:
            return False
    return True


assert matches_at("banana", "ana", 1) is True and matches_at("banana", "ana", 2) is False and matches_at("banana", "ana", 4) is False
assert matches_at("abc", "", 3) is True and matches_at("abc", "", 4) is False and matches_at("abc", "c", 2) is True


# ---- 06 First match by hand ------------------------------------------------------------------------
# Approach: slide the pattern along the text one start position at a time, comparing letter by letter (the naive search). The last start
# that can still fit is len(text) - len(pattern), so the loop runs up to and INCLUDING it. An empty pattern is found at 0.
# (Built in: text.find(pattern).)
def first_match_index(text, pattern):
    for start in range(len(text) - len(pattern) + 1):
        if matches_at(text, pattern, start):
            return start
    return -1


assert first_match_index("banana", "nan") == 2 and first_match_index("banana", "xyz") == -1 and first_match_index("ab", "abc") == -1
assert first_match_index("abc", "") == 0 and first_match_index("", "") == 0 and first_match_index("", "a") == -1


# ---- 07 Every starting position -------------------------------------------------------------------------
# Approach: the same loop, but keep going after a match instead of stopping. Overlaps are allowed because the next start is always start + 1.
def all_match_positions(text, pattern):
    positions = []
    for start in range(len(text) - len(pattern) + 1):
        if matches_at(text, pattern, start):
            positions.append(start)
    return positions


assert all_match_positions("banana", "ana") == [1, 3] and all_match_positions("aaaa", "aa") == [0, 1, 2] and all_match_positions("abc", "d") == []


# ---- 08 Copies by appending ------------------------------------------------------------------------
# Approach: in the copy model `result = result + piece` writes the whole NEW string, so it costs the new length of result. Add that up for every piece
# (byPlus: a growing triangle, quadratic). Joining once writes each character once (byJoin: just the total length). Simulate with numbers; never build
# the long string. Ten one-character pieces: 1 + 2 + ... + 10 = 55 versus 10.
def copies_by_appending(pieces):
    by_plus = 0
    length_so_far = 0
    for piece in pieces:
        length_so_far += len(piece)
        by_plus += length_so_far  # the whole new string is written
    return {"byPlus": by_plus, "byJoin": length_so_far}


assert copies_by_appending(["ab", "c", "def"]) == {"byPlus": 11, "byJoin": 6} and copies_by_appending(["x", "x", "x", "x"]) == {"byPlus": 10, "byJoin": 4}
assert copies_by_appending(["x"] * 10)["byPlus"] == 55 and copies_by_appending([]) == {"byPlus": 0, "byJoin": 0}


# ---- 09 Start a StringBuilder -------------------------------------------------------------------------
# Approach: a StringBuilder collects the pieces in a list and joins them ONCE, when the text is asked for. append stores the piece and returns the
# builder itself so calls can be chained; nothing is joined inside append. (Python's own tools for this: "".join(pieces), or io.StringIO.)
class StringBuilder:
    def __init__(self):
        self.pieces = []

    def append(self, text):
        self.pieces.append(text)
        return self

    def to_string(self):
        return "".join(self.pieces)


assert StringBuilder().append("a").append("bc").to_string() == "abc" and StringBuilder().to_string() == ""


# ---- 10 Track the builder length -----------------------------------------------------------------------
# Approach: keep a running total_length that append updates, so length() only reads a number: O(1), no joining.
class LengthBuilder:
    def __init__(self):
        self.pieces = []
        self.total_length = 0

    def append(self, text):
        self.pieces.append(text)
        self.total_length += len(text)
        return self

    def length(self):
        return self.total_length

    def to_string(self):
        return "".join(self.pieces)


length_builder = LengthBuilder()
length_builder.append("ab").append("cde")
assert length_builder.length() == 5 and length_builder.to_string() == "abcde" and LengthBuilder().length() == 0 and length_builder.pieces == ["ab", "cde"]


# ---- 11 Copies by slicing -------------------------------------------------------------------------
# Approach: each `rest = rest[1:]` writes the new, shorter string, so it costs that string's length. Run the loop and total those lengths:
# (n - 1) + (n - 2) + ... + 0, which grows with n squared. Eating a text from the front is a quadratic habit.
def copies_by_slicing(text):
    rest = text
    total = 0
    while rest != "":
        rest = rest[1:]
        total += len(rest)
    return total


assert copies_by_slicing("abcd") == 6 and copies_by_slicing("a") == 0 and copies_by_slicing("") == 0


# ---- 12 Reverse a segment ---------------------------------------------------------------------------
# Approach: turn the text into a list of characters, swap pairs working inward from both ends of the segment [from_, to), and join the result.
# The part outside the segment is never touched.
def reverse_segment(text, from_, to):
    characters = list(text)
    left = from_
    right = to - 1
    while left < right:
        characters[left], characters[right] = characters[right], characters[left]
        left += 1
        right -= 1
    return "".join(characters)


assert reverse_segment("abcdef", 1, 4) == "adcbef" and reverse_segment("abc", 0, 3) == "cba" and reverse_segment("abc", 2, 2) == "abc" and reverse_segment("abc", 1, 2) == "abc"


# ---- 13 Count without overlap -----------------------------------------------------------------------
# Approach: scan from the left; at a match count it and jump to the position AFTER the matched part (start += len(pattern)); otherwise move on by one.
# So 'aa' in 'aaaa' counts twice, not three times. (Built in: text.count(pattern) counts non-overlapping too.)
def count_non_overlapping(text, pattern):
    count = 0
    start = 0
    while start + len(pattern) <= len(text):
        if matches_at(text, pattern, start):
            count += 1
            start += len(pattern)
        else:
            start += 1
    return count


assert count_non_overlapping("aaaa", "aa") == 2 and count_non_overlapping("banana", "ana") == 1 and count_non_overlapping("abc", "d") == 0 and count_non_overlapping("aaaaa", "aa") == 2


# ---- 14 Fix the missing last position ---------------------------------------------------------------------
# Approach: the buggy loop stopped one start too early (it used `< len(text) - len(pattern)`). The last start that can still fit is
# len(text) - len(pattern), so the loop must include it: in range() terms the end value is len(text) - len(pattern) + 1. That is why the
# pattern at the very END of the text, or a pattern as long as the text, was never tried.
def find_first_index(text, pattern):
    for start in range(len(text) - len(pattern) + 1):
        position = 0
        while position < len(pattern) and text[start + position] == pattern[position]:
            position += 1
        if position == len(pattern):
            return start
    return -1


assert find_first_index("abcd", "cd") == 2 and find_first_index("abcd", "abcd") == 0 and find_first_index("abcd", "a") == 0 and find_first_index("abcd", "e") == -1


# ---- 15 Predict the comparison counts ---------------------------------------------------------------------
# Approach: with n text letters and a pattern of m there are n - m + 1 start positions (none when m > n). Each start stops at its first mismatch,
# and the pattern does not occur, so every start makes at least 1 comparison (best: a mismatch right away) and at most m (worst: all but the last
# letter match). So best = n - m + 1 and worst = (n - m + 1) * m.
def comparison_bounds(text_length, pattern_length):
    starts = text_length - pattern_length + 1
    if starts <= 0:
        return {"best": 0, "worst": 0}
    return {"best": starts, "worst": starts * pattern_length}


assert comparison_bounds(11, 5) == {"best": 7, "worst": 35} and comparison_bounds(3, 5) == {"best": 0, "worst": 0} and comparison_bounds(5, 5) == {"best": 1, "worst": 5} and comparison_bounds(0, 1) == {"best": 0, "worst": 0}


# ---- 16 Substring, subsequence or neither --------------------------------------------------------------
# Approach: a SUBSTRING is contiguous, a SUBSEQUENCE keeps the order but may skip letters. Every substring is also a subsequence, so report the
# stronger label first: contiguous search (Problem 6), then the greedy subsequence scan (walk the text once, advance in the pattern whenever the
# current text letter matches the next wanted letter), else 'neither'. The empty pattern counts as a substring.
def classify_pattern(text, pattern):
    if first_match_index(text, pattern) != -1:
        return "substring"
    wanted = 0
    for character in text:
        if wanted < len(pattern) and character == pattern[wanted]:
            wanted += 1
    return "subsequence" if wanted == len(pattern) else "neither"


assert classify_pattern("abcde", "bcd") == "substring" and classify_pattern("abcde", "ace") == "subsequence" and classify_pattern("abcde", "aec") == "neither"
assert classify_pattern("abc", "") == "substring" and classify_pattern("", "a") == "neither" and classify_pattern("abc", "abc") == "substring"


# ---- 17 Letter count slots ---------------------------------------------------------------------------
# Approach: 26 counters in a list: slot 0 for 'a' up to slot 25 for 'z'. A letter's slot is its character code minus the code of 'a' (97).
# One pass, one list, no dict.
def letter_count_slots(word):
    counts = [0] * 26
    for letter in word:
        counts[ord(letter) - ord("a")] += 1
    return counts


assert letter_count_slots("abca")[:4] == [2, 1, 1, 0] and sum(letter_count_slots("abca")) == 4 and letter_count_slots("") == [0] * 26


# ---- 18 Anagram by counting ---------------------------------------------------------------------------
# Approach: ONE list of 26 counters: add one for each letter of the first word and subtract one for each letter of the second. The words are
# anagrams exactly when every counter ends at zero (different lengths leave something non-zero). O(n), no sorting.
def are_anagrams_by_counts(first, second):
    counts = [0] * 26
    for letter in first:
        counts[ord(letter) - 97] += 1
    for letter in second:
        counts[ord(letter) - 97] -= 1
    for count in counts:
        if count != 0:
            return False
    return True


assert are_anagrams_by_counts("listen", "silent") is True and are_anagrams_by_counts("abc", "abd") is False and are_anagrams_by_counts("", "") is True
assert are_anagrams_by_counts("aab", "abb") is False and are_anagrams_by_counts("a", "") is False


# ---- 19 Numbers in text -----------------------------------------------------------------------------
# Approach: a number is a maximal run of digit characters. Scan with a `position`: skip non-digits; at a digit find where the run ends and cut it out
# with ONE slice, then int() it ('007' becomes 7). A minus sign or a decimal point is an ordinary non-digit, so 3.5 gives 3 and 5. Digits are tested with
# a range check ('0' <= c <= '9') because str.isdigit() would also accept digits of other scripts.
def extract_numbers(text):
    numbers = []
    position = 0
    while position < len(text):
        if not is_ascii_digit(text[position]):
            position += 1
            continue
        end = position
        while end < len(text) and is_ascii_digit(text[end]):
            end += 1
        numbers.append(int(text[position:end]))
        position = end
    return numbers


assert extract_numbers("a12b3") == [12, 3] and extract_numbers("007 and 42") == [7, 42] and extract_numbers("no digits") == [] and extract_numbers("3.5 -4") == [3, 5, 4]


# ---- 20 Split into runs ---------------------------------------------------------------------------
# Approach: a RUN is a maximal block of the same character. Keep a `start` index, move `end` forward while the character stays the same, cut the
# run out, and continue from `end`. No split() and no regular expressions. (Built in: itertools.groupby.)
def split_into_runs(text):
    runs = []
    start = 0
    while start < len(text):
        end = start
        while end < len(text) and text[end] == text[start]:
            end += 1
        runs.append(text[start:end])
        start = end
    return runs


assert split_into_runs("aaabcc") == ["aaa", "b", "cc"] and split_into_runs("abc") == ["a", "b", "c"] and split_into_runs("") == [] and split_into_runs("aa") == ["aa"]


# ---- 21 Rotation offset ---------------------------------------------------------------------------
# Approach: rotating left by k moves the first k characters to the end. The doubling trick: every rotation of `original` is a substring of
# original + original, and the rotation by k starts at index k. So if the lengths are equal, search `candidate` in the doubled text with the hand-written
# search (Problem 6); the first match is the smallest k (a match can only start at 0 .. length - 1 first). Different lengths: not a rotation.
def rotation_offset(original, candidate):
    if len(original) != len(candidate):
        return -1
    return first_match_index(original + original, candidate)


assert rotation_offset("abcde", "cdeab") == 2 and rotation_offset("abab", "baba") == 1 and rotation_offset("abc", "acb") == -1
assert rotation_offset("abc", "abc") == 0 and rotation_offset("", "") == 0 and rotation_offset("ab", "abc") == -1 and rotation_offset("aaaa", "aaaa") == 0


# ---- 22 Builder undo --------------------------------------------------------------------------------
# Approach: a backspace key needs to remove characters from the END of the builder. Work on the pieces list WITHOUT joining: while characters are still
# to be removed, look at the last piece; if the whole piece fits inside the removal, drop it (its length is removed); otherwise trim only that last piece.
# Return how many characters were actually removed (fewer than asked if the text is shorter).
class UndoBuilder:
    def __init__(self):
        self.pieces = []

    def append(self, text):
        self.pieces.append(text)
        return self

    def remove_last(self, count):
        removed = 0
        while removed < count and len(self.pieces) > 0:
            last = self.pieces[-1]
            still_to_remove = count - removed
            if len(last) <= still_to_remove:
                self.pieces.pop()
                removed += len(last)
            else:
                self.pieces[-1] = last[: len(last) - still_to_remove]
                removed += still_to_remove
        return removed

    def to_string(self):
        return "".join(self.pieces)


undo = UndoBuilder()
undo.append("hello").append(" world")
assert undo.remove_last(3) == 3 and undo.to_string() == "hello wo"
assert undo.remove_last(100) == 8 and undo.to_string() == ""
assert UndoBuilder().remove_last(5) == 0
spaced = UndoBuilder()
spaced.append("ab").append("").append("cd")
assert spaced.remove_last(2) == 2 and spaced.to_string() == "ab" and spaced.remove_last(0) == 0 and spaced.remove_last(1) == 1 and spaced.to_string() == "a"


# ---- 23 Fix the stale cache --------------------------------------------------------------------------
# Approach: CachedBuilder saves the joined text after the first to_string so asking again is free. The bug: methods that change `pieces` did not discard
# the saved text. Every method that changes pieces (append AND clear) must set cached back to None; to_string joins again only when the cache is None.
class CachedBuilder:
    def __init__(self):
        self.pieces = []
        self.cached = None

    def append(self, text):
        self.pieces.append(text)
        self.cached = None  # the saved text is now out of date
        return self

    def clear(self):
        self.pieces = []
        self.cached = None  # the saved text is now out of date

    def to_string(self):
        if self.cached is None:
            self.cached = "".join(self.pieces)
        return self.cached


cached_builder = CachedBuilder()
cached_builder.append("ab")
assert cached_builder.to_string() == "ab"
cached_builder.append("c")
assert cached_builder.to_string() == "abc"
cached_builder.clear()
assert cached_builder.to_string() == ""
cached_builder.append("x")
first_text = cached_builder.to_string()
assert cached_builder.cached == "x" and cached_builder.to_string() is first_text  # nothing changed: no second join


# ---- 24 Replace all by hand ---------------------------------------------------------------------------
# Approach: scan from the left; at a match output the replacement and continue after the matched part; otherwise output the single character and move
# on. Collect everything in a list of pieces and join ONCE at the end. An empty `find` returns the text unchanged. (Built in: text.replace(find, replacement).)
def replace_every(text, find, replacement):
    if find == "":
        return text
    pieces = []
    position = 0
    while position < len(text):
        if matches_at(text, find, position):
            pieces.append(replacement)
            position += len(find)
        else:
            pieces.append(text[position])
            position += 1
    return "".join(pieces)


assert replace_every("banana", "an", "AN") == "bANANa" and replace_every("aaaa", "aa", "b") == "bb" and replace_every("abc", "b", "") == "ac"
assert replace_every("abc", "", "x") == "abc" and replace_every("abab", "ab", "abab") == "abababab" and replace_every("", "a", "b") == ""


# ---- 25 Wildcard search ---------------------------------------------------------------------------
# Approach: the naive search, except that a '?' in the pattern matches ANY single text character; every other pattern character must match exactly.
# An empty pattern is found at 0.
def find_with_wildcard(text, pattern):
    for start in range(len(text) - len(pattern) + 1):
        matched = True
        for offset in range(len(pattern)):
            if pattern[offset] != "?" and pattern[offset] != text[start + offset]:
                matched = False
                break
        if matched:
            return start
    return -1


assert find_with_wildcard("banana", "n?n") == 2 and find_with_wildcard("abc", "?c") == 1 and find_with_wildcard("abc", "abcd") == -1
assert find_with_wildcard("abc", "") == 0 and find_with_wildcard("abc", "???") == 0 and find_with_wildcard("ab", "a?c") == -1

# ---- 26 Whole word search ---------------------------------------------------------------------------
# Approach: searching for `cat` in `concat` finds it, but that is not the WORD cat. Try every start with the naive match (Problem 5); accept it only
# when the character just before it (if there is one) and the character just after it (if there is one) are not letters. A letter is a-z or A-Z.
def find_whole_word(text, word):
    for start in range(len(text) - len(word) + 1):
        if not matches_at(text, word, start):
            continue
        end = start + len(word)
        before_is_letter = start > 0 and is_ascii_letter(text[start - 1])
        after_is_letter = end < len(text) and is_ascii_letter(text[end])
        if not before_is_letter and not after_is_letter:
            return start
    return -1


assert find_whole_word("a cat sat", "cat") == 2 and find_whole_word("concat cat", "cat") == 7 and find_whole_word("the cat sat on the mat", "at") == -1
assert find_whole_word("cat", "cat") == 0 and find_whole_word("cat2", "cat") == 0 and find_whole_word("cats", "cat") == -1 and find_whole_word("", "a") == -1


# ---- 27 Count the slicing palindrome copies -------------------------------------------------------------
# Approach: the teammate's check peels both ends with `rest = rest[1:-1]` (in the copy model each slice writes the new string): while at least two
# characters remain, if the ends differ it stops (not a palindrome), otherwise it slices and the new length is written. Run the same steps and add up
# the lengths. 'level': 'eve' (3) + 'v' (1) = 4. The check hides a lot of copying; two indexes moving inward copy nothing.
def copies_in_slicing_palindrome(text):
    rest = text
    written = 0
    while len(rest) > 1:
        if rest[0] != rest[-1]:
            break
        rest = rest[1:-1]
        written += len(rest)
    return written


assert copies_in_slicing_palindrome("level") == 4 and copies_in_slicing_palindrome("abca") == 2 and copies_in_slicing_palindrome("a") == 0
assert copies_in_slicing_palindrome("") == 0 and copies_in_slicing_palindrome("ab") == 0 and copies_in_slicing_palindrome("aa") == 0


# ---- 28 Palindrome across two pieces ------------------------------------------------------------------
# Approach: pretend the two strings are one long row without building it: virtual index i is first[i] when i < len(first), otherwise
# second[i - len(first)]. Compare the mirrored positions from both ends of that virtual row, moving inward.
def is_palindrome_of_join(first, second):
    def virtual_character(index):
        return first[index] if index < len(first) else second[index - len(first)]

    left = 0
    right = len(first) + len(second) - 1
    while left < right:
        if virtual_character(left) != virtual_character(right):
            return False
        left += 1
        right -= 1
    return True


assert is_palindrome_of_join("race", "car") is True and is_palindrome_of_join("ab", "ab") is False and is_palindrome_of_join("", "aba") is True
assert is_palindrome_of_join("", "") is True and is_palindrome_of_join("a", "") is True and is_palindrome_of_join("ab", "a") is True and is_palindrome_of_join("ab", "ba") is True


# ---- 29 Subsequence positions ---------------------------------------------------------------------------
# Approach: greedy: walk the text once; whenever the current text letter equals the next wanted pattern letter, record its index and move on to the next
# pattern letter. Taking the EARLIEST position for each letter is always safe. If the text ends before the pattern is used up, answer None.
def subsequence_positions(text, pattern):
    positions = []
    for index in range(len(text)):
        if len(positions) == len(pattern):
            break
        if text[index] == pattern[len(positions)]:
            positions.append(index)
    return positions if len(positions) == len(pattern) else None


assert subsequence_positions("abcde", "ace") == [0, 2, 4] and subsequence_positions("abcabc", "cb") == [2, 4] and subsequence_positions("abc", "d") is None
assert subsequence_positions("abc", "") == [] and subsequence_positions("", "") == [] and subsequence_positions("", "a") is None and subsequence_positions("aab", "ab") == [0, 2]


# ---- 30 Runs back to text ---------------------------------------------------------------------------
# Approach: a text stored as RUNS is a list of [character, count] pairs. Make one piece per run (character * count) and join the pieces once.
def runs_to_text(runs):
    pieces = []
    for character, count in runs:
        pieces.append(character * count)
    return "".join(pieces)


assert runs_to_text([["a", 3], ["b", 1], ["c", 2]]) == "aaabcc" and runs_to_text([["x", 0], ["y", 2]]) == "yy" and runs_to_text([]) == ""


# ---- 31 Index into compressed text ---------------------------------------------------------------------
# Approach: never expand (the text may be a billion characters). Walk the runs: if the index is smaller than this run's count the answer is this run's
# character, otherwise subtract the count and go on. A negative, non-whole or too large index gives None.
def char_at_in_runs(runs, index):
    if not is_whole_number(index) or index < 0:
        return None
    remaining = int(index)
    for character, count in runs:
        if remaining < count:
            return character
        remaining -= count
    return None


sample_runs = [["a", 3], ["b", 1], ["c", 2]]
assert char_at_in_runs(sample_runs, 3) == "b" and char_at_in_runs(sample_runs, 5) == "c" and char_at_in_runs(sample_runs, 6) is None
assert char_at_in_runs(sample_runs, 0) == "a" and char_at_in_runs(sample_runs, -1) is None and char_at_in_runs([["z", 10 ** 9]], 10 ** 9 - 1) == "z" and char_at_in_runs([["x", 0], ["y", 1]], 0) == "y"


# ---- 32 Concatenate run lists ------------------------------------------------------------------------
# Approach: copy the left runs into NEW pairs (the inputs must not change). Then add the right runs one by one; only the junction can need a merge:
# if the last run so far has the same character as the run being added, add the counts instead of appending a new run.
def concat_runs(left, right):
    result = []
    for character, count in left:
        result.append([character, count])
    for character, count in right:
        if len(result) > 0 and result[-1][0] == character:
            result[-1][1] += count
        else:
            result.append([character, count])
    return result


left_runs = [["a", 2], ["b", 1]]
right_runs = [["b", 3], ["c", 1]]
assert concat_runs(left_runs, right_runs) == [["a", 2], ["b", 4], ["c", 1]] and left_runs == [["a", 2], ["b", 1]] and right_runs == [["b", 3], ["c", 1]]
assert concat_runs([["a", 1]], [["b", 1]]) == [["a", 1], ["b", 1]] and concat_runs([], [["a", 1]]) == [["a", 1]] and concat_runs([["a", 1]], []) == [["a", 1]] and concat_runs([], []) == []


# ---- 33 Repeat by doubling ---------------------------------------------------------------------------
# Approach: the rule: 0 times is '', 1 time is the text; otherwise build the HALF (times // 2) the same way, join it to itself (one concatenation), and
# when times is odd join the text once more (one more). The depth is only about log2(times) and the number of concatenations is about 2 * log2(times),
# where a plain loop needs times - 1. The result carries the concatenation count, including those inside the recursive calls.
def repeat_by_doubling(text, times):
    if times == 0:
        return {"text": "", "concatenations": 0}
    if times == 1:
        return {"text": text, "concatenations": 0}
    half = repeat_by_doubling(text, times // 2)
    built = half["text"] + half["text"]
    concatenations = half["concatenations"] + 1
    if times % 2 == 1:
        built = built + text
        concatenations += 1
    return {"text": built, "concatenations": concatenations}


assert repeat_by_doubling("ab", 5) == {"text": "ababababab", "concatenations": 3} and repeat_by_doubling("ab", 8) == {"text": "abababababababab", "concatenations": 3}
assert repeat_by_doubling("x", 0) == {"text": "", "concatenations": 0} and repeat_by_doubling("x", 1) == {"text": "x", "concatenations": 0}
assert repeat_by_doubling("ab", 100000)["text"] == "ab" * 100000 and repeat_by_doubling("ab", 100000)["concatenations"] < 40


# ---- 34 Shortest palindrome by appending ---------------------------------------------------------------
# Approach: only appending at the END is allowed. The longest suffix that is already a palindrome can stay; the characters before it must be mirrored
# after the end. So find the smallest start i whose suffix text[i:] is a palindrome (checked with two indexes, no slices; the empty suffix always is), then
# append text[i - 1], text[i - 2], ..., text[0].
def shortest_palindrome_by_appending(text):
    def is_palindrome_from(start):
        left = start
        right = len(text) - 1
        while left < right:
            if text[left] != text[right]:
                return False
            left += 1
            right -= 1
        return True

    start = 0
    while not is_palindrome_from(start):
        start += 1
    pieces = [text]
    for index in range(start - 1, -1, -1):
        pieces.append(text[index])
    return "".join(pieces)


assert shortest_palindrome_by_appending("abc") == "abcba" and shortest_palindrome_by_appending("aab") == "aabaa" and shortest_palindrome_by_appending("aba") == "aba"
assert shortest_palindrome_by_appending("") == "" and shortest_palindrome_by_appending("a") == "a" and shortest_palindrome_by_appending("ab") == "aba"


# ---- 35 Smallest rotation -----------------------------------------------------------------------------
# Approach: try every rotation (the text from k onwards followed by the first k characters) and keep the smallest in dictionary order. Strings compare with
# < by character code. O(n^2) is fine for 2000 characters.
def smallest_rotation(text):
    best = text
    for k in range(1, len(text)):
        rotation = text[k:] + text[:k]
        if rotation < best:
            best = rotation
    return best


assert smallest_rotation("cba") == "acb" and smallest_rotation("bab") == "abb" and smallest_rotation("") == "" and smallest_rotation("a") == "a" and smallest_rotation("aab") == "aab"


# ---- 36 Build the worst case text -----------------------------------------------------------------------
# Approach: the naive search makes the most comparisons when every start matches all but the last pattern letter and then fails: a text of n copies of 'a'
# and a pattern of m - 1 copies of 'a' followed by 'b'. The pattern never occurs, and each of the n - m + 1 starts costs m comparisons: (n - m + 1) * m.
def worst_case_input(text_length, pattern_length):
    return {"text": "a" * text_length, "pattern": "a" * (pattern_length - 1) + "b"}


def naive_comparisons(text, pattern):
    """Count one comparison per text-versus-pattern letter test, each start stopping at its first mismatch."""
    comparisons = 0
    for start in range(len(text) - len(pattern) + 1):
        for offset in range(len(pattern)):
            comparisons += 1
            if text[start + offset] != pattern[offset]:
                break
    return comparisons


for n, m in ((10, 4), (5, 5), (7, 1), (30, 12)):
    case = worst_case_input(n, m)
    assert len(case["text"]) == n and len(case["pattern"]) == m and first_match_index(case["text"], case["pattern"]) == -1
    assert naive_comparisons(case["text"], case["pattern"]) == (n - m + 1) * m == comparison_bounds(n, m)["worst"]


# ---- 37 Anagram lookup book ----------------------------------------------------------------------------
# Approach: give each word a SIGNATURE, its letters sorted ('listen' and 'silent' both give 'eilnst'), and store the words in a dict from signature to a
# list of words (in the order given, duplicates kept). A lookup computes the signature and reads ONE list; return a COPY so a caller who changes it cannot
# damage the book.
class AnagramBook:
    def __init__(self, words):
        self.groups = {}
        for word in words:
            signature = "".join(sorted(word))
            if signature not in self.groups:
                self.groups[signature] = []
            self.groups[signature].append(word)

    def lookup(self, word):
        return list(self.groups.get("".join(sorted(word)), []))


book = AnagramBook(["listen", "silent", "enlist", "google", "gogole"])
assert book.lookup("tinsel") == ["listen", "silent", "enlist"] and book.lookup("xyz") == [] and book.lookup("google") == ["google", "gogole"]
answer = book.lookup("tinsel")
answer.append("damage")
assert book.lookup("tinsel") == ["listen", "silent", "enlist"] and AnagramBook(["a", "a"]).lookup("a") == ["a", "a"] and AnagramBook([]).lookup("a") == []


# ---- 38 Tokenize an expression -------------------------------------------------------------------------
# Approach: scan with a position. Skip spaces. A NUMBER is digits, optionally followed by a dot and at least one more digit (so '3.' is the number 3 and then an
# unexpected dot). A NAME starts with a letter or '_' and continues with letters, digits or '_'. An OPERATOR is one of + - * / ( ) < > =, or one of the two-character
# ones <= >= == != (check those FIRST). Any other character raises ValueError('Unexpected character: ' + char).
def tokenize_expression(text):
    tokens = []
    position = 0
    while position < len(text):
        character = text[position]
        if character == " ":
            position += 1
        elif is_ascii_digit(character):
            end = position
            while end < len(text) and is_ascii_digit(text[end]):
                end += 1
            if end + 1 < len(text) and text[end] == "." and is_ascii_digit(text[end + 1]):
                end += 1
                while end < len(text) and is_ascii_digit(text[end]):
                    end += 1
            tokens.append({"type": "number", "text": text[position:end]})
            position = end
        elif is_ascii_letter(character) or character == "_":
            end = position + 1
            while end < len(text) and (is_ascii_letter(text[end]) or is_ascii_digit(text[end]) or text[end] == "_"):
                end += 1
            tokens.append({"type": "name", "text": text[position:end]})
            position = end
        elif text[position:position + 2] in ("<=", ">=", "==", "!="):
            tokens.append({"type": "op", "text": text[position:position + 2]})
            position += 2
        elif character in "+-*/()<>=":
            tokens.append({"type": "op", "text": character})
            position += 1
        else:
            raise ValueError("Unexpected character: " + character)
    return tokens


assert tokenize_expression("x1 >= 3.5") == [{"type": "name", "text": "x1"}, {"type": "op", "text": ">="}, {"type": "number", "text": "3.5"}] and tokenize_expression("") == []
assert tokenize_expression("a<=b!=c") == [{"type": "name", "text": "a"}, {"type": "op", "text": "<="}, {"type": "name", "text": "b"}, {"type": "op", "text": "!="}, {"type": "name", "text": "c"}]
assert [token["text"] for token in tokenize_expression("(_a1+22)*3")] == ["(", "_a1", "+", "22", ")", "*", "3"] and tokenize_expression("  ") == []
for bad_text, bad_character in (("2 $ 3", "$"), ("3.", "."), ("a ! b", "!"), ("x\ty", "\t")):
    try:
        tokenize_expression(bad_text)
        raise AssertionError("expected an error for " + repr(bad_text))
    except ValueError as error:
        assert str(error) == "Unexpected character: " + bad_character


# ---- 39 Parse a duration ----------------------------------------------------------------------------
# Approach: the text is a sequence of pairs, each a run of digits followed by one unit letter d (86400 seconds), h (3600), m (60) or s (1); units may repeat
# and come in any order. Keep the unit values in a dict and look the letter up (`in` only sees the dict's own keys). Scan with a position: read the digits
# (none is an error), then the unit (missing or unknown is an error), add digits * seconds. An empty string is 0; anything else raises ValueError('Bad duration').
SECONDS_PER_UNIT = {"d": 86400, "h": 3600, "m": 60, "s": 1}


def parse_duration_seconds(text):
    total = 0
    position = 0
    while position < len(text):
        start = position
        while position < len(text) and is_ascii_digit(text[position]):
            position += 1
        if position == start or position == len(text):  # a unit without digits, or digits without a unit
            raise ValueError("Bad duration")
        unit = text[position]
        if unit not in SECONDS_PER_UNIT:
            raise ValueError("Bad duration")
        total += int(text[start:position]) * SECONDS_PER_UNIT[unit]
        position += 1
    return total


assert parse_duration_seconds("1h30m15s") == 5415 and parse_duration_seconds("2d") == 172800 and parse_duration_seconds("") == 0 and parse_duration_seconds("90s30s") == 120 and parse_duration_seconds("1s1d") == 86401
for bad_duration in ("12", "h", "5x", "1h2", "1H", "toString", "1h 30m"):
    try:
        parse_duration_seconds(bad_duration)
        raise AssertionError("expected an error for " + repr(bad_duration))
    except ValueError as error:
        assert str(error) == "Bad duration"


# ---- 40 Fill the template -----------------------------------------------------------------------------
# Approach: scan for '{'. Look for the closing '}' before the next '{' or the end of the text: if there is one, the text between is the name; when the name is
# an OWN key of the values dict, output its text, otherwise the placeholder stays exactly as written, braces included. A '{' with no closing '}' is an ordinary
# character, and so is any '}' outside a placeholder. Collect the output in a list and join once.
# js_string turns a value into text the way JavaScript's String(value) does (true, null, 36 and not True, None, 36.0).
def js_string(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def fill_template(template, values):
    pieces = []
    position = 0
    while position < len(template):
        if template[position] != "{":
            pieces.append(template[position])
            position += 1
            continue
        end = position + 1
        while end < len(template) and template[end] not in "{}":
            end += 1
        if end < len(template) and template[end] == "}":
            name = template[position + 1:end]
            pieces.append(js_string(values[name]) if name in values else template[position:end + 1])
            position = end + 1
        else:  # no closing brace before the next '{' or the end: an ordinary character
            pieces.append("{")
            position += 1
    return "".join(pieces)


assert fill_template("Hi {name}, you are {age}.", {"name": "Ada", "age": 36}) == "Hi Ada, you are 36." and fill_template("{x} {y}", {"x": 1}) == "1 {y}"
assert fill_template("open { brace", {}) == "open { brace" and fill_template("{toString}", {}) == "{toString}" and fill_template("{{x}}", {"x": 1}) == "{1}" and fill_template("a } b", {}) == "a } b"
assert fill_template("{a}{a}", {"a": True}) == "truetrue" and fill_template("{}", {"": "empty"}) == "empty" and fill_template("{x", {"x": 1}) == "{x" and fill_template("", {"a": 1}) == ""


# ---- 41 CSV line with quotes -------------------------------------------------------------------------
# Approach: scan with a position and an in_quotes flag, collecting each field's characters in a list and joining them when the field ends. Outside quotes a
# comma ends the field and a quote starts a quoted field (the wrapping quotes are not part of the value). Inside quotes a comma is an ordinary character, a
# doubled quote "" is one literal quote, and a single quote ends the quoted part. An empty line is one empty field. No split().
def parse_csv_line(line):
    fields = []
    current = []
    in_quotes = False
    position = 0
    while position < len(line):
        character = line[position]
        if in_quotes:
            if character == '"':
                if position + 1 < len(line) and line[position + 1] == '"':
                    current.append('"')
                    position += 1
                else:
                    in_quotes = False
            else:
                current.append(character)
        elif character == '"':
            in_quotes = True
        elif character == ",":
            fields.append("".join(current))
            current = []
        else:
            current.append(character)
        position += 1
    fields.append("".join(current))
    return fields


assert parse_csv_line('a,"b,c",d') == ["a", "b,c", "d"] and parse_csv_line('"say ""hi""",x') == ['say "hi"', "x"] and parse_csv_line("a,,b") == ["a", "", "b"]
assert parse_csv_line("") == [""] and parse_csv_line(",") == ["", ""] and parse_csv_line('""') == [""] and parse_csv_line('"a,b"') == ["a,b"] and parse_csv_line('x,""""') == ["x", '"']


# ---- 42 Natural order compare ----------------------------------------------------------------------
# Approach: natural order compares runs of digits as NUMBERS, so file2 comes before file10. Cut each string into chunks (maximal runs of digits and maximal
# runs of non-digits) and compare chunk by chunk: two digit runs compare as numbers, anything else compares as strings with < and >. The first difference
# decides; if every compared chunk is equal, the string with fewer chunks comes first. Returns -1, 0 or 1.
def natural_chunks(text):
    chunks = []
    start = 0
    while start < len(text):
        end = start
        digits = is_ascii_digit(text[start])
        while end < len(text) and is_ascii_digit(text[end]) == digits:
            end += 1
        chunks.append(text[start:end])
        start = end
    return chunks


def compare_natural(first, second):
    first_chunks = natural_chunks(first)
    second_chunks = natural_chunks(second)
    for index in range(min(len(first_chunks), len(second_chunks))):
        left = first_chunks[index]
        right = second_chunks[index]
        if is_ascii_digit(left[0]) and is_ascii_digit(right[0]):
            left_value = int(left)
            right_value = int(right)
            if left_value != right_value:
                return -1 if left_value < right_value else 1
        elif left != right:
            return -1 if left < right else 1
    if len(first_chunks) == len(second_chunks):
        return 0
    return -1 if len(first_chunks) < len(second_chunks) else 1


assert compare_natural("file2", "file10") == -1 and compare_natural("a10", "a9") == 1 and compare_natural("a1", "a01") == 0
assert compare_natural("", "") == 0 and compare_natural("", "a") == -1 and compare_natural("a", "a1") == -1 and compare_natural("a1b", "a1") == 1 and compare_natural("b", "a10") == 1
assert sorted(["file10", "file2", "file1", "File3"], key=lambda name: name) == ["File3", "file1", "file10", "file2"]


# ---- 43 Front coding sorted words ---------------------------------------------------------------------
# Approach: a sorted dictionary repeats the same beginnings (car, card, care). Front coding stores each word as [shared, suffix]: shared is the length of the
# longest common prefix with the PREVIOUS word (0 for the first) and suffix is the rest. Decoding rebuilds each word as the first `shared` characters of the
# previous word plus the suffix. Works for any list, repeated words included.
def front_encode(words):
    encoded = []
    previous = ""
    for word in words:
        shared = 0
        while shared < len(word) and shared < len(previous) and word[shared] == previous[shared]:
            shared += 1
        encoded.append([shared, word[shared:]])
        previous = word
    return encoded


def front_decode(encoded):
    words = []
    previous = ""
    for shared, suffix in encoded:
        word = previous[:shared] + suffix
        words.append(word)
        previous = word
    return words


assert front_encode(["car", "card", "care", "dog"]) == [[0, "car"], [3, "d"], [3, "e"], [0, "dog"]] and front_decode([[0, "car"], [3, "d"], [3, "e"], [0, "dog"]]) == ["car", "card", "care", "dog"]
for word_list in ([], ["a"], ["a", "a", "a"], ["b", "a", "ab", "abc", "ab"], ["", "", "x"]):
    assert front_decode(front_encode(word_list)) == word_list


# ---- 44 Word dictionary compression -------------------------------------------------------------------
# Approach: replace repeated words by small numbers. Walk the words; a dict from word to index makes each lookup one step: a new word is appended to the
# dictionary (order of first appearance) and gets the next index; the code list gets the index of every word. Decompress by looking the codes up and joining
# with spaces. An empty text has no words.
def compress_words(text):
    dictionary = []
    codes = []
    index_of_word = {}
    words = text.split(" ") if text != "" else []
    for word in words:
        if word not in index_of_word:
            index_of_word[word] = len(dictionary)
            dictionary.append(word)
        codes.append(index_of_word[word])
    return {"dictionary": dictionary, "codes": codes}


def decompress_words(packed):
    words = []
    for code in packed["codes"]:
        words.append(packed["dictionary"][code])
    return " ".join(words)


assert compress_words("to be or not to be") == {"dictionary": ["to", "be", "or", "not"], "codes": [0, 1, 2, 3, 0, 1]} and compress_words("") == {"dictionary": [], "codes": []}
assert decompress_words({"dictionary": ["to", "be"], "codes": [0, 1, 0]}) == "to be to" and decompress_words({"dictionary": [], "codes": []}) == ""
assert decompress_words(compress_words("a a a b a")) == "a a a b a"


# ---- 45 Many subsequence queries -----------------------------------------------------------------------
# Approach: prepare a NEXT-OCCURRENCE table once: next[i][c] is the smallest index j >= i where the letter with slot c (0 for 'a' ... 25 for 'z') occurs in the text,
# or -1. Build it from the end of the text backwards (row i is row i + 1 with the letter at i filled in). Then each word is checked by jumping: after matching a letter
# at j, continue from j + 1. Every letter of every word costs one step, instead of scanning the text again for each word.
def count_subsequence_words(text, words):
    table = [[-1] * 26 for _ in range(len(text) + 1)]
    for index in range(len(text) - 1, -1, -1):
        table[index] = table[index + 1][:]
        table[index][ord(text[index]) - 97] = index
    count = 0
    for word in words:
        position = 0
        found = True
        for letter in word:
            jump = table[position][ord(letter) - 97]
            if jump == -1:
                found = False
                break
            position = jump + 1
        if found:
            count += 1
    return count


assert count_subsequence_words("abcde", ["a", "bb", "acd", "ace", "aec"]) == 3 and count_subsequence_words("abc", ["", "abc", "abcd"]) == 2 and count_subsequence_words("", ["", "a"]) == 1
assert count_subsequence_words("abcde", []) == 0 and count_subsequence_words("aaa", ["aa", "aaa", "aaaa"]) == 2


# ---- 46 A suffix array by sorting ----------------------------------------------------------------------
# Approach: the suffix starting at index i is everything from i to the end; a suffix array lists the start indexes in the dictionary order of their suffixes (all
# places where a pattern occurs sit next to each other in it). Sort the indexes 0 .. n - 1 with a comparator that compares two suffixes BY INDEXES, character by
# character, without creating the suffix strings (slicing each suffix would copy about n^2 / 2 characters). When one suffix is a prefix of the other, the
# shorter one comes first.
def suffix_array(text):
    from functools import cmp_to_key

    def compare_suffixes(a, b):
        while a < len(text) and b < len(text):
            if text[a] != text[b]:
                return -1 if text[a] < text[b] else 1
            a += 1
            b += 1
        if a == len(text) and b == len(text):
            return 0
        return -1 if a == len(text) else 1  # the one that ran out first is a prefix of the other

    return sorted(range(len(text)), key=cmp_to_key(compare_suffixes))


assert suffix_array("banana") == [5, 3, 1, 0, 4, 2] and suffix_array("aaa") == [2, 1, 0] and suffix_array("") == [] and suffix_array("a") == [0]
assert suffix_array("abab") == [2, 0, 3, 1] and suffix_array("mississippi") == sorted(range(11), key=lambda i: "mississippi"[i:])


# ---- 47 A peekable scanner ---------------------------------------------------------------------------
# Approach: a small reusable scanner that other tokenizers can use. It holds the text and a position. has_more says whether characters remain; peek returns the
# current character WITHOUT moving (None at the end); next returns it and moves one step (None, without moving, at the end); read_while(test) consumes characters
# while test(char) is true and returns the consumed text cut out with ONE slice (the empty string if nothing was consumed). It never reads past the end.
class Scanner:
    def __init__(self, text):
        self.text = text
        self.position = 0

    def has_more(self):
        return self.position < len(self.text)

    def peek(self):
        return self.text[self.position] if self.has_more() else None

    def next(self):
        if not self.has_more():
            return None
        character = self.text[self.position]
        self.position += 1
        return character

    def read_while(self, test):
        start = self.position
        while self.has_more() and test(self.text[self.position]):
            self.position += 1
        return self.text[start:self.position]


scanner = Scanner("ab12")
assert scanner.read_while(is_ascii_letter) == "ab" and scanner.peek() == "1" and scanner.position == 2
assert scanner.read_while(is_ascii_digit) == "12" and scanner.has_more() is False and scanner.next() is None and scanner.peek() is None and scanner.position == 4
assert Scanner("").has_more() is False and Scanner("x").read_while(is_ascii_digit) == "" and Scanner("xy").next() == "x"


# ---- 48 Longest repeated substring -------------------------------------------------------------------
# Approach: brute force. Try lengths from long to short; for each length count every substring of that length in a dict; as soon as some substring occurs at least
# twice you have the length. Among those of that length return the one that STARTS EARLIEST (scan the starts in order once the counts are complete). Nothing
# repeating gives ''. In the copy model every slice writes its length, so this is cubic in the worst case: fine for 300 characters, not for a million.
def longest_repeated_substring(text):
    for length in range(len(text) - 1, 0, -1):
        counts = {}
        for start in range(len(text) - length + 1):
            piece = text[start:start + length]
            counts[piece] = counts.get(piece, 0) + 1
        for start in range(len(text) - length + 1):
            piece = text[start:start + length]
            if counts[piece] >= 2:
                return piece
    return ""


assert longest_repeated_substring("banana") == "ana" and longest_repeated_substring("abcd") == "" and longest_repeated_substring("aaaa") == "aaa"
assert longest_repeated_substring("") == "" and longest_repeated_substring("a") == "" and longest_repeated_substring("abab") == "ab" and longest_repeated_substring("xabcyabcz") == "abc"


# ---- 49 One edit away -------------------------------------------------------------------------------
# Approach: equal, or made equal by ONE insert, delete or replace. Do not generate every edited string. Walk both strings with two indexes in ONE pass and allow at
# most one difference: on a mismatch, a replace moves both indexes, an insert (the other string is longer) moves only the longer one's index; count the edits. Whatever
# is left over at the end of the longer string is more edits. (Strings whose lengths differ by more than 1 are rejected at once.)
def is_one_edit_away(first, second):
    if abs(len(first) - len(second)) > 1:
        return False
    i = 0
    j = 0
    edits = 0
    while i < len(first) and j < len(second):
        if first[i] == second[j]:
            i += 1
            j += 1
            continue
        edits += 1
        if edits > 1:
            return False
        if len(first) == len(second):
            i += 1
            j += 1
        elif len(first) > len(second):
            i += 1
        else:
            j += 1
    edits += (len(first) - i) + (len(second) - j)
    return edits <= 1


assert is_one_edit_away("pale", "ple") is True and is_one_edit_away("pale", "bake") is False and is_one_edit_away("ab", "ba") is False
assert is_one_edit_away("", "") is True and is_one_edit_away("", "a") is True and is_one_edit_away("a", "") is True and is_one_edit_away("abc", "abc") is True and is_one_edit_away("abc", "axc") is True
assert is_one_edit_away("abc", "abcd") is True and is_one_edit_away("abc", "abcde") is False and is_one_edit_away("abc", "xbcd") is False and is_one_edit_away("ab", "") is False


# ---- 50 Find the changed region -------------------------------------------------------------------------
# Approach: an editor with an undo history stores only the change when two versions differ by one contiguous change. start is the length of the common PREFIX;
# then take the longest common SUFFIX from what is left, WITHOUT overlapping the prefix (at most min(len) - start). removed is the part of `before` between them
# and inserted is the part of `after` between them. Compare by indexes; slice only for the two final pieces. Equal strings: start = the length, both pieces empty.
def changed_region(before, after):
    shortest = min(len(before), len(after))
    start = 0
    while start < shortest and before[start] == after[start]:
        start += 1
    suffix = 0
    while suffix < shortest - start and before[len(before) - 1 - suffix] == after[len(after) - 1 - suffix]:
        suffix += 1
    return {"start": start, "removed": before[start:len(before) - suffix], "inserted": after[start:len(after) - suffix]}


assert changed_region("the cat sat", "the dog sat") == {"start": 4, "removed": "cat", "inserted": "dog"} and changed_region("abc", "abxc") == {"start": 2, "removed": "", "inserted": "x"}
assert changed_region("aaa", "aa") == {"start": 2, "removed": "a", "inserted": ""} and changed_region("same", "same") == {"start": 4, "removed": "", "inserted": ""}
assert changed_region("", "abc") == {"start": 0, "removed": "", "inserted": "abc"} and changed_region("abc", "") == {"start": 0, "removed": "abc", "inserted": ""} and changed_region("", "") == {"start": 0, "removed": "", "inserted": ""}

print("OK")
