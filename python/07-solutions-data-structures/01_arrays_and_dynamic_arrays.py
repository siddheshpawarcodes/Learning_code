"""
PYTHON SOLUTIONS: Arrays and Dynamic Arrays (all 50 practice problems)

JavaScript course, Phase 5, topic 1. The problems are in 05-data-structures/01-arrays-and-dynamic-arrays/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (slotAddress -> slot_address). undefined -> None, null -> None,
arrays -> lists, objects -> dicts (keys such as "row" or "size" stay as written), `throw new RangeError(...)` ->
`raise IndexError(...)`. A JavaScript array is already a dynamic array; Python's list is too. The problems build the
machinery by hand on a plain block (`new Array(capacity).fill(undefined)` is `[None] * capacity`) so that you can see
what a list does for you. Python lists accept negative indexes (counting from the end), which the problems do NOT, so every
index check below is written out.

The `DynamicArray` class holds the answers to the "add a method to the DynamicArray" problems (12-15, 19-25, 27, 28, 32, 36,
37, 40): each method is marked with its problem number, and each of those problems has its own section further down with the
approach and the checks. Problem 50 builds the complete class again from scratch with shrinking, so that one is called
ShrinkingDynamicArray here (the problem calls it DynamicArray too; it only has another name because this file already has one).
"""


def is_whole_number(value):
    """True for 3 and 3.0, False for 3.5, True/False, NaN, text, None (the JavaScript Number.isInteger idea)."""
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and value.is_integer()


def same_value(left, right):
    """JavaScript's === for the values used here: 1 === true is false, but Python says 1 == True."""
    if isinstance(left, bool) != isinstance(right, bool):
        return False
    return left == right


# ---- The DynamicArray kit (plus the answers to Problems 12-15, 19-25, 27, 28, 32, 36, 37 and 40) ---------
class DynamicArray:
    def __init__(self, capacity=4):
        self.capacity = capacity
        self.size = 0
        self.storage = [None] * capacity
        self.resize_count = 0

    def check_index(self, index, limit):
        if not is_whole_number(index) or index < 0 or index >= limit:
            raise IndexError("index " + str(index) + " is outside 0.." + str(limit - 1))

    def get(self, index):  # Problem 12 (and 19: the limit is size, not capacity)
        self.check_index(index, self.size)
        return self.storage[int(index)]

    def set(self, index, value):  # Problem 12 (and 19)
        self.check_index(index, self.size)
        self.storage[int(index)] = value

    def resize(self, new_capacity):  # Problem 13
        if new_capacity < self.size:
            raise IndexError("capacity " + str(new_capacity) + " cannot hold " + str(self.size) + " items")
        new_storage = [None] * new_capacity
        for index in range(self.size):
            new_storage[index] = self.storage[index]
        self.storage = new_storage
        self.capacity = new_capacity
        self.resize_count += 1

    def grow_if_full(self):
        if self.size == self.capacity:
            self.resize(1 if self.capacity == 0 else self.capacity * 2)

    def push(self, value):  # Problem 14
        self.grow_if_full()
        self.storage[self.size] = value
        self.size += 1

    def pop(self):  # Problem 15
        if self.size == 0:
            return None
        last = self.storage[self.size - 1]
        self.storage[self.size - 1] = None
        self.size -= 1
        return last

    def insert_at(self, index, value):  # Problem 21
        self.check_index(index, self.size + 1)
        self.grow_if_full()
        for slot in range(self.size, index, -1):
            self.storage[slot] = self.storage[slot - 1]
        self.storage[index] = value
        self.size += 1

    def remove_at(self, index):  # Problem 22
        self.check_index(index, self.size)
        removed = self.storage[index]
        for slot in range(index, self.size - 1):
            self.storage[slot] = self.storage[slot + 1]
        self.storage[self.size - 1] = None
        self.size -= 1
        return removed

    def index_of(self, value):  # Problem 23
        for index in range(self.size):  # only the first `size` slots are items
            if same_value(self.storage[index], value):
                return index
        return -1

    def ensure_capacity(self, minimum_capacity):  # Problem 24
        if self.capacity >= minimum_capacity:
            return
        new_capacity = 1 if self.capacity == 0 else self.capacity * 2
        while new_capacity < minimum_capacity:
            new_capacity *= 2
        self.resize(new_capacity)  # exactly one resize

    def copy(self):  # Problem 25
        twin = DynamicArray(self.capacity)
        for index in range(self.size):
            twin.storage[index] = self.storage[index]  # its own block, filled slot by slot
        twin.size = self.size
        return twin

    def remove_all(self, value):  # Problem 27
        write = 0
        for read in range(self.size):
            if not same_value(self.storage[read], value):
                self.storage[write] = self.storage[read]
                write += 1
        removed = self.size - write
        for slot in range(write, self.size):
            self.storage[slot] = None
        self.size = write
        return removed

    def zeros_to_back(self):  # Problem 28
        write = 0
        for read in range(self.size):
            if not same_value(self.storage[read], 0):
                self.storage[write] = self.storage[read]
                write += 1
        zeros = self.size - write
        for slot in range(write, self.size):
            self.storage[slot] = 0
        return zeros

    def pop_and_shrink(self):  # Problem 32
        if self.size == 0:
            return None
        last = self.pop()
        if self.size * 4 <= self.capacity and self.capacity > 4:
            self.resize(max(4, self.capacity // 2))
        return last

    def insert_sorted(self, value):  # Problem 36
        index = 0
        while index < self.size and self.storage[index] <= value:  # equal values: the new one goes AFTER them
            index += 1
        self.insert_at(index, value)
        return index

    def swap_remove(self, index):  # Problem 37
        self.check_index(index, self.size)
        removed = self.storage[index]
        self.storage[index] = self.storage[self.size - 1]
        self.storage[self.size - 1] = None
        self.size -= 1
        return removed

    def remove_indexes(self, sorted_indexes):  # Problem 40
        listed = 0  # position in sorted_indexes of the next index to skip
        write = 0
        moved = 0
        for read in range(self.size):
            if listed < len(sorted_indexes) and sorted_indexes[listed] == read:
                listed += 1
                continue
            if write != read:
                self.storage[write] = self.storage[read]
                moved += 1
            write += 1
        for slot in range(write, self.size):
            self.storage[slot] = None
        self.size = write
        return moved

    def to_array(self):
        items = []
        for index in range(self.size):
            items.append(self.storage[index])
        return items


def dynamic_array_of(values, capacity=4):
    """Test helper: a DynamicArray with the given capacity that holds the given values."""
    array = DynamicArray(capacity)
    for value in values:
        array.push(value)
    return array


# ---- 01 Slot address ------------------------------------------------------------------------------------
# Approach: slots sit side by side, all the same width, so slot `index` starts at start + width * index. One multiplication
# and one addition: that is why reading a[i] is O(1).
def slot_address(start_address, slot_size, index):
    return start_address + slot_size * index


assert slot_address(1000, 4, 3) == 1012 and slot_address(2000, 8, 0) == 2000


# ---- 02 Is the index valid ---------------------------------------------------------------------------
# Approach: valid only for a WHOLE number from 0 up to size - 1. Negative numbers, `size` itself, fractions, NaN and text are
# invalid. (Python lists would accept -1; the problem does not.)
def is_valid_index(size, index):
    return is_whole_number(index) and 0 <= index < size


assert is_valid_index(5, 4) is True and is_valid_index(5, 5) is False and is_valid_index(0, 0) is False
assert is_valid_index(5, -1) is False and is_valid_index(5, 1.5) is False and is_valid_index(5, float("nan")) is False and is_valid_index(5, "2") is False
assert is_valid_index(5, 2.0) is True and is_valid_index(5, True) is False and is_valid_index(5, None) is False


# ---- 03 Wrap around the ring ----------------------------------------------------------------------------
# Approach: the item `offset` places after the oldest sits at (start + offset) % capacity: the remainder brings an index past the
# last slot back round to slot 0.
def ring_index(start, offset, capacity):
    return (start + offset) % capacity


assert ring_index(2, 3, 4) == 1 and ring_index(0, 0, 5) == 0 and ring_index(3, 1, 4) == 0 and ring_index(1, 8, 4) == 1


# ---- 04 Count the shifts ----------------------------------------------------------------------------------
# Approach: inserting at `index` slides every item from `index` to the end (size - index of them). Removing slides every item AFTER
# it (size - 1 - index).
def shifts_to_insert(size, index):
    return size - index


def shifts_to_remove(size, index):
    return size - 1 - index


assert shifts_to_insert(10, 3) == 7 and shifts_to_insert(10, 10) == 0 and shifts_to_remove(10, 3) == 6 and shifts_to_remove(10, 9) == 0


# ---- 05 Double the capacity ---------------------------------------------------------------------------
# Approach: twice the old capacity, with one trap: 0 * 2 is 0, so an array created with capacity 0 would never grow. Let 0 become 1.
def next_capacity(capacity):
    return 1 if capacity == 0 else capacity * 2


assert next_capacity(4) == 8 and next_capacity(0) == 1 and next_capacity(1) == 2


# ---- 06 Capacity after pushes ----------------------------------------------------------------------------
# Approach: you only need two numbers, not a real array. A push finds the array full when size == capacity; then the capacity
# doubles first. Simulate the pushes.
def capacity_after_pushes(start_capacity, pushes):
    capacity = start_capacity
    size = 0
    for _ in range(pushes):
        if size == capacity:
            capacity = next_capacity(capacity)
        size += 1
    return capacity


assert capacity_after_pushes(1, 9) == 16 and capacity_after_pushes(4, 4) == 4 and capacity_after_pushes(4, 5) == 8 and capacity_after_pushes(0, 0) == 0
assert capacity_after_pushes(0, 1) == 1 and capacity_after_pushes(0, 5) == 8


# ---- 07 Static array: get and set -----------------------------------------------------------------------
# Approach: all slots exist from the start (like an array in C), so the valid indexes are 0 .. capacity - 1. A bad index raises and
# changes nothing; slots nobody has written hold None (JavaScript null).
class StaticArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.slots = [None] * capacity

    def check_index(self, index):
        if not is_whole_number(index) or index < 0 or index >= self.capacity:
            raise IndexError("index " + str(index) + " is outside 0.." + str(self.capacity - 1))

    def get(self, index):
        self.check_index(index)
        return self.slots[int(index)]

    def set(self, index, value):
        self.check_index(index)
        self.slots[int(index)] = value


row = StaticArray(3)
row.set(1, "x")
assert row.get(1) == "x" and row.get(0) is None
for bad_index in (3, -1, 1.5, "1"):
    try:
        row.get(bad_index)
        raise AssertionError("expected an IndexError for " + repr(bad_index))
    except IndexError:
        pass
try:
    row.set(3, "y")
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
assert row.slots == [None, "x", None]


# ---- 08 Fixed array: push and pop ------------------------------------------------------------------------
# Approach: the array fills from the front. push stores in the first spare slot and answers True, or False when full (a fixed array
# cannot grow). pop returns the last item (None when empty) and also clears the vacated slot.
class FixedArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.slots = [None] * capacity
        self.size = 0

    def push(self, value):
        if self.size == self.capacity:
            return False
        self.slots[self.size] = value
        self.size += 1
        return True

    def pop(self):
        if self.size == 0:
            return None
        self.size -= 1
        last = self.slots[self.size]
        self.slots[self.size] = None
        return last


seats = FixedArray(2)
assert [seats.push("a"), seats.push("b"), seats.push("c")] == [True, True, False]
assert [seats.pop(), seats.pop(), seats.pop()] == ["b", "a", None] and seats.slots == [None, None] and FixedArray(0).push("x") is False


# ---- 09 Flat index of a grid cell ------------------------------------------------------------------------
# Approach: the grid is stored row after row, so all the complete rows before this one take row * columns slots; add the column.
def flat_index(row, column, columns):
    return row * columns + column


assert flat_index(2, 1, 4) == 9 and flat_index(0, 3, 4) == 3


# ---- 10 Row and column of a flat index -----------------------------------------------------------------
# Approach: the other way round: integer division tells how many complete rows come before, the remainder tells the position inside the row.
def row_and_column(flat_index, columns):
    return {"row": flat_index // columns, "column": flat_index % columns}


assert row_and_column(9, 4) == {"row": 2, "column": 1} and row_and_column(3, 4) == {"row": 0, "column": 3} and row_and_column(0, 4) == {"row": 0, "column": 0}


# ---- 11 Copy into a bigger block ----------------------------------------------------------------------
# Approach: a NEW block of new_capacity slots (all None), then copy the first `size` slots one by one with a loop (no slicing). The
# slots after `size` of the old block are leftovers, so they are not copied. A block too small for the items would lose them: raise.
def copy_to_bigger_block(block, size, new_capacity):
    if new_capacity < size:
        raise IndexError("capacity " + str(new_capacity) + " cannot hold " + str(size) + " items")
    new_block = [None] * new_capacity
    for index in range(size):
        new_block[index] = block[index]
    return new_block


old_block = ["a", "b", "old", "old"]
assert copy_to_bigger_block(old_block, 2, 5) == ["a", "b", None, None, None] and old_block == ["a", "b", "old", "old"]
same_size = [1, 2, 3]
assert copy_to_bigger_block(same_size, 3, 3) == [1, 2, 3] and copy_to_bigger_block(same_size, 3, 3) is not same_size
try:
    copy_to_bigger_block(same_size, 3, 2)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass


# ---- 12 DynamicArray: get and set --------------------------------------------------------------------------
# Approach: (the code is DynamicArray.get and .set above.) call check_index with the RIGHT limit: self.size, not the capacity. A spare slot
# (an index at or past size) holds no item, so reading or writing it is an error.
list_abc = dynamic_array_of(["a", "b", "c"], 4)
assert list_abc.get(1) == "b"
try:
    list_abc.get(3)
    raise AssertionError("slot 3 is spare")
except IndexError:
    pass
list_abc.set(0, "z")
assert list_abc.get(0) == "z" and list_abc.to_array() == ["z", "b", "c"]
try:
    list_abc.set(-1, "q")
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
assert list_abc.to_array() == ["z", "b", "c"]


# ---- 13 DynamicArray: resize --------------------------------------------------------------------------
# Approach: (the code is DynamicArray.resize above.) a smaller capacity than size would lose items, so raise and change nothing (shrinking to
# exactly size is fine). Otherwise create a new block of new_capacity slots, copy the `size` items slot by slot, and make it the
# array's block: storage and capacity change, size and the items stay the same.
resized = dynamic_array_of(["a", "b"], 2)
resized.resize(5)
assert resized.capacity == 5 and resized.size == 2 and resized.to_array() == ["a", "b"] and len(resized.storage) == 5 and resized.resize_count == 1
try:
    resized.resize(1)
    raise AssertionError("2 items do not fit in 1 slot")
except IndexError:
    pass
assert resized.capacity == 5 and resized.resize_count == 1
resized.resize(2)
assert resized.capacity == 2 and resized.to_array() == ["a", "b"]


# ---- 14 DynamicArray: push ----------------------------------------------------------------------------
# Approach: (the code is DynamicArray.push above.) grow BEFORE writing, never after, and never when there is room: if size == capacity, resize to
# double (1 when the capacity is 0); then write into the first spare slot and add 1 to size.
growing = DynamicArray(1)
for value in (10, 20, 30):
    growing.push(value)
assert growing.to_array() == [10, 20, 30] and growing.capacity == 4 and growing.resize_count == 2
empty_start = DynamicArray(0)
empty_start.push("x")
assert empty_start.capacity == 1 and empty_start.to_array() == ["x"]


# ---- 15 DynamicArray: pop -------------------------------------------------------------------------------
# Approach: (the code is DynamicArray.pop above.) take the last item, set the vacated slot back to None (no stale value in the spare part
# of the block) and lower size. An empty array returns None and changes nothing; the capacity never changes.
popping = dynamic_array_of([4, 5, 6], 4)
assert popping.pop() == 6 and popping.to_array() == [4, 5] and popping.storage[2] is None and popping.capacity == 4
assert DynamicArray().pop() is None and DynamicArray().size == 0
assert [popping.pop(), popping.pop(), popping.pop()] == [5, 4, None] and popping.size == 0


# ---- 16 Count the copies ---------------------------------------------------------------------------------
# Approach: every time a push finds the array full, the resize copies every stored item (size of them) into the bigger block. Add
# those up while simulating the pushes; writing the new item is not a copy. This total is the cost that doubling keeps small.
def copies_while_growing(pushes, start_capacity):
    capacity = start_capacity
    size = 0
    copies = 0
    for _ in range(pushes):
        if size == capacity:
            copies += size
            capacity = next_capacity(capacity)
        size += 1
    return copies


assert copies_while_growing(10, 1) == 15 and copies_while_growing(5, 4) == 4 and copies_while_growing(3, 4) == 0 and copies_while_growing(0, 0) == 0
assert copies_while_growing(1000000, 1) < 2 * 1000000  # doubling keeps the total below 2 copies per push


# ---- 17 Which pushes trigger a resize -----------------------------------------------------------------------
# Approach: push number p (counting from 1) finds the array full when the items already stored (p - 1) equal the capacity. Record
# those push numbers while simulating: they get further and further apart.
def resizing_pushes(start_capacity, pushes):
    capacity = start_capacity
    resizing = []
    for push_number in range(1, pushes + 1):
        if push_number - 1 == capacity:
            resizing.append(push_number)
            capacity = next_capacity(capacity)
    return resizing


assert resizing_pushes(1, 10) == [2, 3, 5, 9] and resizing_pushes(4, 3) == [] and resizing_pushes(0, 5) == [1, 2, 3, 5] and resizing_pushes(0, 0) == []


# ---- 18 Shifts for front inserts ---------------------------------------------------------------------------
# Approach: inserting at index 0 slides ALL the items already stored: 0 for the first, 1 for the second, 2 for the third... The total
# after `count` inserts is 0 + 1 + ... + (count - 1) = count * (count - 1) / 2: it grows with the square of count, so front inserts do not scale.
def total_shifts_at_front(count):
    return count * (count - 1) // 2


assert total_shifts_at_front(4) == 6 and total_shifts_at_front(10) == 45 and total_shifts_at_front(0) == 0 and total_shifts_at_front(1) == 0
assert total_shifts_at_front(6) == sum(range(6))


# ---- 19 Fix the capacity bug ---------------------------------------------------------------------------
# Approach: (the fix is in DynamicArray.get and .set above.) the buggy version called check_index with self.capacity as the limit, so a spare slot
# looked valid: get(2) quietly returned None and set(3, 'x') wrote into a spare slot without changing size, losing the data. The
# limit must be self.size, the number of ITEMS.
buggy_fix = dynamic_array_of(["a", "b"], 4)
for action in (lambda: buggy_fix.get(2), lambda: buggy_fix.set(3, "x")):
    try:
        action()
        raise AssertionError("a spare slot is not a valid index")
    except IndexError:
        pass
assert buggy_fix.to_array() == ["a", "b"] and buggy_fix.storage == ["a", "b", None, None]


# ---- 20 Predict the state ---------------------------------------------------------------------------
# Approach: trace by hand. capacity 2: push a, b (full); push c: grow to 4 [a b c _]; insertAt(1, x): [a x b c], full; insertAt(4, z):
# grow to 8, append: [a x b c z _ _ _]; removeAt(0): [x b c z _ _ _ _]; pop: removes z; push y: [x b c y _ _ _ _]. Size 4, capacity 8.
def run_sequence():
    array = DynamicArray(2)
    array.push("a")
    array.push("b")
    array.push("c")
    array.insert_at(1, "x")
    array.insert_at(4, "z")
    array.remove_at(0)
    array.pop()
    array.push("y")
    return array


def predict_state():
    return {"size": 4, "capacity": 8, "storage": ["x", "b", "c", "y", None, None, None, None]}


final_array = run_sequence()
assert predict_state() == {"size": final_array.size, "capacity": final_array.capacity, "storage": final_array.storage}


# ---- 21 DynamicArray: insert at an index ----------------------------------------------------------------
# Approach: (the code is DynamicArray.insert_at above.) valid positions are 0 to size (size means "append"); reject anything else BEFORE changing
# anything. If the array is full, grow first. Then slide from the BACK (so no item is overwritten before it has moved) and write the value.
inserting = dynamic_array_of(["A", "B", "C"], 4)
inserting.insert_at(1, "X")
assert inserting.to_array() == ["A", "X", "B", "C"] and inserting.size == 4 and inserting.capacity == 4
inserting.insert_at(4, "Z")
assert inserting.to_array() == ["A", "X", "B", "C", "Z"] and inserting.size == 5 and inserting.capacity == 8
before_bad = inserting.to_array()
try:
    inserting.insert_at(9, "Q")
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
assert inserting.to_array() == before_bad and inserting.capacity == 8
inserting.insert_at(0, "front")
assert inserting.to_array() == ["front", "A", "X", "B", "C", "Z"]


# ---- 22 DynamicArray: remove at an index ---------------------------------------------------------------
# Approach: (the code is DynamicArray.remove_at above.) valid indexes are 0 to size - 1. Save the item, slide every later item one slot left to close
# the gap, set the slot that was last in use back to None, and lower size. The capacity does not change.
removing = dynamic_array_of(["A", "X", "B", "C"], 4)
assert removing.remove_at(1) == "X" and removing.to_array() == ["A", "B", "C"] and removing.storage[3] is None
assert removing.remove_at(2) == "C" and removing.to_array() == ["A", "B"]
try:
    removing.remove_at(5)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
assert removing.to_array() == ["A", "B"] and removing.capacity == 4 and removing.remove_at(0) == "A" and removing.remove_at(0) == "B" and removing.size == 0


# ---- 23 Search only the used part ---------------------------------------------------------------------
# Approach: (the code is DynamicArray.index_of above.) walk the first `size` slots only; spare slots are not part of the array, so asking for
# None in an array that does not contain it must give -1.
searching = dynamic_array_of(["a", "b", "c"], 8)
assert searching.index_of("c") == 2 and searching.index_of("z") == -1 and searching.index_of(None) == -1
searching.push(None)
assert searching.index_of(None) == 3 and dynamic_array_of(["x", "x"]).index_of("x") == 0


# ---- 24 Ensure capacity --------------------------------------------------------------------------------
# Approach: (the code is DynamicArray.ensure_capacity above.) already big enough: do nothing at all (no resize, same block). Otherwise double the
# current capacity (0 becomes 1) until it reaches the minimum, and call resize EXACTLY ONCE with that value, so one call adds at most 1 to
# resize_count (growing step by step would copy the items again and again).
ensured = DynamicArray(4)
ensured.ensure_capacity(10)
assert ensured.capacity == 16 and ensured.resize_count == 1
block_before = ensured.storage
ensured.ensure_capacity(3)
assert ensured.capacity == 16 and ensured.resize_count == 1 and ensured.storage is block_before
zero_start = DynamicArray(0)
zero_start.ensure_capacity(5)
assert zero_start.capacity == 8 and zero_start.resize_count == 1
zero_start.ensure_capacity(0)
assert zero_start.resize_count == 1


# ---- 25 Copy without sharing ---------------------------------------------------------------------------
# Approach: (the code is DynamicArray.copy above.) a new DynamicArray with the same capacity whose OWN block is filled slot by slot, then the same size.
# Copying the reference to the block would make both arrays use one block (a classic bug). Spare slots of the copy are None.
original = dynamic_array_of(["a", "b"], 4)
twin = original.copy()
twin.set(0, "z")
twin.push("c")
assert original.to_array() == ["a", "b"] and twin.to_array() == ["z", "b", "c"]
assert twin.storage is not original.storage and twin.capacity == 4 and original.storage == ["a", "b", None, None]
twin.insert_at(0, "front")
twin.push("grow")
assert original.to_array() == ["a", "b"] and original.capacity == 4

# ---- 26 Typed array wrap-around ----------------------------------------------------------------------
# Approach: an Int8Array is a true static array of signed bytes (-128..127); a value that does not fit wraps around modulo 256 instead
# of raising. Python has no Int8Array, so apply the same rule by hand: shift by 128, take the remainder (Python's % is never
# negative for a positive divisor), shift back. A fractional value is cut towards zero first, and NaN or infinity becomes 0, as in JavaScript.
def int8_slots(values):
    slots = [0] * len(values)  # new Int8Array(n): every slot starts at 0
    for index in range(len(values)):
        number = values[index]
        if isinstance(number, float) and (number != number or number in (float("inf"), float("-inf"))):
            number = 0
        slots[index] = (int(number) + 128) % 256 - 128
    return slots


assert int8_slots([1, 127, 128, 200, -129, 300]) == [1, 127, -128, -56, 127, 44] and int8_slots([]) == []
assert int8_slots([-128, 255, 256, -256, 3.9, -3.9]) == [-128, -1, 0, 0, 3, -3]


# ---- 27 Remove all matches from a DynamicArray -------------------------------------------------------------
# Approach: (the code is DynamicArray.remove_all above.) one pass: a READ index walks every item; each item that is not a match is copied to the
# next free WRITE position. Calling remove_at once per match would slide the tail again and again. At the end the slots that became spare
# are cleared and size is set; the number removed is the difference between the old size and the write position.
many_ones = dynamic_array_of([1, 2, 1, 3, 1], 8)
assert many_ones.remove_all(1) == 3 and many_ones.to_array() == [2, 3] and many_ones.storage[2:5] == [None, None, None] and many_ones.capacity == 8
assert many_ones.remove_all(9) == 0 and many_ones.to_array() == [2, 3]
assert dynamic_array_of([5, 5, 5]).remove_all(5) == 3 and dynamic_array_of([]).remove_all(5) == 0
mixed = dynamic_array_of([1, True, 1], 4)
assert mixed.remove_all(1) == 2 and mixed.to_array() == [True]  # strict equality: 1 === true is false


# ---- 28 Zeros to the back ---------------------------------------------------------------------------
# Approach: (the code is DynamicArray.zeros_to_back above.) one pass with a write position: copy every non-zero item to the next write slot. What is
# left of the USED part (from the write position to size) becomes zeros; the zero count is size - write. Slots beyond size and size itself
# are not touched.
zeros_list = dynamic_array_of([0, 1, 0, 3, 12], 8)
assert zeros_list.zeros_to_back() == 2 and zeros_list.to_array() == [1, 3, 12, 0, 0] and zeros_list.storage[5:] == [None, None, None]
assert dynamic_array_of([4, 5]).zeros_to_back() == 0 and dynamic_array_of([0, 0]).zeros_to_back() == 2 and dynamic_array_of([]).zeros_to_back() == 0


# ---- 29 Grid stored in one row -----------------------------------------------------------------------
# Approach: the cell for (row, column) is at row * columns + column. Check the row and the column SEPARATELY: a column equal to `columns`
# would otherwise point at the first cell of the next row and quietly return the wrong cell.
class Grid:
    def __init__(self, rows, columns, fill_value):
        self.rows = rows
        self.columns = columns
        self.cells = [fill_value] * (rows * columns)

    def check_cell(self, row, column):
        if not is_whole_number(row) or row < 0 or row >= self.rows:
            raise IndexError("row " + str(row) + " is outside 0.." + str(self.rows - 1))
        if not is_whole_number(column) or column < 0 or column >= self.columns:
            raise IndexError("column " + str(column) + " is outside 0.." + str(self.columns - 1))

    def get(self, row, column):
        self.check_cell(row, column)
        return self.cells[int(row) * self.columns + int(column)]

    def set(self, row, column, value):
        self.check_cell(row, column)
        self.cells[int(row) * self.columns + int(column)] = value

    def to_rows(self):
        result = []
        for row in range(self.rows):
            line = []
            for column in range(self.columns):
                line.append(self.cells[row * self.columns + column])
            result.append(line)
        return result


grid = Grid(2, 3, 0)
grid.set(1, 2, "x")
assert grid.get(1, 2) == "x" and grid.cells[5] == "x" and grid.to_rows() == [[0, 0, 0], [0, 0, "x"]]
for bad_row, bad_column in ((0, 3), (2, 0), (-1, 0), (0, -1), (0.5, 0)):
    try:
        grid.get(bad_row, bad_column)
        raise AssertionError("expected an IndexError for " + repr((bad_row, bad_column)))
    except IndexError:
        pass
try:
    grid.set(0, 3, "oops")  # index 3 exists in the flat array, but column 3 does not
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
assert grid.cells[3] == 0


# ---- 30 Ring buffer: keep the last N ---------------------------------------------------------------------
# Approach: `start` is the slot of the oldest item and `size` is how many items it holds. While there is room, store at slot
# (start + size) % capacity. When full, overwrite the OLDEST item: remember it, store the new value in its slot, move start one step
# forward (wrapping with %) and return the item thrown away. Nothing slides, so every add is O(1). get(offset) reads slot
# (start + offset) % capacity for offset 0 .. size - 1.
class RingBuffer:
    def __init__(self, capacity):
        self.capacity = capacity
        self.storage = [None] * capacity
        self.start = 0
        self.size = 0

    def add(self, value):
        if self.size < self.capacity:
            self.storage[(self.start + self.size) % self.capacity] = value
            self.size += 1
            return None
        evicted = self.storage[self.start]
        self.storage[self.start] = value
        self.start = (self.start + 1) % self.capacity
        return evicted

    def get(self, offset):
        if not is_whole_number(offset) or offset < 0 or offset >= self.size:
            raise IndexError("offset " + str(offset) + " is outside 0.." + str(self.size - 1))
        return self.storage[(self.start + int(offset)) % self.capacity]

    def resize(self, new_capacity):  # Problem 43
        if not is_whole_number(new_capacity) or new_capacity < 1:
            raise IndexError("capacity must be a whole number of at least 1")
        keep = min(self.size, new_capacity)  # when it shrinks, only the NEWEST items survive
        skipped = self.size - keep  # the oldest ones are dropped
        new_storage = [None] * new_capacity
        for index in range(keep):  # logical order, oldest first, starting at slot 0
            new_storage[index] = self.storage[(self.start + skipped + index) % self.capacity]
        self.storage = new_storage
        self.capacity = new_capacity
        self.start = 0
        self.size = keep

    def to_array(self):
        items = []
        for offset in range(self.size):
            items.append(self.storage[(self.start + offset) % self.capacity])
        return items


ring = RingBuffer(3)
assert [ring.add(1), ring.add(2), ring.add(3), ring.add(4)] == [None, None, None, 1]
assert ring.to_array() == [2, 3, 4] and ring.get(0) == 2 and ring.get(2) == 4 and ring.storage == [4, 2, 3] and ring.start == 1
try:
    ring.get(3)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
one_slot = RingBuffer(1)
assert one_slot.add("a") is None and one_slot.add("b") == "a" and one_slot.to_array() == ["b"]


# ---- 31 Merge two sorted DynamicArrays ---------------------------------------------------------------
# Approach: keep one read position in each input and always take the smaller current item (on a tie take from `first`); when one input is
# used up, take what is left of the other. The final size is known, so create the result with capacity first.size + second.size: it never
# has to resize (resize_count stays 0). The inputs are only read.
def merge_sorted_arrays(first, second):
    merged = DynamicArray(first.size + second.size)
    i = 0
    j = 0
    while i < first.size and j < second.size:
        if second.get(j) < first.get(i):
            merged.push(second.get(j))
            j += 1
        else:
            merged.push(first.get(i))
            i += 1
    while i < first.size:
        merged.push(first.get(i))
        i += 1
    while j < second.size:
        merged.push(second.get(j))
        j += 1
    return merged


merged = merge_sorted_arrays(dynamic_array_of([1, 4, 9]), dynamic_array_of([2, 4, 10]))
assert merged.to_array() == [1, 2, 4, 4, 9, 10] and merged.capacity == 6 and merged.resize_count == 0
assert merge_sorted_arrays(dynamic_array_of([]), dynamic_array_of([5])).to_array() == [5]
assert merge_sorted_arrays(dynamic_array_of([]), dynamic_array_of([])).to_array() == [] and merge_sorted_arrays(dynamic_array_of([7]), dynamic_array_of([])).to_array() == [7]
left_in = dynamic_array_of([1, 3])
merge_sorted_arrays(left_in, dynamic_array_of([2]))
assert left_in.to_array() == [1, 3]


# ---- 32 Shrink when mostly empty ---------------------------------------------------------------------
# Approach: (the code is DynamicArray.pop_and_shrink above.) pop the last item (an empty array returns None and changes nothing); then if the array is
# a QUARTER full or less (size * 4 <= capacity) and the capacity is above 4, halve the capacity with resize, never below 4. Shrinking at a
# quarter full, not at half full, leaves room to grow again without an immediate resize.
shrinking = dynamic_array_of([1, 2, 3, 4, 5], 16)
capacities = []
for _ in range(4):
    shrinking.pop_and_shrink()
    capacities.append(shrinking.capacity)
assert capacities == [8, 8, 4, 4] and shrinking.to_array() == [1]
assert DynamicArray(16).pop_and_shrink() is None and DynamicArray(16).capacity == 16


# ---- 33 Compare growth policies -----------------------------------------------------------------------
# Approach: start at capacity 1 and simulate the pushes once per rule. A push that finds the array full copies every stored item (size of
# them) and then grows by the rule: +1, +10, or doubling. Add up the copies. Only doubling keeps push amortized O(1): the others copy a
# number of items that grows with the square of the pushes.
def copies_with_rule(pushes, grow):
    capacity = 1
    size = 0
    copies = 0
    for _ in range(pushes):
        if size == capacity:
            copies += size
            capacity = grow(capacity)
        size += 1
    return copies


def compare_growth_costs(pushes):
    return {
        "plusOne": copies_with_rule(pushes, lambda capacity: capacity + 1),
        "plusTen": copies_with_rule(pushes, lambda capacity: capacity + 10),
        "doubling": copies_with_rule(pushes, lambda capacity: capacity * 2),
    }


assert compare_growth_costs(5) == {"plusOne": 10, "plusTen": 1, "doubling": 7}
assert compare_growth_costs(20) == {"plusOne": 190, "plusTen": 12, "doubling": 31}
assert compare_growth_costs(1000) == {"plusOne": 499500, "plusTen": 49600, "doubling": 1023}
assert compare_growth_costs(0) == {"plusOne": 0, "plusTen": 0, "doubling": 0}


# ---- 34 Worst push and total cost -----------------------------------------------------------------------
# Approach: a push costs 1 (the write) plus the items copied if it triggered a resize. Start at capacity 1, double when full, and keep the
# largest single cost and the running total. The worst push grows with the array, while the total stays below 3 times the number of pushes:
# amortized O(1) is not the same as "every push is O(1)".
def push_cost_profile(pushes):
    capacity = 1
    size = 0
    worst = 0
    total = 0
    for _ in range(pushes):
        cost = 1
        if size == capacity:
            cost += size
            capacity *= 2
        size += 1
        worst = max(worst, cost)
        total += cost
    return {"worst": worst, "total": total}


assert push_cost_profile(9) == {"worst": 9, "total": 24} and push_cost_profile(1) == {"worst": 1, "total": 1} and push_cost_profile(0) == {"worst": 0, "total": 0}
assert push_cost_profile(1000)["total"] < 3 * 1000


# ---- 35 A rotating view -----------------------------------------------------------------------------
# Approach: keep the items where they are and remember `offset`, the physical slot of logical index 0. rotate_left(steps) only changes
# the offset: (offset + steps) % length. Python's % is never negative for a positive length, so negative steps (rotating right) and steps
# beyond the length work without extra care (JavaScript's -1 % 5 is -1, which is why the problem warns about it). An empty view ignores rotation.
class RotatedArray:
    def __init__(self, items):
        self.items = []
        for item in items:
            self.items.append(item)
        self.offset = 0

    def rotate_left(self, steps):
        if len(self.items) == 0:
            return
        self.offset = (self.offset + steps) % len(self.items)

    def get(self, index):
        if not is_whole_number(index) or index < 0 or index >= len(self.items):
            raise IndexError("index " + str(index) + " is outside 0.." + str(len(self.items) - 1))
        return self.items[(self.offset + int(index)) % len(self.items)]

    def to_array(self):
        result = []
        for index in range(len(self.items)):
            result.append(self.items[(self.offset + index) % len(self.items)])
        return result


view = RotatedArray([1, 2, 3, 4, 5])
view.rotate_left(2)
assert view.to_array() == [3, 4, 5, 1, 2] and view.items == [1, 2, 3, 4, 5]
view.rotate_left(-1)
assert view.to_array() == [2, 3, 4, 5, 1] and view.get(0) == 2
view.rotate_left(12)
assert view.to_array() == [4, 5, 1, 2, 3]
RotatedArray([]).rotate_left(3)
try:
    view.get(5)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass


# ---- 36 Insert into a sorted DynamicArray ---------------------------------------------------------------
# Approach: (the code is DynamicArray.insert_sorted above.) scan from the front for the first item GREATER than the value; insert there with the kit's
# insert_at (it does the sliding), or append when no item is greater. A value equal to existing items goes after them.
sorted_list = dynamic_array_of([10, 20, 30], 8)
assert sorted_list.insert_sorted(25) == 2 and sorted_list.to_array() == [10, 20, 25, 30]
assert sorted_list.insert_sorted(20) == 2 and sorted_list.to_array() == [10, 20, 20, 25, 30]
assert sorted_list.insert_sorted(99) == 5 and sorted_list.to_array()[-1] == 99 and sorted_list.insert_sorted(1) == 0 and sorted_list.to_array()[0] == 1


# ---- 37 Swap remove ---------------------------------------------------------------------------------
# Approach: (the code is DynamicArray.swap_remove above.) when the order does not matter there is a faster way: take the item at `index`, fill the hole
# with the LAST item, clear the last slot and lower size. Nothing else moves, so the cost does not depend on the size (remove_at slides n - index items).
swapping = dynamic_array_of(["A", "B", "C", "D"], 4)
assert swapping.swap_remove(1) == "B" and swapping.to_array() == ["A", "D", "C"] and swapping.storage[3] is None
assert swapping.swap_remove(2) == "C" and swapping.to_array() == ["A", "D"]
try:
    swapping.swap_remove(5)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
assert swapping.swap_remove(0) == "A" and swapping.to_array() == ["D"] and swapping.swap_remove(0) == "D" and swapping.size == 0


# ---- 38 First free run ---------------------------------------------------------------------------------
# Approach: scan the memory ONCE, counting the length of the current run of free (None) cells; a used cell resets it to 0. The moment the
# run reaches `needed`, the run started at index - needed + 1. This is how an allocator finds room for a new block.
def first_free_run(memory, needed):
    run = 0
    for index in range(len(memory)):
        if memory[index] is None:
            run += 1
            if run == needed:
                return index - needed + 1
        else:
            run = 0
    return -1


ram = ["A", "A", None, None, "B", None, None, None]
assert first_free_run(ram, 2) == 2 and first_free_run(ram, 3) == 5 and first_free_run(ram, 4) == -1 and first_free_run([], 1) == -1 and first_free_run([None], 1) == 0


# ---- 39 Array view without copying --------------------------------------------------------------------
# Approach: a view holds a REFERENCE to a shared storage block plus a start position and a length, so a slice is just a new view of the same
# block (start + from, length to - from): no item is copied. Positions are relative to the view; writes through one view show up in every
# view of that block. get/set accept 0 .. length - 1; slice needs 0 <= from <= to <= length. (`from` is a Python keyword, so the parameter is `from_`.)
class ArrayView:
    def __init__(self, storage, start, length):
        self.storage = storage
        self.start = start
        self.length = length

    def check_index(self, index):
        if not is_whole_number(index) or index < 0 or index >= self.length:
            raise IndexError("index " + str(index) + " is outside 0.." + str(self.length - 1))

    def get(self, index):
        self.check_index(index)
        return self.storage[self.start + int(index)]

    def set(self, index, value):
        self.check_index(index)
        self.storage[self.start + int(index)] = value

    def slice(self, from_, to):
        if not is_whole_number(from_) or not is_whole_number(to) or from_ < 0 or from_ > to or to > self.length:
            raise IndexError("range " + str(from_) + ".." + str(to) + " is outside 0.." + str(self.length))
        return ArrayView(self.storage, self.start + int(from_), int(to) - int(from_))

    def to_array(self):
        items = []
        for index in range(self.length):
            items.append(self.storage[self.start + index])
        return items


block = [10, 20, 30, 40, 50]
whole = ArrayView(block, 0, 5)
middle = whole.slice(1, 4)
assert middle.to_array() == [20, 30, 40] and middle.storage is block
middle.set(0, 99)
assert block[1] == 99 and whole.get(1) == 99 and middle.slice(1, 3).to_array() == [30, 40]
for bad in (lambda: middle.get(3), lambda: middle.set(-1, 0), lambda: middle.slice(2, 1), lambda: middle.slice(0, 4), lambda: middle.slice(-1, 2)):
    try:
        bad()
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass
assert middle.slice(2, 2).to_array() == [] and block == [10, 99, 30, 40, 50]


# ---- 40 Remove many indexes in one pass -------------------------------------------------------------------
# Approach: (the code is DynamicArray.remove_indexes above.) walk every position with a READ index; skip positions that are in the list (it is sorted, so a
# single pointer into it is enough); copy the others to the next WRITE position, counting those that landed in a different slot than before.
# Then clear the spare slots and set size. One pass, instead of sliding the tail once per removed item.
many = dynamic_array_of(["a", "b", "c", "d", "e", "f"], 8)
assert many.remove_indexes([1, 3]) == 3 and many.to_array() == ["a", "c", "e", "f"] and many.storage[4:] == [None] * 4
assert many.remove_indexes([]) == 0 and many.to_array() == ["a", "c", "e", "f"]
assert many.remove_indexes([2, 3]) == 0 and many.to_array() == ["a", "c"] and many.remove_indexes([0, 1]) == 0 and many.size == 0


# ---- 41 Rotate by cycles ---------------------------------------------------------------------------------
# Approach: the item at slot i belongs at slot (i + k) % n, where k is steps reduced to 0 .. n - 1 (Python's % also turns negative steps, which
# rotate left, into the matching right rotation). Carry the item from slot s, drop it at (s + k) % n, pick up the item that was there and
# continue until you are back at s: one CYCLE. If it ends before all n items are placed, start another at s + 1. There are gcd(n, k) cycles and
# every slot is written exactly once, so the writes total n (0 when k is 0 or the array is empty). Only one carried item is held.
def rotate_right_by_cycles(items, steps):
    n = len(items)
    if n == 0:
        return 0
    k = steps % n
    if k == 0:
        return 0
    writes = 0
    cycle_start = 0
    while writes < n:
        slot = cycle_start
        carried = items[slot]
        while True:
            target = (slot + k) % n
            items[target], carried = carried, items[target]
            writes += 1
            slot = target
            if slot == cycle_start:
                break
        cycle_start += 1
    return writes


rot_a = [1, 2, 3, 4, 5, 6]
assert rotate_right_by_cycles(rot_a, 2) == 6 and rot_a == [5, 6, 1, 2, 3, 4]
rot_b = [1, 2, 3, 4, 5]
assert rotate_right_by_cycles(rot_b, 2) == 5 and rot_b == [4, 5, 1, 2, 3]
rot_c = [1, 2, 3]
assert rotate_right_by_cycles(rot_c, 3) == 0 and rot_c == [1, 2, 3]
rot_d = [1, 2, 3, 4, 5]
assert rotate_right_by_cycles(rot_d, -1) == 5 and rot_d == [2, 3, 4, 5, 1] and rotate_right_by_cycles([], 4) == 0


# ---- 42 Gap buffer text editor -------------------------------------------------------------------------
# Approach: one array with an empty GAP at the cursor: the text before the cursor is at the start, the text after it at the end, the unused slots
# between them are the gap (gap_start is the cursor position, gap_end the index of the first character after the gap). Typing fills the gap
# (no sliding). When the gap is empty, insert first doubles the array and moves the text after the cursor to the end of the new array.
# Moving the cursor moves the gap, sliding only as many characters as the cursor travelled: left, one character jumps over the gap each step;
# right, the mirror image. delete_before just moves gap_start back one slot, which "deletes" the character by making it part of the gap.
class GapBuffer:
    def __init__(self, capacity=4):
        self.storage = [None] * capacity
        self.gap_start = 0
        self.gap_end = capacity

    def text_length(self):
        return len(self.storage) - (self.gap_end - self.gap_start)

    def to_string(self):
        text = ""
        for index in range(self.gap_start):
            text += self.storage[index]
        for index in range(self.gap_end, len(self.storage)):
            text += self.storage[index]
        return text

    def grow_gap(self):
        old_capacity = len(self.storage)
        new_capacity = 1 if old_capacity == 0 else old_capacity * 2
        new_storage = [None] * new_capacity
        for index in range(self.gap_start):
            new_storage[index] = self.storage[index]  # the text before the cursor stays at the front
        right_length = old_capacity - self.gap_end
        for offset in range(right_length):
            new_storage[new_capacity - right_length + offset] = self.storage[self.gap_end + offset]  # after the cursor: to the back
        self.gap_end = new_capacity - right_length
        self.storage = new_storage

    def insert(self, character):
        if self.gap_start == self.gap_end:
            self.grow_gap()
        self.storage[self.gap_start] = character
        self.gap_start += 1

    def move_cursor(self, position):
        if not is_whole_number(position) or position < 0 or position > self.text_length():
            raise IndexError("cursor " + str(position) + " is outside 0.." + str(self.text_length()))
        position = int(position)
        while self.gap_start > position:  # move left: one character jumps over the gap
            self.gap_start -= 1
            self.gap_end -= 1
            self.storage[self.gap_end] = self.storage[self.gap_start]
        while self.gap_start < position:  # move right: the mirror image
            self.storage[self.gap_start] = self.storage[self.gap_end]
            self.gap_start += 1
            self.gap_end += 1

    def delete_before(self):
        if self.gap_start == 0:
            return None
        self.gap_start -= 1
        removed = self.storage[self.gap_start]
        self.storage[self.gap_start] = None
        return removed


editor = GapBuffer(4)
for letter in "abc":
    editor.insert(letter)
editor.move_cursor(1)
editor.insert("X")
assert editor.to_string() == "aXbc" and editor.text_length() == 4
assert editor.delete_before() == "X" and editor.to_string() == "abc"
editor.move_cursor(0)
assert editor.delete_before() is None
editor.move_cursor(3)
for letter in "def":
    editor.insert(letter)  # grows from 4 to 8 slots on the way
assert editor.to_string() == "abcdef" and len(editor.storage) == 8
editor.move_cursor(2)
editor.insert("-")
assert editor.to_string() == "ab-cdef" and editor.gap_start == 3
try:
    editor.move_cursor(8)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
tiny = GapBuffer(0)
tiny.insert("z")
assert tiny.to_string() == "z"


# ---- 43 Resize a ring buffer --------------------------------------------------------------------------
# Approach: (the code is RingBuffer.resize above.) copying the block slot by slot would keep the items in their PHYSICAL order, which is wrong once the
# ring has wrapped round (start would point into the middle). Copy the items in LOGICAL order (oldest first) into a new block starting at slot 0
# and set start to 0. If the new capacity is smaller than the number of items, skip the oldest ones and keep only the NEWEST. A capacity below 1 or
# not a whole number raises and changes nothing. Afterwards add keeps working with the new capacity.
wrapped = RingBuffer(3)
for number in (1, 2, 3, 4, 5):
    wrapped.add(number)
assert wrapped.storage == [4, 5, 3] and wrapped.start == 2
wrapped.resize(5)
assert wrapped.to_array() == [3, 4, 5] and wrapped.start == 0 and wrapped.storage == [3, 4, 5, None, None] and wrapped.capacity == 5
wrapped.add(6)
wrapped.add(7)
assert wrapped.to_array() == [3, 4, 5, 6, 7] and wrapped.add(8) == 3 and wrapped.to_array() == [4, 5, 6, 7, 8]
wrapped.resize(2)
assert wrapped.to_array() == [7, 8] and wrapped.capacity == 2 and wrapped.size == 2
before_state = (wrapped.storage[:], wrapped.start, wrapped.size, wrapped.capacity)
for bad_capacity in (0, -1, 2.5):
    try:
        wrapped.resize(bad_capacity)
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass
assert (wrapped.storage, wrapped.start, wrapped.size, wrapped.capacity) == before_state


# ---- 44 Grow a block in memory ---------------------------------------------------------------------------
# Approach: find the block (its start and length: one run of consecutive cells with its name). If the `extra_cells` cells right after it are all free and
# inside the memory, mark them with the id (in place) and return the block's start. Otherwise RELOCATE: find the first run of length + extra_cells
# free cells (the block's own cells do not count as free while it is copied), mark it, free the old cells and return the new start. If there is no
# such run, change nothing and return -1.
def grow_block(memory, id, extra_cells):
    start = 0
    while memory[start] != id:
        start += 1
    length = 0
    while start + length < len(memory) and memory[start + length] == id:
        length += 1
    end = start + length
    if end + extra_cells <= len(memory):
        room = True
        for index in range(end, end + extra_cells):
            if memory[index] is not None:
                room = False
        if room:
            for index in range(end, end + extra_cells):
                memory[index] = id
            return start
    needed = length + extra_cells
    new_start = first_free_run(memory, needed)  # Problem 38: the block's cells are not free, so they never count
    if new_start == -1:
        return -1
    for index in range(new_start, new_start + needed):
        memory[index] = id
    for index in range(start, end):
        memory[index] = None
    return new_start


memory_one = ["A", "A", None, None, "B", None, None, None]
assert grow_block(memory_one, "A", 2) == 0 and memory_one == ["A", "A", "A", "A", "B", None, None, None]
memory_two = ["A", "A", None, "B", None, None, None, None]
assert grow_block(memory_two, "A", 2) == 4 and memory_two == [None, None, None, "B", "A", "A", "A", "A"]
memory_three = ["A", "A", None, None, "B", None, None, None]
assert grow_block(memory_three, "A", 3) == -1 and memory_three == ["A", "A", None, None, "B", None, None, None]
memory_edge = [None, "A", "A"]
assert grow_block(memory_edge, "A", 1) == -1 and memory_edge == [None, "A", "A"]  # no room after, and the free cell before is too small
memory_move = [None, None, None, "A", "B"]
assert grow_block(memory_move, "A", 2) == 0 and memory_move == ["A", "A", "A", None, "B"]  # three free cells at the front fit the grown block
assert grow_block(["A", None, "B", None, None, None], "A", 2) == 3


# ---- 45 Chunked array -----------------------------------------------------------------------------------
# Approach: the items live in fixed-size chunks and a small list of them. When every chunk is full, push adds a NEW empty chunk and never copies or
# moves an existing chunk (a dynamic array copies everything when it grows). Item i lives in chunk i // chunk_size at slot i % chunk_size. The cost:
# the items are not contiguous, and every access does a division and a remainder.
class ChunkedArray:
    def __init__(self, chunk_size):
        self.chunk_size = chunk_size
        self.chunks = []
        self.size = 0

    def push(self, value):
        if self.size == len(self.chunks) * self.chunk_size:
            self.chunks.append([None] * self.chunk_size)
        self.chunks[self.size // self.chunk_size][self.size % self.chunk_size] = value
        self.size += 1

    def check_index(self, index):
        if not is_whole_number(index) or index < 0 or index >= self.size:
            raise IndexError("index " + str(index) + " is outside 0.." + str(self.size - 1))

    def get(self, index):
        self.check_index(index)
        return self.chunks[int(index) // self.chunk_size][int(index) % self.chunk_size]

    def set(self, index, value):
        self.check_index(index)
        self.chunks[int(index) // self.chunk_size][int(index) % self.chunk_size] = value

    def to_array(self):
        items = []
        for index in range(self.size):
            items.append(self.chunks[index // self.chunk_size][index % self.chunk_size])
        return items


chunked = ChunkedArray(4)
first_chunks = []
for number in range(10):
    chunked.push(number)
    if number == 3:
        first_chunks = chunked.chunks[:]
assert len(chunked.chunks) == 3 and [len([c for c in chunk if c is not None]) for chunk in chunked.chunks] == [4, 4, 2]
assert chunked.get(9) == 9 and chunked.to_array() == list(range(10)) and chunked.chunks[0] is first_chunks[0]  # the first chunk was never copied
chunked.set(0, "z")
assert chunked.get(0) == "z"
for bad_index in (10, -1, 1.5):
    try:
        chunked.get(bad_index)
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass


# ---- 46 Thrash test for shrink policies --------------------------------------------------------------------
# Approach: model the array with two numbers, capacity (starting at 4) and size. A push that finds the array full doubles the capacity (one resize) and then adds 1.
# A pop on an empty array does nothing; otherwise subtract 1 and then, if size * shrink_divisor <= capacity and capacity > 4, halve the capacity
# (rounded down, never below 4): one resize. Divisor 2 shrinks at half full, which THRASHES when pushes and pops alternate at the boundary (every
# operation resizes); divisor 4 shrinks at a quarter full and leaves room to breathe.
def count_resizes(operations, shrink_divisor):
    capacity = 4
    size = 0
    resizes = 0
    for operation in operations:
        if operation == "p":
            if size == capacity:
                capacity *= 2
                resizes += 1
            size += 1
        elif operation == "o":
            if size == 0:
                continue
            size -= 1
            if size * shrink_divisor <= capacity and capacity > 4:
                capacity = max(4, capacity // 2)
                resizes += 1
    return resizes


assert count_resizes("pppppppp" + "po" * 10, 2) == 21 and count_resizes("pppppppp" + "po" * 10, 4) == 2 and count_resizes("ppppp", 4) == 1
assert count_resizes("", 2) == 0 and count_resizes("oooo", 2) == 0


# ---- 47 Insert a column into a flat grid ---------------------------------------------------------------
# Approach: cell (row, column) moves from index row * columns + column to row * (columns + 1) + column: never to a smaller index. So first extend the
# array by `rows` slots (append is only used to extend it), then move the cells starting from the LAST row and the last column, so nothing is overwritten
# before it has moved; write fill_value into the new last cell of each row. No second array is created. Returns the new number of columns.
def insert_column_in_place(flat, rows, columns, fill_value):
    for _ in range(rows):
        flat.append(fill_value)  # make room: rows more slots
    for row in range(rows - 1, -1, -1):
        flat[row * (columns + 1) + columns] = fill_value  # the new last cell of this row
        for column in range(columns - 1, -1, -1):
            flat[row * (columns + 1) + column] = flat[row * columns + column]
    return columns + 1


flat_grid = [1, 2, 3, 4, 5, 6]
assert insert_column_in_place(flat_grid, 2, 3, 0) == 4 and flat_grid == [1, 2, 3, 0, 4, 5, 6, 0]
single_column = [1, 2, 3]
assert insert_column_in_place(single_column, 3, 1, "x") == 2 and single_column == [1, "x", 2, "x", 3, "x"]
nothing = []
assert insert_column_in_place(nothing, 0, 2, 7) == 3 and nothing == []


# ---- 48 Lower-triangular storage ------------------------------------------------------------------------
# Approach: keep only the cells with column <= row in a flat array of n * (n + 1) / 2 slots, row after row. Row r starts after the 1 + 2 + ... + r cells
# of the rows above it, which is r * (r + 1) / 2, so cell (row, column) is at index row * (row + 1) / 2 + column. Reading above the diagonal gives 0.
# Writing a non-zero value there raises (writing 0 is allowed and does nothing). Rows or columns outside 0 .. size - 1 raise.
class TriangleStore:
    def __init__(self, size):
        self.size = size
        self.cells = [0] * (size * (size + 1) // 2)
        self.slot_count = len(self.cells)

    def check_cell(self, row, column):
        if not is_whole_number(row) or row < 0 or row >= self.size:
            raise IndexError("row " + str(row) + " is outside 0.." + str(self.size - 1))
        if not is_whole_number(column) or column < 0 or column >= self.size:
            raise IndexError("column " + str(column) + " is outside 0.." + str(self.size - 1))

    def get(self, row, column):
        self.check_cell(row, column)
        if column > row:
            return 0
        return self.cells[int(row) * (int(row) + 1) // 2 + int(column)]

    def set(self, row, column, value):
        self.check_cell(row, column)
        if column > row:
            if not same_value(value, 0):
                raise IndexError("cell (" + str(row) + ", " + str(column) + ") is above the diagonal and can only hold 0")
            return
        self.cells[int(row) * (int(row) + 1) // 2 + int(column)] = value


store = TriangleStore(4)
assert store.slot_count == 10
store.set(3, 1, 7)
assert store.get(3, 1) == 7 and store.cells[7] == 7
assert store.get(1, 3) == 0
try:
    store.set(1, 3, 5)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
store.set(1, 3, 0)
store.set(0, 0, 1)
assert store.cells[0] == 1 and store.get(0, 3) == 0 and TriangleStore(1).slot_count == 1 and TriangleStore(0).slot_count == 0
for bad_cell in ((4, 0), (0, 4), (-1, 0), (0, -1)):
    try:
        store.get(*bad_cell)
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass


# ---- 49 Sparse vector ---------------------------------------------------------------------------------
# Approach: store only the non-zero entries in a dict from index to value, while still behaving like a vector of `length` numbers. set(index, 0) deletes
# the entry, get of a missing entry reads as 0. dot multiplies positions with the same index and adds; positions that are 0 in either vector
# contribute nothing, so loop over the entries of the vector with FEWER of them and look the other one up. No method loops over all `length` positions
# (except to_dense, whose whole job is to build the full array). Indexes outside 0 .. length - 1 raise; dot on different lengths raises.
class SparseVector:
    def __init__(self, length):
        self.length = length
        self.entries = {}

    def stored_count(self):
        return len(self.entries)

    def check_index(self, index):
        if not is_whole_number(index) or index < 0 or index >= self.length:
            raise IndexError("index " + str(index) + " is outside 0.." + str(self.length - 1))

    def set(self, index, value):
        self.check_index(index)
        if same_value(value, 0):
            self.entries.pop(int(index), None)
        else:
            self.entries[int(index)] = value

    def get(self, index):
        self.check_index(index)
        return self.entries.get(int(index), 0)

    def dot(self, other):
        if self.length != other.length:
            raise IndexError("vectors of length " + str(self.length) + " and " + str(other.length) + " cannot be multiplied")
        smaller, larger = (self, other) if len(self.entries) <= len(other.entries) else (other, self)
        total = 0
        for index, value in smaller.entries.items():
            total += value * larger.entries.get(index, 0)
        return total

    def to_dense(self):
        dense = []
        for index in range(self.length):
            dense.append(self.entries.get(index, 0))
        return dense


vector_a = SparseVector(1000)
vector_a.set(3, 2)
vector_a.set(500, 5)
vector_b = SparseVector(1000)
vector_b.set(3, 4)
vector_b.set(7, 1)
assert vector_a.dot(vector_b) == 8 and vector_b.dot(vector_a) == 8 and vector_a.stored_count() == 2 and vector_a.get(4) == 0
vector_a.set(500, 0)
assert vector_a.stored_count() == 1 and vector_a.to_dense()[3] == 2 and len(vector_a.to_dense()) == 1000 and sum(vector_a.to_dense()) == 2
for action in (lambda: vector_a.set(1000, 1), lambda: vector_a.get(-1), lambda: vector_a.dot(SparseVector(5))):
    try:
        action()
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass


# ---- 50 Design a DynamicArray class --------------------------------------------------------------------
# Approach: the complete class from scratch, every method as in the earlier problems (get/set 12, push 14, pop 15, insert_at 21, remove_at 22, resize 13,
# index_of 23), plus clear() (size 0, every slot cleared, capacity kept) and SHRINKING: after pop or remove_at removes an item, if size * 4 <= capacity
# and capacity > 4, resize to max(4, capacity // 2). Run every check BEFORE changing anything, so that a refused call leaves the array as it was.
# (In the problem this class is also called DynamicArray; here it is ShrinkingDynamicArray because the kit class at the top of the file has that name.)
class ShrinkingDynamicArray:
    def __init__(self, capacity=4):
        self.capacity = capacity
        self.size = 0
        self.storage = [None] * capacity
        self.resize_count = 0

    def check_index(self, index, limit):
        if not is_whole_number(index) or index < 0 or index >= limit:
            raise IndexError("index " + str(index) + " is outside 0.." + str(limit - 1))

    def get(self, index):
        self.check_index(index, self.size)
        return self.storage[int(index)]

    def set(self, index, value):
        self.check_index(index, self.size)
        self.storage[int(index)] = value

    def resize(self, new_capacity):
        if new_capacity < self.size:
            raise IndexError("capacity " + str(new_capacity) + " cannot hold " + str(self.size) + " items")
        new_storage = [None] * new_capacity
        for index in range(self.size):
            new_storage[index] = self.storage[index]
        self.storage = new_storage
        self.capacity = new_capacity
        self.resize_count += 1

    def grow_if_full(self):
        if self.size == self.capacity:
            self.resize(1 if self.capacity == 0 else self.capacity * 2)

    def shrink_if_sparse(self):
        if self.size * 4 <= self.capacity and self.capacity > 4:
            self.resize(max(4, self.capacity // 2))

    def push(self, value):
        self.grow_if_full()
        self.storage[self.size] = value
        self.size += 1

    def pop(self):
        if self.size == 0:
            return None
        last = self.storage[self.size - 1]
        self.storage[self.size - 1] = None
        self.size -= 1
        self.shrink_if_sparse()
        return last

    def insert_at(self, index, value):
        self.check_index(index, self.size + 1)
        self.grow_if_full()
        for slot in range(self.size, int(index), -1):
            self.storage[slot] = self.storage[slot - 1]
        self.storage[int(index)] = value
        self.size += 1

    def remove_at(self, index):
        self.check_index(index, self.size)
        index = int(index)
        removed = self.storage[index]
        for slot in range(index, self.size - 1):
            self.storage[slot] = self.storage[slot + 1]
        self.storage[self.size - 1] = None
        self.size -= 1
        self.shrink_if_sparse()
        return removed

    def index_of(self, value):
        for index in range(self.size):
            if same_value(self.storage[index], value):
                return index
        return -1

    def clear(self):
        for index in range(self.size):
            self.storage[index] = None
        self.size = 0

    def to_array(self):
        items = []
        for index in range(self.size):
            items.append(self.storage[index])
        return items


full = ShrinkingDynamicArray(1)
for number in range(1, 21):
    full.push(number)
assert full.capacity == 32 and full.resize_count == 5
for _ in range(14):
    full.pop()
assert (full.size, full.capacity, full.resize_count) == (6, 16, 6)
try:
    full.remove_at(100)
    raise AssertionError("expected an IndexError")
except IndexError:
    pass
assert full.to_array() == [1, 2, 3, 4, 5, 6] and full.resize_count == 6
full.insert_at(0, "front")
assert full.to_array() == ["front", 1, 2, 3, 4, 5, 6] and full.index_of("front") == 0 and full.index_of(99) == -1 and full.remove_at(0) == "front"
full.clear()
assert full.size == 0 and full.capacity == 16 and full.storage == [None] * 16 and full.to_array() == []
assert ShrinkingDynamicArray().pop() is None and ShrinkingDynamicArray(0).capacity == 0
shrinky = ShrinkingDynamicArray(16)
for number in range(5):
    shrinky.push(number)
for _ in range(4):
    shrinky.remove_at(0)
assert shrinky.capacity == 4 and shrinky.to_array() == [4]  # halved to 8 at 4 items, then to 4 at 2 items; never below 4

print("OK")
