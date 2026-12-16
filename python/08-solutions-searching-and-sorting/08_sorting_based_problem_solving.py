"""
PYTHON SOLUTIONS: Sorting-Based Problem Solving (all 50 practice problems)

JavaScript course, Phase 6, topic 8. The problems are in 06-searching-and-sorting/08-sorting-based-problem-solving/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (longestSilence -> longest_silence). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "winner", "price", "teamA", "teamB" stay as written), `Math.floor(a / b)` -> `a // b`.

This topic uses sorting as a TOOL: sort first and the problem gets easy (neighbours tell about gaps, repeats and closest pairs, ends tell about extremes, a key makes anagrams meet...).
Here Python's own `sorted()` and `list.sort()` are allowed (they are Timsort: fast, and STABLE, so equal items keep their order) and always work on a COPY: `sorted(x)` never changes x.
`sorted(items, key=...)` is the Python form of the JavaScript comparator; for descending order use `reverse=True` (which also keeps ties in input order) or a negated key.
JavaScript's `localeCompare` is approximated by the key `(text.lower(), text.swapcase())`: letters compare ignoring case, then a lowercase letter comes before its capital.
"""


def alphabetical_key(text):
    return (text.lower(), text.swapcase())


# ---- 01 Longest silence ----------------------------------------------------------------------------------
# Approach: sort a COPY; after sorting, two messages that follow each other in time are neighbours in the list, so the longest silence is the largest difference between neighbours (0 for fewer than two messages and 0 when messages share a minute). O(n log n).
def longest_silence(minutes):
    ordered = sorted(minutes)
    longest = 0
    for index in range(1, len(ordered)):
        if ordered[index] - ordered[index - 1] > longest:
            longest = ordered[index] - ordered[index - 1]
    return longest


assert longest_silence([30, 5, 12, 50]) == 20 and longest_silence([10, 10, 10]) == 0 and longest_silence([4]) == 0 and longest_silence([]) == 0
log = [30, 5, 12, 50]
longest_silence(log)
assert log == [30, 5, 12, 50]


# ---- 02 Repeated IDs report --------------------------------------------------------------------------------
# Approach: after sorting, equal IDs are NEIGHBOURS: collect each value that equals its left neighbour, but only once (skip it when it is already the last one collected), so an ID logged three times appears once, smallest first.
def repeated_ids(ids):
    ordered = sorted(ids)
    repeated = []
    for index in range(1, len(ordered)):
        if ordered[index] == ordered[index - 1] and (len(repeated) == 0 or repeated[-1] != ordered[index]):
            repeated.append(ordered[index])
    return repeated


assert repeated_ids([7, 3, 7, 1, 3, 7]) == [3, 7] and repeated_ids([4, 5, 6]) == [] and repeated_ids([]) == [] and repeated_ids([2, 2]) == [2]


# ---- 03 Pair the extremes ------------------------------------------------------------------------------------
# Approach: sort a copy, then pair the two ends and move inwards: pair i is [sorted[i], sorted[n - 1 - i]] for i below n // 2, weakest pair first. With an odd count the player in the exact middle has no partner and is left out.
def pair_the_extremes(skills):
    ordered = sorted(skills)
    return [[ordered[index], ordered[len(ordered) - 1 - index]] for index in range(len(ordered) // 2)]


assert pair_the_extremes([5, 1, 9, 3]) == [[1, 9], [3, 5]] and pair_the_extremes([4, 8, 6]) == [[4, 8]] and pair_the_extremes([]) == [] and pair_the_extremes([7]) == []


# ---- 04 Count neighbouring rooms ------------------------------------------------------------------------------
# Approach: two rooms are neighbours when their numbers differ by exactly 1, and after sorting such rooms sit side by side. Count the neighbouring pairs of the sorted copy that differ by exactly 1 (all numbers are different).
def count_neighbouring_rooms(rooms):
    ordered = sorted(rooms)
    count = 0
    for index in range(1, len(ordered)):
        if ordered[index] - ordered[index - 1] == 1:
            count += 1
    return count


assert count_neighbouring_rooms([14, 12, 13, 20, 15]) == 3 and count_neighbouring_rooms([5, 9]) == 0 and count_neighbouring_rooms([]) == 0


# ---- 05 How many items fit the budget -------------------------------------------------------------------------
# Approach: to buy as MANY items as possible buy the CHEAPEST ones first: sort the prices ascending and keep buying while the total stays within the budget (the first item that does not fit ends it, all the later ones cost at least as much).
def count_affordable(prices, budget):
    spent = 0
    count = 0
    for price in sorted(prices):
        if spent + price > budget:
            break
        spent += price
        count += 1
    return count


assert count_affordable([4, 1, 3, 2], 6) == 3 and count_affordable([5], 4) == 0 and count_affordable([], 10) == 0 and count_affordable([2, 2, 2], 4) == 2


# ---- 06 Anagrams side by side -----------------------------------------------------------------------------------
# Approach: a word's LETTER KEY is its letters sorted and joined ('listen' -> 'eilnst'); words with the same key are anagrams. Sort a copy by (key, word): the key puts anagrams next to each other and the word orders them A to Z inside the group.
def letter_key(word):
    return "".join(sorted(word))


def anagrams_side_by_side(words):
    return sorted(words, key=lambda word: (letter_key(word), word))


assert anagrams_side_by_side(["tac", "dog", "act", "god", "cat"]) == ["act", "cat", "tac", "dog", "god"] and anagrams_side_by_side(["b", "a"]) == ["a", "b"] and anagrams_side_by_side([]) == []


# ---- 07 Tally from sorted runs --------------------------------------------------------------------------------
# Approach: after sorting, equal values form one unbroken RUN, and the length of each run is its count. Walk the sorted copy: extend the current pair [value, count] when the item equals it, otherwise start a new pair. Increasing order of value comes for free.
def tally_from_runs(items):
    tally = []
    for item in sorted(items):
        if len(tally) > 0 and tally[-1][0] == item:
            tally[-1][1] += 1
        else:
            tally.append([item, 1])
    return tally


assert tally_from_runs([4, 2, 4, 4, 2, 9]) == [[2, 2], [4, 3], [9, 1]] and tally_from_runs([5]) == [[5, 1]] and tally_from_runs([]) == []


# ---- 08 Can she attend every meeting ---------------------------------------------------------------------------
# Approach: clock text compared directly gives wrong answers ('10:30' < '9:30' as text), so convert to_minutes first ('9:30' -> 9 * 60 + 30 = 570). Sort the meetings by start; she can attend all of them when every meeting starts at or after the END of the previous one (a meeting that starts exactly when another ends is fine).
def to_minutes(clock_text):
    hours, minutes = clock_text.split(":")
    return int(hours) * 60 + int(minutes)


def can_attend_all(meetings):
    ordered = sorted(meetings, key=lambda meeting: to_minutes(meeting["start"]))
    for index in range(1, len(ordered)):
        if to_minutes(ordered[index]["start"]) < to_minutes(ordered[index - 1]["end"]):
            return False
    return True


assert to_minutes("9:30") == 570 and to_minutes("14:05") == 845 and can_attend_all([{"start": "9:30", "end": "10:30"}, {"start": "10:30", "end": "11:00"}]) is True and can_attend_all([{"start": "13:00", "end": "14:00"}, {"start": "9:00", "end": "10:00"}, {"start": "9:45", "end": "9:50"}]) is False and can_attend_all([]) is True


# ---- 09 Second-price auction ---------------------------------------------------------------------------------
# Approach: sort a copy of the bids by amount, highest first, with a STABLE sort so that on a tie the bidder who appears earlier in the list stays first. The first bid is the winner and the second bid sets the price (0 with a single bid); no bids gives None.
def second_price_auction(bids):
    if len(bids) == 0:
        return None
    ordered = sorted(bids, key=lambda bid: bid["amount"], reverse=True)
    return {"winner": ordered[0]["name"], "price": ordered[1]["amount"] if len(ordered) > 1 else 0}


assert second_price_auction([{"name": "Ana", "amount": 50}, {"name": "Ben", "amount": 80}, {"name": "Cy", "amount": 65}]) == {"winner": "Ben", "price": 65} and second_price_auction([{"name": "Ana", "amount": 70}, {"name": "Ben", "amount": 70}]) == {"winner": "Ana", "price": 70} and second_price_auction([{"name": "Dee", "amount": 40}]) == {"winner": "Dee", "price": 0} and second_price_auction([]) is None


# ---- 10 All the closest pairs -----------------------------------------------------------------------------------
# Approach: the closest pair of numbers is always a pair of NEIGHBOURS in sorted order, so sort a copy, find the smallest gap between neighbours and keep every neighbour pair that ties for it, as [smaller, larger] by increasing smaller value. Fewer than two readings: [].
def all_closest_pairs(readings):
    ordered = sorted(readings)
    if len(ordered) < 2:
        return []
    smallest = ordered[1] - ordered[0]
    for index in range(2, len(ordered)):
        if ordered[index] - ordered[index - 1] < smallest:
            smallest = ordered[index] - ordered[index - 1]
    return [[ordered[index - 1], ordered[index]] for index in range(1, len(ordered)) if ordered[index] - ordered[index - 1] == smallest]


assert all_closest_pairs([8, 2, 5, 20]) == [[2, 5], [5, 8]] and all_closest_pairs([6, 1, 3]) == [[1, 3]] and all_closest_pairs([4]) == [] and all_closest_pairs([]) == []


# ---- 11 Free hours between bookings ------------------------------------------------------------------------------
# Approach: sort a copy; every hour hidden in a gap between neighbours (previous + 1 up to next - 1) is free and strictly between the earliest and the latest booked hour. Repeated bookings make a gap of 0 and add nothing.
def free_hours_between(booked_hours):
    ordered = sorted(booked_hours)
    free = []
    for index in range(1, len(ordered)):
        for hour in range(ordered[index - 1] + 1, ordered[index]):
            free.append(hour)
    return free


assert free_hours_between([14, 9, 10, 14, 12]) == [11, 13] and free_hours_between([8, 12]) == [9, 10, 11] and free_hours_between([9, 10, 11]) == [] and free_hours_between([]) == [] and free_hours_between([5]) == []


# ---- 12 Zigzag order ---------------------------------------------------------------------------------------
# Approach: a zigzag goes a[0] <= a[1] >= a[2] <= a[3] >= a[4]... Sort a copy and swap the pairs of positions (1, 2), (3, 4), ...: every swapped pair puts a bigger item at the odd place (a peak) between two items that are no bigger. Any valid zigzag is accepted.
def zigzag_order(numbers):
    result = sorted(numbers)
    for index in range(1, len(result) - 1, 2):
        result[index], result[index + 1] = result[index + 1], result[index]
    return result


def is_zigzag(values):
    return all((values[i] <= values[i + 1]) if i % 2 == 0 else (values[i] >= values[i + 1]) for i in range(len(values) - 1))


assert zigzag_order([4, 1, 3, 2]) == [1, 3, 2, 4] and zigzag_order([1, 2, 3, 4, 5]) == [1, 3, 2, 5, 4] and zigzag_order([7]) == [7] and zigzag_order([]) == []
assert all(is_zigzag(zigzag_order(list(p))) and sorted(zigzag_order(list(p))) == sorted(p) for p in ((4, 1, 3, 2), (2, 2, 2, 2), (5, 4, 3, 2, 1, 0), (1, 1, 2, 2, 3), (9, 1)))


# ---- 13 Smallest number without a leading zero -------------------------------------------------------------
# Approach: the smallest number uses the digits in ascending order, but it must not start with 0: sort the digits, move the FIRST NON-ZERO digit to the front (the zeros follow it) and join as text (it may be longer than a number can hold exactly). When every digit is 0 the answer is '0'.
def smallest_number(digits):
    ordered = sorted(digits)
    if ordered[-1] == 0:
        return "0"
    first = 0
    while ordered[first] == 0:
        first += 1
    ordered.insert(0, ordered.pop(first))
    return "".join(str(digit) for digit in ordered)


assert smallest_number([3, 0, 7, 0]) == "3007" and smallest_number([5, 2, 9]) == "259" and smallest_number([0, 0]) == "0" and smallest_number([0]) == "0" and smallest_number([1, 0]) == "10"


# ---- 14 Smallest total pair gap ---------------------------------------------------------------------------
# Approach: Problem 03 paired the two ends of the sorted list, but to MINIMISE the sum of the gaps pair NEIGHBOURS of the sorted list: (0 and 1), (2 and 3), ... and add the gaps. (Pairing across a bigger distance never helps: swapping two crossing pairs for neighbouring ones cannot increase the total.)
def smallest_total_pair_gap(heights):
    ordered = sorted(heights)
    total = 0
    for index in range(0, len(ordered), 2):
        total += ordered[index + 1] - ordered[index]
    return total


assert smallest_total_pair_gap([9, 3, 6, 4]) == 4 and smallest_total_pair_gap([5, 5]) == 0 and smallest_total_pair_gap([]) == 0 and smallest_total_pair_gap([1, 10, 2, 11]) == 2


# ---- 15 Snake draft teams ------------------------------------------------------------------------------------
# Approach: sort strongest first and deal the players in the order A, B, B, A, A, B, B, A... (the pattern A, B, B, A repeats every four picks): pick number k goes to Team A when k % 4 is 0 or 3, otherwise to Team B. Each team lists its skills in the order they were picked.
def snake_draft(skills):
    team_a = []
    team_b = []
    for pick, skill in enumerate(sorted(skills, reverse=True)):
        if pick % 4 == 0 or pick % 4 == 3:
            team_a.append(skill)
        else:
            team_b.append(skill)
    return {"teamA": team_a, "teamB": team_b}


assert snake_draft([5, 9, 1, 7, 3, 8]) == {"teamA": [9, 5, 3], "teamB": [8, 7, 1]} and snake_draft([4]) == {"teamA": [4], "teamB": []} and snake_draft([]) == {"teamA": [], "teamB": []}


# ---- 16 Nearest-rank percentile ----------------------------------------------------------------------------
# Approach: sort a copy smallest first, compute rank = ceil(p * n / 100) (ranks count from 1, so rank 1 is the smallest number) and take the number at that rank, which is index rank - 1. The ceiling is done with whole numbers, (p * n + 99) // 100, so there is no rounding error.
def percentile(values, p):
    ordered = sorted(values)
    rank = (p * len(ordered) + 99) // 100
    return ordered[rank - 1]


assert percentile([15, 20, 35, 40, 50], 40) == 20 and percentile([50, 15, 40, 20, 35], 30) == 20 and percentile([7], 25) == 7 and percentile([15, 20, 35, 40, 50], 100) == 50 and percentile([15, 20, 35, 40, 50], 1) == 15


# ---- 17 Mixed bag order ------------------------------------------------------------------------------------
# Approach: one list holds numbers and words, and subtracting a word from a number is NaN in JavaScript (in Python comparing a number with a text raises a TypeError). Give each item a key that checks the KIND first: (0, number) for the numbers, which go first, smallest first, and (1, alphabetical key) for the texts, in alphabetical order.
def mixed_bag_order(items):
    return sorted(items, key=lambda item: (1, alphabetical_key(item)) if isinstance(item, str) else (0, item))


assert mixed_bag_order(["pear", 10, "apple", 2, 33]) == [2, 10, 33, "apple", "pear"] and mixed_bag_order(["b", "a"]) == ["a", "b"] and mixed_bag_order([]) == [] and mixed_bag_order(["b", 1.5, "B", "a"]) == [1.5, "a", "b", "B"]


# ---- 18 Order the file sizes --------------------------------------------------------------------------------
# Approach: sorting the text is wrong ('900KB' would come after '2MB'), so convert each size to bytes first (1 KB = 1024 B, 1 MB = 1024 KB, 1 GB = 1024 MB; the unit is the text after the number: GB, MB, KB or B) and sort a copy by that number. The sort is STABLE: sizes that are equal in bytes keep their original order.
def to_bytes(size_text):
    for unit, factor in (("GB", 1024 ** 3), ("MB", 1024 ** 2), ("KB", 1024), ("B", 1)):
        if size_text.endswith(unit):
            return float(size_text[:-len(unit)]) * factor
    raise ValueError("unknown size: " + size_text)


def order_file_sizes(sizes):
    return sorted(sizes, key=to_bytes)


assert to_bytes("1.5KB") == 1536 and to_bytes("512B") == 512 and to_bytes("1GB") == 1073741824 and order_file_sizes(["2MB", "900KB", "1.5KB", "1GB", "512B"]) == ["512B", "1.5KB", "900KB", "2MB", "1GB"] and order_file_sizes(["1KB", "1024B"]) == ["1KB", "1024B"] and order_file_sizes([]) == []


# ---- 19 Custom priority order -----------------------------------------------------------------------------
# Approach: the labels are not in alphabetical order, so a LOOKUP TABLE gives each label a number (urgent 0, high 1, normal 2, low 3); a typo such as 'hgih' is not in the table and counts as less important than 'low' (rank 4). Sort a copy of the tickets by (rank, id) and return the ids.
def order_tickets(tickets):
    rank_of = {"urgent": 0, "high": 1, "normal": 2, "low": 3}
    ordered = sorted(tickets, key=lambda ticket: (rank_of.get(ticket["priority"], 4), ticket["id"]))
    return [ticket["id"] for ticket in ordered]


assert order_tickets([{"id": 4, "priority": "low"}, {"id": 2, "priority": "urgent"}, {"id": 7, "priority": "hgih"}, {"id": 1, "priority": "low"}, {"id": 5, "priority": "high"}]) == [2, 5, 1, 4, 7] and order_tickets([{"id": 3, "priority": "normal"}]) == [3] and order_tickets([]) == []


# ---- 20 Top scores including ties -------------------------------------------------------------------------------
# Approach: a contest announces its top n but anyone TIED with the score in n-th place is on the list too. Sort a copy highest first; if n is at least the number of scores everybody is on the list; otherwise the cutoff is the score at place n (index n - 1) and everyone at or above the cutoff stays. Repeats are kept.
def top_scores_with_ties(scores, n):
    ordered = sorted(scores, reverse=True)
    if n >= len(ordered):
        return ordered
    cutoff = ordered[n - 1]
    return [score for score in ordered if score >= cutoff]


assert top_scores_with_ties([70, 90, 85, 85, 60, 85], 2) == [90, 85, 85, 85] and top_scores_with_ties([50, 40], 5) == [50, 40] and top_scores_with_ties([], 3) == [] and top_scores_with_ties([70, 90, 85], 1) == [90]


# ---- 21 Who climbed the most -------------------------------------------------------------------------------
# Approach: within a test the highest score has rank 1, equal scores share a rank and the next rank is skipped (90, 85, 85, 70 have ranks 1, 2, 2, 4): the rank of a score is 1 + the number of HIGHER scores, found by sorting the scores highest first and giving each different score the place of its first appearance. Rank both tests, climb = rank in test one - rank in test two, and return the name with the biggest
# climb (the one listed first on a tie, so use a strict >); no students gives None.
def rank_table(scores):
    ranks = {}
    for place, score in enumerate(sorted(scores, reverse=True)):
        if score not in ranks:
            ranks[score] = place + 1
    return ranks


def biggest_climber(students):
    if len(students) == 0:
        return None
    first_ranks = rank_table([student["first"] for student in students])
    second_ranks = rank_table([student["second"] for student in students])
    best = None
    best_climb = None
    for student in students:
        climb = first_ranks[student["first"]] - second_ranks[student["second"]]
        if best_climb is None or climb > best_climb:
            best_climb = climb
            best = student["name"]
    return best


assert rank_table([90, 85, 85, 70]) == {90: 1, 85: 2, 70: 4} and biggest_climber([{"name": "Ana", "first": 60, "second": 90}, {"name": "Ben", "first": 80, "second": 70}, {"name": "Cy", "first": 70, "second": 85}, {"name": "Dee", "first": 90, "second": 60}]) == "Ana" and biggest_climber([{"name": "A", "first": 80, "second": 80}, {"name": "B", "first": 80, "second": 90}, {"name": "C", "first": 70, "second": 70}]) == "B" and biggest_climber([]) is None


# ---- 22 Medal labels in input order ----------------------------------------------------------------------
# Approach: the labels must come back in the START order, so sort the POSITIONS (not the times) by time, fastest first, with the position as the tie-breaker (the runner earlier in the list gets the better medal); then write 'gold', 'silver', 'bronze' into the first three positions of that order and '' everywhere else.
def medal_labels(times):
    labels = [""] * len(times)
    medals = ["gold", "silver", "bronze"]
    ordered_positions = sorted(range(len(times)), key=lambda position: (times[position], position))
    for place in range(min(3, len(times))):
        labels[ordered_positions[place]] = medals[place]
    return labels


assert medal_labels([12.5, 11.8, 13.0, 11.8, 12.0]) == ["", "gold", "", "silver", "bronze"] and medal_labels([9]) == ["gold"] and medal_labels([]) == [] and medal_labels([5, 5, 5, 5]) == ["gold", "silver", "bronze", ""]


# ---- 23 Group words by their letters ----------------------------------------------------------------------------
# Approach: anagrams use the same letters ignoring capitals: the KEY of a word is its lower-case letters sorted and joined. Group the words by key, keep the groups of at least two words, put the words of a group in alphabetical order (ignoring case) and order the groups by size, the biggest first, and groups of the same size by their first word.
def anagram_groups(words):
    groups = {}
    for word in words:
        groups.setdefault(letter_key(word.lower()), []).append(word)
    result = [sorted(group, key=alphabetical_key) for group in groups.values() if len(group) >= 2]
    return sorted(result, key=lambda group: (-len(group), alphabetical_key(group[0])))


assert anagram_groups(["Listen", "cat", "silent", "Act", "dog", "enlist", "tac"]) == [["Act", "cat", "tac"], ["enlist", "Listen", "silent"]] and anagram_groups(["ab", "ba", "abc", "cba", "bca"]) == [["abc", "bca", "cba"], ["ab", "ba"]] and anagram_groups(["a", "b"]) == [] and anagram_groups([]) == []


# ---- 24 Same team, different order --------------------------------------------------------------------------
# Approach: two entries are the same team when they hold the same players in any order, so build one KEY per team from its SORTED names joined with a separator that cannot occur inside a name ('|': names may hold letters, digits, spaces and commas but never '|'; joining with ',' would make ['ab', 'c'] and ['a', 'bc'] look alike). Count the different keys. The inner lists are not changed (sorted() copies).
def count_distinct_teams(teams):
    keys = set()
    for team in teams:
        keys.add("|".join(sorted(team)))
    return len(keys)


assert count_distinct_teams([["Ana", "Ben"], ["Ben", "Ana"], ["Cy", "Dee"]]) == 2 and count_distinct_teams([["ab", "c"], ["a", "bc"]]) == 2 and count_distinct_teams([]) == 0 and count_distinct_teams([[], []]) == 1


# ---- 25 Rooms needed at once ----------------------------------------------------------------------------
# Approach: sort all the STARTS in one list and all the ENDS in another and walk the starts: a meeting that starts at or after the earliest unfinished end reuses that room (move the end finger on), otherwise a new room is needed. The number of rooms needed is the largest number of meetings running at the same moment. O(n log n).
def rooms_needed(meetings):
    starts = sorted(meeting[0] for meeting in meetings)
    ends = sorted(meeting[1] for meeting in meetings)
    rooms = 0
    end_index = 0
    for start in starts:
        if start >= ends[end_index]:
            end_index += 1
        else:
            rooms += 1
    return rooms


assert rooms_needed([[9, 11], [10, 12], [11, 13]]) == 2 and rooms_needed([[1, 2], [2, 3], [3, 4]]) == 1 and rooms_needed([]) == 0 and rooms_needed([[1, 5], [2, 6], [3, 7]]) == 3 and rooms_needed([[1, 10], [2, 3], [4, 5]]) == 2

# ---- 26 Closest two times on the clock ----------------------------------------------------------------------
# Approach: sort a copy and look at the gaps between neighbours as in Problem 10, but the clock WRAPS AROUND: the last alarm of the day and the first alarm of the next day are also neighbours, 1440 - last + first minutes apart (23:50 and 00:10 are only 20 minutes apart). The smallest of all those gaps is the answer. Two alarms at the same minute are 0 apart; fewer than two alarms: None.
def closest_clock_gap(minutes):
    if len(minutes) < 2:
        return None
    ordered = sorted(minutes)
    smallest = ordered[0] + 1440 - ordered[-1]
    for index in range(1, len(ordered)):
        if ordered[index] - ordered[index - 1] < smallest:
            smallest = ordered[index] - ordered[index - 1]
    return smallest


assert closest_clock_gap([1430, 10, 600]) == 20 and closest_clock_gap([100, 400]) == 300 and closest_clock_gap([5, 5]) == 0 and closest_clock_gap([0, 1439]) == 1 and closest_clock_gap([100]) is None and closest_clock_gap([]) is None


# ---- 27 Where to build the shop ---------------------------------------------------------------------------
# Approach: the total walking distance is smallest at the MEDIAN house: moving the shop one step towards the larger half of the houses shortens more walks than it lengthens. Sort a copy and take the middle house; with an even number of houses two middle positions give the same total, and the problem wants the smaller one, so use index (n - 1) // 2. Then add up |house - spot|.
def best_shop_spot(houses):
    ordered = sorted(houses)
    spot = ordered[(len(ordered) - 1) // 2]
    total = 0
    for house in ordered:
        total += abs(house - spot)
    return {"spot": spot, "totalDistance": total}


assert best_shop_spot([2, 10, 4, 7, 1]) == {"spot": 4, "totalDistance": 14} and best_shop_spot([3, 9]) == {"spot": 3, "totalDistance": 6} and best_shop_spot([7]) == {"spot": 7, "totalDistance": 0} and best_shop_spot([1, 2, 3, 10]) == {"spot": 2, "totalDistance": 10}


# ---- 28 Minimum seat moves ----------------------------------------------------------------------------------
# Approach: sort the seats and sort the students, then send the i-th student to the i-th seat (like to like): crossing paths never help, because swapping two crossing students never makes the total longer. Add up |seat - student| over the pairs.
def minimum_seat_moves(seats, students):
    ordered_seats = sorted(seats)
    ordered_students = sorted(students)
    total = 0
    for index in range(len(ordered_seats)):
        total += abs(ordered_seats[index] - ordered_students[index])
    return total


assert minimum_seat_moves([3, 1, 5], [2, 7, 4]) == 4 and minimum_seat_moves([4, 1, 5, 9], [1, 3, 2, 6]) == 7 and minimum_seat_moves([], []) == 0 and minimum_seat_moves([5], [5]) == 0


# ---- 29 Cheapest pairing of prices and counts -------------------------------------------------------------
# Approach: the baker's total is the sum of price * amount and the baker chooses the pairing. To make the sum as SMALL as possible pair the cheapest price with the BIGGEST amount (opposite orders: sort the prices ascending and the amounts descending), the exact opposite of Problem 28, where like was paired with like. The same swap argument as in Problem 28 shows no other pairing is cheaper.
def cheapest_total(prices, amounts):
    ordered_prices = sorted(prices)
    ordered_amounts = sorted(amounts, reverse=True)
    total = 0
    for index in range(len(ordered_prices)):
        total += ordered_prices[index] * ordered_amounts[index]
    return total


assert cheapest_total([4, 1, 2], [3, 5, 1]) == 15 and cheapest_total([10], [3]) == 30 and cheapest_total([], []) == 0


# ---- 30 Can all the dolls nest ---------------------------------------------------------------------------------
# Approach: a single chain must use every doll, each one strictly smaller than the next in BOTH width and height. Sort by width (then height); the chain can only be that order, so check that every doll is strictly wider AND strictly taller than the previous one. Equal widths or a height that does not grow break the chain. Zero or one doll nests trivially.
def can_all_nest(dolls):
    ordered = sorted(dolls)
    for index in range(1, len(ordered)):
        if ordered[index][0] <= ordered[index - 1][0] or ordered[index][1] <= ordered[index - 1][1]:
            return False
    return True


assert can_all_nest([[4, 6], [1, 2], [3, 5], [2, 3]]) is True and can_all_nest([[1, 5], [2, 3]]) is False and can_all_nest([[2, 2], [2, 3]]) is False and can_all_nest([[3, 3], [3, 3]]) is False and can_all_nest([[1, 1]]) is True and can_all_nest([]) is True


# ---- 31 Top k in original order --------------------------------------------------------------------------------
# Approach: choose WHICH games make the top k by sorting the POSITIONS by score (highest first, the earlier game first on a tie, which is how equal scores compete for the last place), keep the first k positions, then put those positions back in increasing order and read the scores: they come out in the order played. k at least the number of scores returns everything; k = 0 returns [].
def top_k_in_original_order(scores, k):
    best = sorted(range(len(scores)), key=lambda position: (-scores[position], position))[:k]
    return [scores[position] for position in sorted(best)]


assert top_k_in_original_order([5, 9, 6, 9, 1], 3) == [9, 6, 9] and top_k_in_original_order([7, 9, 7], 2) == [7, 9] and top_k_in_original_order([4, 8], 5) == [4, 8] and top_k_in_original_order([4, 8], 0) == [] and top_k_in_original_order([], 3) == []


# ---- 32 Largest triangle perimeter ------------------------------------------------------------------------------
# Approach: three sticks make a triangle when the two shorter ones together are STRICTLY longer than the longest. Sort descending and look at three NEIGHBOURS at a time: if the two smaller ones of a triple fail, no pair of smaller sticks can help the longer stick (they are even shorter), so move on; the first triple that works has the largest possible perimeter. 0 when no triple works.
def largest_triangle_perimeter(sticks):
    ordered = sorted(sticks, reverse=True)
    for index in range(len(ordered) - 2):
        if ordered[index + 1] + ordered[index + 2] > ordered[index]:
            return ordered[index] + ordered[index + 1] + ordered[index + 2]
    return 0


assert largest_triangle_perimeter([2, 1, 2]) == 5 and largest_triangle_perimeter([1, 2, 1, 10]) == 0 and largest_triangle_perimeter([3, 4, 5, 10]) == 12 and largest_triangle_perimeter([1, 1]) == 0 and largest_triangle_perimeter([]) == 0


# ---- 33 Maximum product of three --------------------------------------------------------------------------------
# Approach: after sorting, the largest product of three is either the three BIGGEST numbers or the two SMALLEST numbers (two negatives multiply to a positive) times the biggest. Compute both candidates and return the larger one.
def max_product_of_three(numbers):
    ordered = sorted(numbers)
    n = len(ordered)
    three_biggest = ordered[n - 1] * ordered[n - 2] * ordered[n - 3]
    two_smallest_and_biggest = ordered[0] * ordered[1] * ordered[n - 1]
    return max(three_biggest, two_smallest_and_biggest)


assert max_product_of_three([1, 2, 3, 4]) == 24 and max_product_of_three([-10, -10, 1, 3, 2]) == 300 and max_product_of_three([-1, -2, -3]) == -6 and max_product_of_three([-5, -4, 0, 1]) == 20


# ---- 34 Groups with a small spread ---------------------------------------------------------------------------
# Approach: sort the ages; walk through them and keep adding to the current lane while the new age minus the lane's youngest age is at most max_spread, otherwise start a new lane. Starting each lane as late as possible (greedy) gives the fewest lanes, each lane listed youngest first and the lanes from the youngest lane to the oldest.
def groups_with_small_spread(ages, max_spread):
    lanes = []
    for age in sorted(ages):
        if len(lanes) > 0 and age - lanes[-1][0] <= max_spread:
            lanes[-1].append(age)
        else:
            lanes.append([age])
    return lanes


assert groups_with_small_spread([8, 3, 1, 10, 4, 12], 3) == [[1, 3, 4], [8, 10], [12]] and groups_with_small_spread([2, 2, 2], 0) == [[2, 2, 2]] and groups_with_small_spread([1, 2, 3], 0) == [[1], [2], [3]] and groups_with_small_spread([], 5) == []


# ---- 35 Fairest team of k -------------------------------------------------------------------------------------
# Approach: the k players with the smallest gap always sit next to each other in the sorted list, so slide a window of k sorted skills and take the smallest value of (last in window - first in window). A squad with fewer than k players gives -1.
def fairest_gap(skills, k):
    if len(skills) < k:
        return -1
    ordered = sorted(skills)
    best = ordered[k - 1] - ordered[0]
    for start in range(1, len(ordered) - k + 1):
        if ordered[start + k - 1] - ordered[start] < best:
            best = ordered[start + k - 1] - ordered[start]
    return best


assert fairest_gap([90, 4, 87, 100, 85, 2], 3) == 5 and fairest_gap([5, 5, 5], 2) == 0 and fairest_gap([1, 9], 3) == -1 and fairest_gap([1, 9], 1) == 0 and fairest_gap([], 1) == -1


# ---- 36 Most meetings in one room ----------------------------------------------------------------------------
# Approach: SORT BY END TIME, not by start: the meeting that finishes first leaves the most room for the others, so take it, then keep taking the next meeting that starts at or after the end of the last taken one (a meeting may start the moment another ends). Sorting by start time goes wrong: [1, 10] would block [2, 3] and [4, 5].
def most_meetings(meetings):
    count = 0
    last_end = None
    for start, end in sorted(meetings, key=lambda meeting: (meeting[1], meeting[0])):
        if last_end is None or start >= last_end:
            count += 1
            last_end = end
    return count


assert most_meetings([[1, 3], [2, 4], [3, 5]]) == 2 and most_meetings([[1, 10], [2, 3], [4, 5]]) == 2 and most_meetings([]) == 0 and most_meetings([[1, 2], [1, 2], [1, 2]]) == 1


# ---- 37 Cookies for children -------------------------------------------------------------------------------
# Approach: sort the greed and the cookies. Walk through the cookies from the smallest: if the current cookie is big enough for the LEAST greedy child still waiting, that child takes it (the smallest cookie that works, nothing is wasted); otherwise the cookie is too small for everybody left and is skipped. The number of children served is the answer.
def content_children(greed, cookies):
    ordered_greed = sorted(greed)
    child = 0
    for cookie in sorted(cookies):
        if child < len(ordered_greed) and cookie >= ordered_greed[child]:
            child += 1
    return child


assert content_children([1, 2, 3], [1, 1]) == 1 and content_children([10, 9, 8, 7], [5, 6, 7, 8]) == 2 and content_children([], [1, 2]) == 0 and content_children([5], []) == 0 and content_children([1, 1], [1, 1, 1]) == 2


# ---- 38 Fewest bills to pass half ------------------------------------------------------------------------------
# Approach: pay the BIGGEST bills first: sort descending and keep adding bills until the amount paid reaches at least half of the total. Compare paid * 2 with the total instead of dividing, so that no fractions appear. With no bills nothing is owed and the answer is 0.
def fewest_bills_for_half(bills):
    total = sum(bills)
    paid = 0
    count = 0
    for bill in sorted(bills, reverse=True):
        if paid * 2 >= total:
            break
        paid += bill
        count += 1
    return count


assert fewest_bills_for_half([5, 1, 4, 2, 8]) == 2 and fewest_bills_for_half([3, 3, 3, 3]) == 2 and fewest_bills_for_half([]) == 0 and fewest_bills_for_half([7]) == 1 and fewest_bills_for_half([1, 1, 1]) == 2


# ---- 39 Load the truck ------------------------------------------------------------------------------------
# Approach: bags can be SPLIT, so greedy by value per kilogram is best: sort the offers by value / weight, highest first, take whole bags while they fit, then take the fraction of the next bag that fits (value * room / weight) and stop. A capacity of 0 takes nothing.
def best_load_value(items, capacity):
    room = capacity
    total = 0
    for value, weight in sorted(items, key=lambda item: item[0] / item[1], reverse=True):
        if room <= 0:
            break
        if weight <= room:
            total += value
            room -= weight
        else:
            total += value * room / weight
            room = 0
    return total


assert best_load_value([[60, 10], [100, 20], [120, 30]], 50) == 240 and best_load_value([[10, 5]], 3) == 6 and best_load_value([[10, 5]], 0) == 0 and best_load_value([], 9) == 0 and best_load_value([[10, 5]], 50) == 10


# ---- 40 Deal cards in runs ---------------------------------------------------------------------------------
# Approach: the smallest card left must START a run (nothing smaller is left to continue it). Tally the cards, go through the different values from the smallest and, for each value with c copies still left, start c runs: each of the next run_length values must have at least c copies left, and takes c away. Any value that cannot finish its runs, or a leftover card, means false. An empty hand can be dealt.
def can_deal_in_runs(cards, run_length):
    counts = {}
    for card in cards:
        counts[card] = counts.get(card, 0) + 1
    for value in sorted(counts):
        needed = counts[value]
        if needed == 0:
            continue
        for step in range(run_length):
            if counts.get(value + step, 0) < needed:
                return False
            counts[value + step] -= needed
    return True


assert can_deal_in_runs([1, 2, 3, 6, 2, 3, 4, 7, 8], 3) is True and can_deal_in_runs([1, 2, 3, 4, 5], 4) is False and can_deal_in_runs([], 3) is True and can_deal_in_runs([5, 5, 5], 1) is True and can_deal_in_runs([1, 2, 2, 4], 2) is False and can_deal_in_runs([1, 2, 2, 3], 2) is True and can_deal_in_runs([1, 1, 2, 2], 2) is True


# ---- 41 Reorder the log lines ---------------------------------------------------------------------------------
# Approach: split each line at its FIRST space into identifier and content; a line is a digit-log when the first character of its content is a digit. Letter-logs go first, sorted by (content, identifier); digit-logs follow in their ORIGINAL order (they are simply not sorted).
def reorder_logs(logs):
    letter_logs = []
    digit_logs = []
    for line in logs:
        identifier, content = line.split(" ", 1)
        if content[0].isdigit():
            digit_logs.append(line)
        else:
            letter_logs.append((content, identifier, line))
    letter_logs.sort(key=lambda entry: (entry[0], entry[1]))
    return [entry[2] for entry in letter_logs] + digit_logs


assert reorder_logs(["dig1 8 1 5", "let1 art can", "dig2 3 6", "let2 own kit", "let3 art zero"]) == ["let1 art can", "let3 art zero", "let2 own kit", "dig1 8 1 5", "dig2 3 6"] and reorder_logs(["b2 x y", "a9 x y"]) == ["a9 x y", "b2 x y"] and reorder_logs([]) == [] and reorder_logs(["d2 5", "d1 4"]) == ["d2 5", "d1 4"]


# ---- 42 Closest across two lists -------------------------------------------------------------------------------
# Approach: checking every pair is far too slow for 100000 prices in each list. Sort both lists and walk them with one finger each: compare the two prices under the fingers, keep the smallest difference and move the finger on the SMALLER price (moving the other one could only make the gap bigger). O(n log n). Either list empty: None.
def closest_across_lists(prices_a, prices_b):
    if len(prices_a) == 0 or len(prices_b) == 0:
        return None
    a = sorted(prices_a)
    b = sorted(prices_b)
    i = 0
    j = 0
    best = abs(a[0] - b[0])
    while i < len(a) and j < len(b):
        gap = abs(a[i] - b[j])
        if gap < best:
            best = gap
        if a[i] < b[j]:
            i += 1
        else:
            j += 1
    return best


assert closest_across_lists([1, 9, 15, 3], [20, 8, 12]) == 1 and closest_across_lists([5], [5]) == 0 and closest_across_lists([], [1]) is None and closest_across_lists([1], []) is None and closest_across_lists([10, 20], [1, 100]) == 9


# ---- 43 Rank teams by votes ------------------------------------------------------------------------------
# Approach: for each team count how many votes put it in 1st, 2nd, 3rd... place (a list of counts, one per position). Rank by that list with MORE first places first, then more second places, and so on: a sort key of the NEGATED counts compares position by position. Teams that stay tied are ordered alphabetically: the letter is the last part of the key.
def rank_teams(votes):
    if len(votes) == 0:
        return ""
    places = len(votes[0])
    tallies = {}
    for team in votes[0]:
        tallies[team] = [0] * places
    for vote in votes:
        for position, team in enumerate(vote):
            tallies[team][position] += 1
    ordered = sorted(tallies, key=lambda team: ([-count for count in tallies[team]], team))
    return "".join(ordered)


assert rank_teams(["MNO", "NMO", "NOM"]) == "NMO" and rank_teams(["PQ", "QP"]) == "PQ" and rank_teams(["ABC", "ACB", "ABC", "ACB"]) == "ABC" and rank_teams(["Z"]) == "Z" and rank_teams([]) == ""


# ---- 44 Comparator from rules ------------------------------------------------------------------------------
# Approach: return a function (a, b) that goes through the rules in order: for each rule read the field of both items; if they are equal this rule does not separate them, so go on to the next rule; otherwise the result is -1 when a < b and 1 otherwise, FLIPPED for order 'desc'. When no rule separates them the result is 0 (so with no rules a stable sort leaves the order alone). Python's sorted() wants a KEY, not a comparator:
# functools.cmp_to_key turns a comparator into a key.
from functools import cmp_to_key


def make_comparator(rules):
    def compare(a, b):
        for rule in rules:
            left = a[rule["field"]]
            right = b[rule["field"]]
            if left == right:
                continue
            result = -1 if left < right else 1
            return -result if rule["order"] == "desc" else result
        return 0

    return compare


people = [{"name": "Cy", "age": 30}, {"name": "Ann", "age": 25}, {"name": "Bo", "age": 30}]


def names_for(rules):
    return [person["name"] for person in sorted(people, key=cmp_to_key(make_comparator(rules)))]


assert names_for([{"field": "age", "order": "desc"}, {"field": "name", "order": "asc"}]) == ["Bo", "Cy", "Ann"] and names_for([{"field": "name", "order": "asc"}]) == ["Ann", "Bo", "Cy"] and names_for([]) == ["Cy", "Ann", "Bo"] and names_for([{"field": "age", "order": "asc"}, {"field": "name", "order": "desc"}]) == ["Ann", "Cy", "Bo"]
by_age_desc = make_comparator([{"field": "age", "order": "desc"}])
assert by_age_desc({"age": 30}, {"age": 25}) == -1 and by_age_desc({"age": 25}, {"age": 30}) == 1 and by_age_desc({"age": 30}, {"age": 30}) == 0


# ---- 45 Lazy sorted tracker ----------------------------------------------------------------------------------
# Approach: sorting after every new number wastes work. Keep the numbers in one list plus a flag "numbers were added since the last sort". add just appends and sets the flag; a question first checks the NULL cases (kth_smallest with k outside 1..size, median of nothing: they must not sort), then sorts only when the flag is set (and counts it in sorts_done) and reads the answer: index k - 1 or index (size - 1) // 2.
class LazySortedList:
    def __init__(self):
        self.numbers = []
        self.unsorted_since_last_sort = False
        self.sorts_done = 0

    def add(self, value):
        self.numbers.append(value)
        self.unsorted_since_last_sort = True

    def make_sorted(self):
        if self.unsorted_since_last_sort:
            self.numbers.sort()
            self.sorts_done += 1
            self.unsorted_since_last_sort = False

    def kth_smallest(self, k):
        if k < 1 or k > len(self.numbers):
            return None
        self.make_sorted()
        return self.numbers[k - 1]

    def median(self):
        if len(self.numbers) == 0:
            return None
        self.make_sorted()
        return self.numbers[(len(self.numbers) - 1) // 2]


tracker = LazySortedList()
tracker.add(5)
tracker.add(1)
tracker.add(3)
assert tracker.kth_smallest(2) == 3 and tracker.sorts_done == 1 and tracker.median() == 3 and tracker.sorts_done == 1
tracker.add(2)
assert tracker.kth_smallest(1) == 1 and tracker.sorts_done == 2 and tracker.kth_smallest(0) is None and tracker.kth_smallest(5) is None and tracker.sorts_done == 2 and tracker.median() == 2
empty_tracker = LazySortedList()
assert empty_tracker.median() is None and empty_tracker.kth_smallest(1) is None and empty_tracker.sorts_done == 0


# ---- 46 Comparator contract checker ---------------------------------------------------------------------------
# Approach: test the three rules on every sample, in the order given: first REFLEXIVE (compare(x, x) must have sign 0), then ANTISYMMETRIC (sign of compare(x, y) must be the opposite of the sign of compare(y, x)), then TRANSITIVE (never compare(x, y) <= 0 and compare(y, z) <= 0 with compare(x, z) > 0). Return the name of the first rule that fails, None when none does. sign() is written with comparisons, so a comparator that returns True or False (like a > b) is still read as 1 or 0.
def sign(value):
    return (value > 0) - (value < 0)


def find_comparator_flaw(compare, samples):
    for x in samples:
        if sign(compare(x, x)) != 0:
            return "reflexive"
    for x in samples:
        for y in samples:
            if sign(compare(x, y)) != -sign(compare(y, x)):
                return "antisymmetric"
    for x in samples:
        for y in samples:
            for z in samples:
                if compare(x, y) <= 0 and compare(y, z) <= 0 and compare(x, z) > 0:
                    return "transitive"
    return None


beats = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def rock_paper_scissors(a, b):
    return 0 if a == b else (-1 if beats[a] == b else 1)


def with_tolerance(a, b):
    return 0 if abs(a - b) <= 5 else a - b  # "close enough counts as equal"


assert find_comparator_flaw(lambda a, b: a - b, [3, 1, 2]) is None and find_comparator_flaw(lambda a, b: -1 if a < b else 1, [2, 5]) == "reflexive" and find_comparator_flaw(lambda a, b: a > b, [1, 2]) == "antisymmetric" and find_comparator_flaw(rock_paper_scissors, ["rock", "paper", "scissors"]) == "transitive"
assert find_comparator_flaw(lambda a, b: a - b, []) is None and find_comparator_flaw(with_tolerance, [1, 5, 9]) == "transitive" and find_comparator_flaw(lambda a, b: len(a) - len(b), ["aa", "b", "cc"]) is None


# ---- 47 Pick the sort for the job ---------------------------------------------------------------------------
# Approach: apply the rules in order. 'largest' needs only a scan; 'kth' uses quickselect above 1000 values and the built-in sort below; a full 'sorted' copy of 20 values or fewer uses insertion sort. Larger lists need the facts: ONE pass finds the smallest, the largest and whether every value is a whole number (a float such as 2.5 is not, 3.0 is): all whole and range = largest - smallest + 1 at most twice the number of values -> counting sort, else the built-in sort. Nothing is sorted here.
def pick_sorting_tool(values, task):
    if task == "largest":
        return "scan"
    if task == "kth":
        return "quickselect" if len(values) > 1000 else "built-in sort"
    if len(values) <= 20:
        return "insertion sort"
    smallest = values[0]
    biggest = values[0]
    all_whole = True
    for value in values:
        if isinstance(value, float) and not value.is_integer():
            all_whole = False
        if value < smallest:
            smallest = value
        if value > biggest:
            biggest = value
    if all_whole and biggest - smallest + 1 <= 2 * len(values):
        return "counting sort"
    return "built-in sort"


ages = [index % 100 for index in range(500)]
prices = [index + 0.5 if index % 3 == 0 else index for index in range(500)]
wide = [index * 1000 for index in range(100)]
assert pick_sorting_tool([5, 3, 9], "sorted") == "insertion sort" and pick_sorting_tool(ages, "sorted") == "counting sort" and pick_sorting_tool(prices, "sorted") == "built-in sort" and pick_sorting_tool([], "largest") == "scan" and pick_sorting_tool(list(range(2000)), "kth") == "quickselect" and pick_sorting_tool(ages, "kth") == "built-in sort" and pick_sorting_tool(wide, "sorted") == "built-in sort" and pick_sorting_tool([], "sorted") == "insertion sort"


# ---- 48 Keep the newest record per id -----------------------------------------------------------------------
# Approach: sort a copy by (id, time) with a STABLE sort, so two records of the same id and the same time keep their input order. Records of one id are then in a block, oldest first, and the newest one is the LAST of the block (the later one in the input when two tie): keep every record whose next record has a different id (or that is the last record). The ids come out ascending.
def newest_per_id(records):
    ordered = sorted(records, key=lambda record: (record[0], record[1]))
    newest = []
    for index in range(len(ordered)):
        if index == len(ordered) - 1 or ordered[index + 1][0] != ordered[index][0]:
            newest.append(ordered[index])
    return newest


assert newest_per_id([[2, 5, "b1"], [1, 3, "a1"], [2, 9, "b2"], [1, 3, "a2"]]) == [[1, 3, "a2"], [2, 9, "b2"]] and newest_per_id([[4, 1, "x"]]) == [[4, 1, "x"]] and newest_per_id([]) == [] and newest_per_id([[1, 9, "new"], [1, 2, "old"]]) == [[1, 9, "new"]]


# ---- 49 Flag the outliers --------------------------------------------------------------------------------------
# Approach: follow the rule step by step. Fewer than 4 values: []. Sort a copy; the lower half is the first n // 2 values and the upper half the last n // 2 (with an odd n the middle value is in neither). q1 and q3 are the medians of the halves (the median of an even-sized list is the mean of its two middle values), spread = q3 - q1, and the fences are q1 - 1.5 * spread and q3 + 1.5 * spread. Keep the values outside the fences in the ORDER THEY APPEAR in the input, not sorted.
def median_of_sorted(ordered):
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def find_outliers(sales):
    if len(sales) < 4:
        return []
    ordered = sorted(sales)
    half = len(ordered) // 2
    q1 = median_of_sorted(ordered[:half])
    q3 = median_of_sorted(ordered[len(ordered) - half:])
    spread = q3 - q1
    low_fence = q1 - 1.5 * spread
    high_fence = q3 + 1.5 * spread
    return [value for value in sales if value < low_fence or value > high_fence]


assert find_outliers([10, 12, 11, 13, 12, 95, 11, 10, 13]) == [95] and find_outliers([3, 3, 3, 3, 40, -30]) == [40, -30] and find_outliers([1, 2, 3]) == [] and find_outliers([]) == [] and find_outliers([5, 6, 7, 8]) == []


# ---- 50 Unique seat numbers ------------------------------------------------------------------------------
# Approach: tickets may only be raised, so after sorting each ticket must be at least its own number AND at least one more than the ticket before it (the smallest number not yet used). Walk the sorted copy: the final number is max(ticket, previous final + 1) and the raise is final - ticket; add the raises up. Sorting first means no later ticket needs to go below an earlier one.
def minimum_raises(tickets):
    previous = None
    total = 0
    for ticket in sorted(tickets):
        final = ticket if previous is None or ticket > previous else previous + 1
        total += final - ticket
        previous = final
    return total


assert minimum_raises([3, 2, 1, 2, 1, 7]) == 6 and minimum_raises([5, 5, 5]) == 3 and minimum_raises([]) == 0 and minimum_raises([1, 2, 3]) == 0 and minimum_raises([0, 0]) == 1

print("OK")
