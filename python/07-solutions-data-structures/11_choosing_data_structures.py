"""
PYTHON SOLUTIONS: Choosing Data Structures (all 50 practice problems)

JavaScript course, Phase 5, topic 11. The problems are in 05-data-structures/11-choosing-data-structures/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (structureForNeed -> structure_for_need). undefined -> None,
null -> None, objects -> dicts (keys such as "orderId" or "lookupByKey" are data, so they stay exactly as written),
Map -> dict (a Python dict remembers insertion order like a JS Map), Set -> set, or a dict used as an ordered set
where the problem needs the first-added item. The `stats` objects of the problems are dicts: {"comparisons": 0}.

Every class below starts with the three-line justification the problems ask for: Choice, Why, Gave up.
"""


# ---- The kit: lower_bound with a comparison counter ---------------------------------------------------
def lower_bound(sorted_values, target, stats):
    low = 0
    high = len(sorted_values)
    while low < high:
        middle = (low + high) // 2
        stats["comparisons"] += 1
        if sorted_values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low


def is_whole_number(value):
    """True for 3 and 3.0, False for 3.5, True/False, text, None (the JavaScript Number.isInteger idea)."""
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and value.is_integer()


# ---- 01 Name the right structure -------------------------------------------------------------------------
# Approach: a lookup by key, so a dict is the natural table. dict.get answers 'unknown' for a miss, and (unlike a
# JavaScript plain object) a dict holds no inherited names such as 'toString'.
NEED_TO_STRUCTURE = {
    "lookup-by-key": "hash table",
    "newest-first": "stack",
    "oldest-first": "queue",
    "smallest-first": "heap",
    "by-position": "array",
    "sorted-range": "sorted array",
    "relationships": "graph",
}


def structure_for_need(need):
    return NEED_TO_STRUCTURE.get(need, "unknown")


assert structure_for_need("oldest-first") == "queue" and structure_for_need("teleport") == "unknown"
assert structure_for_need("") == "unknown" and structure_for_need("toString") == "unknown"
assert [structure_for_need(n) for n in NEED_TO_STRUCTURE] == list(NEED_TO_STRUCTURE.values())


# ---- 02 Read the cost table ------------------------------------------------------------------------
# Approach: two lookups, and either can miss, so each gets its own guard. dict.get returns None for a missing name
# (even 'constructor'), and then the function answers 'unsupported' instead of crashing.
def cost_of(table, structure_name, operation_name):
    operations = table.get(structure_name)
    if operations is None:
        return "unsupported"
    return operations.get(operation_name, "unsupported")


cost_table = {"dynamic array": {"add at the front": "O(n)"}, "queue": {"remove the first item": "O(1)"}}
assert cost_of(cost_table, "dynamic array", "add at the front") == "O(n)"
assert cost_of(cost_table, "queue", "add at the front") == "unsupported" and cost_of(cost_table, "heap", "peek") == "unsupported"
assert cost_of(cost_table, "constructor", "x") == "unsupported" and cost_of(cost_table, "queue", "constructor") == "unsupported"


# ---- 03 Count scan comparisons ------------------------------------------------------------------------
# Approach: count the comparison BEFORE testing the item; stop at the first match. If nothing matches, every item was
# examined, so the counter equals the length.
def count_scan_comparisons(items, target):
    comparisons = 0
    for item in items:
        comparisons += 1
        if item == target:
            break
    return comparisons


assert count_scan_comparisons([4, 8, 6, 9], 6) == 3 and count_scan_comparisons([4, 8, 6, 9], 5) == 4 and count_scan_comparisons([], 1) == 0


# ---- 04 Array scan versus map lookup ----------------------------------------------------------------------
# Approach: the array side repeats the scan of Problem 03 for every query and adds all comparisons into one total. The
# set side is one lookup per query. The array's cost grows with len(ids) for each query; the set's does not.
def compare_lookup_costs(ids, queries):
    in_stock = set(ids)
    array_comparisons = 0
    map_lookups = 0
    found = 0
    for query in queries:
        array_comparisons += count_scan_comparisons(ids, query)
        map_lookups += 1
        if query in in_stock:
            found += 1
    return {"arrayComparisons": array_comparisons, "mapLookups": map_lookups, "found": found}


assert compare_lookup_costs(["a", "b", "c", "d"], ["d", "a", "z"]) == {"arrayComparisons": 9, "mapLookups": 3, "found": 2}
assert compare_lookup_costs([], ["x"]) == {"arrayComparisons": 0, "mapLookups": 1, "found": 0}


# ---- 05 Score a workload ------------------------------------------------------------------------------
# Approach: a running total (an accumulator) that grows by the cost of every logged call. The same operation twice pays
# twice, which is why frequent operations dominate.
def workload_total(step_costs, operation_log):
    total = 0
    for operation_name in operation_log:
        total += step_costs[operation_name]
    return total


assert workload_total({"add": 1, "find": 500}, ["add", "find", "add"]) == 502 and workload_total({"add": 1, "find": 500}, []) == 0


# ---- 06 Pick the cheaper structure ---------------------------------------------------------------------
# Approach: one total per candidate (reusing total_steps_for, the helper from the starter), keeping the smallest. Start from
# infinity so the first real total always wins, and use `<` (not `<=`) so the FIRST candidate wins a tie.
def total_steps_for(step_costs, operation_log):
    total = 0
    for operation_name in operation_log:
        total += step_costs[operation_name]
    return total


def cheaper_structure(candidates, operation_log):
    best_name = None
    best_total = float("inf")
    for name, step_costs in candidates.items():
        total = total_steps_for(step_costs, operation_log)
        if total < best_total:
            best_name = name
            best_total = total
    return best_name


candidates = {"unsorted array": {"add": 1, "find": 500}, "hash table": {"add": 3, "find": 3}}
assert cheaper_structure(candidates, ["add", "add", "add", "find"]) == "hash table"
assert cheaper_structure(candidates, ["add", "add", "add"]) == "unsorted array" and cheaper_structure({"a": {"x": 1}, "b": {"x": 1}}, ["x"]) == "a"


# ---- 07 Object or Map for keys -----------------------------------------------------------------------------
# Approach: run the same insertions into both and read them back. A JavaScript plain object turns every key into a STRING
# (2 and '2' share a slot) and lists integer-like keys first in ascending order; a Map keeps keys as given and lists
# them in insertion order. Here a dict of text keys plays the object (we sort its keys the JavaScript way), and a dict
# with the original keys plays the Map. (Python also treats 2 and 2.0 as one key, as JavaScript does.)
def is_array_index(text):
    return text.isascii() and text.isdigit() and (text == "0" or text[0] != "0") and int(text) < 2 ** 32 - 1


def key_as_text(key):
    if isinstance(key, float) and key.is_integer():
        key = int(key)
    return str(key)


def object_versus_map(keys):
    as_object = {}
    as_map = {}
    for key in keys:
        as_object[key_as_text(key)] = True
        as_map[key] = True
    texts = list(as_object)
    integer_keys = sorted((text for text in texts if is_array_index(text)), key=int)
    other_keys = [text for text in texts if not is_array_index(text)]
    return {"objectOrder": integer_keys + other_keys, "mapOrder": list(as_map), "objectCount": len(as_object), "mapCount": len(as_map)}


assert object_versus_map(["b", 10, "a", 2, "2"]) == {
    "objectOrder": ["2", "10", "b", "a"], "mapOrder": ["b", 10, "a", 2, "2"], "objectCount": 4, "mapCount": 5,
}
assert object_versus_map([]) == {"objectOrder": [], "mapOrder": [], "objectCount": 0, "mapCount": 0}
assert object_versus_map(["01", "1", 0])["objectOrder"] == ["0", "1", "01"]


# ---- 08 Look up both ways ----------------------------------------------------------------------------
# Choice: two dicts, sku -> name and name -> sku.
# Why: a dict is searched only by its KEYS, and the till asks by SKU while the stock room asks by name.
# Gave up: some memory (every product is stored twice) and the extra work of keeping both in step.
# Approach: add refuses when EITHER key is taken (otherwise one dict would hold a product the other does not); remove
# deletes from both, reading the name first because the entry disappears from the first dict.
class ProductIndex:
    def __init__(self):
        self.name_by_sku = {}
        self.sku_by_name = {}

    def add(self, sku, name):
        if sku in self.name_by_sku or name in self.sku_by_name:
            return False
        self.name_by_sku[sku] = name
        self.sku_by_name[name] = sku
        return True

    def name_of(self, sku):
        return self.name_by_sku.get(sku)

    def sku_of(self, name):
        return self.sku_by_name.get(name)

    def remove(self, sku):
        if sku not in self.name_by_sku:
            return False
        name = self.name_by_sku.pop(sku)
        del self.sku_by_name[name]
        return True

    def count(self):
        return len(self.name_by_sku)


index = ProductIndex()
assert index.add("A1", "bolt") is True and index.add("B2", "nut") is True
assert index.sku_of("nut") == "B2" and index.name_of("A1") == "bolt" and index.add("C3", "bolt") is False and index.add("A1", "other") is False
assert index.count() == 2 and index.remove("A1") is True and index.sku_of("bolt") is None and index.remove("A1") is False
assert index.count() == len(index.sku_by_name) == 1


# ---- 09 Browser tabs by position -------------------------------------------------------------------------
# Choice: a list of titles.
# Why: every operation names a tab by its NUMBER, and titles[index] is one step.
# Gave up: closing slides later tabs left (O(n)), which is fine because there are only a handful of tabs.
# Approach: one shared bounds check (whole number from 0 to count - 1: it rejects negatives, fractions and indexes past
# the end, which a Python list would otherwise accept as counting from the end).
class TabStrip:
    def __init__(self):
        self.titles = []

    def open(self, title):
        self.titles.append(title)
        return len(self.titles) - 1

    def is_valid_index(self, index):
        return is_whole_number(index) and 0 <= index < len(self.titles)

    def title_at(self, index):
        return self.titles[int(index)] if self.is_valid_index(index) else None

    def close(self, index):
        return self.titles.pop(int(index)) if self.is_valid_index(index) else None

    def count(self):
        return len(self.titles)


tabs = TabStrip()
assert [tabs.open("news"), tabs.open("mail"), tabs.open("maps")] == [0, 1, 2]
assert tabs.close(1) == "mail" and tabs.title_at(1) == "maps" and tabs.title_at(5) is None and tabs.count() == 2
assert tabs.title_at(-1) is None and tabs.title_at(0.5) is None and tabs.close(2) is None and tabs.close(-1) is None


# ---- 10 Unique visitors: count the checks -----------------------------------------------------------------
# Approach: run both ways side by side. The set side is one decision per id. The array side compares the id with every
# earlier unique id until it finds a match, so its cost grows as the list of unique ids grows.
def count_unique_visitors(visitor_ids):
    seen_list = []
    seen_set = set()
    array_checks = 0
    set_checks = 0
    for visitor_id in visitor_ids:
        array_checks += count_scan_comparisons(seen_list, visitor_id)
        if visitor_id not in seen_list:
            seen_list.append(visitor_id)
        set_checks += 1
        if visitor_id not in seen_set:
            seen_set.add(visitor_id)
    return {"unique": len(seen_set), "arrayChecks": array_checks, "setChecks": set_checks}


assert count_unique_visitors(["a", "b", "a", "c", "b"]) == {"unique": 3, "arrayChecks": 6, "setChecks": 5}
assert count_unique_visitors([]) == {"unique": 0, "arrayChecks": 0, "setChecks": 0}


# ---- 11 Read-heavy or write-heavy ----------------------------------------------------------------------
# Approach: reads are 'get', 'has', 'find', 'list'; everything else is a write. Compare with whole numbers
# (reads * 10 against total * 7) so exactly 70% counts without a rounding surprise. Answer the empty log first: with
# a total of 0 both comparisons would be true. Both heavy labels cannot hold together (70% + 70% is over 100%).
READ_NAMES = {"get", "has", "find", "list"}


def classify_workload(operation_log):
    total = len(operation_log)
    if total == 0:
        return "balanced"
    reads = sum(1 for name in operation_log if name in READ_NAMES)
    writes = total - reads
    if reads * 10 >= total * 7:
        return "read-heavy"
    if writes * 10 >= total * 7:
        return "write-heavy"
    return "balanced"


assert classify_workload(["get", "get", "get", "find", "add"]) == "read-heavy"
assert classify_workload(["add", "remove", "add", "get"]) == "write-heavy" and classify_workload(["get", "add"]) == "balanced"
assert classify_workload([]) == "balanced" and classify_workload(["get"] * 7 + ["add"] * 3) == "read-heavy"


# ---- 12 Leaderboard rank by counting ------------------------------------------------------------------
# Approach: the rank is 1 plus the number of scores STRICTLY higher, so one pass with a counter is enough and nothing is
# sorted. Ties are not counted, so equal scores share a rank. Every rank question scans all n scores.
def rank_of(scores, player_score):
    higher = 0
    for score in scores:
        if score > player_score:
            higher += 1
    return higher + 1


assert rank_of([50, 80, 80, 20], 80) == 1 and rank_of([50, 80, 80, 20], 50) == 3 and rank_of([], 10) == 1 and rank_of([5], 7) == 1


# ---- 13 Matrix or list by cell count -------------------------------------------------------------------
# Approach: the matrix always costs V * V cells. The list costs one entry per vertex plus one per stored edge direction
# (1 per directed edge, 2 per undirected one). Fewer cells wins; a tie goes to the list.
def cheaper_graph_storage(vertex_count, edge_count, is_directed):
    matrix_cells = vertex_count * vertex_count
    list_cells = vertex_count + (edge_count if is_directed else 2 * edge_count)
    return "matrix" if matrix_cells < list_cells else "list"


assert cheaper_graph_storage(5, 4, False) == "list" and cheaper_graph_storage(3, 9, True) == "matrix"
assert cheaper_graph_storage(4, 6, True) == "list" and cheaper_graph_storage(3, 7, True) == "matrix"
assert cheaper_graph_storage(3, 6, True) == "list"  # a tie (9 cells each) goes to the list


# ---- 14 Stop early in sorted data -------------------------------------------------------------------------
# Approach: sortedness is information. Count each number you look at; stop at the target (found) or at the first number
# LARGER than the target (it cannot be further along). Only a target larger than everything forces a look at all items.
def scan_sorted_for_value(sorted_numbers, target):
    looked = 0
    for number in sorted_numbers:
        looked += 1
        if number == target:
            return {"found": True, "looked": looked}
        if number > target:
            break
    return {"found": False, "looked": looked}


assert scan_sorted_for_value([2, 4, 6, 8], 5) == {"found": False, "looked": 3}
assert scan_sorted_for_value([2, 4, 6, 8], 8) == {"found": True, "looked": 4} and scan_sorted_for_value([], 3) == {"found": False, "looked": 0}
assert scan_sorted_for_value([2, 4, 6, 8], 9) == {"found": False, "looked": 4} and scan_sorted_for_value([2, 4, 6, 8], 1) == {"found": False, "looked": 1}


# ---- 15 Bag that counts duplicates -------------------------------------------------------------------------
# Choice: a dict from item to the NUMBER of copies.
# Why: the only fact worth remembering about an item is how many copies there are; a missing item has zero copies.
# Gave up: a running total (size() adds up the counts when asked), because a second copy of the truth can drift.
# Approach: when the last copy goes the item is deleted, so distinct() is just the dict's length and no zero counts pile up.
class Bag:
    def __init__(self):
        self.counts = {}

    def add(self, item):
        self.counts[item] = self.counts.get(item, 0) + 1

    def remove(self, item):
        if item not in self.counts:
            return False
        if self.counts[item] == 1:
            del self.counts[item]
        else:
            self.counts[item] -= 1
        return True

    def count(self, item):
        return self.counts.get(item, 0)

    def size(self):
        return sum(self.counts.values())

    def distinct(self):
        return len(self.counts)


bag = Bag()
for fruit in ("apple", "apple", "pear"):
    bag.add(fruit)
assert (bag.count("apple"), bag.size(), bag.distinct()) == (2, 3, 2)
assert bag.remove("pear") is True and bag.distinct() == 1 and bag.remove("kiwi") is False and bag.count("pear") == 0 and "pear" not in bag.counts


# ---- 16 Drop the repeats and report where -------------------------------------------------------------------
# Approach: a set remembers what has been seen; two lists record the first occurrences (in order) and the indexes of the
# dropped ones. Falsy items such as 0 and '' are ordinary items, so test membership, never truthiness.
def drop_repeats(items):
    seen = set()
    kept = []
    dropped_indexes = []
    for index, item in enumerate(items):
        if item in seen:
            dropped_indexes.append(index)
        else:
            seen.add(item)
            kept.append(item)
    return {"kept": kept, "droppedIndexes": dropped_indexes}


assert drop_repeats([3, 1, 3, 2, 1]) == {"kept": [3, 1, 2], "droppedIndexes": [2, 4]} and drop_repeats([]) == {"kept": [], "droppedIndexes": []}
assert drop_repeats([0, "", 0, ""]) == {"kept": [0, ""], "droppedIndexes": [2, 3]}


# ---- 17 Where does a late event go ---------------------------------------------------------------------
# Approach: scan from the END. Step left past every event that is later than the new one; stop at the first event whose time
# is less than or equal to it (so an equal time goes AFTER the existing ones). Each event compared counts as looked.
# A typical event looks at one or two entries; scanning from the front would look at almost all of them.
def insertion_spot(times, new_time):
    index = len(times)
    looked = 0
    while index > 0:
        looked += 1
        if times[index - 1] <= new_time:
            break
        index -= 1
    return {"index": index, "looked": looked}


assert insertion_spot([1, 3, 5, 8], 9) == {"index": 4, "looked": 1} and insertion_spot([1, 3, 5, 8], 6) == {"index": 3, "looked": 2}
assert insertion_spot([1, 3, 5, 8], 0) == {"index": 0, "looked": 4} and insertion_spot([], 5) == {"index": 0, "looked": 0}
assert insertion_spot([1, 3, 5, 8], 5) == {"index": 3, "looked": 2}


# ---- 18 Fix the drifting counter ------------------------------------------------------------------------
# Approach: the set already knows how many tags it holds, so delete the second counter and ask the set. A value that can
# be derived from a structure you already have should be derived, never stored twice (it can only drift).
class TagSet:
    def __init__(self):
        self.tags = set()

    def add(self, tag):
        self.tags.add(tag)

    def remove(self, tag):
        self.tags.discard(tag)  # discard, unlike remove, is fine when the tag is not there

    def count(self):
        return len(self.tags)


tag_set = TagSet()
tag_set.add("a")
tag_set.add("a")
assert tag_set.count() == 1
fresh_tags = TagSet()
fresh_tags.remove("zzz")
assert fresh_tags.count() == 0
tag_set.remove("a")
assert tag_set.count() == 0


# ---- 19 Seats on a sparse grid -----------------------------------------------------------------------------
# Choice: a dict that holds ONLY the reserved seats, keyed by one string like '3,7'.
# Why: a million-seat hall with a handful of reservations would waste a million cells in a 2D list.
# Gave up: fast iteration in seat order, and a little time building the key strings.
# Approach: the key needs a separator: without it (1, 11) and (11, 1) would both become '111'. Valid positions are whole
# numbers inside the hall.
class SeatChart:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.reserved = {}

    def is_valid(self, row, col):
        return is_whole_number(row) and is_whole_number(col) and 0 <= row < self.rows and 0 <= col < self.cols

    def key_for(self, row, col):
        return str(int(row)) + "," + str(int(col))

    def reserve(self, row, col, name):
        if not self.is_valid(row, col) or self.key_for(row, col) in self.reserved:
            return False
        self.reserved[self.key_for(row, col)] = name
        return True

    def name_at(self, row, col):
        return self.reserved.get(self.key_for(row, col)) if self.is_valid(row, col) else None

    def release(self, row, col):
        if not self.is_valid(row, col) or self.key_for(row, col) not in self.reserved:
            return False
        del self.reserved[self.key_for(row, col)]
        return True

    def reserved_count(self):
        return len(self.reserved)


chart = SeatChart(1000, 1000)
assert [chart.reserve(3, 7, "ann"), chart.reserve(3, 7, "bob"), chart.reserve(1000, 0, "x")] == [True, False, False]
assert chart.name_at(3, 7) == "ann" and chart.release(3, 7) is True and chart.reserved_count() == 0 and chart.release(3, 7) is False
assert chart.reserve(1, 11, "p") is True and chart.reserve(11, 1, "q") is True and chart.reserved_count() == 2 and chart.name_at(11, 1) == "q"
assert chart.reserve(-1, 0, "n") is False and chart.reserve(1.5, 0, "f") is False and chart.name_at(-1, 0) is None


# ---- 20 Same commands, three containers ------------------------------------------------------------------
# Approach: 'add N' puts N in all three lists; 'remove' takes one number out of each: the STACK gives the newest (pop from
# the end), the QUEUE the oldest (pop from the front), the smallest-first container the smallest.
def replay_three_ways(commands):
    stack, queue, smallest_first = [], [], []
    removed = {"stack": [], "queue": [], "minFirst": []}
    for command in commands:
        if command == "remove":
            removed["stack"].append(stack.pop())
            removed["queue"].append(queue.pop(0))
            smallest = min(smallest_first)
            smallest_first.remove(smallest)
            removed["minFirst"].append(smallest)
        else:
            number = int(command.split(" ")[1])
            stack.append(number)
            queue.append(number)
            smallest_first.append(number)
    return removed


assert replay_three_ways(["add 5", "remove", "add 4", "add 6", "remove"]) == {"stack": [5, 6], "queue": [5, 4], "minFirst": [5, 4]}
assert replay_three_ways(["add 3", "add 1", "add 2", "remove", "remove", "remove"]) == {"stack": [2, 1, 3], "queue": [3, 1, 2], "minFirst": [1, 2, 3]}


# ---- 21 Needs profile to structure ----------------------------------------------------------------------
# Approach: apply the four rules in order. (1) lookupByKey + oldestFirst: the LRU pattern. (2) lookupByKey + byPosition.
# (3) otherwise list every needed structure in the fixed order. (4) an empty list means the simple default, an array.
def suggest_structures(needs):
    def needed(field):
        return needs.get(field) is True

    if needed("lookupByKey") and needed("oldestFirst"):
        return ["hash table + usage order"]
    if needed("lookupByKey") and needed("byPosition"):
        return ["hash table + array"]
    order = [
        ("lookupByKey", "hash table"), ("sortedOrder", "sorted array"), ("smallestFirst", "heap"),
        ("newestFirst", "stack"), ("oldestFirst", "queue"), ("byPosition", "array"),
    ]
    suggestions = [name for field, name in order if needed(field)]
    return suggestions if suggestions else ["array"]


assert suggest_structures({"lookupByKey": True, "oldestFirst": True}) == ["hash table + usage order"]
assert suggest_structures({"smallestFirst": True, "lookupByKey": True}) == ["hash table", "heap"] and suggest_structures({}) == ["array"]
assert suggest_structures({"lookupByKey": True, "byPosition": True}) == ["hash table + array"]
assert suggest_structures({"lookupByKey": True, "oldestFirst": True, "byPosition": True}) == ["hash table + usage order"]
assert suggest_structures({"newestFirst": True, "sortedOrder": True, "byPosition": False}) == ["sorted array", "stack"]


# ---- 22 Collect the prefix block --------------------------------------------------------------------------
# Approach: in a SORTED array the words with a prefix form one unbroken block. Scan from the front: skip words that come
# before the block, collect words that start with the prefix, and stop when you have `limit` matches (BEFORE looking at
# another word) or when you reach a word that comes AFTER the block. Count every word you look at.
def autocomplete_scan(sorted_words, prefix, limit):
    matches = []
    looked = 0
    for word in sorted_words:
        if len(matches) == limit:
            break
        looked += 1
        if word.startswith(prefix):
            matches.append(word)
        elif word > prefix:  # past the block
            break
    return {"matches": matches, "looked": looked}


autocomplete_words = ["apple", "apply", "banana", "band", "bandana", "cat"]
assert autocomplete_scan(autocomplete_words, "ban", 5) == {"matches": ["banana", "band", "bandana"], "looked": 6}
assert autocomplete_scan(autocomplete_words, "ban", 2) == {"matches": ["banana", "band"], "looked": 4}
assert autocomplete_scan(autocomplete_words, "x", 5) == {"matches": [], "looked": 6} and autocomplete_scan(autocomplete_words, "ban", 0) == {"matches": [], "looked": 0}


# ---- 23 Recently played songs with move to end ---------------------------------------------------------------
# Choice: a plain list, oldest first.
# Why: capacity is tiny (about 20), so scanning to find a song costs almost nothing, and a list keeps the order for free.
# Gave up: constant-time moves (a dict-based LRU would do those for big capacities).
# Approach: play removes the song if it is already there, appends it as the newest, and drops the oldest if too long.
class RecentSongs:
    def __init__(self, capacity):
        self.capacity = capacity
        self.songs = []

    def play(self, song):
        if song in self.songs:
            self.songs.remove(song)
        self.songs.append(song)
        if len(self.songs) > self.capacity:
            self.songs.pop(0)

    def list(self):
        return self.songs[:]  # a copy, oldest first


recent = RecentSongs(3)
for song in ("a", "b", "c", "a"):
    recent.play(song)
assert recent.list() == ["b", "c", "a"]
recent.play("d")
assert recent.list() == ["c", "a", "d"]
copy_of_list = recent.list()
copy_of_list.append("zzz")
assert recent.list() == ["c", "a", "d"]


# ---- 24 Tabs without duplicates -----------------------------------------------------------------------------
# Choice: a list of URLs (order and position) PLUS a set of the same URLs (fast "is it open?").
# Why: two questions, two structures: by position and by membership.
# Gave up: one extra structure that must always hold exactly the URLs in the list.
# Approach: open refuses a URL already in the set; close removes from BOTH.
class UniqueTabs:
    def __init__(self):
        self.url_list = []
        self.url_set = set()

    def open(self, url):
        if url in self.url_set:
            return False
        self.url_list.append(url)
        self.url_set.add(url)
        return True

    def close(self, index):
        if not is_whole_number(index) or not 0 <= index < len(self.url_list):
            return None
        url = self.url_list.pop(int(index))
        self.url_set.remove(url)
        return url

    def is_open(self, url):
        return url in self.url_set

    def urls(self):
        return self.url_list[:]

    def count(self):
        return len(self.url_list)


unique_tabs = UniqueTabs()
unique_tabs.open("a")
unique_tabs.open("b")
assert unique_tabs.open("a") is False and unique_tabs.close(0) == "a" and unique_tabs.is_open("a") is False and unique_tabs.open("a") is True
assert unique_tabs.urls() == ["b", "a"] and unique_tabs.count() == 2 and unique_tabs.close(5) is None and unique_tabs.close(-1) is None
assert unique_tabs.url_set == set(unique_tabs.url_list)


# ---- 25 Per-user cooldown gate ---------------------------------------------------------------------------
# Choice: a dict from user to the time of their last ALLOWED action.
# Why: each user needs one number, and each call asks about one user (a lookup by key).
# Gave up: a history of actions (a refused attempt is not recorded and does not restart the cooldown).
# Approach: allowed if the user never acted, or at least `cooldown` time units have passed since the last allowed action.
class CooldownGate:
    def __init__(self, cooldown):
        self.cooldown = cooldown
        self.last_allowed = {}

    def try_action(self, user, time):
        if user not in self.last_allowed or time - self.last_allowed[user] >= self.cooldown:
            self.last_allowed[user] = time
            return True
        return False


gate = CooldownGate(10)
assert [gate.try_action("a", 0), gate.try_action("a", 5), gate.try_action("a", 10)] == [True, False, True]
assert gate.try_action("b", 5) is True and [gate.try_action("a", 19), gate.try_action("a", 20)] == [False, True]


# ---- 26 Insert into a leaderboard -------------------------------------------------------------------------
# Choice: a list of {name, score} kept in DESCENDING score order.
# Why: "who is in the top k?" is asked all day, so pay a little on each insert and make top(k) a slice.
# Gave up: a cheap add (it slides entries) and score updates (Problem 46 fixes that).
# Approach: add walks left from the end while the entry before is STRICTLY lower, so an equal score stays behind the earlier
# player. rank_of is the 1-based position, or -1 for an unknown name.
class Leaderboard:
    def __init__(self):
        self.entries = []

    def add(self, name, score):
        position = len(self.entries)
        while position > 0 and self.entries[position - 1]["score"] < score:
            position -= 1
        self.entries.insert(position, {"name": name, "score": score})

    def top(self, k):
        return [entry["name"] for entry in self.entries[:k]]

    def rank_of(self, name):
        for position, entry in enumerate(self.entries):
            if entry["name"] == name:
                return position + 1
        return -1


board = Leaderboard()
board.add("ann", 50)
board.add("bob", 80)
board.add("cy", 50)
assert board.top(2) == ["bob", "ann"] and board.rank_of("cy") == 3 and board.rank_of("zed") == -1
assert board.top(10) == ["bob", "ann", "cy"] and board.top(0) == []


# ---- 27 Priority scheduler by scanning -----------------------------------------------------------------
# Choice: an UNSORTED list; add just appends.
# Why: adding is the frequent operation and costs one step.
# Gave up: takeNext must scan every waiting task (O(n)).
# Approach: scan all tasks keeping the best; replace it only when another is STRICTLY larger, so the task added first wins ties.
# Remove the winner with pop(index), which keeps the arrival order of the rest. work counts 1 per add and 1 per task examined.
class ScanScheduler:
    def __init__(self):
        self.tasks = []
        self.work = 0

    def add(self, name, priority):
        self.tasks.append({"name": name, "priority": priority})
        self.work += 1

    def take_next(self):
        if not self.tasks:
            return None
        best = 0
        for index in range(len(self.tasks)):
            self.work += 1
            if self.tasks[index]["priority"] > self.tasks[best]["priority"]:
                best = index
        return self.tasks.pop(best)["name"]


scan_scheduler = ScanScheduler()
scan_scheduler.add("a", 1)
scan_scheduler.add("b", 3)
scan_scheduler.add("c", 3)
assert scan_scheduler.take_next() == "b" and scan_scheduler.work == 6
assert scan_scheduler.take_next() == "c" and scan_scheduler.work == 8
assert scan_scheduler.take_next() == "a" and scan_scheduler.take_next() is None and scan_scheduler.work == 9


# ---- 28 Fix the quadratic join -----------------------------------------------------------------------
# Approach: the slow version scanned every customer for every order (10,000 x 10,000 = 100 million steps). INDEX the customers
# once in a dict (id -> name), then look each order up: customers + orders steps in total. A missing customer is 'unknown'.
def attach_names(orders, customers, stats):
    name_by_id = {}
    for customer in customers:
        stats["steps"] += 1
        name_by_id[customer["id"]] = customer["name"]
    joined = []
    for order in orders:
        stats["steps"] += 1
        customer_id = order["customerId"]
        joined.append({"orderId": order["id"], "name": name_by_id[customer_id] if customer_id in name_by_id else "unknown"})
    return joined


join_stats = {"steps": 0}
assert attach_names([{"id": 1, "customerId": 7}, {"id": 2, "customerId": 9}], [{"id": 7, "name": "Ann"}], join_stats) == [
    {"orderId": 1, "name": "Ann"}, {"orderId": 2, "name": "unknown"},
]
assert join_stats["steps"] == 3
big_stats = {"steps": 0}
attach_names([{"id": i, "customerId": i} for i in range(2000)], [{"id": i, "name": "n" + str(i)} for i in range(2000)], big_stats)
assert big_stats["steps"] == 4000


# ---- 29 Deduplicating job queue --------------------------------------------------------------------------
# Choice: a list used as a queue (a moving FRONT index, so removal does not slide items) plus a set of the ids waiting.
# Why: the queue gives oldest-first order, the set answers "is this id already waiting?" in O(1).
# Gave up: the consumed slots stay in the list (a real system would compact it now and then).
# Approach: enqueue refuses an id already waiting; dequeue advances the front and also removes the id from the set, so the
# same id may be enqueued again later. The set always holds exactly the waiting ids.
class UniqueJobQueue:
    def __init__(self):
        self.items = []
        self.front = 0
        self.waiting = set()

    def enqueue(self, job_id):
        if job_id in self.waiting:
            return False
        self.items.append(job_id)
        self.waiting.add(job_id)
        return True

    def dequeue(self):
        if self.front >= len(self.items):
            return None
        job_id = self.items[self.front]
        self.front += 1
        self.waiting.remove(job_id)
        return job_id

    def size(self):
        return len(self.items) - self.front


job_queue = UniqueJobQueue()
assert job_queue.enqueue("j1") is True and job_queue.enqueue("j2") is True and job_queue.enqueue("j1") is False
assert job_queue.dequeue() == "j1" and job_queue.enqueue("j1") is True and job_queue.size() == 2
assert [job_queue.dequeue(), job_queue.dequeue(), job_queue.dequeue()] == ["j2", "j1", None] and job_queue.waiting == set()


# ---- 30 History with a cursor and jump ------------------------------------------------------------------
# Choice: a list of every state plus a CURSOR index.
# Why: undo and redo just move the cursor, and a history panel can jump to any state in one step (two stacks would have to
# pop and push one at a time).
# Gave up: record has to cut the list (the undone future is discarded).
class History:
    def __init__(self, initial):
        self.states = [initial]
        self.cursor = 0

    def record(self, state):
        self.states = self.states[:self.cursor + 1]  # discard the undone future
        self.states.append(state)
        self.cursor = len(self.states) - 1

    def current(self):
        return self.states[self.cursor]

    def undo(self):
        if self.cursor > 0:
            self.cursor -= 1
        return self.current()

    def redo(self):
        if self.cursor < len(self.states) - 1:
            self.cursor += 1
        return self.current()

    def jump_to(self, index):
        if not is_whole_number(index) or not 0 <= index < len(self.states):
            return False
        self.cursor = int(index)
        return True

    def length(self):
        return len(self.states)


history = History("a")
history.record("b")
history.record("c")
history.undo()
history.record("d")
assert history.length() == 3 and history.redo() == "d" and history.jump_to(0) is True and history.current() == "a"
assert history.jump_to(5) is False and history.jump_to(-1) is False and history.undo() == "a" and history.redo() == "b" and history.states == ["a", "b", "d"]


# ---- 31 Scheduler with sorted insert --------------------------------------------------------------------
# Choice: a list kept ASCENDING by priority, so the most urgent task is at the END.
# Why: takeNext is a single pop; adding pays the cost instead.
# Gave up: cheap adds (an add slides every task with an equal or greater priority one place right).
# Approach: open a slot at the end, slide every task whose priority is >= the new one right (1 unit each), then write the new
# task (1 unit). Among equal priorities the earlier-added task sits closer to the end, so it is taken first.
class SortedScheduler:
    def __init__(self):
        self.tasks = []
        self.work = 0

    def add(self, name, priority):
        self.tasks.append(None)
        position = len(self.tasks) - 1
        while position > 0 and self.tasks[position - 1]["priority"] >= priority:
            self.tasks[position] = self.tasks[position - 1]
            self.work += 1
            position -= 1
        self.tasks[position] = {"name": name, "priority": priority}
        self.work += 1

    def take_next(self):
        if not self.tasks:
            return None
        self.work += 1
        return self.tasks.pop()["name"]


sorted_scheduler = SortedScheduler()
sorted_scheduler.add("a", 1)
sorted_scheduler.add("b", 3)
sorted_scheduler.add("c", 3)
assert sorted_scheduler.work == 4 and sorted_scheduler.take_next() == "b" and sorted_scheduler.work == 5
assert sorted_scheduler.take_next() == "c" and sorted_scheduler.take_next() == "a" and sorted_scheduler.take_next() is None and sorted_scheduler.work == 7


# ---- 32 Scheduler showdown --------------------------------------------------------------------------------
# Approach: compute both designs' work without building them, from ONE list of waiting priorities. Scan design: an add costs 1,
# a take costs the number of waiting tasks. Sorted design: an add costs the number of waiting tasks with priority >= the new
# one (they all slide) plus 1; a take costs 1. A take on an empty scheduler does nothing.
def compare_schedulers(operations):
    waiting = []
    scan_work = 0
    sorted_work = 0
    for operation in operations:
        if operation[0] == "add":
            priority = operation[1]
            scan_work += 1
            sorted_work += sum(1 for other in waiting if other >= priority) + 1
            waiting.append(priority)
        elif waiting:
            scan_work += len(waiting)
            sorted_work += 1
            waiting.remove(max(waiting))
    if scan_work < sorted_work:
        cheaper = "scan"
    elif sorted_work < scan_work:
        cheaper = "sorted"
    else:
        cheaper = "tie"
    return {"scanWork": scan_work, "sortedWork": sorted_work, "cheaper": cheaper}


assert compare_schedulers([["add", 5], ["add", 9], ["add", 2], ["take"], ["take"]]) == {"scanWork": 8, "sortedWork": 7, "cheaper": "sorted"}
assert compare_schedulers([["add", 6], ["add", 5], ["add", 4], ["add", 3], ["add", 2], ["add", 1], ["take"]]) == {"scanWork": 12, "sortedWork": 22, "cheaper": "scan"}
assert compare_schedulers([]) == {"scanWork": 0, "sortedWork": 0, "cheaper": "tie"} and compare_schedulers([["take"]])["cheaper"] == "tie"


# ---- 33 Autocomplete with a halving helper -------------------------------------------------------------
# Approach: jump to the prefix block with start_of_block (the provided halving helper: the first index whose word is >= the
# text, counting each comparison in stats["comparisons"]), then read words forward while they start with the prefix and fewer
# than `limit` are collected. Add 1 to the count for every word you test. About log2(n) + limit comparisons.
def start_of_block(sorted_words, text, stats):
    return lower_bound(sorted_words, text, stats)


def suggest_words(sorted_words, prefix, limit, stats):
    matches = []
    index = start_of_block(sorted_words, prefix, stats)
    while index < len(sorted_words) and len(matches) < limit:
        stats["comparisons"] += 1
        if not sorted_words[index].startswith(prefix):
            break
        matches.append(sorted_words[index])
        index += 1
    return matches


word_stats = {"comparisons": 0}
assert suggest_words(autocomplete_words, "ban", 5, word_stats) == ["banana", "band", "bandana"] and word_stats["comparisons"] == 7
word_stats = {"comparisons": 0}
assert suggest_words(autocomplete_words, "x", 2, word_stats) == [] and word_stats["comparisons"] == 2
many_words = sorted("w" + str(number).zfill(4) for number in range(1000))
word_stats = {"comparisons": 0}
assert len(suggest_words(many_words, "w05", 5, word_stats)) == 5 and word_stats["comparisons"] < 20


# ---- 34 Count words with a prefix in two lookups -----------------------------------------------------
# Approach: the words with a prefix form a block, so the count is (where the block ends) - (where it starts). The start is the
# first word >= the prefix. The end is the first word >= the NEXT prefix: the prefix with its last letter increased by one
# ('ban' -> 'bao'), because every word starting with 'ban' is smaller than 'bao' and every later word is not. An empty prefix
# matches every word.
def first_word_at_least(sorted_words, text, stats):
    return lower_bound(sorted_words, text, stats)


def count_with_prefix(sorted_words, prefix, stats):
    if prefix == "":
        return len(sorted_words)
    next_prefix = prefix[:-1] + chr(ord(prefix[-1]) + 1)
    start = first_word_at_least(sorted_words, prefix, stats)
    end = first_word_at_least(sorted_words, next_prefix, stats)
    return end - start


prefix_stats = {"comparisons": 0}
assert count_with_prefix(autocomplete_words, "ban", prefix_stats) == 3 and count_with_prefix(autocomplete_words, "z", prefix_stats) == 0
assert count_with_prefix(autocomplete_words, "", prefix_stats) == 6 and count_with_prefix(autocomplete_words, "app", prefix_stats) == 2
ten_thousand = sorted("k" + str(number).zfill(5) for number in range(10000))
prefix_stats = {"comparisons": 0}
assert count_with_prefix(ten_thousand, "k00", prefix_stats) == 1000 and prefix_stats["comparisons"] < 30


# ---- 35 Identify the mystery container -------------------------------------------------------------------
# Approach: put 5, 9, 1, 7 (in that order) into a fresh container and take four times. A STACK returns 7, 1, 9, 5; a QUEUE
# 5, 9, 1, 7; a min-first priority queue 1, 5, 7, 9; a max-first one 9, 7, 5, 1. Anything else is 'other'. Call the factory once.
def identify_container(create_container):
    container = create_container()
    for value in (5, 9, 1, 7):
        container.put(value)
    taken = [container.take() for _ in range(4)]
    if taken == [7, 1, 9, 5]:
        return "stack"
    if taken == [5, 9, 1, 7]:
        return "queue"
    if taken == [1, 5, 7, 9]:
        return "min-first"
    if taken == [9, 7, 5, 1]:
        return "max-first"
    return "other"


class StackBox:  # test containers, written the way the problem's examples use them
    def __init__(self):
        self.items = []

    def put(self, value):
        self.items.append(value)

    def take(self):
        return self.items.pop() if self.items else None


class QueueBox(StackBox):
    def take(self):
        return self.items.pop(0) if self.items else None


class SmallestFirstBox(StackBox):
    def take(self):
        if not self.items:
            return None
        smallest = min(self.items)
        self.items.remove(smallest)
        return smallest


class LargestFirstBox(StackBox):
    def take(self):
        if not self.items:
            return None
        largest = max(self.items)
        self.items.remove(largest)
        return largest


class ShuffledBox(StackBox):
    def take(self):
        return self.items.pop(1) if len(self.items) > 1 else (self.items.pop() if self.items else None)


assert identify_container(StackBox) == "stack" and identify_container(QueueBox) == "queue"
assert identify_container(SmallestFirstBox) == "min-first" and identify_container(LargestFirstBox) == "max-first" and identify_container(ShuffledBox) == "other"


# ---- 36 FIFO versus LRU hit counts ----------------------------------------------------------------------
# Approach: a dict per policy, so its FIRST key is the next one to evict. FIFO: a hit changes nothing, a miss evicts the oldest
# insertion. LRU: a hit deletes the key and sets it again (it becomes the newest), a miss evicts the first key (used longest ago).
def compare_eviction_policies(requests, capacity):
    fifo = {}
    lru = {}
    fifo_hits = 0
    lru_hits = 0
    for key in requests:
        if key in fifo:
            fifo_hits += 1
        else:
            if len(fifo) == capacity:
                del fifo[next(iter(fifo))]
            fifo[key] = True
        if key in lru:
            lru_hits += 1
            del lru[key]
            lru[key] = True
        else:
            if len(lru) == capacity:
                del lru[next(iter(lru))]
            lru[key] = True
    return {"fifoHits": fifo_hits, "lruHits": lru_hits}


assert compare_eviction_policies(["a", "b", "a", "c", "a"], 2) == {"fifoHits": 1, "lruHits": 2}
assert compare_eviction_policies(["a", "b", "a", "c", "b"], 2) == {"fifoHits": 2, "lruHits": 1} and compare_eviction_policies([], 3) == {"fifoHits": 0, "lruHits": 0}


# ---- 37 Cache with a byte budget ------------------------------------------------------------------------
# Choice: a dict whose FIRST key is the least recently used, plus a running total of the bytes used.
# Why: the limit is memory, not item count, so items have sizes; the dict gives LRU order for free.
# Gave up: re-adding all the sizes on every put (the running total is kept in step instead).
# Approach: an item bigger than the whole budget is refused and nothing changes. Otherwise remove any old entry for the key,
# evict the least recently used entries UNTIL THE NEW ITEM FITS, store it as the newest.
class ByteBudgetCache:
    def __init__(self, max_bytes):
        self.max_bytes = max_bytes
        self.entries = {}  # key -> (value, size); first key = least recently used
        self.used = 0

    def put(self, key, value, size):
        if size > self.max_bytes:
            return False
        if key in self.entries:
            self.used -= self.entries.pop(key)[1]
        while self.used + size > self.max_bytes:
            oldest = next(iter(self.entries))
            self.used -= self.entries.pop(oldest)[1]
        self.entries[key] = (value, size)
        self.used += size
        return True

    def get(self, key):
        if key not in self.entries:
            return None
        entry = self.entries.pop(key)
        self.entries[key] = entry  # now the newest
        return entry[0]

    def used_bytes(self):
        return self.used

    def keys(self):
        return list(self.entries)


byte_cache = ByteBudgetCache(10)
assert byte_cache.put("a", "A", 4) and byte_cache.put("b", "B", 4) and byte_cache.put("c", "C", 4)
assert byte_cache.keys() == ["b", "c"] and byte_cache.used_bytes() == 8
byte_cache.get("b")
byte_cache.put("d", "D", 6)
assert byte_cache.keys() == ["b", "d"] and byte_cache.used_bytes() == 10 and byte_cache.put("huge", "H", 11) is False and byte_cache.keys() == ["b", "d"]
assert byte_cache.put("b", "B2", 2) is True and byte_cache.used_bytes() == 8 and byte_cache.get("b") == "B2" and byte_cache.get("zzz") is None


# ---- 38 Token bucket rate limiter ---------------------------------------------------------------------
# Approach: each user has a bucket that starts FULL (capacity tokens) with last = the time of the first request. On every request first
# compute earned = (time - last) // refill_every; if earned > 0, tokens = min(capacity, tokens + earned) and last moves forward
# by earned * refill_every (not to `time`, so a partly elapsed refill period is not lost). Then use a token if there is one.
class TokenBucketLimiter:
    def __init__(self, capacity, refill_every):
        self.capacity = capacity
        self.refill_every = refill_every
        self.buckets = {}  # user -> {"tokens", "last"}

    def allow(self, user, time):
        if user not in self.buckets:
            self.buckets[user] = {"tokens": self.capacity, "last": time}
        bucket = self.buckets[user]
        earned = (time - bucket["last"]) // self.refill_every
        if earned > 0:
            bucket["tokens"] = min(self.capacity, bucket["tokens"] + earned)
            bucket["last"] += earned * self.refill_every
        if bucket["tokens"] > 0:
            bucket["tokens"] -= 1
            return True
        return False


limiter = TokenBucketLimiter(2, 5)
assert [limiter.allow("a", t) for t in (0, 1, 2, 5, 6)] == [True, True, False, True, False]
assert [limiter.allow("a", 15) for _ in range(3)] == [True, True, False] and limiter.allow("b", 15) is True


# ---- 39 Count prices in a range --------------------------------------------------------------------------
# Approach: a dict or set cannot answer a range (hashing scatters neighbouring values), but a SORTED list can: the prices in the range
# sit side by side, so the count is the difference of two positions. first_at_least(low) is the first index with price >= low;
# first_above(high) the first index with price > high. Answer first_above(high) - first_at_least(low), or 0 when low > high.
def first_at_least(sorted_values, target, stats):
    return lower_bound(sorted_values, target, stats)


def first_above(sorted_values, target, stats):
    low = 0
    high = len(sorted_values)
    while low < high:
        middle = (low + high) // 2
        stats["comparisons"] += 1
        if sorted_values[middle] <= target:
            low = middle + 1
        else:
            high = middle
    return low


def count_prices_in_range(sorted_prices, low, high, stats):
    if low > high:
        return 0
    return first_above(sorted_prices, high, stats) - first_at_least(sorted_prices, low, stats)


price_stats = {"comparisons": 0}
assert count_prices_in_range([1, 2, 2, 2, 3, 7], 2, 3, price_stats) == 4 and count_prices_in_range([1, 2, 2, 2, 3, 7], 4, 6, price_stats) == 0
assert count_prices_in_range([1, 2, 2, 2, 3, 7], 5, 1, price_stats) == 0 and count_prices_in_range([], 1, 9, price_stats) == 0
price_stats = {"comparisons": 0}
assert count_prices_in_range(list(range(0, 20000, 2)), 100, 5000, price_stats) == 2451 and price_stats["comparisons"] < 60


# ---- 40 Reorder buffer for out-of-order events ------------------------------------------------------------
# Approach: a dict seq -> payload holds events that are not yet due, and next_seq (starting at 1) is the number the consumer needs
# next. An event older than next_seq, or already waiting, is a duplicate: ignore it. Otherwise store it, then release the
# payloads for next_seq, next_seq + 1, ... for as long as they are present, removing each as it leaves.
class ReorderBuffer:
    def __init__(self):
        self.next_seq = 1
        self.waiting = {}

    def receive(self, seq, payload):
        if seq < self.next_seq or seq in self.waiting:
            return []
        self.waiting[seq] = payload
        released = []
        while self.next_seq in self.waiting:
            released.append(self.waiting.pop(self.next_seq))
            self.next_seq += 1
        return released

    def waiting_count(self):
        return len(self.waiting)


reorder = ReorderBuffer()
assert reorder.receive(2, "b") == [] and reorder.receive(3, "c") == [] and reorder.waiting_count() == 2
assert reorder.receive(1, "a") == ["a", "b", "c"] and reorder.waiting_count() == 0
assert reorder.receive(5, "e") == [] and reorder.receive(4, "d") == ["d", "e"] and reorder.receive(2, "again") == []
assert reorder.receive(7, "g") == [] and reorder.receive(7, "again") == [] and reorder.waiting_count() == 1


# ---- 41 LFU cache from frequency buckets ----------------------------------------------------------------
# Approach: evict the entry used the FEWEST times, and among equals the one used longest ago, in O(1): `entries` maps key -> {value,
# count}; `buckets` maps a use count -> an ordered set of keys (a dict used as a set: its FIRST key reached that count longest
# ago); `lowest` is the smallest count with a non-empty bucket. A "use" moves a key from its bucket to the next count's bucket;
# an emptied bucket is deleted, and if it was the lowest, lowest moves up. A brand-new key always makes lowest 1.
class LfuCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.entries = {}
        self.buckets = {}
        self.lowest = 0

    def size(self):
        return len(self.entries)

    def frequency_of(self, key):
        return self.entries[key]["count"] if key in self.entries else 0

    def use(self, key):
        entry = self.entries[key]
        old_count = entry["count"]
        bucket = self.buckets[old_count]
        del bucket[key]
        if not bucket:
            del self.buckets[old_count]
            if self.lowest == old_count:
                self.lowest = old_count + 1
        entry["count"] = old_count + 1
        self.buckets.setdefault(old_count + 1, {})[key] = None

    def get(self, key):
        if key not in self.entries:
            return None
        self.use(key)
        return self.entries[key]["value"]

    def put(self, key, value):
        if key in self.entries:
            self.entries[key]["value"] = value
            self.use(key)
            return
        if len(self.entries) >= self.capacity:
            bucket = self.buckets[self.lowest]
            victim = next(iter(bucket))
            del bucket[victim]
            if not bucket:
                del self.buckets[self.lowest]
            del self.entries[victim]
        self.entries[key] = {"value": value, "count": 1}
        self.buckets.setdefault(1, {})[key] = None
        self.lowest = 1


lfu = LfuCache(2)
lfu.put("a", 1)
lfu.put("b", 2)
lfu.get("a")
lfu.put("c", 3)
assert lfu.get("b") is None and lfu.get("c") == 3
lfu.put("d", 4)
assert lfu.get("a") is None and lfu.get("c") == 3 and lfu.get("d") == 4 and lfu.size() == 2
assert lfu.frequency_of("c") == 3 and lfu.frequency_of("nope") == 0
lfu.put("c", 30)
assert lfu.get("c") == 30 and lfu.frequency_of("c") == 5


# ---- 42 Set with position access --------------------------------------------------------------------------
# Choice: a dict (value -> index) plus a list (the values).
# Why: "is it in?" is the dict's job, "give me the item at position i" the list's, and removal must not slide everything.
# Gave up: the order of the values (a removal moves the LAST value into the freed slot).
# Approach: remove swaps in the last value, updates that value's index in the dict, and pops. Every method is O(1) on
# average, and index[values[i]] == i always holds.
class IndexedSet:
    def __init__(self):
        self.values = []
        self.index = {}

    def add(self, value):
        if value in self.index:
            return False
        self.index[value] = len(self.values)
        self.values.append(value)
        return True

    def remove(self, value):
        if value not in self.index:
            return False
        position = self.index.pop(value)
        last = self.values.pop()
        if position < len(self.values):  # the removed value was not the last one
            self.values[position] = last
            self.index[last] = position
        return True

    def has(self, value):
        return value in self.index

    def at(self, index):
        if not is_whole_number(index) or not 0 <= index < len(self.values):
            return None
        return self.values[int(index)]

    def size(self):
        return len(self.values)


indexed = IndexedSet()
for ticket in (10, 20, 30, 40):
    indexed.add(ticket)
assert indexed.add(10) is False and indexed.remove(20) is True and indexed.at(1) == 40 and indexed.at(3) is None and indexed.size() == 3
assert indexed.remove(999) is False and indexed.has(40) and not indexed.has(20) and indexed.at(-1) is None
assert indexed.remove(30) is True and indexed.remove(40) is True and indexed.remove(10) is True and indexed.size() == 0
assert all(indexed.index[value] == position for position, value in enumerate(indexed.values))


# ---- 43 Sliding-window rate limiter per user --------------------------------------------------------------
# Choice: a dict from user to a log of ALLOWED request times (a list with a moving `start` index).
# Why: each request asks about one user's recent requests, and old times expire from the front like a queue.
# Gave up: the one- or two-number state of Problems 25 and 38, for exact window behaviour.
# Approach: expire first, then count, then decide: drop times <= time - window_size, count what is left, allow only if the count is
# below the limit (refused requests are not logged). When start > 0 and start * 2 >= len(times), rebuild the list from the live
# entries so memory stays proportional to the limit. forget_idle removes users with nothing live.
class SlidingLogLimiter:
    def __init__(self, limit, window_size):
        self.limit = limit
        self.window_size = window_size
        self.users = {}

    def expire(self, entry, time):
        while entry["start"] < len(entry["times"]) and entry["times"][entry["start"]] <= time - self.window_size:
            entry["start"] += 1

    def allow(self, user, time):
        if user not in self.users:
            self.users[user] = {"times": [], "start": 0}
        entry = self.users[user]
        self.expire(entry, time)
        allowed = False
        if len(entry["times"]) - entry["start"] < self.limit:
            entry["times"].append(time)
            allowed = True
        if entry["start"] > 0 and entry["start"] * 2 >= len(entry["times"]):
            entry["times"] = entry["times"][entry["start"]:]
            entry["start"] = 0
        return allowed

    def forget_idle(self, time):
        removed = 0
        for user in list(self.users):  # a copy: we delete while looping
            entry = self.users[user]
            self.expire(entry, time)
            if entry["start"] == len(entry["times"]):
                del self.users[user]
                removed += 1
        return removed

    def stored_count(self):
        return sum(len(entry["times"]) - entry["start"] for entry in self.users.values())


sliding = SlidingLogLimiter(2, 10)
assert [sliding.allow("a", t) for t in (8, 9, 10, 11)] == [True, True, False, False]
assert sliding.allow("a", 18) is True and sliding.allow("a", 18) is False
steady = SlidingLogLimiter(3, 10)
assert sum(1 for t in range(1000) if steady.allow("u", t)) == 300 and len(steady.users["u"]["times"]) <= 2 * 3 + 1
idle = SlidingLogLimiter(2, 10)
idle.allow("a", 1)
idle.allow("a", 2)
idle.allow("b", 5)
assert idle.stored_count() == 3 and idle.forget_idle(12) == 1 and idle.stored_count() == 1
assert idle.forget_idle(30) == 1 and idle.stored_count() == 0 and idle.users == {}


# ---- 44 Autocomplete that learns ----------------------------------------------------------------------
# Choice: a dict word -> how many times it was typed, plus a SORTED list of the distinct words.
# Why: counts need a lookup by word; prefix search needs the words with a prefix to be neighbours.
# Gave up: record pays an insert into the sorted list the first time a word is seen.
# Approach: record inserts a new word at insertion_index (the halving helper) and always raises its count. suggest jumps to the
# block of words with the prefix, reads it forward, orders the block by count (highest first; Python's sort is stable, so equal
# counts keep alphabetical order) and returns at most `limit`.
def insertion_index(sorted_words, text):
    low = 0
    high = len(sorted_words)
    while low < high:
        middle = (low + high) // 2
        if sorted_words[middle] < text:
            low = middle + 1
        else:
            high = middle
    return low


class LearningAutocomplete:
    def __init__(self):
        self.counts = {}
        self.words = []

    def record(self, word):
        if word not in self.counts:
            self.words.insert(insertion_index(self.words, word), word)
            self.counts[word] = 0
        self.counts[word] += 1

    def suggest(self, prefix, limit):
        block = []
        index = insertion_index(self.words, prefix)
        while index < len(self.words) and self.words[index].startswith(prefix):
            block.append(self.words[index])
            index += 1
        block.sort(key=lambda word: -self.counts[word])
        return block[:limit]


learning = LearningAutocomplete()
for word, times in (("car", 3), ("cat", 5), ("cart", 1), ("dog", 2)):
    for _ in range(times):
        learning.record(word)
assert learning.suggest("ca", 2) == ["cat", "car"] and learning.suggest("ca", 10) == ["cat", "car", "cart"] and learning.suggest("x", 3) == []
assert learning.words == ["car", "cart", "cat", "dog"] and learning.suggest("", 2) == ["cat", "car"] and learning.suggest("ca", 0) == []


# ---- 45 Tabs with most-recent switching ---------------------------------------------------------------------
# Choice: two lists over the same tabs: `tabs` ({id, title}) in OPENING order and `recent` (ids, most recently used LAST).
# Why: showing tabs and picking the next active tab are two different orders.
# Gave up: simplicity; every call must keep both lists consistent. Scanning lists is fine because tabs number in the dozens.
# Approach: open appends to both and makes the tab active; activate moves its id to the end of `recent`; close removes it from
# both, and the new active tab is simply the last id still in `recent` (or None).
class TabManager:
    def __init__(self):
        self.tabs = []
        self.recent = []
        self.next_id = 1

    def open(self, title):
        tab_id = self.next_id
        self.next_id += 1
        self.tabs.append({"id": tab_id, "title": title})
        self.recent.append(tab_id)
        return tab_id

    def activate(self, tab_id):
        if tab_id not in self.recent:
            return False
        self.recent.remove(tab_id)
        self.recent.append(tab_id)
        return True

    def close(self, tab_id):
        if tab_id not in self.recent:
            return False
        self.recent.remove(tab_id)
        self.tabs = [tab for tab in self.tabs if tab["id"] != tab_id]
        return True

    def active_id(self):
        return self.recent[-1] if self.recent else None

    def titles_in_order(self):
        return [tab["title"] for tab in self.tabs]


manager = TabManager()
assert [manager.open("a"), manager.open("b"), manager.open("c")] == [1, 2, 3]
assert manager.activate(1) is True and manager.close(1) is True and manager.active_id() == 3
assert manager.close(3) is True and manager.active_id() == 2 and manager.titles_in_order() == ["b"] and manager.close(99) is False and manager.activate(99) is False
assert manager.close(2) is True and manager.active_id() is None and manager.titles_in_order() == []


# ---- 46 Leaderboard with updates and rank queries -----------------------------------------------------
# Choice: a dict name -> score AND a sorted list of {name, score} (higher score first, ties by name).
# Why: "what is this player's score?" is a lookup by key; "what is this player's rank?" is a position in a sorted list.
# Gave up: an update costs a removal and an insertion (both slide entries), and two structures to keep in step.
# Approach: insertion_point halves the list and returns where an entry with that score and name belongs (an existing entry's own
# index). set_score removes the old entry (found with the helper) and inserts the new one; rank_of never scans the whole list.
def insertion_point(entries, score, name):
    low = 0
    high = len(entries)
    while low < high:
        middle = (low + high) // 2
        entry = entries[middle]
        comes_before = entry["score"] > score or (entry["score"] == score and entry["name"] < name)
        if comes_before:
            low = middle + 1
        else:
            high = middle
    return low


class LiveLeaderboard:
    def __init__(self):
        self.scores = {}
        self.entries = []

    def set_score(self, name, score):
        if name in self.scores:
            del self.entries[insertion_point(self.entries, self.scores[name], name)]
        self.entries.insert(insertion_point(self.entries, score, name), {"name": name, "score": score})
        self.scores[name] = score

    def score_of(self, name):
        return self.scores.get(name)

    def rank_of(self, name):
        if name not in self.scores:
            return -1
        return insertion_point(self.entries, self.scores[name], name) + 1

    def top(self, k):
        return [entry["name"] for entry in self.entries[:k]]


live = LiveLeaderboard()
live.set_score("ann", 50)
live.set_score("bob", 80)
live.set_score("cy", 50)
assert live.top(3) == ["bob", "ann", "cy"] and live.rank_of("cy") == 3
live.set_score("cy", 90)
assert live.top(3) == ["cy", "bob", "ann"] and live.rank_of("ann") == 3 and live.score_of("cy") == 90 and live.score_of("zed") is None and live.rank_of("zed") == -1
assert len(live.entries) == 3


# ---- 47 Moving median with a queue and a sorted window ---------------------------------------------------
# Choice: a queue of arrivals (a list with a moving `front`) PLUS a sorted list of the window's values.
# Why: "which reading expires next?" is arrival order (a queue); "what is the middle value?" is rank order (a sorted list).
# Gave up: each add pays a sorted insert and a sorted removal (list.insert / del) instead of re-sorting the window every time.
# Approach: add appends to the arrivals and inserts into the sorted window at first_index_at_least; if the window is too big, the
# OLDEST arrival leaves both. The median is the LOWER median: the value at sorted position (count - 1) // 2.
def first_index_at_least(sorted_values, target):
    low = 0
    high = len(sorted_values)
    while low < high:
        middle = (low + high) // 2
        if sorted_values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low


class MovingMedian:
    def __init__(self, window_size):
        self.window_size = window_size
        self.arrivals = []
        self.front = 0
        self.window = []

    def add(self, value):
        self.arrivals.append(value)
        self.window.insert(first_index_at_least(self.window, value), value)
        if len(self.window) > self.window_size:
            oldest = self.arrivals[self.front]
            self.front += 1
            del self.window[first_index_at_least(self.window, oldest)]

    def median(self):
        return self.window[(len(self.window) - 1) // 2] if self.window else None

    def count(self):
        return len(self.window)


moving = MovingMedian(3)
medians = []
for reading in (5, 1, 3, 9, 7, 7):
    moving.add(reading)
    medians.append(moving.median())
assert medians == [5, 1, 3, 3, 7, 7] and moving.count() == 3 and MovingMedian(2).median() is None
assert moving.window == sorted(moving.arrivals[moving.front:])


# ---- 48 Rank structures for a growing workload --------------------------------------------------------
# Approach: a cost table gives, for each structure, a FUNCTION of n for each operation it supports. Simulate the log starting at
# start_size: every operation pays cost(n) for the CURRENT n, then 'add' makes n one bigger, 'remove' one smaller (never below 0),
# 'find' changes nothing. A structure missing a cost function for any logged operation is left out entirely. Sort by total
# cost, then by name.
def rank_structures(cost_table, start_size, operation_log):
    totals = []
    for name, functions in cost_table.items():
        if any(operation not in functions for operation in operation_log):
            continue
        size = start_size
        total = 0
        for operation in operation_log:
            total += functions[operation](size)
            if operation == "add":
                size += 1
            elif operation == "remove":
                size = max(0, size - 1)
        totals.append((total, name))
    return [name for total, name in sorted(totals)]


growing_table = {
    "unsorted array": {"add": lambda n: 1, "find": lambda n: n, "remove": lambda n: n},
    "hash table": {"add": lambda n: 3, "find": lambda n: 3, "remove": lambda n: 3},
    "stack": {"add": lambda n: 1, "remove": lambda n: 1},
}
assert rank_structures(growing_table, 100, ["add", "add", "find", "remove"]) == ["hash table", "unsorted array"]
assert rank_structures(growing_table, 100, ["add", "remove"]) == ["stack", "hash table", "unsorted array"]
assert rank_structures(growing_table, 0, ["remove", "remove"]) == ["unsorted array", "stack", "hash table"]  # n never goes below 0, so a remove costs 0 there
assert rank_structures(growing_table, 5, ["peek"]) == []
assert rank_structures({"b": {"add": lambda n: 1}, "a": {"add": lambda n: 1}}, 0, ["add"]) == ["a", "b"]


# ---- 49 Inventory with prefix search --------------------------------------------------------------------
# Choice: a dict sku -> {name, quantity} AND a SORTED list of the product names.
# Why: by SKU needs a dict; by name PREFIX needs the names sorted so the matches are neighbours.
# Gave up: every add and remove also pays a sorted insert or removal.
# Approach: names are unique, and the sorted list checks that itself: first_name_at_least returns the first index whose name is >= text,
# so a name exists exactly when the name at that index equals it. add refuses when the SKU OR the name is used; remove deletes
# from BOTH structures; search_by_prefix jumps to the block and reads up to `limit` names.
def first_name_at_least(sorted_names, text):
    low = 0
    high = len(sorted_names)
    while low < high:
        middle = (low + high) // 2
        if sorted_names[middle] < text:
            low = middle + 1
        else:
            high = middle
    return low


class ProductCatalog:
    def __init__(self):
        self.products = {}
        self.names = []

    def add(self, sku, name, quantity):
        if sku in self.products:
            return False
        position = first_name_at_least(self.names, name)
        if position < len(self.names) and self.names[position] == name:
            return False
        self.names.insert(position, name)
        self.products[sku] = {"name": name, "quantity": quantity}
        return True

    def quantity_of(self, sku):
        return self.products[sku]["quantity"] if sku in self.products else 0

    def remove(self, sku):
        if sku not in self.products:
            return False
        name = self.products.pop(sku)["name"]
        del self.names[first_name_at_least(self.names, name)]
        return True

    def search_by_prefix(self, prefix, limit):
        found = []
        position = first_name_at_least(self.names, prefix)
        while position < len(self.names) and len(found) < limit and self.names[position].startswith(prefix):
            found.append(self.names[position])
            position += 1
        return found

    def count(self):
        return len(self.products)


catalog = ProductCatalog()
assert catalog.add("A1", "bolt", 10) and catalog.add("B2", "bolt-large", 5) and catalog.add("C3", "nut", 20)
assert catalog.search_by_prefix("bol", 5) == ["bolt", "bolt-large"] and catalog.remove("A1") is True
assert catalog.search_by_prefix("bol", 5) == ["bolt-large"] and catalog.add("D4", "nut", 1) is False and catalog.add("C3", "other", 1) is False
assert catalog.quantity_of("C3") == 20 and catalog.quantity_of("zzz") == 0 and catalog.remove("A1") is False and catalog.names == ["bolt-large", "nut"]
assert catalog.count() == 2 and sorted(catalog.names) == catalog.names and set(catalog.names) == {p["name"] for p in catalog.products.values()}


# ---- 50 Kanban board with constant-time moves --------------------------------------------------------------
# Choice: `tasks_by_column` (column -> an ordered set of task ids, a dict used as a set) and `column_by_id` (task id -> column).
# Why: two structures describe the same tasks from two sides: "what is in this column?" and "which column is this task in?".
# Removing an id from the middle of a dict is O(1); a list would slide the rest.
# Gave up: every call must update both structures. Moves never scan.
# Approach: a move deletes the id from its old column and adds it at the END of the new one (even if it is the same column).
class KanbanBoard:
    def __init__(self, column_names):
        self.tasks_by_column = {name: {} for name in column_names}
        self.column_by_id = {}

    def add(self, task_id, column):
        if task_id in self.column_by_id or column not in self.tasks_by_column:
            return False
        self.tasks_by_column[column][task_id] = None
        self.column_by_id[task_id] = column
        return True

    def move(self, task_id, to_column):
        if task_id not in self.column_by_id or to_column not in self.tasks_by_column:
            return False
        del self.tasks_by_column[self.column_by_id[task_id]][task_id]
        self.tasks_by_column[to_column][task_id] = None
        self.column_by_id[task_id] = to_column
        return True

    def remove(self, task_id):
        if task_id not in self.column_by_id:
            return False
        del self.tasks_by_column[self.column_by_id.pop(task_id)][task_id]
        return True

    def column_of(self, task_id):
        return self.column_by_id.get(task_id)

    def tasks_in(self, column):
        return list(self.tasks_by_column[column]) if column in self.tasks_by_column else []

    def task_count(self):
        return len(self.column_by_id)


kanban = KanbanBoard(["todo", "doing", "done"])
assert kanban.add("t1", "todo") and kanban.add("t2", "todo") and kanban.add("t3", "doing")
assert kanban.move("t1", "doing") is True and kanban.tasks_in("doing") == ["t3", "t1"] and kanban.tasks_in("todo") == ["t2"]
assert kanban.move("t9", "done") is False and kanban.move("t2", "review") is False and kanban.add("t1", "done") is False and kanban.add("t4", "review") is False
assert kanban.move("t3", "doing") is True and kanban.tasks_in("doing") == ["t1", "t3"] and kanban.column_of("t3") == "doing" and kanban.column_of("zzz") is None
assert kanban.remove("t1") is True and kanban.remove("t1") is False and kanban.task_count() == 2 and kanban.tasks_in("nowhere") == []


print("OK")
