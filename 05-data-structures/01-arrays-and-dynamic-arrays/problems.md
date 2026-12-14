# Arrays and Dynamic Arrays: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md) and everything before it. Read the [Arrays and Dynamic Arrays lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Compute where a slot lives in a contiguous block (`start + index * slotSize`), and turn 2D positions into flat indexes and back.
- Tell `size` from `capacity`, and check indexes against the right one.
- Count the slides an insert or remove costs, and the copies a resize costs.
- Show by counting that doubling the capacity makes `push` amortized O(1) and adding a fixed amount does not.
- Write a class with a `constructor`, properties through `this`, and methods, and build a `DynamicArray` with `get`, `set`, `push`, `pop`, `insertAt`, `removeAt` and `resize`.
- Change an array in place with one pass: remove matches, move zeros, merge, remove many indexes at once.
- Use `%` for circular buffers, rotating views and rotation by cycles.
- Compare designs by their costs: shrink policies, chunked storage, gap buffers, sparse storage.

## The concept in brief

An array is a contiguous row of equal-sized slots, so slot `i` lives at `start + i * slotSize` and reading or writing it is O(1). A dynamic array adds two numbers, `size` (items in use) and `capacity` (slots reserved). When it is full, a push moves everything into a block twice as large; doubling makes the copies add up to less than twice the number of pushes, so `push` is **amortized O(1)**. Inserting or removing in the middle slides items and costs O(n).

```text
index      0     1     2     3     4     5
         +-----+-----+-----+-----+-----+-----+
storage  |  A  |  B  |  C  |  _  |  _  |  _  |       size = 3, capacity = 6
         +-----+-----+-----+-----+-----+-----+
          items in use       spare slots (never read them)
```

## Syntax and important rules

```text
class Name {                       a blueprint (capital first letter)
  constructor(a, b = 4) { ... }    runs once for every `new Name(...)`
  method(x) { ... }                a function that belongs to the object
}
new Name(1, 2)                     build an object
this.size                          a property of the object being worked on
this.checkIndex(i, limit)          call another method of the same object
throw new RangeError('message')    reject a bad index loudly
```

Rules that prevent most bugs:

1. `0 <= size <= capacity`. Loops and bounds checks use `size`; `capacity` only decides whether to grow.
2. Valid indexes for read, write and remove are `0` to `size - 1`. For insert they are `0` to `size` (`size` means append).
3. Grow **before** writing: capacity `0` becomes `1`, otherwise `capacity * 2`.
4. Insert by sliding from the **back**, remove by sliding from the **front**. Then fix `size` and clear the vacated slot.
5. A resize replaces `this.storage` and `this.capacity` together.
6. A ring slot for logical offset `i` is `(start + i) % capacity`. A flat grid index is `row * columns + column`.
7. The pretend rule: use `storage` only as `storage[i]` with `i < capacity`. No `push`, `pop`, `splice` or `length` changes on it.

## Worked examples

### Worked Example 1: Wasted slots after doubling

**Restate the task.** A dynamic array starts with capacity 1 and doubles when full. After `pushes` pushes, how many spare slots are there (`capacity - size`)?

**Inputs and outputs.** Input: `pushes`, a whole number from 1 up. Output: the number of spare slots.

**Solve it by hand first.** After 5 pushes: capacity went 1, 2, 4, 8, so the block holds 8 slots and 5 are used: 3 are spare. After 16 pushes: capacity 16, nothing spare. After 17 pushes the block doubled to 32, so 15 are spare. Spare slots are never more than about the size itself.

**Pseudocode.**

```text
capacity = 1
for each push from 1 to pushes:
    if size == capacity: capacity = capacity * 2
    size = size + 1
return capacity - size
```

**Code, with its verified output.**

```js
function wastedSlots(pushes) {
  let capacity = 1;
  let size = 0;
  for (let push = 1; push <= pushes; push += 1) {
    if (size === capacity) {
      capacity = capacity * 2;
    }
    size += 1;
  }
  return capacity - size;
}

console.log(wastedSlots(1), wastedSlots(5), wastedSlots(16), wastedSlots(17));
```

```output
0 3 0 15
```

**Test.** The four values cover a fresh array, a partly filled block, a block that is exactly full, and a block that has just doubled. **Cost.** O(pushes) time, O(1) space.

### Worked Example 2: Add `last()` to a small class

**Restate the task.** Give a small array class a method `last()` that returns the final item, or `undefined` when the array is empty.

**Inputs and outputs.** `last()` takes nothing and changes nothing. For items `[4, 9]` it returns `9`; for no items it returns `undefined`.

**Solve it by hand first.** The items sit in slots `0` to `size - 1`, so the last item is at `size - 1`. When `size` is `0` that would be slot `-1`, which is not a real slot, so check for the empty array first.

**Pseudocode.**

```text
last():
    if size == 0: return undefined
    return storage[size - 1]
```

**Code, with its verified output.**

```js
class MiniArray {
  constructor(capacity) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  push(value) {
    this.storage[this.size] = value;
    this.size += 1;
  }

  last() {
    if (this.size === 0) {
      return undefined;
    }
    return this.storage[this.size - 1];
  }
}

const items = new MiniArray(4);
console.log(items.last());
items.push(4);
items.push(9);
console.log(items.last(), items.size);
```

```output
undefined
9 2
```

**Test.** One call on the empty array and one on a two-item array. **Cost.** O(1) time and space: one comparison and one read.

## How to use this file

1. **Set up once.** Create `practice.js` and paste this **kit** at the top. It is the finished `DynamicArray` from the lesson, plus `resizeCount` (how many times `resize` ran, so tests can count resizes) and a test helper `dynamicArrayOf`.

   ```js
   const assert = require('node:assert/strict');

   class DynamicArray {
     constructor(capacity = 4) {
       this.capacity = capacity;
       this.size = 0;
       this.storage = new Array(capacity).fill(undefined);
       this.resizeCount = 0;
     }

     checkIndex(index, limit) {
       if (!Number.isInteger(index) || index < 0 || index >= limit) {
         throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
       }
     }

     get(index) {
       this.checkIndex(index, this.size);
       return this.storage[index];
     }

     set(index, value) {
       this.checkIndex(index, this.size);
       this.storage[index] = value;
     }

     resize(newCapacity) {
       if (newCapacity < this.size) {
         throw new RangeError('capacity ' + newCapacity + ' cannot hold ' + this.size + ' items');
       }
       const newStorage = new Array(newCapacity).fill(undefined);
       for (let index = 0; index < this.size; index += 1) {
         newStorage[index] = this.storage[index];
       }
       this.storage = newStorage;
       this.capacity = newCapacity;
       this.resizeCount += 1;
     }

     growIfFull() {
       if (this.size === this.capacity) {
         this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
       }
     }

     push(value) {
       this.growIfFull();
       this.storage[this.size] = value;
       this.size += 1;
     }

     pop() {
       if (this.size === 0) {
         return undefined;
       }
       const last = this.storage[this.size - 1];
       this.storage[this.size - 1] = undefined;
       this.size -= 1;
       return last;
     }

     insertAt(index, value) {
       this.checkIndex(index, this.size + 1);
       this.growIfFull();
       for (let slot = this.size; slot > index; slot -= 1) {
         this.storage[slot] = this.storage[slot - 1];
       }
       this.storage[index] = value;
       this.size += 1;
     }

     removeAt(index) {
       this.checkIndex(index, this.size);
       const removed = this.storage[index];
       for (let slot = index; slot < this.size - 1; slot += 1) {
         this.storage[slot] = this.storage[slot + 1];
       }
       this.storage[this.size - 1] = undefined;
       this.size -= 1;
       return removed;
     }

     toArray() {
       const items = [];
       for (let index = 0; index < this.size; index += 1) {
         items.push(this.storage[index]);
       }
       return items;
     }
   }

   // Test helper: a DynamicArray with the given capacity that holds the given values.
   function dynamicArrayOf(values, capacity = 4) {
     const list = new DynamicArray(capacity);
     for (const value of values) {
       list.push(value);
     }
     return list;
   }
   ```

2. **Which problems use the kit.** Problems 7, 8, 12-15, 19, 21 and 22 show the whole class in their starter code, because you write pieces that the kit already contains. Problem 20 and every later `DynamicArray` problem assume the kit is pasted. Their starters show only the new method inside `class DynamicArray` with the comment `// ...kit methods...`: put your method inside the kit's class (a class cannot be split in two).
3. **Reading the notation.** `[A, B, C, _]` is an array with `size = 3` and `capacity = 4`; `_` is a spare slot. `list.insertAt(1, 'X')` means "call the method on a `DynamicArray` called `list`".
4. **Try first, on paper.** Draw the slots as boxes. Mark `size` and `capacity` before and after, and write down which items slide.
5. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
6. **Test the edge cases yourself.** Empty array, full array, one item, first index, last index, index equal to `size`, and an index that is too big.
7. **Compare with the solution** only after yours passes. Each solution is a complete program you can run, with a dry run and its complexity.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic, 31-40 Intermediate, 41-50 Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Slot Address | Beginner | index arithmetic in a contiguous block |
| 2 | Is the Index Valid | Beginner | bounds checking against a size |
| 3 | Wrap Around the Ring | Beginner | modulo for circular positions |
| 4 | Count the Shifts | Beginner | slides needed to insert or remove |
| 5 | Double the Capacity | Beginner | the growth rule and the zero case |
| 6 | Capacity After Pushes | Beginner | simulating growth with a loop |
| 7 | Static Array: Get and Set | Beginner | first class: constructor, `this`, bounds by capacity |
| 8 | Fixed Array: Push and Pop | Beginner | tracking `size` in a class, refusing when full |
| 9 | Flat Index of a Grid Cell | Beginner | row-major index arithmetic |
| 10 | Row and Column of a Flat Index | Beginner | division and remainder as the inverse |
| 11 | Copy Into a Bigger Block | Beginner | new block, copying only the used items |
| 12 | DynamicArray: Get and Set | Beginner | bounds by `size`, spare slots unreadable |
| 13 | DynamicArray: Resize | Beginner | the resize method |
| 14 | DynamicArray: Push | Beginner | grow before writing, capacity zero |
| 15 | DynamicArray: Pop | Beginner | clearing the vacated slot, the empty case |
| 16 | Count the Copies | Beginner | adding up resize work |
| 17 | Which Pushes Trigger a Resize | Beginner | recording events in a simulation |
| 18 | Shifts for Front Inserts | Beginner | summing costs, why front inserts add up fast |
| 19 | Fix the Capacity Bug | Beginner | a bounds check that uses the wrong number |
| 20 | Predict the State | Beginner | tracing operations by hand |
| 21 | DynamicArray: Insert at an Index | Basic | sliding from the back, growth, validation |
| 22 | DynamicArray: Remove at an Index | Basic | sliding from the front, clearing a slot |
| 23 | Search Only the Used Part | Basic | scanning to `size`, not `capacity` |
| 24 | Ensure Capacity | Basic | one resize instead of many |
| 25 | Copy Without Sharing | Basic | a new storage block, no aliasing |
| 26 | Typed Array Wrap-Around | Basic | fixed-size, fixed-type arrays |
| 27 | Remove All Matches From a DynamicArray | Basic | one-pass compaction |
| 28 | Zeros to the Back | Basic | stable compaction, then filling |
| 29 | Grid Stored in One Row | Basic | a class over a flat array with two bounds |
| 30 | Ring Buffer: Keep the Last N | Basic | wrap-around writes and reads |
| 31 | Merge Two Sorted DynamicArrays | Intermediate | merging with two read positions |
| 32 | Shrink When Mostly Empty | Intermediate | the quarter-full shrink rule |
| 33 | Compare Growth Policies | Intermediate | copies under three growth rules |
| 34 | Worst Push and Total Cost | Intermediate | spikes versus total cost |
| 35 | A Rotating View | Intermediate | O(1) rotation with an offset |
| 36 | Insert Into a Sorted DynamicArray | Intermediate | find the position, then insert |
| 37 | Swap Remove | Intermediate | O(1) removal when order is free |
| 38 | First Free Run | Intermediate | contiguous free space in a memory map |
| 39 | Array View Without Copying | Intermediate | slices that share storage |
| 40 | Remove Many Indexes in One Pass | Intermediate | batch removal instead of repeated sliding |
| 41 | Rotate by Cycles | Medium | in-place rotation with gcd cycles |
| 42 | Gap Buffer Text Editor | Medium | an array with a movable gap |
| 43 | Resize a Ring Buffer | Medium | unwrapping when capacity changes |
| 44 | Grow a Block in Memory | Medium | grow in place or relocate |
| 45 | Chunked Array | Medium | growth without copying |
| 46 | Thrash Test for Shrink Policies | Medium | comparing policies by counting resizes |
| 47 | Insert a Column Into a Flat Grid | Medium | in-place relayout from the back |
| 48 | Lower-Triangular Storage | Medium | triangular-number index |
| 49 | Sparse Vector | Medium | dense versus sparse storage, dot product |
| 50 | Design a DynamicArray Class | Medium | growth, shrink and bounds together |

## Problems

### Problem 01: Slot Address

- **Difficulty:** Beginner
- **Concepts:** contiguous memory, index arithmetic, O(1) access
- **Problem description:** An array stores its slots side by side, all the same width. Given the address where the array starts, the width of one slot in bytes and an index, return the address where that slot starts. This one multiplication and one addition is why reading `a[i]` is O(1).
- **Input:** `startAddress`, `slotSize`, `index`: whole numbers.
- **Output:** The address where the slot starts, a whole number.
- **Constraints:** `startAddress >= 0`, `slotSize >= 1`, `index >= 0`. The index is not checked against any size.
- **Example:**

  ```text
  Input:  slotAddress(1000, 4, 3)
  Output: 1012
  Input:  slotAddress(2000, 8, 0)
  Output: 2000
  ```

- **Explanation:** Slot 3 is three slots after the start and each slot is 4 bytes wide, so it starts 3 * 4 = 12 bytes later: 1000 + 12. Slot 0 starts at the array's own address.
- **Hints:**
  - **Hint 1:** How many slots lie between the start and the slot you want?
  - **Hint 2:** Each of those slots takes `slotSize` bytes.
  - **Hint 3:** `address = startAddress + index * slotSize`. The cost does not depend on `index`.
- **Starter code:**

  ```js
  function slotAddress(startAddress, slotSize, index) {
    // TODO: return the address where slot `index` starts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Is the Index Valid

- **Difficulty:** Beginner
- **Concepts:** `size`, bounds, `Number.isInteger`
- **Problem description:** Before reading or writing a slot, a dynamic array must be sure the index points at an **item**. Return `true` only when `index` is a whole number from `0` up to `size - 1`. Everything else (negative numbers, `size` itself, fractions, `NaN`, text) is invalid.
- **Input:** `size`: the number of items (a whole number, `0` or more). `index`: any value.
- **Output:** `true` or `false`.
- **Constraints:** `size >= 0`. `index` may be a number of any kind, `NaN`, or a string.
- **Example:**

  ```text
  Input:  isValidIndex(5, 4)
  Output: true
  Input:  isValidIndex(5, 5)
  Output: false
  Input:  isValidIndex(0, 0)
  Output: false
  ```

- **Explanation:** With 5 items the valid indexes are 0 to 4, so 4 is valid and 5 is one past the end. An empty array has no valid index at all.
- **Hints:**
  - **Hint 1:** Which smallest and largest index values are allowed?
  - **Hint 2:** `Number.isInteger(value)` is `false` for `2.5`, `NaN` and `'3'`.
  - **Hint 3:** The answer is true when the value is a whole number **and** it is at least 0 **and** it is less than `size`.
- **Starter code:**

  ```js
  function isValidIndex(size, index) {
    // TODO: true only for whole numbers from 0 to size - 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Wrap Around the Ring

- **Difficulty:** Beginner
- **Concepts:** modulo `%`, circular buffer, physical versus logical position
- **Problem description:** A circular buffer reuses its slots. Its oldest item sits at slot `start`, and the item `offset` places after it sits at slot `(start + offset) % capacity`: the remainder brings an index past the last slot back to slot 0. Return the physical slot of the item `offset` places after the oldest one.
- **Input:** `start`, `offset`, `capacity`: whole numbers.
- **Output:** The physical slot, from `0` to `capacity - 1`.
- **Constraints:** `start >= 0`, `offset >= 0`, `capacity >= 1`.
- **Example:**

  ```text
  Input:  ringIndex(2, 3, 4)
  Output: 1
  Input:  ringIndex(0, 0, 5)
  Output: 0
  ```

- **Explanation:** From slot 2, three steps go to 3, then 4, which does not exist in a ring of 4 slots, so it wraps to 0, then 1. Arithmetic: `(2 + 3) % 4 = 5 % 4 = 1`.
- **Hints:**
  - **Hint 1:** What should happen when the position goes past the last slot?
  - **Hint 2:** The remainder operator gives "what is left after dividing".
  - **Hint 3:** Add `start` and `offset`, then take the remainder after dividing by `capacity`.
- **Starter code:**

  ```js
  function ringIndex(start, offset, capacity) {
    // TODO: return the physical slot of the item `offset` places after the oldest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count the Shifts

- **Difficulty:** Beginner
- **Concepts:** insert and remove cost, sliding items
- **Problem description:** Inserting at `index` into an array that holds `size` items slides every item from `index` to the end one slot to the right. Removing the item at `index` slides every item **after** it one slot to the left. Write two functions that return how many items slide.
- **Input:** `size`: items in the array. `index`: the position. For `shiftsToInsert` it is `0` to `size`; for `shiftsToRemove` it is `0` to `size - 1`.
- **Output:** The number of items that move, as a whole number.
- **Constraints:** `index` is always in the valid range described above.
- **Example:**

  ```text
  Input:  shiftsToInsert(10, 3)
  Output: 7
  Input:  shiftsToInsert(10, 10)
  Output: 0
  Input:  shiftsToRemove(10, 3)
  Output: 6
  Input:  shiftsToRemove(10, 9)
  Output: 0
  ```

- **Explanation:** Inserting at 3 slides the items at indexes 3 to 9: seven of them. Inserting at 10 appends, so nothing slides. Removing at 3 slides indexes 4 to 9: six items. Removing the last item slides nothing.
- **Hints:**
  - **Hint 1:** Which indexes hold the items that have to move?
  - **Hint 2:** Count how many indexes lie between the position and the end.
  - **Hint 3:** Insert slides `size - index` items. Remove slides `size - 1 - index` items.
- **Starter code:**

  ```js
  function shiftsToInsert(size, index) {
    // TODO: how many items slide right when inserting at `index`
  }

  function shiftsToRemove(size, index) {
    // TODO: how many items slide left when removing the item at `index`
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Double the Capacity

- **Difficulty:** Beginner
- **Concepts:** growth rule, doubling, the zero case
- **Problem description:** When a dynamic array is full, its new capacity is twice the old one. There is one trap: an array created with capacity `0` would stay at `0` forever, because `0 * 2` is `0`. Return the new capacity, and let `0` grow to `1`.
- **Input:** `capacity`: the current capacity (a whole number, `0` or more).
- **Output:** The capacity after one growth step.
- **Constraints:** `0 <= capacity <= 1000000`.
- **Example:**

  ```text
  Input:  nextCapacity(4)
  Output: 8
  Input:  nextCapacity(0)
  Output: 1
  Input:  nextCapacity(1)
  Output: 2
  ```

- **Explanation:** 4 doubles to 8 and 1 doubles to 2. Zero is special-cased to 1 so that an array that started empty-handed can still hold one item.
- **Hints:**
  - **Hint 1:** What is `0 * 2`?
  - **Hint 2:** Handle the zero case first, then the general case.
  - **Hint 3:** If `capacity` is `0` return `1`; otherwise return `capacity * 2`.
- **Starter code:**

  ```js
  function nextCapacity(capacity) {
    // TODO: return the capacity after one growth step (0 becomes 1)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Capacity After Pushes

- **Difficulty:** Beginner
- **Concepts:** simulation with a loop, growth rule, `size` versus `capacity`
- **Problem description:** A dynamic array starts with `startCapacity` slots. A push finds the array full when `size === capacity`, and then the capacity doubles first (capacity `0` becomes `1`). Return the capacity after `pushes` pushes. You only need the two numbers, not a real array.
- **Input:** `startCapacity`: whole number, `0` or more. `pushes`: whole number, `0` or more.
- **Output:** The capacity after all the pushes.
- **Constraints:** `0 <= startCapacity <= 100`, `0 <= pushes <= 100000`.
- **Example:**

  ```text
  Input:  capacityAfterPushes(1, 9)
  Output: 16
  Input:  capacityAfterPushes(4, 4)
  Output: 4
  Input:  capacityAfterPushes(4, 5)
  Output: 8
  Input:  capacityAfterPushes(0, 0)
  Output: 0
  ```

- **Explanation:** From capacity 1, nine pushes go through capacities 1, 2, 4, 8 and finally 16. Four pushes fit exactly into capacity 4, so nothing grows; the fifth push finds it full. With no pushes nothing happens.
- **Hints:**
  - **Hint 1:** Keep two variables: `size` and `capacity`.
  - **Hint 2:** Check "is it full?" **before** the push is counted.
  - **Hint 3:** `repeat pushes times: if size == capacity then capacity = (capacity == 0 ? 1 : capacity * 2); size = size + 1`. Return `capacity`.
- **Starter code:**

  ```js
  function capacityAfterPushes(startCapacity, pushes) {
    // TODO: simulate the pushes and return the final capacity
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Static Array: Get and Set

- **Difficulty:** Beginner
- **Concepts:** `class`, `constructor`, `this`, methods, `RangeError`
- **Problem description:** A **static array** has all its slots from the moment it is created, like an array in C. Complete the class: `get(index)` returns the value in a slot and `set(index, value)` stores one. Slots nobody has written hold `null`. In a static array every slot is real, so the valid indexes are `0` to `capacity - 1`. Anything else must throw a `RangeError`.
- **Input:** `index`: any value. `value`: anything.
- **Output:** `get` returns the stored value; `set` returns nothing.
- **Constraints:** `capacity >= 0` is set by the constructor. A bad index throws `new RangeError(...)` and changes nothing.
- **Example:**

  ```text
  Input:  const row = new StaticArray(3); row.set(1, 'x');
          row.get(1)   then   row.get(0)
  Output: 'x'   then   null
  Input:  row.get(3)
  Output: throws a RangeError
  ```

- **Explanation:** The array has slots 0, 1 and 2. Slot 1 was written, slot 0 never was, so it still holds `null`. Slot 3 does not exist.
- **Hints:**
  - **Hint 1:** Inside a method, the slots are reached through `this.storage`.
  - **Hint 2:** Check the index first: it must be a whole number, not below 0, and below `this.capacity`.
  - **Hint 3:** Throw a `RangeError` when the index is not a whole number, is below 0, or is `capacity` or more. After that check, `get` returns the value in that slot of `this.storage` and `set` stores into it.
- **Starter code:**

  ```js
  class StaticArray {
    constructor(capacity) {
      this.capacity = capacity;
      this.storage = new Array(capacity).fill(null);
    }

    get(index) {
      // TODO: throw a RangeError for a bad index, otherwise return the value in that slot
    }

    set(index, value) {
      // TODO: throw a RangeError for a bad index, otherwise store the value
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Fixed Array: Push and Pop

- **Difficulty:** Beginner
- **Concepts:** `size` versus `capacity`, methods that change `this`, refusing when full
- **Problem description:** This fixed-capacity array starts empty and fills from the front. Complete `push(value)`: it stores the value in the first spare slot and returns `true`, or returns `false` when the array is already full (a fixed array cannot grow). Complete `pop()`: it removes and returns the last item, or returns `undefined` when empty. `pop` must also clear the vacated slot.
- **Input:** `value`: anything.
- **Output:** `push` returns `true` or `false`; `pop` returns the removed item or `undefined`.
- **Constraints:** `capacity >= 0` is set by the constructor. Never write outside the first `capacity` slots.
- **Example:**

  ```text
  Input:  const seats = new FixedArray(2);
          seats.push('a'), seats.push('b'), seats.push('c')
  Output: true, true, false
  Input:  seats.pop(), seats.pop(), seats.pop()
  Output: 'b', 'a', undefined
  ```

- **Explanation:** Two items fit, so the third push is refused and changes nothing. Pops return items from the back: `'b'`, then `'a'`, and the empty array answers `undefined`.
- **Hints:**
  - **Hint 1:** Which comparison tells you the array is full? Which one tells you it is empty?
  - **Hint 2:** The first spare slot is `this.storage[this.size]`; the last item is at `this.size - 1`.
  - **Hint 3:** `push`: if `size === capacity` return false; store at `size`; `size += 1`; return true. `pop`: if `size === 0` return undefined; save the last item; clear its slot; `size -= 1`; return the saved item.
- **Starter code:**

  ```js
  class FixedArray {
    constructor(capacity) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    push(value) {
      // TODO: store the value and return true, or return false when full
    }

    pop() {
      // TODO: remove and return the last item, or return undefined when empty
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Flat Index of a Grid Cell

- **Difficulty:** Beginner
- **Concepts:** row-major order, index arithmetic
- **Problem description:** A grid with `columns` columns is stored in **one flat array**, row after row: all of row 0, then all of row 1, and so on. Given a cell's `row` and `column`, return its index in the flat array. Images and game boards are stored like this.
- **Input:** `row`, `column`, `columns`: whole numbers.
- **Output:** The index of the cell in the flat array.
- **Constraints:** `columns >= 1`, `row >= 0`, `0 <= column < columns`.
- **Example:**

  ```text
  Input:  flatIndex(2, 1, 4)
  Output: 9
  Input:  flatIndex(0, 3, 4)
  Output: 3
  ```

- **Explanation:** With 4 columns, rows 0 and 1 use 8 slots, so row 2 starts at index 8. Column 1 is one step further: 9. In row 0 the column number is the index.
- **Hints:**
  - **Hint 1:** How many cells come before the start of row `row`?
  - **Hint 2:** Every earlier row contributes `columns` cells.
  - **Hint 3:** `index = row * columns + column`.
- **Starter code:**

  ```js
  function flatIndex(row, column, columns) {
    // TODO: return the index in the flat array of the cell at (row, column)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Row and Column of a Flat Index

- **Difficulty:** Beginner
- **Concepts:** integer division, remainder, the inverse of an index formula
- **Problem description:** Go the other way: given an index in the flat array of a grid with `columns` columns, return the `row` and `column` of that cell as an object `{ row, column }`. Division tells how many complete rows come before; the remainder tells the position inside the row.
- **Input:** `flatIndex`: a whole number, `0` or more. `columns`: a whole number, `1` or more.
- **Output:** An object `{ row, column }`.
- **Constraints:** No grid height is given; any index is accepted.
- **Example:**

  ```text
  Input:  rowAndColumn(9, 4)
  Output: { row: 2, column: 1 }
  Input:  rowAndColumn(3, 4)
  Output: { row: 0, column: 3 }
  ```

- **Explanation:** 9 divided by 4 is 2 complete rows with remainder 1, so row 2, column 1. Index 3 is smaller than one full row, so it is in row 0.
- **Hints:**
  - **Hint 1:** How many complete rows fit before this index?
  - **Hint 2:** `Math.floor(a / b)` drops the fraction; `a % b` is what is left over.
  - **Hint 3:** `row = Math.floor(flatIndex / columns)` and `column = flatIndex % columns`.
- **Starter code:**

  ```js
  function rowAndColumn(flatIndex, columns) {
    // TODO: return { row, column } for the cell stored at flatIndex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Copy Into a Bigger Block

- **Difficulty:** Beginner
- **Concepts:** resizing, new block, used items versus spare slots
- **Problem description:** A dynamic array lives in `block`, a plain array with room for several items. Only the first `size` slots hold real items; the slots after them may contain leftovers. Return a **new** array of exactly `newCapacity` slots whose first `size` slots hold the items and whose remaining slots are `undefined`. The old block must not change. If `newCapacity` is smaller than `size`, items would be lost, so throw a `RangeError`.
- **Input:** `block`: an array. `size`: how many leading slots are real items. `newCapacity`: the length of the new array.
- **Output:** The new array.
- **Constraints:** `0 <= size <= block.length`. Use a loop; do not use `slice` or the spread syntax.
- **Example:**

  ```text
  Input:  copyToBiggerBlock(['a', 'b', 'old', 'old'], 2, 5)
  Output: ['a', 'b', undefined, undefined, undefined]
  Input:  copyToBiggerBlock([1, 2, 3], 3, 3)
  Output: [1, 2, 3]   (a different array object)
  ```

- **Explanation:** Only `'a'` and `'b'` are items; the two `'old'` leftovers are not copied, so the new block ends in empty slots. In the second call every slot is used and the copy has the same capacity.
- **Hints:**
  - **Hint 1:** What should happen first if `newCapacity < size`?
  - **Hint 2:** `new Array(newCapacity).fill(undefined)` creates a block of empty slots.
  - **Hint 3:** Check the capacity, create the new block, copy slot `0` up to `size - 1` one by one, return the new block.
- **Starter code:**

  ```js
  function copyToBiggerBlock(block, size, newCapacity) {
    // TODO: return a new block of newCapacity slots holding the first `size` items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: DynamicArray: Get and Set

- **Difficulty:** Beginner
- **Concepts:** methods calling methods, bounds by `size`, spare slots
- **Problem description:** Complete `get(index)` and `set(index, value)` of a `DynamicArray`. The class already has a helper, `checkIndex(index, limit)`, which throws a `RangeError` unless `index` is a whole number from `0` to `limit - 1`. Your job is to call it with the **right limit**. A spare slot (an index at or past `size`) holds no item, so reading or writing it must be an error even though the slot physically exists.
- **Input:** `index`: any value. `value`: anything.
- **Output:** `get` returns the item; `set` returns nothing.
- **Constraints:** A bad index throws a `RangeError` and changes nothing.
- **Example:**

  ```text
  Input:  list holds ['a', 'b', 'c'] with capacity 4
          list.get(1)
  Output: 'b'
  Input:  list.get(3)
  Output: throws a RangeError   (slot 3 is spare)
  Input:  list.set(0, 'z'), then list.get(0)
  Output: 'z'
  ```

- **Explanation:** Three items occupy slots 0 to 2. Slot 3 exists inside the block but is not part of the array, so it is rejected.
- **Hints:**
  - **Hint 1:** How many valid indexes does an array with `size` items have?
  - **Hint 2:** `checkIndex(index, limit)` accepts `0` up to `limit - 1`. Which number should `limit` be?
  - **Hint 3:** Call `this.checkIndex` first, giving it the number of items as the limit. Then `get` returns the slot of `this.storage` and `set` stores into it.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    checkIndex(index, limit) {
      if (!Number.isInteger(index) || index < 0 || index >= limit) {
        throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
      }
    }

    // Simplified push for this problem: it assumes there is room (growth comes in Problem 14).
    push(value) {
      this.storage[this.size] = value;
      this.size += 1;
    }

    get(index) {
      // TODO: validate with this.checkIndex, then return the item
    }

    set(index, value) {
      // TODO: validate with this.checkIndex, then store the value
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: DynamicArray: Resize

- **Difficulty:** Beginner
- **Concepts:** moving house, copying `size` items, updating two properties
- **Problem description:** Complete `resize(newCapacity)`. It must create a new block of `newCapacity` slots, copy the `size` items into it, and make it the array's block: `this.storage` and `this.capacity` both change, `size` and the items stay the same. A `newCapacity` smaller than `size` would lose items, so throw a `RangeError` and change nothing. Shrinking to exactly `size` is allowed. The provided `push` already calls `resize` when the array is full.
- **Input:** `newCapacity`: a whole number.
- **Output:** Nothing. The array's block changes.
- **Constraints:** Do not call `push`, `splice` or `slice` on the storage; copy slot by slot.
- **Example:**

  ```text
  Input:  list holds ['a', 'b'] with capacity 2
          list.resize(5)
  Output: list.capacity is 5, list.size is 2, list.toArray() is ['a', 'b']
  Input:  list.resize(1)
  Output: throws a RangeError   (2 items do not fit in 1 slot)
  ```

- **Explanation:** The new block has 5 slots; the first two hold `'a'` and `'b'`, the other three are empty. Capacity 1 cannot hold two items, so the call is refused.
- **Hints:**
  - **Hint 1:** What is the first thing to check?
  - **Hint 2:** Build the new block in a local variable and fill it before touching `this`.
  - **Hint 3:** Reject `newCapacity < this.size`. Create the block, loop `index` from `0` to `this.size - 1` copying slot by slot, then assign `this.storage` and `this.capacity`.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    push(value) {
      if (this.size === this.capacity) {
        this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
      }
      this.storage[this.size] = value;
      this.size += 1;
    }

    resize(newCapacity) {
      // TODO: move the items into a new block of newCapacity slots
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.size; index += 1) {
        items.push(this.storage[index]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: DynamicArray: Push

- **Difficulty:** Beginner
- **Concepts:** grow before writing, capacity zero, `this.resize`
- **Problem description:** Complete `push(value)`. It adds the value after the last item. If the array is full (`size === capacity`) it must first grow by calling `this.resize` with double the capacity, or with `1` when the capacity is `0`. Only then does it write the value into the first spare slot and add 1 to `size`. The `resize` method is given.
- **Input:** `value`: anything.
- **Output:** Nothing.
- **Constraints:** Grow before writing, never after. Never grow when there is room.
- **Example:**

  ```text
  Input:  const list = new DynamicArray(1);
          list.push(10); list.push(20); list.push(30);
  Output: list.toArray() is [10, 20, 30]; list.capacity is 4
  Input:  const empty = new DynamicArray(0); empty.push('x');
  Output: empty.capacity is 1; empty.toArray() is ['x']
  ```

- **Explanation:** Capacity 1 holds one item. The second push doubles it to 2, the third doubles it to 4. Capacity 0 grows to 1 so that the first push has a slot.
- **Hints:**
  - **Hint 1:** In which situation must the array grow?
  - **Hint 2:** The new capacity is double the old one, except for capacity `0`.
  - **Hint 3:** `if size === capacity: resize(capacity === 0 ? 1 : capacity * 2)`; then `storage[size] = value; size += 1`.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    resize(newCapacity) {
      const newStorage = new Array(newCapacity).fill(undefined);
      for (let index = 0; index < this.size; index += 1) {
        newStorage[index] = this.storage[index];
      }
      this.storage = newStorage;
      this.capacity = newCapacity;
    }

    push(value) {
      // TODO: grow first if the array is full, then add the value at the end
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.size; index += 1) {
        items.push(this.storage[index]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: DynamicArray: Pop

- **Difficulty:** Beginner
- **Concepts:** removing at the end, clearing the vacated slot, the empty case
- **Problem description:** Complete `pop()`. It removes the last item and returns it. It must also set the vacated slot back to `undefined`, so that no stale value stays in the spare part of the block, and lower `size` by one. Popping an empty array returns `undefined` and changes nothing. The capacity never changes in this problem.
- **Input:** Nothing.
- **Output:** The removed item, or `undefined` when the array is empty.
- **Constraints:** `size` must never become negative.
- **Example:**

  ```text
  Input:  list holds [4, 5, 6] with capacity 4;  list.pop()
  Output: 6;   list.toArray() is [4, 5];   list.storage[2] is undefined
  Input:  new DynamicArray().pop()
  Output: undefined
  ```

- **Explanation:** The last item is at index `size - 1`, which is 2. After the pop the array shows `[4, 5]`, and slot 2 is empty again. A new array has no items to remove.
- **Hints:**
  - **Hint 1:** Which slot holds the last item? What if there are no items?
  - **Hint 2:** Save the item in a variable before you clear its slot.
  - **Hint 3:** `if size === 0 return undefined; last = storage[size - 1]; storage[size - 1] = undefined; size = size - 1; return last`.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    push(value) {
      if (this.size === this.capacity) {
        const newStorage = new Array(this.capacity === 0 ? 1 : this.capacity * 2).fill(undefined);
        for (let index = 0; index < this.size; index += 1) {
          newStorage[index] = this.storage[index];
        }
        this.storage = newStorage;
        this.capacity = newStorage.length;
      }
      this.storage[this.size] = value;
      this.size += 1;
    }

    pop() {
      // TODO: remove and return the last item, or return undefined when empty
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.size; index += 1) {
        items.push(this.storage[index]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Count the Copies

- **Difficulty:** Beginner
- **Concepts:** resize cost, total work, simulation
- **Problem description:** Every time a push finds the array full, the resize copies every stored item into the bigger block. Return the **total number of items copied** by all resizes during `pushes` pushes. The capacity doubles when full (`0` becomes `1`). Writing the new item itself is not a copy. This total is the cost that doubling keeps small.
- **Input:** `pushes`: the number of pushes. `startCapacity`: the starting capacity.
- **Output:** The total number of items copied.
- **Constraints:** `0 <= startCapacity <= 100`, `0 <= pushes <= 1000000`.
- **Example:**

  ```text
  Input:  copiesWhileGrowing(10, 1)
  Output: 15
  Input:  copiesWhileGrowing(5, 4)
  Output: 4
  Input:  copiesWhileGrowing(3, 4)
  Output: 0
  ```

- **Explanation:** From capacity 1, resizes happen when the array holds 1, 2, 4 and 8 items, copying 1 + 2 + 4 + 8 = 15. With capacity 4, the fifth push finds 4 items and copies them. Three pushes fit with no resize.
- **Hints:**
  - **Hint 1:** When does a resize happen, and how many items does it copy?
  - **Hint 2:** Keep a counter `copies` next to `size` and `capacity`.
  - **Hint 3:** For each push: if `size === capacity`, add `size` to `copies` and grow the capacity; then add 1 to `size`.
- **Starter code:**

  ```js
  function copiesWhileGrowing(pushes, startCapacity) {
    // TODO: return the total number of items copied by resizes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Which Pushes Trigger a Resize

- **Difficulty:** Beginner
- **Concepts:** recording events, push numbers counted from 1, powers of two
- **Problem description:** Return the list of push numbers (counting from 1) that trigger a resize, for an array that starts with `startCapacity` slots and doubles when full (`0` becomes `1`). Looking at the list shows how far apart the expensive pushes are.
- **Input:** `startCapacity`, `pushes`: whole numbers.
- **Output:** An array of push numbers in increasing order.
- **Constraints:** `0 <= startCapacity <= 100`, `0 <= pushes <= 1000000`.
- **Example:**

  ```text
  Input:  resizingPushes(1, 10)
  Output: [2, 3, 5, 9]
  Input:  resizingPushes(4, 3)
  Output: []
  Input:  resizingPushes(0, 5)
  Output: [1, 2, 3, 5]
  ```

- **Explanation:** From capacity 1, push 2 finds one item and doubles, push 3 finds two, push 5 finds four, and push 9 finds eight. Capacity 4 holds three pushes with no resize. From capacity 0 the first push already needs a resize.
- **Hints:**
  - **Hint 1:** Same simulation as before, but instead of counting copies you note which push it was.
  - **Hint 2:** The loop variable is the push number, so add it to the result when the array is full.
  - **Hint 3:** `for push from 1 to pushes: if size === capacity { grow; record push }; size += 1`.
- **Starter code:**

  ```js
  function resizingPushes(startCapacity, pushes) {
    // TODO: return the numbers of the pushes that cause a resize
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Shifts for Front Inserts

- **Difficulty:** Beginner
- **Concepts:** summing a cost over many operations, quadratic growth
- **Problem description:** A program builds an array by inserting every new item at index `0`. Each insert slides **all** items already stored one slot to the right. Return the total number of slides after `count` inserts into an empty array (ignore resizes). The result shows why front inserts do not scale.
- **Input:** `count`: how many items are inserted.
- **Output:** The total number of slides.
- **Constraints:** `0 <= count <= 100000`. Return `0`, not `-0`, for `count = 0`.
- **Example:**

  ```text
  Input:  totalShiftsAtFront(4)
  Output: 6
  Input:  totalShiftsAtFront(10)
  Output: 45
  Input:  totalShiftsAtFront(0)
  Output: 0
  ```

- **Explanation:** The first insert finds 0 items, the second 1, the third 2, the fourth 3: 0 + 1 + 2 + 3 = 6. For 10 inserts the sum is 0 + 1 + ... + 9 = 45.
- **Hints:**
  - **Hint 1:** How many items are stored when the `k`-th insert happens?
  - **Hint 2:** The `k`-th insert slides `k - 1` items. Add them up with a loop.
  - **Hint 3:** `total = 0; for k from 1 to count: total = total + (k - 1)`. Doubling `count` roughly quadruples the answer.
- **Starter code:**

  ```js
  function totalShiftsAtFront(count) {
    // TODO: return the total number of slides for `count` inserts at index 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Capacity Bug

- **Difficulty:** Beginner
- **Concepts:** `size` versus `capacity`, spare slots, reading a failing test
- **Problem description:** This `DynamicArray` has a bug. With two items in a block of four, `get(2)` quietly returns `undefined` instead of throwing, and `set(3, 'x')` succeeds, but `toArray()` never shows the new value because `size` did not change. A caller can write into a spare slot and lose the data. Find the mistake and fix it with the smallest change.
- **Input:** `index` (and `value` for `set`).
- **Output:** After the fix, `get` and `set` throw a `RangeError` for any index that is not an item index.
- **Constraints:** Do not change `checkIndex`; the bug is in how it is called.
- **Example:**

  ```text
  Input:  list holds ['a', 'b'] with capacity 4
          list.get(2)
  Output: throws a RangeError   (the buggy version returns undefined)
  Input:  list.set(3, 'x')
  Output: throws a RangeError   (the buggy version stores 'x' in a spare slot)
  ```

- **Explanation:** Only slots 0 and 1 hold items. Slots 2 and 3 are spare, and nothing outside `size` may be read or written.
- **Hints:**
  - **Hint 1:** Which number tells how many items the array has?
  - **Hint 2:** Look at the second argument that `get` and `set` pass to `checkIndex`.
  - **Hint 3:** Replace the limit `this.capacity` with `this.size` in both methods.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    checkIndex(index, limit) {
      if (!Number.isInteger(index) || index < 0 || index >= limit) {
        throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
      }
    }

    push(value) {
      this.storage[this.size] = value;
      this.size += 1;
    }

    get(index) {
      this.checkIndex(index, this.capacity); // TODO: this limit is wrong
      return this.storage[index];
    }

    set(index, value) {
      this.checkIndex(index, this.capacity); // TODO: this limit is wrong
      this.storage[index] = value;
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.size; index += 1) {
        items.push(this.storage[index]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Predict the State

- **Difficulty:** Beginner
- **Concepts:** tracing `push`, `insertAt`, `removeAt` and `pop` by hand, when a resize happens
- **Problem description:** `runSequence()` below performs a sequence of operations on a `DynamicArray` (the kit from "How to use this file"). **Without running it**, work out on paper the final `size`, `capacity` and the **whole `storage` block** (spare slots as `undefined`) and return them from `predictState()`. Then run `runSequence()` to check your answer. Watch for the two resizes and for which slots are cleared.
- **Input:** None.
- **Output:** An object `{ size, capacity, storage }`.
- **Constraints:** Predict first, run second.
- **Example:**

  ```text
  A shorter sequence:  const list = new DynamicArray(1); list.push('a'); list.push('b');
  Its state:           { size: 2, capacity: 2, storage: ['a', 'b'] }
  ```

- **Explanation:** Capacity 1 holds `'a'`. Pushing `'b'` finds the array full, so it doubles to 2 and then writes. The whole block is the two items.
- **Hints:**
  - **Hint 1:** Keep a small table with one row per operation: `size`, `capacity`, `storage`.
  - **Hint 2:** A resize happens only when `size === capacity` at the start of a push or an `insertAt`.
  - **Hint 3:** `insertAt` slides items right from the back; `removeAt` slides them left and clears the last used slot; `pop` clears the last item's slot.
- **Starter code:**

  ```js
  // Assumes the DynamicArray kit from "How to use this file" is pasted above.
  function runSequence() {
    const list = new DynamicArray(2);
    list.push('a');
    list.push('b');
    list.push('c');
    list.insertAt(1, 'x');
    list.insertAt(4, 'z');
    list.removeAt(0);
    list.pop();
    list.push('y');
    return list;
  }

  function predictState() {
    // TODO: replace these placeholders with your prediction
    return { size: 0, capacity: 0, storage: [] };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: DynamicArray: Insert at an Index

- **Difficulty:** Basic
- **Concepts:** insert position, sliding from the back, growing first, validation
- **Problem description:** Complete `insertAt(index, value)`, which puts `value` at position `index` and moves the items from `index` onwards one slot to the right. Valid positions are `0` to `size`, where `size` means "append". Reject anything else with a `RangeError` **before** changing anything. If the array is full, grow it first (the helper `growIfFull` does that). Slide from the back, so no item is overwritten before it has moved.
- **Input:** `index`: the position. `value`: the item to insert.
- **Output:** Nothing.
- **Constraints:** A rejected call must leave the array unchanged.
- **Example:**

  ```text
  Input:  list holds [A, B, C] with capacity 4;  list.insertAt(1, 'X')
  Output: [A, X, B, C], size 4, capacity 4
  Input:  list.insertAt(4, 'Z')
  Output: [A, X, B, C, Z], size 5, capacity 8   (full, so it doubled first)
  Input:  list.insertAt(9, 'Q')
  Output: throws a RangeError
  ```

- **Explanation:** `C` moves to slot 3, `B` to slot 2, and `X` takes slot 1. The array is now full, so the append at index 4 doubles the capacity before writing.
- **Hints:**
  - **Hint 1:** Which indexes are valid for an insert? One more than for `get`.
  - **Hint 2:** The loop runs from the last item down to `index`, copying each slot into the next one.
  - **Hint 3:** Check the index against `size + 1`; grow if full. Then, starting at the first spare slot and walking down to just above `index`, copy each slot's left neighbour into it. Write `value` at `index` and add 1 to `size`.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    checkIndex(index, limit) {
      if (!Number.isInteger(index) || index < 0 || index >= limit) {
        throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
      }
    }

    resize(newCapacity) {
      const newStorage = new Array(newCapacity).fill(undefined);
      for (let index = 0; index < this.size; index += 1) {
        newStorage[index] = this.storage[index];
      }
      this.storage = newStorage;
      this.capacity = newCapacity;
    }

    growIfFull() {
      if (this.size === this.capacity) {
        this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
      }
    }

    push(value) {
      this.growIfFull();
      this.storage[this.size] = value;
      this.size += 1;
    }

    insertAt(index, value) {
      // TODO: validate, grow if full, slide from the back, write the value
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.size; index += 1) {
        items.push(this.storage[index]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: DynamicArray: Remove at an Index

- **Difficulty:** Basic
- **Concepts:** removal, sliding from the front, clearing the last slot
- **Problem description:** Complete `removeAt(index)`. It removes the item at `index`, returns it, and moves every later item one slot to the left to close the gap. The slot that was last in use becomes spare again, so set it to `undefined`, and lower `size` by one. Valid indexes are `0` to `size - 1`; anything else throws a `RangeError` and changes nothing.
- **Input:** `index`: the position of the item to remove.
- **Output:** The removed item.
- **Constraints:** The capacity does not change.
- **Example:**

  ```text
  Input:  list holds [A, X, B, C] with capacity 4;  list.removeAt(1)
  Output: 'X';  the array is [A, B, C];  storage[3] is undefined
  Input:  list.removeAt(2)
  Output: 'C';  the array is [A, B]
  Input:  list.removeAt(5)
  Output: throws a RangeError
  ```

- **Explanation:** `B` slides into slot 1 and `C` into slot 2, the old last slot is cleared, and `size` drops to 3. Removing the last item slides nothing.
- **Hints:**
  - **Hint 1:** Save the item before anything overwrites it.
  - **Hint 2:** Slide from the front: slot `index` receives slot `index + 1`, then `index + 1` receives `index + 2`, and so on.
  - **Hint 3:** Check the index against `size` and save the item. Then, starting at `index` and walking up to the second-to-last used slot, copy each slot's right neighbour into it. Clear the last used slot, lower `size`, and return the saved item.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
    }

    checkIndex(index, limit) {
      if (!Number.isInteger(index) || index < 0 || index >= limit) {
        throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
      }
    }

    push(value) {
      if (this.size === this.capacity) {
        const newStorage = new Array(this.capacity === 0 ? 1 : this.capacity * 2).fill(undefined);
        for (let index = 0; index < this.size; index += 1) {
          newStorage[index] = this.storage[index];
        }
        this.storage = newStorage;
        this.capacity = newStorage.length;
      }
      this.storage[this.size] = value;
      this.size += 1;
    }

    removeAt(index) {
      // TODO: validate, save the item, slide later items left, clear the last slot
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.size; index += 1) {
        items.push(this.storage[index]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Search Only the Used Part

- **Difficulty:** Basic
- **Concepts:** linear search, scanning to `size`, spare slots are not items
- **Problem description:** Add `indexOf(value)` to the `DynamicArray`. It returns the index of the **first** item strictly equal (`===`) to `value`, or `-1` when there is none. Only the first `size` slots are items. Spare slots hold `undefined`, but they are not part of the array: asking for `undefined` in an array that does not contain it must give `-1`.
- **Input:** `value`: anything.
- **Output:** The first matching index, or `-1`.
- **Constraints:** Do not use the built-in `indexOf`, `includes` or `findIndex`; walk the slots yourself.
- **Example:**

  ```text
  Input:  list holds ['a', 'b', 'c'] with capacity 8;  list.indexOf('c')
  Output: 2
  Input:  list.indexOf('z')
  Output: -1
  Input:  list.indexOf(undefined)
  Output: -1
  ```

- **Explanation:** `'c'` is at index 2. `'z'` is nowhere. Slots 3 to 7 hold `undefined`, but they are spare, so the array does not contain `undefined`. (If the array really stored `undefined` as an item, the answer would be that item's index.)
- **Hints:**
  - **Hint 1:** Which slots are part of the array?
  - **Hint 2:** A `for` loop from `0` to `this.size - 1` visits exactly the items.
  - **Hint 3:** Loop `index` from `0` while `index < this.size`; if `this.storage[index] === value` return `index`; after the loop return `-1`.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    indexOf(value) {
      // TODO: return the first index holding value, or -1
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Ensure Capacity

- **Difficulty:** Basic
- **Concepts:** reserving room, one resize instead of many, doubling loop
- **Problem description:** When you know how many items are coming, you can prepare once instead of growing again and again. Add `ensureCapacity(minimumCapacity)`. If the capacity is already at least `minimumCapacity`, do nothing at all (no resize, same block). Otherwise work out the new capacity by doubling the current one (`0` becomes `1`) until it reaches `minimumCapacity`, and call `this.resize` **exactly once** with that value.
- **Input:** `minimumCapacity`: a whole number, `0` or more.
- **Output:** Nothing.
- **Constraints:** Use the kit's `resizeCount` in your tests: a call may increase it by at most 1.
- **Example:**

  ```text
  Input:  list with capacity 4;  list.ensureCapacity(10)
  Output: capacity 16, resizeCount 1
  Input:  list.ensureCapacity(3)
  Output: nothing changes (capacity is still 16)
  Input:  new DynamicArray(0), then ensureCapacity(5)
  Output: capacity 8
  ```

- **Explanation:** 4 doubles to 8 (not enough) and 16 (enough), but only the final value is used, so the items are copied once. Capacity 16 already covers 3. From 0 the sequence is 1, 2, 4, 8.
- **Hints:**
  - **Hint 1:** Why is one resize to 16 better than resizing to 8 and then 16?
  - **Hint 2:** Compute the target in a local variable with a `while` loop, without touching the array yet.
  - **Hint 3:** If the capacity is already enough, return. Otherwise start a local `target` at the current capacity and keep applying the growth rule (`0` becomes `1`, else double) while `target` is below the minimum; then call `this.resize(target)` once.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    ensureCapacity(minimumCapacity) {
      // TODO: grow to the first doubling of the capacity that reaches the minimum, in one resize
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Copy Without Sharing

- **Difficulty:** Basic
- **Concepts:** aliasing, a new storage block, copying the used items
- **Problem description:** Add `copy()`, which returns a **new** `DynamicArray` with the same items and the same capacity. The copy must own its own block: changing the copy (`set`, `push`, `insertAt`, and so on) must never change the original, and the other way round. Copying the reference to the block would make both arrays use one block, which is a classic bug.
- **Input:** Nothing.
- **Output:** A new `DynamicArray`.
- **Constraints:** `copy.storage` must be a different array object from `this.storage`. Spare slots of the copy are `undefined`.
- **Example:**

  ```text
  Input:  const original = dynamicArrayOf(['a', 'b'], 4);  const twin = original.copy();
          twin.set(0, 'z');  twin.push('c');
  Output: original.toArray() is ['a', 'b'];  twin.toArray() is ['z', 'b', 'c']
  ```

- **Explanation:** Because the twin has its own block, writing `'z'` and pushing `'c'` happen only there. With a shared block the original would have shown `'z'` too.
- **Hints:**
  - **Hint 1:** What does `twin.storage = this.storage` do? Remember "two names, one array".
  - **Hint 2:** The constructor already creates a fresh block for a given capacity.
  - **Hint 3:** Create a new `DynamicArray` with this array's capacity, copy the first `size` items into its storage one by one, give it the same `size`, and return it.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    copy() {
      // TODO: return a new DynamicArray with the same items and capacity and its own block
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Typed Array Wrap-Around

- **Difficulty:** Basic
- **Concepts:** static arrays in real JavaScript, fixed element type, wrapping
- **Problem description:** A typed array such as `Int8Array` is a true static array: a fixed number of slots, each exactly one signed byte, which can hold `-128` to `127`. A number that does not fit does not raise an error; it **wraps around** (modulo 256). Write `int8Slots(values)`: create `new Int8Array(values.length)`, store each value in the slot with the same index, and return what the slots actually contain as a plain array.
- **Input:** `values`: an array of whole numbers (any size).
- **Output:** A plain array with the same length, holding the values as the byte slots stored them.
- **Constraints:** Copy slot by slot with loops; do not use `Array.from`, `map` or the spread syntax on the typed array.
- **Example:**

  ```text
  Input:  int8Slots([1, 127, 128, 200, -129, 300])
  Output: [1, 127, -128, -56, 127, 44]
  Input:  int8Slots([])
  Output: []
  ```

- **Explanation:** 1 and 127 fit. 128 is one past the top, so it wraps to -128. 200 wraps to 200 - 256 = -56, -129 to -129 + 256 = 127, and 300 to 300 - 256 = 44. An `Int8Array` with no slots is empty.
- **Hints:**
  - **Hint 1:** `new Int8Array(3)` creates three slots that start at 0; you read and write them like `slots[0]`.
  - **Hint 2:** Assign each value into `slots[index]` and let the typed array do the wrapping.
  - **Hint 3:** Create the typed array, loop to store each value, create an ordinary empty array, loop again to push each slot into it, return it.
- **Starter code:**

  ```js
  function int8Slots(values) {
    // TODO: store the values in an Int8Array and return its contents as a plain array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Remove All Matches From a DynamicArray

- **Difficulty:** Basic
- **Concepts:** one-pass compaction, read position and write position, clearing the tail
- **Problem description:** Add `removeAll(value)` to the `DynamicArray`. It removes **every** item strictly equal to `value`, keeps the other items in their original order, and returns how many items were removed. Calling `removeAt` once per match would slide the tail again and again; do it in a **single pass** instead: walk every item with a read index, copy each item that is not a match to the next free write position, and finally clear the slots that became spare and set `size`.
- **Input:** `value`: the item to remove.
- **Output:** The number of removed items.
- **Constraints:** One pass over the items; do not call `removeAt` or `splice`. The capacity does not change.
- **Example:**

  ```text
  Input:  list holds [1, 2, 1, 3, 1] with capacity 8;  list.removeAll(1)
  Output: 3;  the array is [2, 3];  storage[2], storage[3], storage[4] are undefined
  Input:  list.removeAll(9)
  Output: 0;  the array is unchanged
  ```

- **Explanation:** The kept items `2` and `3` are copied to slots 0 and 1. The slots from 2 to 4 held old items, so they are cleared. Nothing matches `9`, so nothing moves.
- **Hints:**
  - **Hint 1:** Use two positions: one reads every item, the other marks where the next kept item goes.
  - **Hint 2:** The write position only moves when an item is kept.
  - **Hint 3:** Start `write` at 0. For each `read` position over the items: if the item is not a match, copy it to the `write` slot and move `write` on. At the end `write` is the new size: clear the slots from `write` to the old last slot, and the removed count is the old size minus `write`.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    removeAll(value) {
      // TODO: remove every item equal to value in one pass and return how many were removed
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Zeros to the Back

- **Difficulty:** Basic
- **Concepts:** stable compaction, filling the tail, counting
- **Problem description:** Add `zerosToBack()` to the `DynamicArray`, which holds numbers. It moves every `0` to the end of the **used** part of the array, keeps the other numbers in their original order, and returns how many zeros there were. Do it in one pass with a write position, then write zeros into the remaining used slots. Slots beyond `size` are not touched, and `size` does not change.
- **Input:** Nothing.
- **Output:** The number of zeros.
- **Constraints:** Compare with `=== 0`. No second array.
- **Example:**

  ```text
  Input:  list holds [0, 1, 0, 3, 12] with capacity 8;  list.zerosToBack()
  Output: 2;  the array is [1, 3, 12, 0, 0]
  Input:  list holds [4, 5];  list.zerosToBack()
  Output: 0;  the array is [4, 5]
  ```

- **Explanation:** The non-zero items 1, 3 and 12 move to the front in order, and the two freed slots at the end receive zeros. An array without zeros is left alone.
- **Hints:**
  - **Hint 1:** Think of the same two-position walk as removing matches.
  - **Hint 2:** After the walk, the write position is the number of non-zero items.
  - **Hint 3:** Copy each non-zero item to the `write` slot and move `write` on. Afterwards the slots from `write` to the last used slot receive zeros, and the zero count is `size - write`.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    zerosToBack() {
      // TODO: move zeros to the end of the used part, keep the rest in order, return the zero count
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Grid Stored in One Row

- **Difficulty:** Basic
- **Concepts:** a class over a flat array, row-major index, two separate bounds
- **Problem description:** A `Grid` keeps `rows * columns` cells in one flat array, row after row. Complete `get(row, column)` and `set(row, column, value)`. The cell for `(row, column)` is at `row * columns + column`. Check the row and the column **separately**: a column equal to `columns` would otherwise point at the first cell of the next row and silently return the wrong cell. A bad row or column throws a `RangeError`.
- **Input:** `row`, `column`: any values. `value`: anything.
- **Output:** `get` returns the cell's value; `set` returns nothing.
- **Constraints:** Valid rows are whole numbers `0` to `rows - 1`, valid columns `0` to `columns - 1`.
- **Example:**

  ```text
  Input:  const grid = new Grid(2, 3, 0);  grid.set(1, 2, 'x');
          grid.get(1, 2)   then   grid.cells[5]
  Output: 'x'   then   'x'
  Input:  grid.get(0, 3)
  Output: throws a RangeError   (column 3 does not exist, even though index 3 does)
  ```

- **Explanation:** Row 1 starts at index 3 and column 2 is two further, so cell `(1, 2)` is index 5, the last cell. `(0, 3)` would map to index 3, which belongs to `(1, 0)`, so it must be rejected by the column check.
- **Hints:**
  - **Hint 1:** What are the two smallest and largest values a column may have?
  - **Hint 2:** Write one helper that checks both numbers, and call it from `get` and `set`.
  - **Hint 3:** Reject if `row` is not a whole number in `0` to `rows - 1`, or `column` is not a whole number in `0` to `columns - 1`. Then use `this.cells[row * this.columns + column]`.
- **Starter code:**

  ```js
  class Grid {
    constructor(rows, columns, fillValue) {
      this.rows = rows;
      this.columns = columns;
      this.cells = new Array(rows * columns).fill(fillValue);
    }

    get(row, column) {
      // TODO: validate row and column, then return the cell
    }

    set(row, column, value) {
      // TODO: validate row and column, then store the value
    }

    toRows() {
      const result = [];
      for (let row = 0; row < this.rows; row += 1) {
        const line = [];
        for (let column = 0; column < this.columns; column += 1) {
          line.push(this.cells[row * this.columns + column]);
        }
        result.push(line);
      }
      return result;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Ring Buffer: Keep the Last N

- **Difficulty:** Basic
- **Concepts:** circular buffer, overwrite the oldest, wrap-around reads
- **Problem description:** A `RingBuffer` of capacity `N` keeps only the `N` most recent items. `start` is the slot of the oldest item and `size` is how many items it holds. Complete `add(value)`: while there is room it stores the value at slot `(start + size) % capacity` and returns `undefined`; when full it **overwrites the oldest item**, moves `start` one step forward (wrapping), and returns the item it threw away. Complete `get(offset)`: `offset` 0 is the oldest item, and an invalid offset throws a `RangeError`.
- **Input:** `value` for `add`; `offset` for `get`.
- **Output:** `add` returns the evicted item or `undefined`; `get` returns an item.
- **Constraints:** `capacity >= 1`. Nothing may be slid: every `add` is O(1).
- **Example:**

  ```text
  Input:  const ring = new RingBuffer(3);
          ring.add(1), ring.add(2), ring.add(3), ring.add(4)
  Output: undefined, undefined, undefined, 1
  Input:  ring.toArray()   then   ring.get(0)   then   ring.get(2)
  Output: [2, 3, 4]   then   2   then   4
  Input:  ring.get(3)
  Output: throws a RangeError
  ```

- **Explanation:** The fourth `add` finds the ring full, replaces `1` (the oldest), and returns it. Oldest first, the contents are now `2, 3, 4`.
- **Hints:**
  - **Hint 1:** Two cases for `add`: not full, and full.
  - **Hint 2:** When full, the slot to overwrite is `start`, and after overwriting it `start` becomes `(start + 1) % capacity`.
  - **Hint 3:** `get(offset)` reads slot `(start + offset) % capacity` after checking `0 <= offset < size`.
- **Starter code:**

  ```js
  class RingBuffer {
    constructor(capacity) {
      this.capacity = capacity;
      this.storage = new Array(capacity).fill(undefined);
      this.start = 0;
      this.size = 0;
    }

    add(value) {
      // TODO: store the value, overwriting the oldest item when full; return the evicted item
    }

    get(offset) {
      // TODO: return the item `offset` places after the oldest, or throw a RangeError
    }

    toArray() {
      const items = [];
      for (let offset = 0; offset < this.size; offset += 1) {
        items.push(this.storage[(this.start + offset) % this.capacity]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Merge Two Sorted DynamicArrays

- **Difficulty:** Intermediate
- **Concepts:** merging two sorted sequences, two read positions, a pre-sized result
- **Problem description:** Two `DynamicArray` objects `first` and `second` hold numbers in ascending order. Return a **new** `DynamicArray` holding all their numbers in ascending order. Keep one read position in each input and always take the smaller current item (on a tie take from `first`). Because the final size is known, create the result with capacity `first.size + second.size` so that it never has to resize. The inputs must not change.
- **Input:** `first`, `second`: `DynamicArray` objects of numbers, each already sorted ascending (either may be empty).
- **Output:** A new `DynamicArray`.
- **Constraints:** Use the arrays' `get` and `size`, and the result's `push`. The result's `resizeCount` must be `0`. Do not sort.
- **Example:**

  ```text
  Input:  first = [1, 4, 9],  second = [2, 4, 10]
  Output: [1, 2, 4, 4, 9, 10], capacity 6, resizeCount 0
  Input:  first = [],  second = [5]
  Output: [5]
  ```

- **Explanation:** Compare `1` and `2`: take 1. Compare `4` and `2`: take 2. Then `4` against `4`: tie, take the one from `first`, and so on, until one input runs out and the other's remaining items are appended.
- **Hints:**
  - **Hint 1:** Imagine two stacks of sorted cards; you always pick the smaller top card.
  - **Hint 2:** Use `i` for `first` and `j` for `second`, and loop while both still have items. Afterwards one input may have items left.
  - **Hint 3:** While both inputs have unused items, push the smaller current item to the result and advance only that input's position. Afterwards push whatever is left of `first`, then whatever is left of `second`.
- **Starter code:**

  ```js
  // Assumes the DynamicArray kit from "How to use this file" is pasted above.
  function mergeSortedArrays(first, second) {
    // TODO: return a new DynamicArray with every item of both inputs, in ascending order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Shrink When Mostly Empty

- **Difficulty:** Intermediate
- **Concepts:** shrink policy, quarter-full rule, minimum capacity
- **Problem description:** A dynamic array that never shrinks keeps its memory after a big clean-out. Add `popAndShrink()`. It removes and returns the last item (an empty array returns `undefined` and changes nothing). After removing, if `size * 4 <= capacity` **and** `capacity > 4`, halve the capacity with `resize`, but never below 4. Shrinking at a quarter full, not at half full, leaves room to grow again without an immediate resize.
- **Input:** Nothing.
- **Output:** The removed item, or `undefined`.
- **Constraints:** Use `this.resize`. The capacity never drops below 4 because of this method.
- **Example:**

  ```text
  Input:  list has capacity 16 and holds 5 items
          popAndShrink()  (size 4)    popAndShrink()  (size 3)    popAndShrink()  (size 2)    popAndShrink()  (size 1)
  Output: capacity after each call: 8, 8, 4, 4
  ```

- **Explanation:** With 4 items `4 * 4 <= 16`, so the capacity halves to 8. With 3 items `12 <= 8` is false. With 2 items `8 <= 8` is true, so it halves to 4. With 1 item `4 <= 4` is true, but the capacity is already 4, so it stays.
- **Hints:**
  - **Hint 1:** Remove the item first, exactly like `pop`, then decide about shrinking.
  - **Hint 2:** The shrink test uses the size **after** the removal.
  - **Hint 3:** If the array is empty return `undefined`. Otherwise pop the last item, then (using the new `size`) halve the capacity with `resize` when the array is at most a quarter full and the capacity is above 4. Return the popped item.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    popAndShrink() {
      // TODO: remove and return the last item, then halve the capacity if the array is a quarter full
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Compare Growth Policies

- **Difficulty:** Intermediate
- **Concepts:** growth policies, counting copies, comparing designs
- **Problem description:** An array starts with capacity 1. Compare three rules for growing a full array: `plusOne` adds 1 slot, `plusTen` adds 10 slots, and `doubling` multiplies the capacity by 2. For a number of pushes, return how many items each rule copies in total (a resize copies every stored item). The answer shows why only doubling keeps `push` amortized O(1).
- **Input:** `pushes`: the number of pushes.
- **Output:** An object `{ plusOne, plusTen, doubling }` of copy counts.
- **Constraints:** `0 <= pushes <= 100000`.
- **Example:**

  ```text
  Input:  compareGrowthCosts(5)
  Output: { plusOne: 10, plusTen: 1, doubling: 7 }
  Input:  compareGrowthCosts(20)
  Output: { plusOne: 190, plusTen: 12, doubling: 31 }
  Input:  compareGrowthCosts(1000)
  Output: { plusOne: 499500, plusTen: 49600, doubling: 1023 }
  ```

- **Explanation:** For 20 pushes, `plusOne` resizes at sizes 1 to 19 (1 + 2 + ... + 19 = 190); `plusTen` resizes at sizes 1 and 11 (1 + 11 = 12); doubling resizes at sizes 1, 2, 4, 8, 16 (31). At 1000 pushes `plusTen` has become only ten times cheaper than `plusOne`, but both are huge compared with doubling.
- **Hints:**
  - **Hint 1:** The simulation is the same for all three; only the growth step differs.
  - **Hint 2:** Write one helper that takes a function describing how to compute the next capacity.
  - **Hint 3:** For each push: if the array is full, add `size` to the copies and let the growth rule compute the new capacity; then add 1 to `size`. Call this helper once per rule.
- **Starter code:**

  ```js
  function compareGrowthCosts(pushes) {
    // TODO: return { plusOne, plusTen, doubling } with the total copies for each rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Worst Push and Total Cost

- **Difficulty:** Intermediate
- **Concepts:** cost of one operation versus total cost, amortized thinking
- **Problem description:** Count the cost of each push as `1` (the write) plus the number of items copied if that push triggered a resize. The array starts with capacity 1 and doubles when full. Return the **worst** cost of any single push and the **total** cost of all pushes. The two numbers show why amortized O(1) is not the same as "every push is O(1)": the worst push grows with the array, while the total stays below 3 times the number of pushes.
- **Input:** `pushes`: the number of pushes.
- **Output:** An object `{ worst, total }`. For no pushes both are `0`.
- **Constraints:** `0 <= pushes <= 1000000`.
- **Example:**

  ```text
  Input:  pushCostProfile(9)
  Output: { worst: 9, total: 24 }
  Input:  pushCostProfile(1)
  Output: { worst: 1, total: 1 }
  Input:  pushCostProfile(0)
  Output: { worst: 0, total: 0 }
  ```

- **Explanation:** The nine push costs are 1, 2, 3, 1, 5, 1, 1, 1, 9. Their sum is 24 and the largest is the ninth push, which copies 8 items (cost 9).
- **Hints:**
  - **Hint 1:** Work out the cost of one push first: 1, or more when it resizes.
  - **Hint 2:** Keep two accumulators: the best-so-far maximum and the running sum.
  - **Hint 3:** For each push start with cost 1; if the array is full, add `size` to the cost and double the capacity. Add the cost to the total, update the worst cost if this one is larger, then add 1 to `size`.
- **Starter code:**

  ```js
  function pushCostProfile(pushes) {
    // TODO: return { worst, total } for the push costs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: A Rotating View

- **Difficulty:** Intermediate
- **Concepts:** offset and modulo, O(1) rotation, negative remainders
- **Problem description:** Rotating an array by moving every item costs O(n). A `RotatedArray` instead keeps the items where they are and remembers an `offset`: the physical index of logical index 0. Logical index `i` lives at slot `(offset + i) % length`. Complete `rotateLeft(steps)`, which makes the item at logical index `steps` the new first item by changing only `offset`, and `get(index)`. Negative `steps` rotate right, and `steps` may exceed the length. An empty view ignores rotation.
- **Input:** `steps`: any whole number. `index`: any value.
- **Output:** `get` returns an item and throws a `RangeError` for an invalid index; `rotateLeft` returns nothing.
- **Constraints:** `rotateLeft` must not move items. In JavaScript `-1 % 5` is `-1`, so negative offsets need care.
- **Example:**

  ```text
  Input:  const view = new RotatedArray([1, 2, 3, 4, 5]);  view.rotateLeft(2)
  Output: view.toArray() is [3, 4, 5, 1, 2]
  Input:  view.rotateLeft(-1)
  Output: view.toArray() is [2, 3, 4, 5, 1];  view.get(0) is 2
  ```

- **Explanation:** After `rotateLeft(2)` the offset is 2, so logical index 0 reads slot 2 (the value 3). Rotating right by one subtracts 1 from the offset, giving 1, and the view starts at the value 2.
- **Hints:**
  - **Hint 1:** What must stay the same? What is the only number that changes?
  - **Hint 2:** New offset = `(offset + steps)` wrapped into `0` to `length - 1`. For negative sums, add `length` before the final `%`.
  - **Hint 3:** If the length is 0, do nothing. Otherwise add `steps` to the offset, take the remainder after dividing by the length, add the length, and take the remainder again, so negative results wrap into `0` to `length - 1`. `get` checks the index, then reads slot `(offset + index) % length`.
- **Starter code:**

  ```js
  class RotatedArray {
    constructor(items) {
      this.items = [];
      for (const item of items) {
        this.items.push(item);
      }
      this.offset = 0;
    }

    rotateLeft(steps) {
      // TODO: change only this.offset
    }

    get(index) {
      // TODO: return the item at logical index, or throw a RangeError
    }

    toArray() {
      const result = [];
      for (let index = 0; index < this.items.length; index += 1) {
        result.push(this.items[(this.offset + index) % this.items.length]);
      }
      return result;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Insert Into a Sorted DynamicArray

- **Difficulty:** Intermediate
- **Concepts:** keeping an array sorted, finding the position, reusing `insertAt`
- **Problem description:** Add `insertSorted(value)` to a `DynamicArray` whose numbers are in ascending order. It must insert `value` so that the array stays in ascending order, and return the index where it was placed. Scan from the front for the first item **greater than** `value` and insert there; if no item is greater, append. A value equal to existing items goes **after** them. Reuse the kit's `insertAt` for the sliding.
- **Input:** `value`: a number.
- **Output:** The index the value was inserted at.
- **Constraints:** The array is already sorted ascending. A linear scan is fine; binary search belongs to a later topic.
- **Example:**

  ```text
  Input:  list holds [10, 20, 30];  list.insertSorted(25)
  Output: 2;  the array is [10, 20, 25, 30]
  Input:  list.insertSorted(20)
  Output: 2;  the array is [10, 20, 20, 25, 30]
  Input:  list.insertSorted(99)
  Output: 5;  the array ends with 99
  ```

- **Explanation:** The first item above 25 is 30, at index 2, so 25 goes there. For 20, the first item above it is now 25 at index 2, so the new 20 lands after the old one. 99 is larger than everything, so it is appended at index `size`.
- **Hints:**
  - **Hint 1:** Which index should the new item take?
  - **Hint 2:** Walk the items until one is bigger than `value`; stop there.
  - **Hint 3:** Start at position 0 and move forward while the position is inside the array and the item there is not greater than `value`. Insert at the position where you stopped with `insertAt`, and return it.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    insertSorted(value) {
      // TODO: insert value so the array stays ascending; return the index used
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Swap Remove

- **Difficulty:** Intermediate
- **Concepts:** O(1) removal, order does not matter, clearing the last slot
- **Problem description:** `removeAt` keeps the order but slides every later item. When the order does not matter (a bag of enemies in a game, for instance) there is a faster way. Add `swapRemove(index)`: it removes and returns the item at `index`, fills the hole with the **last** item, clears the last slot and lowers `size`. Nothing else moves, so the cost does not depend on the size. An invalid index throws a `RangeError`.
- **Input:** `index`: the position of the item to remove.
- **Output:** The removed item.
- **Constraints:** The relative order of the other items may change. Do not call `removeAt`.
- **Example:**

  ```text
  Input:  list holds [A, B, C, D];  list.swapRemove(1)
  Output: 'B';  the array is [A, D, C]
  Input:  list.swapRemove(2)
  Output: 'C';  the array is [A, D]
  Input:  list.swapRemove(5)
  Output: throws a RangeError
  ```

- **Explanation:** The last item, `D`, jumps into slot 1. When the item to remove is already the last one, there is nothing to move into the hole, so it behaves like `pop`.
- **Hints:**
  - **Hint 1:** Which single item can fill the hole without sliding anything?
  - **Hint 2:** Save the removed item first. The last item sits at `size - 1`.
  - **Hint 3:** Check the index and save the item. Copy the last item into the hole, clear the last slot, lower `size`, and return the saved item. (If the item removed is the last one, the copy and the clear touch the same slot; doing the clear last keeps the result correct.)
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    swapRemove(index) {
      // TODO: remove the item at index by moving the last item into its place
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: First Free Run

- **Difficulty:** Intermediate
- **Concepts:** contiguous free space, why arrays need unbroken room, run counting
- **Problem description:** An array needs **contiguous** free memory. Memory is modelled as an array of cells: `null` is a free cell and anything else (a block name) is in use. Return the start index of the first run of `needed` consecutive free cells, or `-1` if there is none. This is how an allocator finds room for a new block.
- **Input:** `memory`: an array of cells. `needed`: how many consecutive free cells are required.
- **Output:** The start index of the first suitable run, or `-1`.
- **Constraints:** `needed >= 1`. Scan the memory once.
- **Example:**

  ```text
  Input:  firstFreeRun(['A', 'A', null, null, 'B', null, null, null], 2)
  Output: 2
  Input:  firstFreeRun(['A', 'A', null, null, 'B', null, null, null], 3)
  Output: 5
  Input:  firstFreeRun(['A', 'A', null, null, 'B', null, null, null], 4)
  Output: -1
  ```

- **Explanation:** Cells 2 and 3 are free, which is enough for a block of 2. A block of 3 does not fit there (cell 4 is in use), so the first run of three is at 5 to 7. Nowhere are four free cells in a row, even though five cells are free in total.
- **Hints:**
  - **Hint 1:** Free cells in total do not help; they must be neighbours.
  - **Hint 2:** Keep a counter of the current run length and reset it at every used cell.
  - **Hint 3:** `run = 0`; for each cell: if free, `run += 1` and when `run === needed` return `index - needed + 1`; otherwise `run = 0`. Return `-1` at the end.
- **Starter code:**

  ```js
  function firstFreeRun(memory, needed) {
    // TODO: return the start index of the first run of `needed` free (null) cells, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Array View Without Copying

- **Difficulty:** Intermediate
- **Concepts:** views over shared storage, slicing in O(1), offsets
- **Problem description:** The built-in `slice` copies items: O(n). An `ArrayView` does not. It stores a reference to a shared `storage` block plus a `start` position and a `length`, so a slice is just a new view of the same block. Complete `get(index)`, `set(index, value)` and `slice(from, to)`. Positions are relative to the view. `slice(from, to)` covers positions `from` up to but not including `to`; it needs `0 <= from <= to <= length`. Writes through one view must show up in every view of that block. Bad indexes or ranges throw a `RangeError`.
- **Input:** `index`, `from`, `to`: whole numbers. `value`: anything.
- **Output:** `get` returns an item; `set` returns nothing; `slice` returns a new `ArrayView`.
- **Constraints:** `slice` must not copy items. Valid `get`/`set` indexes are `0` to `length - 1`.
- **Example:**

  ```text
  Input:  const block = [10, 20, 30, 40, 50];  const whole = new ArrayView(block, 0, 5);
          const middle = whole.slice(1, 4);  middle.toArray()
  Output: [20, 30, 40]
  Input:  middle.set(0, 99);  block[1]  and  whole.get(1)
  Output: 99  and  99
  Input:  middle.get(3)
  Output: throws a RangeError
  ```

- **Explanation:** `middle` starts at physical index 1 and has length 3. Its position 0 is block index `1 + 0`, so writing 99 there changes the shared block. Position 3 is outside a length-3 view.
- **Hints:**
  - **Hint 1:** What does a view need to remember to find an item in the shared block?
  - **Hint 2:** Position `i` of a view that starts at `start` is block index `start + i`.
  - **Hint 3:** `slice` checks the range, then returns a new view over the **same** storage whose start is this view's start plus `from` and whose length is `to - from`. `get` and `set` check the index and use start plus index.
- **Starter code:**

  ```js
  class ArrayView {
    constructor(storage, start, length) {
      this.storage = storage;
      this.start = start;
      this.length = length;
    }

    get(index) {
      // TODO: return the item at position index of this view
    }

    set(index, value) {
      // TODO: store the value at position index of this view
    }

    slice(from, to) {
      // TODO: return a new view of positions from..to-1 that shares the same storage
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.length; index += 1) {
        items.push(this.storage[this.start + index]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Remove Many Indexes in One Pass

- **Difficulty:** Intermediate
- **Concepts:** batch removal, read and write positions, counting moves
- **Problem description:** Removing several items by calling `removeAt` for each index slides the tail once per removal. Add `removeIndexes(sortedIndexes)`, which removes **all** the given positions in a single pass. `sortedIndexes` lists valid, distinct positions in increasing order. Walk every position with a read index; skip positions that are in the list; copy the others to the next write position; then clear the spare slots and set `size`. Return how many kept items ended up in a **different slot** than before.
- **Input:** `sortedIndexes`: an array of valid item indexes, strictly increasing (it may be empty).
- **Output:** The number of kept items that moved.
- **Constraints:** One pass; do not call `removeAt`. The capacity does not change.
- **Example:**

  ```text
  Input:  list holds [a, b, c, d, e, f];  list.removeIndexes([1, 3])
  Output: 3;  the array is [a, c, e, f]
  Input:  list.removeIndexes([])
  Output: 0;  the array is unchanged
  ```

- **Explanation:** `b` and `d` are removed. The kept items `c` (slot 2 to 1), `e` (4 to 2) and `f` (5 to 3) move; `a` stays. That is 3 moves, where calling `removeAt(3)` and then `removeAt(1)` would have slid 2 + 3 = 5 items.
- **Hints:**
  - **Hint 1:** Keep a second counter that points into `sortedIndexes`, telling which position is removed next.
  - **Hint 2:** A kept item moves exactly when its write position differs from its read position.
  - **Hint 3:** Keep `next` (which listed index is waiting) and `write`. For each `read` position: if it equals the waiting listed index, skip it and advance `next`; otherwise copy the item to `write` (counting a move when `write` differs from `read`) and advance `write`. At the end clear the slots from `write` on and set `size`.
- **Starter code:**

  ```js
  class DynamicArray {
    // ...kit methods...

    removeIndexes(sortedIndexes) {
      // TODO: remove the listed positions in one pass; return how many kept items moved
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Rotate by Cycles

- **Difficulty:** Medium
- **Concepts:** in-place rotation, cycles, gcd, counting writes
- **Problem description:** Rotate `items` to the **right** by `steps` places **in place**, with no second array, writing every item into its final slot exactly once. The item at slot `i` belongs at slot `(i + k) % n`, where `n` is the length and `k` is `steps` reduced to `0 .. n - 1` (negative steps rotate left). Carry the item from slot `s`, drop it at `(s + k) % n`, pick up the item that was there, and continue until you are back at `s`: one **cycle**. If it ends before all `n` items are placed, start another at `s + 1`. There are `gcd(n, k)` cycles. Return the number of slot writes.
- **Input:** `items`: an array (changed in place). `steps`: any whole number.
- **Output:** The number of writes: `n` when something moves, `0` when `k` is `0` or the array is empty.
- **Constraints:** No `slice`, `concat`, spread or second array. Hold at most one carried item in a variable.
- **Example:**

  ```text
  Input:  const a = [1, 2, 3, 4, 5, 6];  rotateRightByCycles(a, 2)
  Output: 6;  a is [5, 6, 1, 2, 3, 4]    (gcd(6, 2) = 2 cycles of 3 writes)
  Input:  const b = [1, 2, 3, 4, 5];  rotateRightByCycles(b, 2)
  Output: 5;  b is [4, 5, 1, 2, 3]       (gcd(5, 2) = 1 cycle of 5 writes)
  Input:  const c = [1, 2, 3];  rotateRightByCycles(c, 3)
  Output: 0;  c is unchanged
  ```

- **Explanation:** For six items and `k = 2`, one cycle visits slots 0, 2, 4 and the second visits 1, 3, 5. With five items one cycle visits 0, 2, 4, 1, 3. A full turn (`k = 0`) moves nothing.
- **Hints:**
  - **Hint 1:** Where does the item at slot 0 end up? And the item that was displaced there?
  - **Hint 2:** The number of cycles is the greatest common divisor of `n` and `k`; use Euclid's loop. Each cycle ends when you are back at its start slot.
  - **Hint 3:** For each start slot from `0` to `gcd - 1`: pick up the item at the start slot, then repeat: compute the next slot `(current + k) % n`, put the carried item there while picking up the one that was there, count a write, move `current` to that slot. Stop the cycle when `current` is back at the start slot.
- **Starter code:**

  ```js
  function rotateRightByCycles(items, steps) {
    // TODO: rotate items right by `steps` in place and return the number of writes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Gap Buffer Text Editor

- **Difficulty:** Medium
- **Concepts:** an array with a movable gap, cursor, amortized growth
- **Problem description:** Text editors often store text in a **gap buffer**: one array with an empty gap at the cursor. The text before the cursor is at the start of the array, the text after it at the end, and the unused slots between them are the gap. Typing fills the gap (no sliding); moving the cursor moves the gap, sliding only as many characters as the cursor travelled. Complete `insert(character)`, `moveCursor(position)` and `deleteBefore()`. `gapStart` is the cursor position and `gapEnd` is the index of the first character after the gap. When the gap is empty, `insert` first doubles the array, moving the text after the cursor to the end of the new array.
- **Input:** `character`: a one-character string. `position`: a cursor position.
- **Output:** `insert` and `moveCursor` return nothing; `deleteBefore` returns the deleted character or `undefined` at the start.
- **Constraints:** `moveCursor` accepts whole numbers `0` to `textLength()`, otherwise it throws a `RangeError`. No `splice`, `slice` or string building inside these methods.
- **Example:**

  ```text
  Input:  const editor = new GapBuffer(4);  type 'a', 'b', 'c'
          editor.moveCursor(1);  editor.insert('X');  editor.toString()
  Output: 'aXbc'
  Input:  editor.deleteBefore()  then  editor.toString()
  Output: 'X'  then  'abc'
  Input:  editor.moveCursor(0);  editor.deleteBefore()
  Output: undefined
  ```

- **Explanation:** After `moveCursor(1)` the gap sits between `a` and `bc`, so `X` goes straight into it. `deleteBefore` removes the character just before the cursor (that `X`). At the start of the text there is nothing before the cursor.
- **Hints:**
  - **Hint 1:** Moving the cursor left by one means one character jumps from before the gap to after it.
  - **Hint 2:** Left: `gapStart -= 1; gapEnd -= 1; storage[gapEnd] = storage[gapStart]`. Right is the mirror image.
  - **Hint 3:** `insert`: when the gap is empty, make a block twice as big, copy the left part to its front and the right part to its end (then update `gapEnd`); write the character at `gapStart` and move `gapStart` forward. `deleteBefore`: when the cursor is at 0 return `undefined`; otherwise move `gapStart` back by one and return the character that was there.
- **Starter code:**

  ```js
  class GapBuffer {
    constructor(capacity = 4) {
      this.storage = new Array(capacity).fill(undefined);
      this.gapStart = 0;
      this.gapEnd = capacity;
    }

    textLength() {
      return this.storage.length - (this.gapEnd - this.gapStart);
    }

    toString() {
      let text = '';
      for (let index = 0; index < this.gapStart; index += 1) {
        text += this.storage[index];
      }
      for (let index = this.gapEnd; index < this.storage.length; index += 1) {
        text += this.storage[index];
      }
      return text;
    }

    insert(character) {
      // TODO: grow if the gap is empty, then write the character at the cursor
    }

    moveCursor(position) {
      // TODO: move the gap so that gapStart equals position
    }

    deleteBefore() {
      // TODO: remove the character before the cursor and return it
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Resize a Ring Buffer

- **Difficulty:** Medium
- **Concepts:** unwrapping a circular buffer, physical versus logical order, keeping the newest items
- **Problem description:** Copying a ring buffer's block slot by slot into a bigger block would keep the items in their **physical** order, which is wrong once the ring has wrapped around: `start` would point into the middle. Complete `resize(newCapacity)`. Copy the items in **logical order** (oldest first) into a new block starting at slot 0, and set `start` to 0. If `newCapacity` is smaller than the number of items, keep only the **newest** `newCapacity` items. A `newCapacity` below 1 or not a whole number throws a `RangeError` and changes nothing.
- **Input:** `newCapacity`: a whole number, `1` or more.
- **Output:** Nothing. The ring changes.
- **Constraints:** After `resize`, `add` must keep working with the new capacity. Do not rely on `toArray` inside the method.
- **Example:**

  ```text
  Input:  const ring = new RingBuffer(3);  add 1, 2, 3, 4, 5     (storage [4, 5, 3], start 2)
          ring.resize(5)
  Output: ring.toArray() is [3, 4, 5];  start is 0;  storage is [3, 4, 5, undefined, undefined]
  Input:  ring.resize(2)
  Output: ring.toArray() is [4, 5]      (the oldest item was dropped)
  ```

- **Explanation:** The oldest item of the wrapped ring is at slot 2. Copying in logical order places 3, 4, 5 at slots 0 to 2 of the new block. Shrinking to 2 slots keeps the two newest items.
- **Hints:**
  - **Hint 1:** Which slot holds the oldest item? Which holds the second oldest?
  - **Hint 2:** The item at logical offset `o` is at slot `(start + o) % capacity`.
  - **Hint 3:** Work out how many items to keep (the smaller of `size` and `newCapacity`) and how many of the oldest to drop. Copy the kept items, oldest first, into slots `0, 1, 2, ...` of a new block, reading each one at slot `(start + dropped + offset) % capacity`. Then replace `storage` and `capacity`, and reset `start` and `size`.
- **Starter code:**

  ```js
  class RingBuffer {
    constructor(capacity) {
      this.capacity = capacity;
      this.storage = new Array(capacity).fill(undefined);
      this.start = 0;
      this.size = 0;
    }

    add(value) {
      if (this.size < this.capacity) {
        this.storage[(this.start + this.size) % this.capacity] = value;
        this.size += 1;
      } else {
        this.storage[this.start] = value;
        this.start = (this.start + 1) % this.capacity;
      }
    }

    resize(newCapacity) {
      // TODO: copy the items in logical order into a new block, keeping the newest if it shrinks
    }

    toArray() {
      const items = [];
      for (let offset = 0; offset < this.size; offset += 1) {
        items.push(this.storage[(this.start + offset) % this.capacity]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Grow a Block in Memory

- **Difficulty:** Medium
- **Concepts:** grow in place versus relocate, contiguous runs, copying a block
- **Problem description:** Memory is an array of cells: `null` is free and a string such as `'A'` marks a cell used by the block with that name (one run of consecutive cells per name). Write `growBlock(memory, id, extraCells)`. If the `extraCells` cells right after the block are all free and inside the memory, mark them with `id` (**in place**) and return the block's start. Otherwise **relocate**: find the first run of `length + extraCells` free cells (the block's own cells are not free while it is copied), mark it with `id`, free the old cells, and return the new start. If there is no such run, change nothing and return `-1`.
- **Input:** `memory`: the cells (changed in place). `id`: the block's name. `extraCells`: how many cells to add (`>= 1`).
- **Output:** The start index of the block after growing, or `-1`.
- **Constraints:** The block `id` exists. Use loops, not `indexOf`.
- **Example:**

  ```text
  Input:  memory = ['A', 'A', null, null, 'B', null, null, null];  growBlock(memory, 'A', 2)
  Output: 0;  memory is ['A', 'A', 'A', 'A', 'B', null, null, null]      (in place)
  Input:  memory = ['A', 'A', null, 'B', null, null, null, null];  growBlock(memory, 'A', 2)
  Output: 4;  memory is [null, null, null, 'B', 'A', 'A', 'A', 'A']      (relocated)
  Input:  memory = ['A', 'A', null, null, 'B', null, null, null];  growBlock(memory, 'A', 3)
  Output: -1;  memory is unchanged
  ```

- **Explanation:** In the first call cells 2 and 3 are free, so the block extends. In the second, cell 3 belongs to `B`, so the block needs four free cells in a row, first available at 4 to 7. In the third, a run of five is needed and the memory only has runs of 2 and 3.
- **Hints:**
  - **Hint 1:** First find where the block starts and where it ends.
  - **Hint 2:** Check the cells after the end: all free? If so, fill them. If not, search the memory for a free run (only `null` cells count).
  - **Hint 3:** Find `start` and `end` of the block. In place if `end + extra` fits and those cells are all `null`. Otherwise scan with a run counter for `blockLength + extra` nulls; if found, write `id` over the run, set the old cells to `null`, return the run's start.
- **Starter code:**

  ```js
  function growBlock(memory, id, extraCells) {
    // TODO: grow the block in place if possible, else relocate it, else return -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Chunked Array

- **Difficulty:** Medium
- **Concepts:** growth without copying, index arithmetic across blocks, trade-offs
- **Problem description:** A dynamic array copies all its items when it grows. A **chunked array** avoids that: it keeps its items in fixed-size chunks and a small list `chunks` of them. When every chunk is full, `push` adds a **new** empty chunk (`new Array(chunkSize).fill(undefined)`) and never copies or moves an existing chunk. Item `i` lives in chunk `Math.floor(i / chunkSize)` at slot `i % chunkSize`. Complete `push(value)`, `get(index)` and `set(index, value)`. A bad index (not a whole number from `0` to `size - 1`) throws a `RangeError`. The cost of this design: the items are not contiguous, and every access does a division and a remainder.
- **Input:** `value`, `index`: as usual.
- **Output:** `get` returns an item; `push` and `set` return nothing.
- **Constraints:** `chunkSize >= 1`. Existing chunk objects must stay the same objects after any number of pushes.
- **Example:**

  ```text
  Input:  const list = new ChunkedArray(4);  push the values 0 to 9;  list.chunks.length
  Output: 3     (chunks hold 4, 4 and 2 items)
  Input:  list.get(9)  then  list.get(10)
  Output: 9  then  throws a RangeError
  ```

- **Explanation:** Ten items need three chunks of four slots. Item 9 is in chunk `Math.floor(9 / 4) = 2` at slot `9 % 4 = 1`. Index 10 is not an item.
- **Hints:**
  - **Hint 1:** When is a new chunk needed? Compare `size` with the total number of slots in all chunks.
  - **Hint 2:** The same arithmetic finds the chunk and the slot for `push`, `get` and `set`.
  - **Hint 3:** If `size` equals the total number of slots in all chunks, append a new empty chunk to `chunks`. Then write the value into the chunk and slot that the index arithmetic gives for index `size`, and add 1 to `size`.
- **Starter code:**

  ```js
  class ChunkedArray {
    constructor(chunkSize) {
      this.chunkSize = chunkSize;
      this.chunks = [];
      this.size = 0;
    }

    push(value) {
      // TODO: add a new chunk when all are full, then store the value
    }

    get(index) {
      // TODO: validate, then return the item
    }

    set(index, value) {
      // TODO: validate, then store the value
    }

    toArray() {
      const items = [];
      for (let index = 0; index < this.size; index += 1) {
        items.push(this.chunks[Math.floor(index / this.chunkSize)][index % this.chunkSize]);
      }
      return items;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Thrash Test for Shrink Policies

- **Difficulty:** Medium
- **Concepts:** shrink policy, hysteresis, counting resizes, comparing designs
- **Problem description:** Two shrink policies look alike but behave very differently. Model an array with two numbers: `capacity` (starting at 4) and `size` (starting at 0). `operations` is a string of `'p'` (push) and `'o'` (pop). A push that finds `size === capacity` first doubles the capacity (one resize), then adds 1 to `size`. A pop on an empty array does nothing; otherwise it subtracts 1 from `size` and then, if `size * shrinkDivisor <= capacity` **and** `capacity > 4`, halves the capacity (rounded down, never below 4): one resize. Divisor 2 shrinks at half full, divisor 4 at a quarter full. Return the total number of resizes.
- **Input:** `operations`: a string of `'p'` and `'o'`. `shrinkDivisor`: a whole number, `2` or more.
- **Output:** The number of resizes.
- **Constraints:** `0 <= operations.length <= 100000`.
- **Example:**

  ```text
  Input:  countResizes('pppppppp' + 'po'.repeat(10), 2)
  Output: 21
  Input:  countResizes('pppppppp' + 'po'.repeat(10), 4)
  Output: 2
  Input:  countResizes('ppppp', 4)
  Output: 1
  ```

- **Explanation:** Eight pushes grow the capacity from 4 to 8 (1 resize). Then each push finds the array full and doubles to 16. With divisor 2, the next pop leaves 8 items in 16 slots (half full), so the capacity halves again: two resizes per pair, 1 + 20 = 21. With divisor 4, `8 * 4 = 32 > 16`, so nothing shrinks, later pushes fit, and the only extra resize is the first doubling: 2.
- **Hints:**
  - **Hint 1:** Simulate the two numbers exactly as the rules say.
  - **Hint 2:** Use `for (const operation of operations)` and handle `'p'` and `'o'` separately.
  - **Hint 3:** For a push: if full, double the capacity and count a resize; then add 1 to `size`. For a pop: only if `size > 0`, subtract 1 from `size`, then test the shrink condition from the description and, if it holds, halve the capacity (not below 4) and count a resize.
- **Starter code:**

  ```js
  function countResizes(operations, shrinkDivisor) {
    // TODO: simulate the operations and return the total number of resizes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Insert a Column Into a Flat Grid

- **Difficulty:** Medium
- **Concepts:** in-place relayout, row-major index, writing from the back
- **Problem description:** A grid with `rows` rows and `columns` columns is stored in the flat array `flat`, row by row. Add a new **last column** filled with `fillValue`, so that `flat` holds `rows * (columns + 1)` items, **in place** with no second array. Every later row now starts further along: cell `(row, column)` moves from index `row * columns + column` to `row * (columns + 1) + column`, never to a smaller index. So first extend the array by `rows` slots, then move the cells starting from the **last** one, so nothing is overwritten before it has moved. Return the new number of columns.
- **Input:** `flat`: the array (changed in place). `rows`, `columns`: the current dimensions. `fillValue`: the value for the new cells.
- **Output:** `columns + 1`.
- **Constraints:** `rows >= 0`, `columns >= 1`, and `flat.length === rows * columns`. Use `flat.push` only to extend it; do not create another array.
- **Example:**

  ```text
  Input:  const flat = [1, 2, 3, 4, 5, 6];  insertColumnInPlace(flat, 2, 3, 0)
  Output: 4;  flat is [1, 2, 3, 0, 4, 5, 6, 0]
  Input:  const column = [1, 2, 3];  insertColumnInPlace(column, 3, 1, 'x')
  Output: 2;  column is [1, 'x', 2, 'x', 3, 'x']
  ```

- **Explanation:** The first row `1 2 3` keeps its place and gains a new cell; the second row `4 5 6` moves from index 3 to index 4. Moving from the back means the `6` goes to index 6 before anything overwrites it.
- **Hints:**
  - **Hint 1:** Which items have to move, and in which direction (towards higher indexes)?
  - **Hint 2:** Process the last row first, and inside a row the last column first.
  - **Hint 3:** Push `rows` copies of `fillValue`. Then go through the rows from last to first, and inside each row through the columns from last to first: copy the cell from its old index to its new index (use the two index formulas). When a row's cells are done, write `fillValue` into that row's new last cell.
- **Starter code:**

  ```js
  function insertColumnInPlace(flat, rows, columns, fillValue) {
    // TODO: add a last column of fillValue to the flat grid, in place; return the new column count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Lower-Triangular Storage

- **Difficulty:** Medium
- **Concepts:** triangular numbers, saving space, index formulas
- **Problem description:** In a **lower-triangular** matrix every cell above the diagonal (`column > row`) is 0, so storing all `n * n` cells wastes about half of them. A `TriangleStore` keeps only the cells with `column <= row` in a flat array of `n * (n + 1) / 2` slots, row after row: row 0 has 1 cell, row 1 has 2, and so on. Row `r` starts after the `1 + 2 + ... + r` cells of the rows above it, which is `r * (r + 1) / 2`, so cell `(row, column)` is at index `row * (row + 1) / 2 + column`. Complete `get` and `set`. Reading above the diagonal gives `0`. Writing a non-zero value there throws a `RangeError`; writing `0` is allowed and does nothing. Rows or columns outside `0` to `size - 1` throw a `RangeError`.
- **Input:** `row`, `column`: any values. `value`: anything.
- **Output:** `get` returns the stored value or `0`; `set` returns nothing.
- **Constraints:** Valid rows and columns are whole numbers `0` to `size - 1`.
- **Example:**

  ```text
  Input:  const store = new TriangleStore(4);  store.slotCount
  Output: 10
  Input:  store.set(3, 1, 7);  store.get(3, 1)  then  store.cells[7]
  Output: 7  then  7
  Input:  store.get(1, 3)  then  store.set(1, 3, 5)
  Output: 0  then  throws a RangeError
  ```

- **Explanation:** Rows 0 to 2 hold 1 + 2 + 3 = 6 cells, so row 3 starts at index 6; column 1 is one further: 7. The cell `(1, 3)` is above the diagonal, so it reads as 0 and cannot hold anything else.
- **Hints:**
  - **Hint 1:** Check the two coordinates first. Then decide whether the cell is above the diagonal.
  - **Hint 2:** The rows above row `r` hold `1 + 2 + ... + r = r * (r + 1) / 2` cells in total.
  - **Hint 3:** `get`: if `column > row` return `0`, else `cells[row * (row + 1) / 2 + column]`. `set`: if `column > row`, throw when `value !== 0`, otherwise return; else store at that index.
- **Starter code:**

  ```js
  class TriangleStore {
    constructor(size) {
      this.size = size;
      this.cells = new Array((size * (size + 1)) / 2).fill(0);
      this.slotCount = this.cells.length;
    }

    get(row, column) {
      // TODO: validate, return 0 above the diagonal, else the stored cell
    }

    set(row, column, value) {
      // TODO: validate, refuse non-zero values above the diagonal, else store the value
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Sparse Vector

- **Difficulty:** Medium
- **Concepts:** dense versus sparse storage, a `Map` of non-zero entries, cost by non-zero count
- **Problem description:** A vector with a million positions where almost all values are 0 wastes memory in an array. A `SparseVector` stores only the non-zero entries in a `Map` from index to value, while still behaving like a vector of `length` numbers. Complete `set(index, value)` (storing `0` deletes the entry), `get(index)` (a missing entry reads as `0`), `dot(other)` (the dot product: multiply positions with the same index and add; positions that are 0 in either vector contribute nothing, so loop over the entries of the vector that has fewer of them), and `toDense()` (a plain array of `length` numbers). Indexes outside `0` to `length - 1` throw a `RangeError`; `dot` on vectors of different lengths throws a `RangeError`.
- **Input:** `index`, `value`, `other`: as described.
- **Output:** `get` a number; `set` nothing; `dot` a number; `toDense` an array.
- **Constraints:** `storedCount()` (given) returns the number of stored entries. Never loop over all `length` positions in `get`, `set` or `dot`.
- **Example:**

  ```text
  Input:  const a = new SparseVector(1000);  a.set(3, 2);  a.set(500, 5);
          const b = new SparseVector(1000);  b.set(3, 4);  b.set(7, 1);
          a.dot(b)
  Output: 8      (only index 3 is non-zero in both: 2 * 4)
  Input:  a.storedCount()  then  a.get(4)
  Output: 2  then  0
  ```

- **Explanation:** `a` has non-zero entries at 3 and 500; `b` at 3 and 7. Only index 3 appears in both, giving 8. The vector stores 2 numbers instead of 1,000.
- **Hints:**
  - **Hint 1:** What does a position that is not in the map mean?
  - **Hint 2:** `map.has(index)`, `map.get(index)`, `map.set(index, value)` and `map.delete(index)` cover everything; `for (const [index, value] of map)` walks the entries.
  - **Hint 3:** `dot`: pick the vector with fewer entries; for each of its entries add `value * other.get(index)` to a total.
- **Starter code:**

  ```js
  class SparseVector {
    constructor(length) {
      this.length = length;
      this.entries = new Map();
    }

    storedCount() {
      return this.entries.size;
    }

    set(index, value) {
      // TODO: validate; store non-zero values, delete the entry for 0
    }

    get(index) {
      // TODO: validate; return the stored value or 0
    }

    dot(other) {
      // TODO: the dot product, looping over the vector with fewer stored entries
    }

    toDense() {
      // TODO: return a plain array of `length` numbers
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a DynamicArray Class

- **Difficulty:** Medium
- **Concepts:** putting everything together: growth, shrink, bounds, counting resizes
- **Problem description:** Build the complete `DynamicArray` from scratch, as a final test of this topic. Every method behaves as in the earlier problems: `get`, `set`, `push` (Problem 14), `pop` (15), `insertAt` (21), `removeAt` (22), `resize` (13, counting every successful call in `resizeCount`), `indexOf` (23) and `toArray`. Add `clear()`: size 0, every slot `undefined`, capacity kept. **Shrinking** is new here: after `pop` or `removeAt` removes an item, if `size * 4 <= capacity` and `capacity > 4`, call `resize` with `Math.max(4, Math.floor(capacity / 2))`.
- **Input:** As described per method.
- **Output:** As described per method.
- **Constraints:** Obey the pretend rule for `storage`. Run every check **before** changing anything, so that a refused call leaves the array as it was.
- **Example:**

  ```text
  Input:  const list = new DynamicArray(1);  push 1 to 20;  list.capacity  then  list.resizeCount
  Output: 32  then  5
  Input:  then pop 14 times;  list.size,  list.capacity,  list.resizeCount
  Output: 6,  16,  6
  Input:  list.removeAt(100)
  Output: throws a RangeError
  ```

- **Explanation:** Twenty pushes from capacity 1 double through 2, 4, 8, 16 and 32: five resizes. The first 11 pops leave 9 items, which is more than a quarter of 32. The 12th pop leaves 8 items: `8 * 4 <= 32`, so the capacity halves to 16 (the sixth resize). Two more pops leave 6 items, and `6 * 4 = 24 > 16`, so nothing else shrinks.
- **Hints:**
  - **Hint 1:** Reuse the pieces you wrote in problems 12 to 15, 21 and 22, and the shrink rule from problem 32.
  - **Hint 2:** Write the index check once and call it from `get`, `set`, `insertAt` and `removeAt` with different limits.
  - **Hint 3:** After every removal, once `size` has been lowered, apply the shrink rule from the description. Put it in one helper method that `pop` and `removeAt` both call.
- **Starter code:**

  ```js
  class DynamicArray {
    constructor(capacity = 4) {
      this.capacity = capacity;
      this.size = 0;
      this.storage = new Array(capacity).fill(undefined);
      this.resizeCount = 0;
    }

    get(index) {
      // TODO
    }

    set(index, value) {
      // TODO
    }

    push(value) {
      // TODO
    }

    pop() {
      // TODO
    }

    insertAt(index, value) {
      // TODO
    }

    removeAt(index) {
      // TODO
    }

    resize(newCapacity) {
      // TODO
    }

    indexOf(value) {
      // TODO
    }

    clear() {
      // TODO
    }

    toArray() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can compute the address of a slot, and the flat index of a grid cell, and go back again. (Problems 1, 9, 10)
- [ ] I can say which number to check an index against, `size` or `capacity`, and why. (Problems 2, 7, 12, 19)
- [ ] I can count the slides of an insert or a remove at any index. (Problems 4, 18, 21, 22)
- [ ] I can write `resize`, `push` and `pop` for a `DynamicArray`, including capacity zero and the empty array. (Problems 13-15)
- [ ] I can count the copies of a growth policy and show that doubling beats adding a fixed amount. (Problems 16, 17, 33, 34)
- [ ] I can insert and remove at an index, sliding in the safe direction. (Problems 21, 22, 36)
- [ ] I can remove or move many items with a single pass instead of repeated sliding. (Problems 27, 28, 40)
- [ ] I can use `%` for a ring and explain how a circular buffer overwrites the oldest item. (Problems 3, 30, 35, 43)
- [ ] I can rotate an array in place without a second array. (Problems 35, 41)
- [ ] I can explain when a block can grow in place and when it must move. (Problems 38, 44, 11)
- [ ] I can describe a shrink policy and why shrinking at half full thrashes. (Problems 32, 46, 50)
- [ ] I can compare dynamic, chunked, gap-buffer and sparse storage by their costs. (Problems 42, 45, 48, 49)

## Solutions and Explanations

### Solution 01: Slot Address

```js
const assert = require('node:assert/strict');

function slotAddress(startAddress, slotSize, index) {
  return startAddress + index * slotSize;
}

assert.equal(slotAddress(1000, 4, 3), 1012);
assert.equal(slotAddress(2000, 8, 0), 2000);
assert.equal(slotAddress(5000, 1, 250), 5250); // additional test: one-byte slots
assert.equal(slotAddress(1000, 4, 1000000), 4001000); // a huge index costs the same
console.log('Solution 01: all tests passed');
```

**Approach:** The slots are side by side and equal in width, so the slot `index` places after the start begins `index * slotSize` bytes later. No loop is needed, which is exactly why array access is O(1): the work does not grow with the index.

**Dry run:** `slotAddress(1000, 4, 3)`:

| Step | Value |
|---|---|
| `index * slotSize` | 3 * 4 = 12 |
| `startAddress + 12` | 1012 |

**Time complexity:** O(1). One multiplication and one addition, whatever the index.

**Space complexity:** O(1) auxiliary. No extra storage.

**Edge cases:** Index 0 returns the start address; a slot size of 1 makes the address `start + index`.

**Additional test:** `slotAddress(5000, 1, 250)` is `5250` (asserted above).

### Solution 02: Is the Index Valid

```js
const assert = require('node:assert/strict');

function isValidIndex(size, index) {
  return Number.isInteger(index) && index >= 0 && index < size;
}

assert.equal(isValidIndex(5, 4), true);
assert.equal(isValidIndex(5, 5), false);
assert.equal(isValidIndex(0, 0), false); // an empty array has no valid index
assert.equal(isValidIndex(5, 0), true); // first slot
assert.equal(isValidIndex(5, -1), false);
assert.equal(isValidIndex(5, 2.5), false); // additional test: fractions are not slots
assert.equal(isValidIndex(5, '1'), false); // text is not a number
assert.equal(isValidIndex(5, NaN), false);
console.log('Solution 02: all tests passed');
```

**Approach:** An index must be a whole number, not below 0, and below `size` (the last item is at `size - 1`). `Number.isInteger` is strict: it is `false` for `2.5`, `NaN` and the text `'1'`, so one call removes three kinds of bad input. The comparisons then reject negatives and anything at or past `size`.

**Dry run:**

| Call | `Number.isInteger` | `>= 0` | `< size` | Result |
|---|---|---|---|---|
| `(5, 4)` | true | true | true | `true` |
| `(5, 5)` | true | true | false | `false` |
| `(0, 0)` | true | true | false | `false` |
| `(5, 2.5)` | false | not reached | not reached | `false` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `size` 0 rejects every index; `-0` counts as `0` and is accepted, which is fine for slot 0; the text `'1'` is rejected on purpose.

**Additional test:** `isValidIndex(5, 2.5)` is `false` (asserted above).

### Solution 03: Wrap Around the Ring

```js
const assert = require('node:assert/strict');

function ringIndex(start, offset, capacity) {
  return (start + offset) % capacity;
}

assert.equal(ringIndex(2, 3, 4), 1);
assert.equal(ringIndex(0, 0, 5), 0);
assert.equal(ringIndex(3, 1, 4), 0); // one past the last slot wraps to slot 0
assert.equal(ringIndex(7, 9, 5), 1); // additional test: start beyond one lap
assert.equal(ringIndex(4, 4, 1), 0); // a ring of one slot is always slot 0
console.log('Solution 03: all tests passed');
```

**Approach:** Count `offset` steps from `start`, giving the plain position `start + offset`. A ring has only `capacity` slots, so any position past the end wraps around; the remainder after dividing by `capacity` is exactly that wrapped position.

**Dry run:** `ringIndex(2, 3, 4)`:

| Step | Value |
|---|---|
| `start + offset` | 2 + 3 = 5 |
| `5 % 4` | 1 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A position that equals `capacity` wraps to 0; `capacity = 1` always gives 0. A `capacity` of 0 would divide by zero and gives `NaN`, which the constraints rule out.

**Additional test:** `ringIndex(7, 9, 5)` is `16 % 5 = 1` (asserted above).

### Solution 04: Count the Shifts

```js
const assert = require('node:assert/strict');

function shiftsToInsert(size, index) {
  return size - index;
}

function shiftsToRemove(size, index) {
  return size - 1 - index;
}

assert.equal(shiftsToInsert(10, 3), 7);
assert.equal(shiftsToInsert(10, 10), 0);
assert.equal(shiftsToRemove(10, 3), 6);
assert.equal(shiftsToRemove(10, 9), 0);
assert.equal(shiftsToInsert(10, 0), 10); // additional test: the front moves everything
assert.equal(shiftsToInsert(0, 0), 0); // inserting into an empty array
assert.equal(shiftsToRemove(1, 0), 0); // removing the only item
console.log('Solution 04: all tests passed');
```

**Approach:** Insert at `index` moves the items at indexes `index` to `size - 1`: that is `size - index` items. Remove at `index` moves the items at `index + 1` to `size - 1`: that is one fewer, `size - 1 - index`. Both counts shrink as the position moves towards the end, which is why working at the end of an array is cheap.

**Dry run:** `size = 10`:

| Call | Items that move | Count |
|---|---|---|
| `shiftsToInsert(10, 3)` | indexes 3 to 9 | 7 |
| `shiftsToInsert(10, 10)` | none (append) | 0 |
| `shiftsToRemove(10, 3)` | indexes 4 to 9 | 6 |
| `shiftsToRemove(10, 9)` | none | 0 |

**Time complexity:** O(1) to compute the count (performing the slides would be O(n)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Insert at the front slides all `size` items; insert into an empty array and removing the only item slide nothing.

**Additional test:** `shiftsToInsert(10, 0)` is `10` (asserted above).

### Solution 05: Double the Capacity

```js
const assert = require('node:assert/strict');

function nextCapacity(capacity) {
  if (capacity === 0) {
    return 1; // 0 * 2 would stay 0 and the array could never grow
  }
  return capacity * 2;
}

assert.equal(nextCapacity(4), 8);
assert.equal(nextCapacity(0), 1);
assert.equal(nextCapacity(1), 2);
assert.equal(nextCapacity(500000), 1000000); // additional test: large capacity
console.log('Solution 05: all tests passed');
```

**Approach:** Doubling is the growth rule that makes `push` amortized O(1). The only value for which doubling fails is `0`, so it gets its own branch that returns `1`; from there doubling takes over.

**Dry run:** growing from `0` three times:

| Step | `capacity` in | Branch | `capacity` out |
|---|---|---|---|
| 1 | 0 | zero case | 1 |
| 2 | 1 | `capacity * 2` | 2 |
| 3 | 2 | `capacity * 2` | 4 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` is the only special input. Capacity 1 doubles normally.

**Additional test:** `nextCapacity(500000)` is `1000000` (asserted above).

### Solution 06: Capacity After Pushes

```js
const assert = require('node:assert/strict');

function capacityAfterPushes(startCapacity, pushes) {
  let capacity = startCapacity;
  let size = 0;
  for (let push = 1; push <= pushes; push += 1) {
    if (size === capacity) {
      capacity = capacity === 0 ? 1 : capacity * 2;
    }
    size += 1;
  }
  return capacity;
}

assert.equal(capacityAfterPushes(1, 9), 16);
assert.equal(capacityAfterPushes(4, 4), 4);
assert.equal(capacityAfterPushes(4, 5), 8);
assert.equal(capacityAfterPushes(0, 0), 0);
assert.equal(capacityAfterPushes(0, 1), 1); // the zero case grows to 1
assert.equal(capacityAfterPushes(1, 1000), 1024); // additional test: 1024 is the first power of two >= 1000
console.log('Solution 06: all tests passed');
```

**Approach:** Mimic the real `push`: before each push, if `size === capacity`, grow (`0` becomes `1`, otherwise double); then count the new item. Checking fullness before counting means an array that is exactly full does not grow until the next push arrives.

**Dry run:** `capacityAfterPushes(1, 5)`:

| Push | `size` before | `capacity` before | Full? | `capacity` after |
|---|---|---|---|---|
| 1 | 0 | 1 | no | 1 |
| 2 | 1 | 1 | yes | 2 |
| 3 | 2 | 2 | yes | 4 |
| 4 | 3 | 4 | no | 4 |
| 5 | 4 | 4 | yes | 8 |

The function returns `8`.

**Time complexity:** O(p), where p is `pushes`: one loop trip per push.

**Space complexity:** O(1) auxiliary: two numbers.

**Edge cases:** No pushes returns the start capacity (even `0`); a start capacity of `0` grows to `1` on the first push.

**Additional test:** `capacityAfterPushes(1, 1000)` is `1024` (asserted above).

### Solution 07: Static Array: Get and Set

```js
const assert = require('node:assert/strict');

class StaticArray {
  constructor(capacity) {
    this.capacity = capacity;
    this.storage = new Array(capacity).fill(null);
  }

  checkIndex(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.capacity) {
      throw new RangeError('index ' + index + ' is outside 0..' + (this.capacity - 1));
    }
  }

  get(index) {
    this.checkIndex(index);
    return this.storage[index];
  }

  set(index, value) {
    this.checkIndex(index);
    this.storage[index] = value;
  }
}

const row = new StaticArray(3);
row.set(1, 'x');
assert.equal(row.get(1), 'x');
assert.equal(row.get(0), null); // never written
assert.throws(() => row.get(3), RangeError);
assert.throws(() => row.set(-1, 'y'), RangeError);
assert.throws(() => row.get(1.5), RangeError); // additional test: fractions are not slots
assert.equal(row.get(2), null); // the failed calls changed nothing
assert.throws(() => new StaticArray(0).get(0), RangeError); // no slots at all
console.log('Solution 07: all tests passed');
```

**Approach:** All `capacity` slots exist from the start, so any whole number from 0 to `capacity - 1` is a real slot and the bound is `capacity`. (A dynamic array will use `size` instead, because it has spare slots that must stay unreadable.) The check lives in one helper, `checkIndex`, that both methods call through `this.`, so the rule cannot drift apart between `get` and `set`.

**Dry run:** `row.set(1, 'x')` then `row.get(3)` on `StaticArray(3)`:

| Call | `this.capacity` | Check | Result |
|---|---|---|---|
| `set(1, 'x')` | 3 | whole, `1 >= 0`, `1 < 3` | `storage` becomes `[null, 'x', null]` |
| `get(3)` | 3 | `3 >= 3` is true | throws `RangeError` |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary. The block itself is O(capacity).

**Edge cases:** An array of capacity 0 rejects every index; `-1`, `1.5` and `'1'` are rejected; a failed call leaves the array unchanged.

**Additional test:** `row.get(1.5)` throws `RangeError` (asserted above).

### Solution 08: Fixed Array: Push and Pop

```js
const assert = require('node:assert/strict');

class FixedArray {
  constructor(capacity) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  push(value) {
    if (this.size === this.capacity) {
      return false;
    }
    this.storage[this.size] = value;
    this.size += 1;
    return true;
  }

  pop() {
    if (this.size === 0) {
      return undefined;
    }
    const last = this.storage[this.size - 1];
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return last;
  }
}

const seats = new FixedArray(2);
assert.deepEqual([seats.push('a'), seats.push('b'), seats.push('c')], [true, true, false]);
assert.deepEqual([seats.pop(), seats.pop(), seats.pop()], ['b', 'a', undefined]);
assert.equal(seats.size, 0);
assert.equal(new FixedArray(0).push('x'), false); // capacity zero: always full
const one = new FixedArray(1);
one.push('only');
assert.equal(one.pop(), 'only');
assert.equal(one.storage[0], undefined); // additional test: the vacated slot was cleared
console.log('Solution 08: all tests passed');
```

**Approach:** `size` is the count of items and also the index of the first spare slot. `push` checks `size === capacity` first, because a fixed block cannot grow; otherwise it writes at `size` and counts the item. `pop` guards the empty array, saves the last item (at `size - 1`), clears its slot so no stale value stays behind, and lowers `size`.

**Dry run:** capacity 2, `push('a')`, `push('b')`, `push('c')`, `pop()`:

| Call | `size` before | Action | `storage` after | `size` after | Returns |
|---|---|---|---|---|---|
| `push('a')` | 0 | write slot 0 | `[a, _]` | 1 | `true` |
| `push('b')` | 1 | write slot 1 | `[a, b]` | 2 | `true` |
| `push('c')` | 2 | full, refuse | `[a, b]` | 2 | `false` |
| `pop()` | 2 | save `b`, clear slot 1 | `[a, _]` | 1 | `'b'` |

**Time complexity:** O(1) for both methods.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A capacity-0 array is full and empty at the same time (`push` returns `false`, `pop` returns `undefined`); popping an empty array must not make `size` negative.

**Additional test:** after `one.pop()` the slot is `undefined` again (asserted above).

### Solution 09: Flat Index of a Grid Cell

```js
const assert = require('node:assert/strict');

function flatIndex(row, column, columns) {
  return row * columns + column;
}

assert.equal(flatIndex(2, 1, 4), 9);
assert.equal(flatIndex(0, 3, 4), 3);
assert.equal(flatIndex(0, 0, 7), 0); // the very first cell
assert.equal(flatIndex(3, 0, 5), 15); // additional test: first cell of a later row
assert.equal(flatIndex(9, 0, 1), 9); // one column: the row is the index
console.log('Solution 09: all tests passed');
```

**Approach:** Row-major order lays out whole rows one after another. Before row `row` begins, `row` complete rows have been stored, each with `columns` cells, so row `row` starts at `row * columns`. The column number then counts cells into the row.

**Dry run:** `flatIndex(2, 1, 4)` for a grid stored as `[r0c0, r0c1, r0c2, r0c3, r1c0, ..., r1c3, r2c0, r2c1, ...]`:

| Step | Value |
|---|---|
| cells before row 2 | 2 * 4 = 8 |
| plus the column | 8 + 1 = 9 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Cell (0, 0) is index 0; with a single column the row number is the index; the formula does not check the row against a height, because the problem promises valid input.

**Additional test:** `flatIndex(3, 0, 5)` is `15` (asserted above).

### Solution 10: Row and Column of a Flat Index

```js
const assert = require('node:assert/strict');

function rowAndColumn(flatIndex, columns) {
  const row = Math.floor(flatIndex / columns);
  const column = flatIndex % columns;
  return { row, column };
}

assert.deepEqual(rowAndColumn(9, 4), { row: 2, column: 1 });
assert.deepEqual(rowAndColumn(3, 4), { row: 0, column: 3 });
assert.deepEqual(rowAndColumn(0, 4), { row: 0, column: 0 });
assert.deepEqual(rowAndColumn(8, 4), { row: 2, column: 0 }); // additional test: start of a row
assert.deepEqual(rowAndColumn(6, 1), { row: 6, column: 0 }); // one column
console.log('Solution 10: all tests passed');
```

**Approach:** This reverses `row * columns + column`. Dividing by `columns` and dropping the fraction counts the complete rows before the cell (that is `row`), and the remainder is what is left over inside the row (that is `column`). The two functions undo each other.

**Dry run:** `rowAndColumn(9, 4)`:

| Step | Calculation | Result |
|---|---|---|
| complete rows | `Math.floor(9 / 4)` = `Math.floor(2.25)` | 2 |
| position inside the row | `9 % 4` | 1 |

The returned object is `{ row: 2, column: 1 }`.

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary (one small result object).

**Edge cases:** The first cell of each row has remainder 0 (index 8 gives column 0 of row 2); index 0 is `{ row: 0, column: 0 }`.

**Additional test:** `rowAndColumn(8, 4)` is `{ row: 2, column: 0 }` (asserted above).

### Solution 11: Copy Into a Bigger Block

```js
const assert = require('node:assert/strict');

function copyToBiggerBlock(block, size, newCapacity) {
  if (newCapacity < size) {
    throw new RangeError('capacity ' + newCapacity + ' cannot hold ' + size + ' items');
  }
  const newBlock = new Array(newCapacity).fill(undefined);
  for (let index = 0; index < size; index += 1) {
    newBlock[index] = block[index];
  }
  return newBlock;
}

const oldBlock = ['a', 'b', 'old', 'old'];
assert.deepEqual(copyToBiggerBlock(oldBlock, 2, 5), ['a', 'b', undefined, undefined, undefined]);
assert.deepEqual(oldBlock, ['a', 'b', 'old', 'old']); // the old block is untouched

const full = [1, 2, 3];
const same = copyToBiggerBlock(full, 3, 3);
assert.deepEqual(same, [1, 2, 3]);
assert.notEqual(same, full); // a different array object

assert.throws(() => copyToBiggerBlock([1, 2, 3], 3, 2), RangeError); // additional test
assert.deepEqual(copyToBiggerBlock([], 0, 0), []); // empty block, empty result
console.log('Solution 11: all tests passed');
```

**Approach:** A resize is "reserve a new block, copy the items, drop the old block". First refuse a capacity that cannot hold the items. Then create the new block, copy exactly `size` slots (not the whole old block, because the slots after `size` are not items), and return it. The old block is only read, never changed.

**Dry run:** `copyToBiggerBlock(['a', 'b', 'old', 'old'], 2, 5)`:

| Step | `index` | `newBlock` after |
|---|---|---|
| create | | `[_, _, _, _, _]` |
| trip 1 | 0 | `[a, _, _, _, _]` |
| trip 2 | 1 | `[a, b, _, _, _]` |
| end | 2 | `2 < 2` is false, loop stops |

**Time complexity:** O(size) for the copy (plus O(newCapacity) to create the block).

**Space complexity:** O(newCapacity) for the new block; O(1) auxiliary besides it.

**Edge cases:** `newCapacity === size` is allowed; `size === 0` copies nothing; `newCapacity < size` throws before anything is built.

**Additional test:** shrinking below `size` throws `RangeError` (asserted above).

### Solution 12: DynamicArray: Get and Set

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  // Simplified push for this problem: it assumes there is room (growth comes in Problem 14).
  push(value) {
    this.storage[this.size] = value;
    this.size += 1;
  }

  get(index) {
    this.checkIndex(index, this.size);
    return this.storage[index];
  }

  set(index, value) {
    this.checkIndex(index, this.size);
    this.storage[index] = value;
  }
}

const list = new DynamicArray(4);
list.push('a');
list.push('b');
list.push('c');
assert.equal(list.get(1), 'b');
assert.throws(() => list.get(3), RangeError); // slot 3 exists but is spare
list.set(0, 'z');
assert.equal(list.get(0), 'z');
assert.throws(() => list.set(3, 'q'), RangeError); // additional test: writing a spare slot
assert.equal(list.storage[3], undefined); // the failed set changed nothing
assert.throws(() => new DynamicArray(4).get(0), RangeError); // empty array
console.log('Solution 12: all tests passed');
```

**Approach:** The array consists of the first `size` slots only. `checkIndex(index, limit)` accepts `0` to `limit - 1`, so passing `this.size` accepts exactly the item indexes. Passing `this.capacity` would let callers read and write spare slots, which is the bug in Problem 19.

**Dry run:** `list` holds `[a, b, c, _]` (`size = 3`):

| Call | `this.checkIndex(index, this.size)` | Result |
|---|---|---|
| `get(1)` | `1 < 3` ok | returns `'b'` |
| `get(3)` | `3 >= 3` fails | throws `RangeError` |
| `set(0, 'z')` | `0 < 3` ok | `storage[0] = 'z'` |
| `set(3, 'q')` | `3 >= 3` fails | throws, nothing stored |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array rejects every index; `-1`, `1.5` and `'1'` are rejected by `checkIndex`; a rejected `set` leaves the storage untouched.

**Additional test:** `list.set(3, 'q')` throws and `storage[3]` stays `undefined` (asserted above).

### Solution 13: DynamicArray: Resize

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  resize(newCapacity) {
    if (newCapacity < this.size) {
      throw new RangeError('capacity ' + newCapacity + ' cannot hold ' + this.size + ' items');
    }
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const list = new DynamicArray(2);
list.push('a');
list.push('b');
const oldBlock = list.storage;
list.resize(5);
assert.equal(list.capacity, 5);
assert.equal(list.size, 2);
assert.deepEqual(list.toArray(), ['a', 'b']);
assert.equal(list.storage.length, 5);
assert.notEqual(list.storage, oldBlock); // a new block, not the old one grown

assert.throws(() => list.resize(1), RangeError);
assert.equal(list.capacity, 5); // a refused resize changes nothing
list.resize(2); // additional test: shrinking to exactly `size` is fine
assert.equal(list.capacity, 2);
assert.deepEqual(list.toArray(), ['a', 'b']);
list.push('c'); // push grows through resize again
assert.equal(list.capacity, 4);
console.log('Solution 13: all tests passed');
```

**Approach:** Move house in four steps: refuse a capacity that cannot hold the items; build the new block; copy the first `size` slots; then replace **both** `this.storage` and `this.capacity`. Building the block in a local variable first means an error cannot leave the array half-updated.

**Dry run:** `resize(5)` on `[a, b]` with capacity 2:

| Step | `newStorage` | `this.storage` | `this.capacity` |
|---|---|---|---|
| check | | `[a, b]` | 2 |
| create | `[_, _, _, _, _]` | `[a, b]` | 2 |
| copy trips 0 and 1 | `[a, b, _, _, _]` | `[a, b]` | 2 |
| assign | | `[a, b, _, _, _]` | 5 |

**Time complexity:** O(size) to copy, plus O(newCapacity) to create the block.

**Space complexity:** O(newCapacity) for the new block; the old one becomes garbage.

**Edge cases:** `newCapacity === size` works; an empty array can resize to any capacity including 0; `newCapacity < size` throws and leaves the array unchanged.

**Additional test:** shrinking to exactly `size` works, and a following `push` grows again (asserted above).

### Solution 14: DynamicArray: Push

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const list = new DynamicArray(1);
list.push(10);
list.push(20);
list.push(30);
assert.deepEqual(list.toArray(), [10, 20, 30]);
assert.equal(list.capacity, 4);

const empty = new DynamicArray(0);
empty.push('x');
assert.equal(empty.capacity, 1);
assert.deepEqual(empty.toArray(), ['x']);

const growing = new DynamicArray(1); // additional test: the capacity after each of 9 pushes
const capacities = [];
for (let item = 1; item <= 9; item += 1) {
  growing.push(item);
  capacities.push(growing.capacity);
}
assert.deepEqual(capacities, [1, 2, 4, 4, 8, 8, 8, 8, 16]);
assert.deepEqual(growing.toArray(), [1, 2, 3, 4, 5, 6, 7, 8, 9]);
console.log('Solution 14: all tests passed');
```

**Approach:** Check first, write second. If `size === capacity` there is no spare slot, so grow to double (or to `1` from `0`) before writing; otherwise the write would land outside the block. After the check there is always a spare slot at index `size`, so write there and count the item.

**Dry run:** `new DynamicArray(1)`, then three pushes:

| Push | `size` | `capacity` | Full? | Action | `storage` after |
|---|---|---|---|---|---|
| 10 | 0 | 1 | no | write slot 0 | `[10]` |
| 20 | 1 | 1 | yes | resize to 2, write slot 1 | `[10, 20]` |
| 30 | 2 | 2 | yes | resize to 4, write slot 2 | `[10, 20, 30, _]` |

**Time complexity:** Amortized O(1). Most pushes are O(1); a push into a full array copies `size` items (O(n)), but doubling makes those rare.

**Space complexity:** O(1) auxiliary per push; the block is at most about twice the size.

**Edge cases:** Capacity 0 grows to 1; pushing exactly `capacity` items causes no growth until the next push.

**Additional test:** nine pushes from capacity 1 give capacities `1 2 4 4 8 8 8 8 16` (asserted above).

### Solution 15: DynamicArray: Pop

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  push(value) {
    if (this.size === this.capacity) {
      const newStorage = new Array(this.capacity === 0 ? 1 : this.capacity * 2).fill(undefined);
      for (let index = 0; index < this.size; index += 1) {
        newStorage[index] = this.storage[index];
      }
      this.storage = newStorage;
      this.capacity = newStorage.length;
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  pop() {
    if (this.size === 0) {
      return undefined;
    }
    const last = this.storage[this.size - 1];
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return last;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const list = new DynamicArray(4);
list.push(4);
list.push(5);
list.push(6);
assert.equal(list.pop(), 6);
assert.deepEqual(list.toArray(), [4, 5]);
assert.equal(list.storage[2], undefined); // the vacated slot is clear

assert.equal(new DynamicArray().pop(), undefined);
const drained = new DynamicArray(2); // additional test: pop everything, then reuse the array
drained.push('a');
drained.pop();
assert.equal(drained.pop(), undefined);
assert.equal(drained.size, 0); // size never goes negative
drained.push('b');
assert.deepEqual(drained.toArray(), ['b']);
assert.equal(list.capacity, 4); // pop never changes the capacity
console.log('Solution 15: all tests passed');
```

**Approach:** The last item sits at `size - 1`. Save it, clear its slot, lower `size`, and return the saved item. The saving must come before the clearing, otherwise the value is gone. Clearing the slot keeps the spare part of the block honest: it never holds an item that has been removed. The empty array is guarded first, because `size - 1` would be `-1`.

**Dry run:** `[4, 5, 6, _]` (`size = 3`), `pop()`:

| Step | `last` | `storage` | `size` |
|---|---|---|---|
| guard: `size === 0`? no | | `[4, 5, 6, _]` | 3 |
| `last = storage[2]` | 6 | `[4, 5, 6, _]` | 3 |
| clear slot 2 | 6 | `[4, 5, _, _]` | 3 |
| `size -= 1` | 6 | `[4, 5, _, _]` | 2 |

The method returns `6`.

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Popping an empty array returns `undefined` without changing `size`; popping the only item leaves an empty array that can be pushed to again.

**Additional test:** pop until empty, pop once more, then push again (asserted above).

### Solution 16: Count the Copies

```js
const assert = require('node:assert/strict');

function copiesWhileGrowing(pushes, startCapacity) {
  let capacity = startCapacity;
  let size = 0;
  let copies = 0;
  for (let push = 1; push <= pushes; push += 1) {
    if (size === capacity) {
      copies += size; // a resize copies every item stored right now
      capacity = capacity === 0 ? 1 : capacity * 2;
    }
    size += 1;
  }
  return copies;
}

assert.equal(copiesWhileGrowing(10, 1), 15);
assert.equal(copiesWhileGrowing(5, 4), 4);
assert.equal(copiesWhileGrowing(3, 4), 0);
assert.equal(copiesWhileGrowing(8, 1), 7); // 1 + 2 + 4
assert.equal(copiesWhileGrowing(3, 0), 3); // from capacity 0: copies 0, then 1, then 2
assert.equal(copiesWhileGrowing(1000, 1), 1023); // additional test: less than twice the number of pushes
console.log('Solution 16: all tests passed');
```

**Approach:** Simulate only the bookkeeping. A resize is needed exactly when `size === capacity` at the start of a push, and it copies `size` items. Add that to a running total, grow the capacity, and count the new item. Notice how small the totals are: 1000 pushes cost 1023 copies, which is the point of doubling.

**Dry run:** `copiesWhileGrowing(5, 4)`:

| Push | `size` before | `capacity` before | Full? | `copies` after |
|---|---|---|---|---|
| 1 | 0 | 4 | no | 0 |
| 2 | 1 | 4 | no | 0 |
| 3 | 2 | 4 | no | 0 |
| 4 | 3 | 4 | no | 0 |
| 5 | 4 | 4 | yes, copy 4, capacity 8 | 4 |

**Time complexity:** O(p), where p is `pushes`; one loop trip per push.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No pushes returns 0; a start capacity of 0 copies nothing on the first resize (there are no items yet).

**Additional test:** 1000 pushes from capacity 1 copy `1023` items (asserted above).

### Solution 17: Which Pushes Trigger a Resize

```js
const assert = require('node:assert/strict');

function resizingPushes(startCapacity, pushes) {
  const resizeNumbers = [];
  let capacity = startCapacity;
  let size = 0;
  for (let push = 1; push <= pushes; push += 1) {
    if (size === capacity) {
      capacity = capacity === 0 ? 1 : capacity * 2;
      resizeNumbers.push(push);
    }
    size += 1;
  }
  return resizeNumbers;
}

assert.deepEqual(resizingPushes(1, 10), [2, 3, 5, 9]);
assert.deepEqual(resizingPushes(4, 3), []);
assert.deepEqual(resizingPushes(0, 5), [1, 2, 3, 5]);
assert.deepEqual(resizingPushes(4, 10), [5, 9]); // additional test
assert.deepEqual(resizingPushes(1, 1000), [2, 3, 5, 9, 17, 33, 65, 129, 257, 513]);
assert.deepEqual(resizingPushes(3, 0), []); // no pushes at all
console.log('Solution 17: all tests passed');
```

**Approach:** The same simulation as Problem 16, but when the array is full we write down the push number instead of adding to a total. The loop variable `push` is already the push number counted from 1. The result shows resizes becoming rarer: after capacity `c` is reached, the next resize waits `c` more pushes.

**Dry run:** `resizingPushes(1, 5)`:

| Push | `size` before | `capacity` before | Full? | Result so far |
|---|---|---|---|---|
| 1 | 0 | 1 | no | `[]` |
| 2 | 1 | 1 | yes, capacity 2 | `[2]` |
| 3 | 2 | 2 | yes, capacity 4 | `[2, 3]` |
| 4 | 3 | 4 | no | `[2, 3]` |
| 5 | 4 | 4 | yes, capacity 8 | `[2, 3, 5]` |

**Time complexity:** O(p), where p is `pushes`.

**Space complexity:** O(log p) for the result: doubling gives about log2(p) resizes. O(1) otherwise.

**Edge cases:** Capacity 0 resizes on pushes 1, 2, 3 and then 5; if every push fits, the result is empty.

**Additional test:** `resizingPushes(4, 10)` is `[5, 9]` (asserted above).

### Solution 18: Shifts for Front Inserts

```js
const assert = require('node:assert/strict');

function totalShiftsAtFront(count) {
  let total = 0;
  for (let insert = 1; insert <= count; insert += 1) {
    total += insert - 1; // the array already holds insert - 1 items, and all of them slide
  }
  return total;
}

assert.equal(totalShiftsAtFront(4), 6);
assert.equal(totalShiftsAtFront(10), 45);
assert.equal(totalShiftsAtFront(0), 0);
assert.equal(totalShiftsAtFront(1), 0); // the first insert slides nothing
assert.equal(totalShiftsAtFront(100), 4950); // additional test: 10 times the inserts, about 100 times the slides
assert.equal(totalShiftsAtFront(1000), 499500);
console.log('Solution 18: all tests passed');
```

**Approach:** When the `k`-th item is inserted at index 0, the array already holds `k - 1` items and every one of them slides right. So the total is 0 + 1 + 2 + ... + (count - 1). The numbers grow much faster than `count`: 10 inserts cost 45 slides, 100 inserts cost 4,950, 1,000 inserts cost 499,500.

**Dry run:** `totalShiftsAtFront(4)`:

| Insert | Items already stored | `total` after |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 2 | 3 |
| 4 | 3 | 6 |

**Time complexity:** O(count) to add up the sum. The sum itself is about count squared / 2, so building an array by front inserts is O(n squared) work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `count = 0` and `count = 1` both give 0.

**Additional test:** `totalShiftsAtFront(100)` is `4950` (asserted above).

#### Improved approach: the closed formula

```js
const assert = require('node:assert/strict');

function totalShiftsAtFront(count) {
  if (count === 0) {
    return 0; // count * (count - 1) / 2 would be -0 here
  }
  return (count * (count - 1)) / 2;
}

assert.equal(totalShiftsAtFront(4), 6);
assert.equal(totalShiftsAtFront(10), 45);
assert.equal(totalShiftsAtFront(0), 0);
assert.equal(totalShiftsAtFront(100000), 4999950000);
console.log('Solution 18 improved: all tests passed');
```

**Trade-offs:** The formula `count * (count - 1) / 2` answers in O(1) instead of O(count), but it needs the guard for `0`: `0 * -1 / 2` is `-0`, and `assert.equal` (which uses `Object.is`) says `-0` is not `0`. The loop is slower, but each trip matches the story of the inserts, so trust it until you have checked the formula against it.

### Solution 19: Fix the Capacity Bug

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  push(value) {
    this.storage[this.size] = value;
    this.size += 1;
  }

  get(index) {
    this.checkIndex(index, this.size); // the limit is the number of items, not the number of slots
    return this.storage[index];
  }

  set(index, value) {
    this.checkIndex(index, this.size);
    this.storage[index] = value;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const list = new DynamicArray(4);
list.push('a');
list.push('b');
assert.throws(() => list.get(2), RangeError);
assert.throws(() => list.set(3, 'x'), RangeError);
assert.equal(list.storage[3], undefined); // the refused write left the spare slot alone
assert.equal(list.get(1), 'b'); // item indexes still work
list.set(0, 'z');
assert.deepEqual(list.toArray(), ['z', 'b']);
assert.throws(() => new DynamicArray(4).get(0), RangeError); // additional test: empty array
console.log('Solution 19: all tests passed');
```

**Approach:** `checkIndex(index, limit)` is correct; the bug is the number passed to it. Items live in slots `0` to `size - 1`, so the limit is `this.size`. With `this.capacity`, the check accepts spare slots, where `get` returns meaningless `undefined` and `set` stores data that `size` does not cover, so `toArray()` hides it. The fix changes one word in two places.

**Dry run:** `list` holds `[a, b, _, _]`, `size = 2`, `capacity = 4`:

| Call | Limit before the fix | Check before | Limit after the fix | Check after |
|---|---|---|---|---|
| `get(2)` | 4 | `2 < 4` passes, returns `undefined` | 2 | `2 >= 2` throws |
| `set(3, 'x')` | 4 | `3 < 4` passes, writes a spare slot | 2 | `3 >= 2` throws |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array has no valid index; `capacity` is still the right number for deciding whether `push` must grow, just not for index checks.

**Additional test:** `new DynamicArray(4).get(0)` throws, because `size` is 0 (asserted above).

### Solution 20: Predict the State

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  growIfFull() {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
  }

  push(value) {
    this.growIfFull();
    this.storage[this.size] = value;
    this.size += 1;
  }

  pop() {
    if (this.size === 0) {
      return undefined;
    }
    const last = this.storage[this.size - 1];
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return last;
  }

  insertAt(index, value) {
    this.checkIndex(index, this.size + 1);
    this.growIfFull();
    for (let slot = this.size; slot > index; slot -= 1) {
      this.storage[slot] = this.storage[slot - 1];
    }
    this.storage[index] = value;
    this.size += 1;
  }

  removeAt(index) {
    this.checkIndex(index, this.size);
    const removed = this.storage[index];
    for (let slot = index; slot < this.size - 1; slot += 1) {
      this.storage[slot] = this.storage[slot + 1];
    }
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return removed;
  }
}

function runSequence() {
  const list = new DynamicArray(2);
  list.push('a');
  list.push('b');
  list.push('c');
  list.insertAt(1, 'x');
  list.insertAt(4, 'z');
  list.removeAt(0);
  list.pop();
  list.push('y');
  return list;
}

function predictState() {
  return {
    size: 4,
    capacity: 8,
    storage: ['x', 'b', 'c', 'y', undefined, undefined, undefined, undefined],
  };
}

const actual = runSequence();
assert.deepEqual(predictState(), { size: actual.size, capacity: actual.capacity, storage: actual.storage });
assert.equal(predictState().size, 4);
assert.equal(predictState().capacity, 8);
const short = new DynamicArray(1); // the shorter example from the problem
short.push('a');
short.push('b');
assert.deepEqual(short.storage, ['a', 'b']); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Keep a table with one row per operation and apply the rules exactly: a resize happens only when `size === capacity` at the start of `push` or `insertAt`; `insertAt` slides from the back; `removeAt` slides left and clears the last used slot; `pop` clears the last slot. The prediction is then read off the last row, and the real run is used only to check it.

**Dry run:**

| Operation | `size` | `capacity` | `storage` after |
|---|---|---|---|
| start | 0 | 2 | `[_, _]` |
| `push('a')` | 1 | 2 | `[a, _]` |
| `push('b')` | 2 | 2 | `[a, b]` |
| `push('c')` | 3 | 4 | `[a, b, c, _]` (full, so it doubled first) |
| `insertAt(1, 'x')` | 4 | 4 | `[a, x, b, c]` (room for one more, no resize) |
| `insertAt(4, 'z')` | 5 | 8 | `[a, x, b, c, z, _, _, _]` (full, doubled; nothing to slide) |
| `removeAt(0)` | 4 | 8 | `[x, b, c, z, _, _, _, _]` |
| `pop()` | 3 | 8 | `[x, b, c, _, _, _, _, _]` |
| `push('y')` | 4 | 8 | `[x, b, c, y, _, _, _, _]` |

**Time complexity:** O(1) to write the prediction; the sequence itself does O(n) work for its few operations.

**Space complexity:** O(capacity) for the block of the real run; O(1) auxiliary for the prediction.

**Edge cases:** `insertAt(4, 'z')` uses index equal to `size`, which is the append position and is valid; the capacity never shrinks.

**Additional test:** the shorter sequence `push('a'); push('b')` on capacity 1 has storage `['a', 'b']` (asserted above).

### Solution 21: DynamicArray: Insert at an Index

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  growIfFull() {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
  }

  push(value) {
    this.growIfFull();
    this.storage[this.size] = value;
    this.size += 1;
  }

  insertAt(index, value) {
    this.checkIndex(index, this.size + 1); // size itself is allowed: it means "append"
    this.growIfFull();
    for (let slot = this.size; slot > index; slot -= 1) {
      this.storage[slot] = this.storage[slot - 1]; // move the last item first
    }
    this.storage[index] = value;
    this.size += 1;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const list = new DynamicArray(4);
['A', 'B', 'C'].forEach((letter) => list.push(letter));
list.insertAt(1, 'X');
assert.deepEqual(list.toArray(), ['A', 'X', 'B', 'C']);
assert.equal(list.capacity, 4);
list.insertAt(4, 'Z'); // full, so it doubles first
assert.deepEqual(list.toArray(), ['A', 'X', 'B', 'C', 'Z']);
assert.equal(list.capacity, 8);
assert.throws(() => list.insertAt(9, 'Q'), RangeError);
assert.throws(() => list.insertAt(-1, 'Q'), RangeError);
assert.throws(() => list.insertAt(1.5, 'Q'), RangeError);
assert.equal(list.size, 5); // refused calls changed nothing
list.insertAt(0, 'F'); // additional test: insert at the front
assert.deepEqual(list.toArray(), ['F', 'A', 'X', 'B', 'C', 'Z']);
const empty = new DynamicArray(0);
empty.insertAt(0, 'only'); // edge: empty array with capacity 0
assert.deepEqual(empty.toArray(), ['only']);
assert.equal(empty.capacity, 1);
console.log('Solution 21: all tests passed');
```

**Approach:** Validate first, so a bad call changes nothing. The limit is `size + 1` because inserting at `size` is an append. Grow before sliding, so there is always a spare slot at index `size`. Then slide from the back: the last item moves into the spare slot, the one before it moves into the slot just freed, and so on down to `index`. Finally write the value and count it.

**Dry run:** `insertAt(0, 'F')` on `[A, B, C, _]` (`size = 3`, `capacity = 4`):

| Step | `slot` | Action | `storage` |
|---|---|---|---|
| check | | `0` is valid (0 to 3); not full | `[A, B, C, _]` |
| trip 1 | 3 | `storage[3] = storage[2]` | `[A, B, C, C]` |
| trip 2 | 2 | `storage[2] = storage[1]` | `[A, B, B, C]` |
| trip 3 | 1 | `storage[1] = storage[0]` | `[A, A, B, C]` |
| end | 0 | `0 > 0` is false | |
| write | | `storage[0] = 'F'`, `size` becomes 4 | `[F, A, B, C]` |

**Time complexity:** O(n) in the worst case (`size - index` slides, plus a possible O(n) resize that happens only on full arrays). Inserting at the end is amortized O(1).

**Space complexity:** O(1) auxiliary besides a possible larger block.

**Edge cases:** Index `size` appends; index 0 slides everything; an array with capacity 0 grows to 1 first; negative, fractional or too-large indexes throw before anything changes.

**Additional test:** inserting at the front gives `['F', 'A', 'X', 'B', 'C', 'Z']` (asserted above).

### Solution 22: DynamicArray: Remove at an Index

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  push(value) {
    if (this.size === this.capacity) {
      const newStorage = new Array(this.capacity === 0 ? 1 : this.capacity * 2).fill(undefined);
      for (let index = 0; index < this.size; index += 1) {
        newStorage[index] = this.storage[index];
      }
      this.storage = newStorage;
      this.capacity = newStorage.length;
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  removeAt(index) {
    this.checkIndex(index, this.size);
    const removed = this.storage[index]; // save it before anything overwrites it
    for (let slot = index; slot < this.size - 1; slot += 1) {
      this.storage[slot] = this.storage[slot + 1]; // close the gap from the front
    }
    this.storage[this.size - 1] = undefined; // the last used slot is spare again
    this.size -= 1;
    return removed;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const list = new DynamicArray(4);
['A', 'X', 'B', 'C'].forEach((letter) => list.push(letter));
assert.equal(list.removeAt(1), 'X');
assert.deepEqual(list.toArray(), ['A', 'B', 'C']);
assert.equal(list.storage[3], undefined);
assert.equal(list.removeAt(2), 'C'); // the last item slides nothing
assert.deepEqual(list.toArray(), ['A', 'B']);
assert.throws(() => list.removeAt(5), RangeError);
assert.throws(() => list.removeAt(2), RangeError); // index === size is not an item
assert.equal(list.size, 2);
assert.equal(list.removeAt(0), 'A'); // additional test: remove the front
assert.deepEqual(list.toArray(), ['B']);
assert.equal(list.removeAt(0), 'B'); // edge: remove the only item
assert.equal(list.size, 0);
assert.throws(() => list.removeAt(0), RangeError); // empty array
console.log('Solution 22: all tests passed');
```

**Approach:** Validate against `size` (an item must exist at the index). Save the item first, because the slide overwrites its slot. Slide from the front: each slot receives its right-hand neighbour, which closes the gap one slot at a time. The old last slot is now a duplicate, so clear it, and lower `size`.

**Dry run:** `removeAt(0)` on `[A, B, C, D]` (`size = 4`):

| Step | `slot` | Action | `storage` |
|---|---|---|---|
| save | | `removed = 'A'` | `[A, B, C, D]` |
| trip 1 | 0 | `storage[0] = storage[1]` | `[B, B, C, D]` |
| trip 2 | 1 | `storage[1] = storage[2]` | `[B, C, C, D]` |
| trip 3 | 2 | `storage[2] = storage[3]` | `[B, C, D, D]` |
| end | 3 | `3 < 3` is false | |
| clear | | `storage[3] = undefined`, `size` becomes 3 | `[B, C, D, _]` |

The method returns `'A'`.

**Time complexity:** O(n) worst case: `size - 1 - index` slides. Removing the last item is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Index `size` is not valid (there is no item there); the only item can be removed; an empty array rejects every index; the capacity never changes.

**Additional test:** removing index 0 leaves `['B']` (asserted above).

### Solution 23: Search Only the Used Part

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  indexOf(value) {
    for (let index = 0; index < this.size; index += 1) { // size, never capacity
      if (this.storage[index] === value) {
        return index;
      }
    }
    return -1;
  }
}

const list = new DynamicArray(8);
['a', 'b', 'c'].forEach((letter) => list.push(letter));
assert.equal(list.indexOf('c'), 2);
assert.equal(list.indexOf('z'), -1);
assert.equal(list.indexOf(undefined), -1); // spare slots hold undefined but are not items
list.push('b');
assert.equal(list.indexOf('b'), 1); // the first match, not the last
const real = new DynamicArray(4); // additional test: an item that really is undefined
real.push(undefined);
assert.equal(real.indexOf(undefined), 0);
assert.equal(new DynamicArray(4).indexOf('a'), -1); // empty array
console.log('Solution 23: all tests passed');
```

**Approach:** This is a linear search that visits only the slots `0` to `size - 1`. Looping to `capacity` would also look at spare slots; they hold `undefined`, so a search for `undefined` would "find" something that is not in the array. Returning at the first match makes the answer the first index; reaching the end of the loop means no match.

**Dry run:** `indexOf('c')` on `['a', 'b', 'c']` with capacity 8:

| Step | `index` | `storage[index]` | Equal to `'c'`? |
|---|---|---|---|
| 1 | 0 | `'a'` | no |
| 2 | 1 | `'b'` | no |
| 3 | 2 | `'c'` | yes, return 2 |

For `indexOf(undefined)` the loop ends after index 2 without a match and returns `-1`.

**Time complexity:** O(n), where n is `size`. The best case (first item) is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `-1`; an item that really is `undefined` is found at its own index; strict equality means `'1'` does not match `1`.

**Additional test:** an array holding a real `undefined` finds it at index 0 (asserted above).

### Solution 24: Ensure Capacity

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
    this.resizeCount = 0;
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
    this.resizeCount += 1;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  ensureCapacity(minimumCapacity) {
    if (this.capacity >= minimumCapacity) {
      return; // already enough room: no resize, same block
    }
    let target = this.capacity;
    while (target < minimumCapacity) {
      target = target === 0 ? 1 : target * 2;
    }
    this.resize(target); // one copy, however many doublings were needed
  }
}

const list = new DynamicArray(4);
list.push('a');
list.push('b');
list.ensureCapacity(10);
assert.equal(list.capacity, 16);
assert.equal(list.resizeCount, 1); // not 2: the intermediate 8 was skipped
const block = list.storage;
list.ensureCapacity(3);
assert.equal(list.capacity, 16);
assert.equal(list.resizeCount, 1);
assert.equal(list.storage, block); // no new block was made

const zero = new DynamicArray(0);
zero.ensureCapacity(5);
assert.equal(zero.capacity, 8); // 0 -> 1 -> 2 -> 4 -> 8

const planned = new DynamicArray(4); // additional test: reserve before a bulk load
planned.ensureCapacity(100);
for (let item = 0; item < 100; item += 1) {
  planned.push(item);
}
assert.equal(planned.resizeCount, 1);
const unplanned = new DynamicArray(4);
for (let item = 0; item < 100; item += 1) {
  unplanned.push(item);
}
assert.equal(unplanned.resizeCount, 5); // 4 -> 8 -> 16 -> 32 -> 64 -> 128
console.log('Solution 24: all tests passed');
```

**Approach:** Compute where the capacity will end up **before** touching the array: start from the current capacity and double (`0` becomes `1`) while it is below the minimum. Then call `resize` once with the result. If the array already has enough room, return immediately without creating a block. One resize copies the items once, where growing step by step would copy them at every doubling.

**Dry run:** `ensureCapacity(10)` with `capacity = 4`, two items stored:

| Step | `target` | `target < 10`? | Action |
|---|---|---|---|
| start | 4 | yes | `target = 8` |
| trip 2 | 8 | yes | `target = 16` |
| trip 3 | 16 | no | loop ends |
| resize | | | `this.resize(16)`: one copy of 2 items |

**Time complexity:** O(log(minimum / capacity)) to find the target, plus one O(size) resize.

**Space complexity:** O(minimum) for the new block; O(1) auxiliary otherwise.

**Edge cases:** A minimum at or below the capacity changes nothing; capacity `0` starts doubling from `1`; a minimum of `0` does nothing.

**Additional test:** loading 100 items after `ensureCapacity(100)` needs 1 resize, against 5 without it (asserted above).

### Solution 25: Copy Without Sharing

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  set(index, value) {
    this.checkIndex(index, this.size);
    this.storage[index] = value;
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }

  copy() {
    const duplicate = new DynamicArray(this.capacity); // its own fresh block
    for (let index = 0; index < this.size; index += 1) {
      duplicate.storage[index] = this.storage[index];
    }
    duplicate.size = this.size;
    return duplicate;
  }
}

function dynamicArrayOf(values, capacity = 4) {
  const list = new DynamicArray(capacity);
  for (const value of values) {
    list.push(value);
  }
  return list;
}

const original = dynamicArrayOf(['a', 'b'], 4);
const twin = original.copy();
twin.set(0, 'z');
twin.push('c');
assert.deepEqual(original.toArray(), ['a', 'b']);
assert.deepEqual(twin.toArray(), ['z', 'b', 'c']);
assert.notEqual(twin.storage, original.storage); // different block objects
assert.equal(twin.capacity, original.capacity);
original.push('d'); // additional test: the other direction
assert.deepEqual(twin.toArray(), ['z', 'b', 'c']);
assert.equal(dynamicArrayOf([], 2).copy().size, 0); // edge: empty array
console.log('Solution 25: all tests passed');
```

**Approach:** The constructor makes a fresh block, so `new DynamicArray(this.capacity)` already gives the copy its own storage. Then copy the first `size` items one by one (the spare slots stay `undefined`) and set `size`. The tempting shortcut `duplicate.storage = this.storage` copies only the **reference**: both arrays would then write into one block, which is the aliasing bug from the references lesson.

**Dry run:** `original.copy()` where `original` holds `[a, b, _, _]`:

| Step | `duplicate.storage` | `duplicate.size` |
|---|---|---|
| `new DynamicArray(4)` | `[_, _, _, _]` | 0 |
| trip 1 (index 0) | `[a, _, _, _]` | 0 |
| trip 2 (index 1) | `[a, b, _, _]` | 0 |
| `duplicate.size = 2` | `[a, b, _, _]` | 2 |

**Time complexity:** O(capacity) to build the block plus O(size) to copy.

**Space complexity:** O(capacity) for the new block.

**Edge cases:** Copying an empty array gives an empty array with the same capacity; copying a full array works the same way; the items themselves are copied by value if they are numbers or strings (objects inside would still be shared, as in a shallow copy).

**Additional test:** after `original.push('d')` the twin is unchanged (asserted above).

### Solution 26: Typed Array Wrap-Around

```js
const assert = require('node:assert/strict');

function int8Slots(values) {
  const slots = new Int8Array(values.length);
  for (let index = 0; index < values.length; index += 1) {
    slots[index] = values[index]; // the typed array wraps what does not fit
  }
  const result = [];
  for (let index = 0; index < slots.length; index += 1) {
    result.push(slots[index]);
  }
  return result;
}

assert.deepEqual(int8Slots([1, 127, 128, 200, -129, 300]), [1, 127, -128, -56, 127, 44]);
assert.deepEqual(int8Slots([]), []);
assert.deepEqual(int8Slots([-128, 255, 256, -1]), [-128, -1, 0, -1]); // additional test
assert.deepEqual(int8Slots([127, 128, 383, 384]), [127, -128, 127, -128]); // the pattern repeats every 256
console.log('Solution 26: all tests passed');
```

**Approach:** An `Int8Array` is a block of one-byte signed slots. Storing a number that is too large or too small keeps only what fits in 8 bits, which is the same as wrapping around modulo 256 into the range -128 to 127. We let the typed array do that work, then read each slot back into an ordinary array. This is what "static" means in practice: the type and the length are fixed when the array is created.

**Dry run:** `int8Slots([127, 128, 200])`:

| Index | Value stored | Wrap | Slot holds |
|---|---|---|---|
| 0 | 127 | fits (maximum) | 127 |
| 1 | 128 | 128 - 256 | -128 |
| 2 | 200 | 200 - 256 | -56 |

The result is `[127, -128, -56]`.

**Time complexity:** O(n), where n is `values.length`: two passes.

**Space complexity:** O(n) auxiliary: the typed array and the result.

**Edge cases:** An empty input gives an empty array; 255 wraps to -1 and 256 to 0; the values at the edges (-128 and 127) are stored unchanged.

**Additional test:** `[-128, 255, 256, -1]` gives `[-128, -1, 0, -1]` (asserted above).

### Solution 27: Remove All Matches From a DynamicArray

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  removeAll(value) {
    let write = 0; // where the next kept item goes
    for (let read = 0; read < this.size; read += 1) {
      if (this.storage[read] !== value) {
        this.storage[write] = this.storage[read];
        write += 1;
      }
    }
    const removed = this.size - write;
    for (let slot = write; slot < this.size; slot += 1) {
      this.storage[slot] = undefined; // these slots are spare now
    }
    this.size = write;
    return removed;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

function dynamicArrayOf(values, capacity = 4) {
  const list = new DynamicArray(capacity);
  for (const value of values) {
    list.push(value);
  }
  return list;
}

const list = dynamicArrayOf([1, 2, 1, 3, 1], 8);
assert.equal(list.removeAll(1), 3);
assert.deepEqual(list.toArray(), [2, 3]);
assert.deepEqual(list.storage, [2, 3, undefined, undefined, undefined, undefined, undefined, undefined]);
assert.equal(list.removeAll(9), 0);
assert.deepEqual(list.toArray(), [2, 3]);
const all = dynamicArrayOf([7, 7, 7]);
assert.equal(all.removeAll(7), 3); // edge: everything matches
assert.equal(all.size, 0);
assert.equal(dynamicArrayOf([]).removeAll(1), 0); // edge: empty array
const mixed = dynamicArrayOf([1, '1', 1]); // additional test: strict equality
assert.equal(mixed.removeAll(1), 2);
assert.deepEqual(mixed.toArray(), ['1']);
console.log('Solution 27: all tests passed');
```

**Approach:** `read` looks at every item once. `write` is the slot where the next kept item belongs, so it never runs ahead of `read`: copying `storage[read]` into `storage[write]` cannot overwrite an item that has not been looked at. After the walk, `write` is the number of kept items, so the removed count is `size - write`. The slots from `write` to the old end hold leftovers and are cleared, and `size` becomes `write`. Calling `removeAt` per match would slide the tail once per match: O(n times matches).

**Dry run:** `[1, 2, 1, 3, 1]`, `removeAll(1)`:

| `read` | Item | Keep? | `write` after | `storage` after |
|---|---|---|---|---|
| 0 | 1 | no | 0 | `[1, 2, 1, 3, 1]` |
| 1 | 2 | yes, copy to slot 0 | 1 | `[2, 2, 1, 3, 1]` |
| 2 | 1 | no | 1 | `[2, 2, 1, 3, 1]` |
| 3 | 3 | yes, copy to slot 1 | 2 | `[2, 3, 1, 3, 1]` |
| 4 | 1 | no | 2 | `[2, 3, 1, 3, 1]` |
| clear | | slots 2 to 4 | | `[2, 3, _, _, _]` |

`removed = 5 - 2 = 3` and `size` becomes 2.

**Time complexity:** O(n), where n is `size`: one pass plus clearing at most n slots.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No match changes nothing; all items matching leaves an empty array; an empty array returns 0; `1` and `'1'` are different under `!==`.

**Additional test:** `[1, '1', 1]` loses two items and keeps `'1'` (asserted above).

### Solution 28: Zeros to the Back

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  zerosToBack() {
    let write = 0;
    for (let read = 0; read < this.size; read += 1) {
      if (this.storage[read] !== 0) {
        this.storage[write] = this.storage[read];
        write += 1;
      }
    }
    for (let slot = write; slot < this.size; slot += 1) {
      this.storage[slot] = 0; // the freed used slots become zeros
    }
    return this.size - write;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

function dynamicArrayOf(values, capacity = 4) {
  const list = new DynamicArray(capacity);
  for (const value of values) {
    list.push(value);
  }
  return list;
}

const list = dynamicArrayOf([0, 1, 0, 3, 12], 8);
assert.equal(list.zerosToBack(), 2);
assert.deepEqual(list.toArray(), [1, 3, 12, 0, 0]);
assert.equal(list.storage[5], undefined); // spare slots are not touched
const none = dynamicArrayOf([4, 5]);
assert.equal(none.zerosToBack(), 0);
assert.deepEqual(none.toArray(), [4, 5]);
const allZero = dynamicArrayOf([0, 0, 0]); // edge: nothing to move
assert.equal(allZero.zerosToBack(), 3);
assert.deepEqual(allZero.toArray(), [0, 0, 0]);
assert.equal(dynamicArrayOf([]).zerosToBack(), 0); // edge: empty array
const text = dynamicArrayOf(['0', 0, 2]); // additional test: only the number 0 counts
assert.equal(text.zerosToBack(), 1);
assert.deepEqual(text.toArray(), ['0', 2, 0]);
console.log('Solution 28: all tests passed');
```

**Approach:** This is the compaction from Problem 27 with "is not zero" as the keep test. `write` ends up equal to the number of non-zero items, which also means the used part from `write` to `size - 1` is exactly as long as the number of zeros. Fill it with zeros and return its length. The order of the non-zero items never changes, because they are copied front to back.

**Dry run:** `[0, 1, 0, 3, 12]`:

| `read` | Item | Keep? | `write` after | `storage` (used part) |
|---|---|---|---|---|
| 0 | 0 | no | 0 | `[0, 1, 0, 3, 12]` |
| 1 | 1 | yes, to slot 0 | 1 | `[1, 1, 0, 3, 12]` |
| 2 | 0 | no | 1 | `[1, 1, 0, 3, 12]` |
| 3 | 3 | yes, to slot 1 | 2 | `[1, 3, 0, 3, 12]` |
| 4 | 12 | yes, to slot 2 | 3 | `[1, 3, 12, 3, 12]` |
| fill | | slots 3 and 4 get `0` | | `[1, 3, 12, 0, 0]` |

The method returns `5 - 3 = 2`.

**Time complexity:** O(n), where n is `size`: one pass and one fill.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No zeros means `write === size` and the fill loop does not run; all zeros leaves the array as it is; an empty array returns 0; the text `'0'` is not the number `0`.

**Additional test:** `['0', 0, 2]` becomes `['0', 2, 0]` (asserted above).

### Solution 29: Grid Stored in One Row

```js
const assert = require('node:assert/strict');

class Grid {
  constructor(rows, columns, fillValue) {
    this.rows = rows;
    this.columns = columns;
    this.cells = new Array(rows * columns).fill(fillValue);
  }

  checkCell(row, column) {
    const rowOk = Number.isInteger(row) && row >= 0 && row < this.rows;
    const columnOk = Number.isInteger(column) && column >= 0 && column < this.columns;
    if (!rowOk || !columnOk) {
      throw new RangeError('cell (' + row + ', ' + column + ') is outside the grid');
    }
  }

  get(row, column) {
    this.checkCell(row, column);
    return this.cells[row * this.columns + column];
  }

  set(row, column, value) {
    this.checkCell(row, column);
    this.cells[row * this.columns + column] = value;
  }

  toRows() {
    const result = [];
    for (let row = 0; row < this.rows; row += 1) {
      const line = [];
      for (let column = 0; column < this.columns; column += 1) {
        line.push(this.cells[row * this.columns + column]);
      }
      result.push(line);
    }
    return result;
  }
}

const grid = new Grid(2, 3, 0);
grid.set(1, 2, 'x');
assert.equal(grid.get(1, 2), 'x');
assert.equal(grid.cells[5], 'x');
assert.throws(() => grid.get(0, 3), RangeError); // would be cell (1, 0) without the column check
assert.throws(() => grid.get(2, 0), RangeError);
assert.throws(() => grid.set(-1, 0, 'y'), RangeError);
assert.throws(() => grid.get(0.5, 0), RangeError);
assert.deepEqual(grid.toRows(), [[0, 0, 0], [0, 0, 'x']]); // the refused calls changed nothing
grid.set(0, 0, 'a'); // additional test: the first cell
assert.deepEqual(grid.toRows()[0], ['a', 0, 0]);
assert.throws(() => new Grid(0, 3, 0).get(0, 0), RangeError); // edge: no rows
console.log('Solution 29: all tests passed');
```

**Approach:** One flat array can only be addressed with one index, so each `(row, column)` pair is converted with `row * columns + column`. That formula is blind: it maps `(0, 3)` to index 3 in a grid of 3 columns, which is the first cell of row 1. The two coordinates must therefore be validated one at a time, **before** the conversion. A single helper `checkCell` does that for both methods.

**Dry run:** `Grid(2, 3, 0)` stores `[0, 0, 0, 0, 0, 0]`:

| Call | Checks | Index | Result |
|---|---|---|---|
| `set(1, 2, 'x')` | row 1 < 2, column 2 < 3 | `1 * 3 + 2 = 5` | `cells[5] = 'x'` |
| `get(1, 2)` | same | 5 | `'x'` |
| `get(0, 3)` | column 3 < 3 fails | not computed | `RangeError` |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary; the grid itself is O(rows * columns).

**Edge cases:** A column equal to `columns` and a row equal to `rows` are rejected; fractional and negative coordinates are rejected; a grid with no rows has no valid cell.

**Additional test:** setting cell `(0, 0)` changes only the first cell (asserted above).

### Solution 30: Ring Buffer: Keep the Last N

```js
const assert = require('node:assert/strict');

class RingBuffer {
  constructor(capacity) {
    this.capacity = capacity;
    this.storage = new Array(capacity).fill(undefined);
    this.start = 0;
    this.size = 0;
  }

  add(value) {
    if (this.size < this.capacity) {
      this.storage[(this.start + this.size) % this.capacity] = value;
      this.size += 1;
      return undefined;
    }
    const evicted = this.storage[this.start]; // the oldest item is about to be replaced
    this.storage[this.start] = value;
    this.start = (this.start + 1) % this.capacity;
    return evicted;
  }

  get(offset) {
    if (!Number.isInteger(offset) || offset < 0 || offset >= this.size) {
      throw new RangeError('offset ' + offset + ' is outside 0..' + (this.size - 1));
    }
    return this.storage[(this.start + offset) % this.capacity];
  }

  toArray() {
    const items = [];
    for (let offset = 0; offset < this.size; offset += 1) {
      items.push(this.storage[(this.start + offset) % this.capacity]);
    }
    return items;
  }
}

const ring = new RingBuffer(3);
assert.deepEqual([ring.add(1), ring.add(2), ring.add(3), ring.add(4)], [undefined, undefined, undefined, 1]);
assert.deepEqual(ring.toArray(), [2, 3, 4]);
assert.equal(ring.get(0), 2);
assert.equal(ring.get(2), 4);
assert.throws(() => ring.get(3), RangeError);
const tiny = new RingBuffer(1); // edge: a ring of one slot
assert.equal(tiny.add('a'), undefined);
assert.equal(tiny.add('b'), 'a');
assert.equal(tiny.get(0), 'b');
const busy = new RingBuffer(3); // additional test: many adds keep only the last 3
for (let reading = 1; reading <= 10; reading += 1) {
  busy.add(reading);
}
assert.deepEqual(busy.toArray(), [8, 9, 10]);
console.log('Solution 30: all tests passed');
```

**Approach:** Two cases in `add`. With room, the new item goes into the first free slot after the items, `(start + size) % capacity`. When full, the slot at `start` holds the oldest item: save it, overwrite it with the new value, and move `start` forward by one (wrapping with `%`) because the second-oldest is now the oldest. No item moves, so `add` is O(1). `get` converts the logical position `offset` into the physical slot the same way.

**Dry run:** capacity 2, adding `'a'`, `'b'`, `'c'`, `'d'`:

| Add | Case | `storage` after | `start` after | Returns |
|---|---|---|---|---|
| `'a'` | room: slot `(0 + 0) % 2 = 0` | `[a, _]` | 0 | `undefined` |
| `'b'` | room: slot `(0 + 1) % 2 = 1` | `[a, b]` | 0 | `undefined` |
| `'c'` | full: replace slot 0 | `[c, b]` | 1 | `'a'` |
| `'d'` | full: replace slot 1 | `[c, d]` | 0 | `'b'` |

After the last add, `get(0)` reads slot `(0 + 0) % 2 = 0`, which is `'c'`, the oldest.

**Time complexity:** O(1) for `add` and `get`; `toArray` is O(size).

**Space complexity:** O(capacity) for the block; O(1) auxiliary per call.

**Edge cases:** A ring of one slot evicts the previous item every time; an offset equal to `size` is invalid; after many adds only the newest `capacity` items remain.

**Additional test:** ten adds into a capacity-3 ring leave `[8, 9, 10]` (asserted above).

### Solution 31: Merge Two Sorted DynamicArrays

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
    this.resizeCount = 0;
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  get(index) {
    this.checkIndex(index, this.size);
    return this.storage[index];
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
    this.resizeCount += 1;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

function dynamicArrayOf(values, capacity = 4) {
  const list = new DynamicArray(capacity);
  for (const value of values) {
    list.push(value);
  }
  return list;
}

function mergeSortedArrays(first, second) {
  const merged = new DynamicArray(first.size + second.size); // exact size: no resize needed
  let i = 0;
  let j = 0;
  while (i < first.size && j < second.size) {
    if (second.get(j) < first.get(i)) {
      merged.push(second.get(j));
      j += 1;
    } else {
      merged.push(first.get(i)); // a tie takes the item from first
      i += 1;
    }
  }
  while (i < first.size) {
    merged.push(first.get(i));
    i += 1;
  }
  while (j < second.size) {
    merged.push(second.get(j));
    j += 1;
  }
  return merged;
}

const first = dynamicArrayOf([1, 4, 9]);
const second = dynamicArrayOf([2, 4, 10]);
const merged = mergeSortedArrays(first, second);
assert.deepEqual(merged.toArray(), [1, 2, 4, 4, 9, 10]);
assert.equal(merged.capacity, 6);
assert.equal(merged.resizeCount, 0);
assert.deepEqual(first.toArray(), [1, 4, 9]); // the inputs are unchanged
assert.deepEqual(second.toArray(), [2, 4, 10]);
assert.deepEqual(mergeSortedArrays(dynamicArrayOf([]), dynamicArrayOf([5])).toArray(), [5]);
assert.equal(mergeSortedArrays(dynamicArrayOf([]), dynamicArrayOf([])).size, 0); // edge: both empty
assert.deepEqual(mergeSortedArrays(dynamicArrayOf([1, 2, 3, 4, 5]), dynamicArrayOf([0])).toArray(), [0, 1, 2, 3, 4, 5]); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** Two read positions, `i` in `first` and `j` in `second`, each pointing at the smallest item not yet used from its array. The smaller of the two goes into the result and that position moves on. When one input runs out, the other's remaining items are already in order, so they are appended unchanged. Since the result will hold exactly `first.size + second.size` items, creating it with that capacity means `push` never has to grow it.

**Dry run:** `first = [1, 4, 9]`, `second = [2, 4, 10]`:

| Step | `i` | `j` | Compare | Taken | `merged` |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 vs 2 | 1 (first) | `[1]` |
| 2 | 1 | 0 | 4 vs 2 | 2 (second) | `[1, 2]` |
| 3 | 1 | 1 | 4 vs 4 (tie) | 4 (first) | `[1, 2, 4]` |
| 4 | 2 | 1 | 9 vs 4 | 4 (second) | `[1, 2, 4, 4]` |
| 5 | 2 | 2 | 9 vs 10 | 9 (first) | `[1, 2, 4, 4, 9]` |
| leftover | 3 | 2 | `first` is empty | 10 (second) | `[1, 2, 4, 4, 9, 10]` |

**Time complexity:** O(a + b), where a and b are the two sizes: every item is taken once.

**Space complexity:** O(a + b) for the result; O(1) auxiliary.

**Edge cases:** One or both inputs empty; one input much longer than the other; ties take `first` first, which keeps the merge stable.

**Additional test:** merging `[1, 2, 3, 4, 5]` with `[0]` gives `[0, 1, 2, 3, 4, 5]` (asserted above).

### Solution 32: Shrink When Mostly Empty

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
    this.resizeCount = 0;
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
    this.resizeCount += 1;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  pop() {
    if (this.size === 0) {
      return undefined;
    }
    const last = this.storage[this.size - 1];
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return last;
  }

  popAndShrink() {
    if (this.size === 0) {
      return undefined;
    }
    const item = this.pop();
    if (this.size * 4 <= this.capacity && this.capacity > 4) {
      this.resize(Math.max(4, Math.floor(this.capacity / 2)));
    }
    return item;
  }
}

const list = new DynamicArray(16);
for (let item = 1; item <= 5; item += 1) {
  list.push(item);
}
const capacities = [];
for (let call = 1; call <= 4; call += 1) {
  list.popAndShrink();
  capacities.push(list.capacity);
}
assert.deepEqual(capacities, [8, 8, 4, 4]);
assert.equal(list.resizeCount, 2);
assert.equal(new DynamicArray(16).popAndShrink(), undefined); // an empty array changes nothing
const big = new DynamicArray(64); // additional test: a bigger array shrinks once, then waits
for (let item = 1; item <= 16; item += 1) {
  big.push(item);
}
assert.equal(big.popAndShrink(), 16);
assert.equal(big.capacity, 32); // 15 * 4 = 60 <= 64
big.popAndShrink();
assert.equal(big.capacity, 32); // 14 * 4 = 56 > 32
const small = new DynamicArray(4); // edge: never below 4
small.push('x');
assert.equal(small.popAndShrink(), 'x');
assert.equal(small.capacity, 4);
console.log('Solution 32: all tests passed');
```

**Approach:** First remove the last item exactly as `pop` does. Then apply the quarter-full rule using the size **after** the removal: if the items fill at most a quarter of the slots (`size * 4 <= capacity`) and the capacity is above the minimum of 4, halve it. After halving, the array is about half full, so it can take roughly as many pushes as it has items before the next growth, and as many pops before the next shrink. That gap is what prevents thrashing. `Math.max(4, ...)` keeps odd capacities from dropping below the minimum.

**Dry run:** capacity 16, 5 items, four calls:

| Call | Item removed | `size` after | `size * 4` vs `capacity` | Action | `capacity` after |
|---|---|---|---|---|---|
| 1 | 5 | 4 | 16 <= 16 | shrink to 8 | 8 |
| 2 | 4 | 3 | 12 <= 8 false | none | 8 |
| 3 | 3 | 2 | 8 <= 8 | shrink to 4 | 4 |
| 4 | 2 | 1 | 4 <= 4 but capacity is 4 | none | 4 |

**Time complexity:** O(1) normally; O(size) on the call that shrinks. Amortized O(1), because shrinks are as rare as growths.

**Space complexity:** O(1) auxiliary besides the smaller block.

**Edge cases:** An empty array returns `undefined` and keeps its capacity; the capacity never goes below 4; the shrink test runs after the removal.

**Additional test:** capacity 64 with 16 items shrinks to 32 after one pop and then waits (asserted above).

### Solution 33: Compare Growth Policies

```js
const assert = require('node:assert/strict');

function copiesFor(pushes, grow) {
  let capacity = 1;
  let size = 0;
  let copies = 0;
  for (let push = 1; push <= pushes; push += 1) {
    if (size === capacity) {
      copies += size; // a resize copies every stored item
      capacity = grow(capacity);
    }
    size += 1;
  }
  return copies;
}

function compareGrowthCosts(pushes) {
  return {
    plusOne: copiesFor(pushes, (capacity) => capacity + 1),
    plusTen: copiesFor(pushes, (capacity) => capacity + 10),
    doubling: copiesFor(pushes, (capacity) => capacity * 2),
  };
}

assert.deepEqual(compareGrowthCosts(5), { plusOne: 10, plusTen: 1, doubling: 7 });
assert.deepEqual(compareGrowthCosts(20), { plusOne: 190, plusTen: 12, doubling: 31 });
assert.deepEqual(compareGrowthCosts(1000), { plusOne: 499500, plusTen: 49600, doubling: 1023 });
assert.deepEqual(compareGrowthCosts(0), { plusOne: 0, plusTen: 0, doubling: 0 }); // edge: no pushes
const big = compareGrowthCosts(10000); // additional test: doubling stays linear, the others do not
assert.equal(big.doubling < 2 * 10000, true);
assert.equal(big.plusTen > 100 * big.doubling, true);
console.log('Solution 33: all tests passed');
```

**Approach:** The three rules differ only in how the next capacity is computed, so one helper does the simulation and receives the rule as a function. With `+1` or `+10` the capacity grows by a fixed amount, so the number of resizes is proportional to the number of pushes and each copies a growing array: quadratic. Only multiplication makes resizes rarer as the array grows, which keeps the total copies below twice the number of pushes.

**Dry run:** `compareGrowthCosts(5)`, capacity starts at 1:

| Push | `size` before | `plusOne` (cap, copies) | `plusTen` (cap, copies) | `doubling` (cap, copies) |
|---|---|---|---|---|
| 1 | 0 | 1, 0 | 1, 0 | 1, 0 |
| 2 | 1 | full: 2, 1 | full: 11, 1 | full: 2, 1 |
| 3 | 2 | full: 3, 3 | 11, 1 | full: 4, 3 |
| 4 | 3 | full: 4, 6 | 11, 1 | 4, 3 |
| 5 | 4 | full: 5, 10 | 11, 1 | full: 8, 7 |

The result is `{ plusOne: 10, plusTen: 1, doubling: 7 }`.

**Time complexity:** O(p) per policy, where p is `pushes`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No pushes (and one push) copy nothing; `plusTen` looks cheap for small p (a single resize for 11 pushes) but its total still grows quadratically.

**Additional test:** for 10,000 pushes doubling copies fewer than 20,000 items, and `plusTen` copies more than 100 times as many (asserted above).

### Solution 34: Worst Push and Total Cost

```js
const assert = require('node:assert/strict');

function pushCostProfile(pushes) {
  let capacity = 1;
  let size = 0;
  let worst = 0;
  let total = 0;
  for (let push = 1; push <= pushes; push += 1) {
    let cost = 1; // writing the new item
    if (size === capacity) {
      cost += size; // plus copying every stored item
      capacity *= 2;
    }
    total += cost;
    if (cost > worst) {
      worst = cost;
    }
    size += 1;
  }
  return { worst, total };
}

assert.deepEqual(pushCostProfile(9), { worst: 9, total: 24 });
assert.deepEqual(pushCostProfile(1), { worst: 1, total: 1 });
assert.deepEqual(pushCostProfile(0), { worst: 0, total: 0 });
assert.deepEqual(pushCostProfile(1000), { worst: 513, total: 2023 }); // additional test
const profile = pushCostProfile(100000);
assert.equal(profile.total < 3 * 100000, true); // the average cost stays below 3
assert.equal(profile.worst > 60000, true); // yet one push cost more than 60000
console.log('Solution 34: all tests passed');
```

**Approach:** Treat each push as costing 1 for the write, plus `size` when it finds the block full and must copy. Track the largest single cost seen and the running total. The two results tell different stories: `worst` keeps growing (65,537 for 100,000 pushes) because a resize copies a whole large array, while `total` stays below `3 * pushes`, so the **average** push is cheap. That is exactly what "amortized O(1)" claims, and nothing more.

**Dry run:** `pushCostProfile(5)`:

| Push | `size` before | Full? | `cost` | `total` | `worst` |
|---|---|---|---|---|---|
| 1 | 0 | no (capacity 1) | 1 | 1 | 1 |
| 2 | 1 | yes, copy 1 | 2 | 3 | 2 |
| 3 | 2 | yes, copy 2 | 3 | 6 | 3 |
| 4 | 3 | no | 1 | 7 | 3 |
| 5 | 4 | yes, copy 4 | 5 | 12 | 5 |

The result is `{ worst: 5, total: 12 }`.

**Time complexity:** O(p), where p is `pushes`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No pushes gives zeros; one push costs 1; the worst push always happens at the push right after the array became full.

**Additional test:** 1,000 pushes cost 2,023 in total, and the worst push costs 513 (asserted above).

### Solution 35: A Rotating View

```js
const assert = require('node:assert/strict');

class RotatedArray {
  constructor(items) {
    this.items = [];
    for (const item of items) {
      this.items.push(item);
    }
    this.offset = 0;
  }

  rotateLeft(steps) {
    const length = this.items.length;
    if (length === 0) {
      return; // % 0 would give NaN
    }
    this.offset = (((this.offset + steps) % length) + length) % length;
  }

  get(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.items.length) {
      throw new RangeError('index ' + index + ' is outside 0..' + (this.items.length - 1));
    }
    return this.items[(this.offset + index) % this.items.length];
  }

  toArray() {
    const result = [];
    for (let index = 0; index < this.items.length; index += 1) {
      result.push(this.items[(this.offset + index) % this.items.length]);
    }
    return result;
  }
}

const view = new RotatedArray([1, 2, 3, 4, 5]);
view.rotateLeft(2);
assert.deepEqual(view.toArray(), [3, 4, 5, 1, 2]);
view.rotateLeft(-1);
assert.deepEqual(view.toArray(), [2, 3, 4, 5, 1]);
assert.equal(view.get(0), 2);
assert.throws(() => view.get(5), RangeError);

const far = new RotatedArray([1, 2, 3, 4, 5]); // additional test: steps beyond the length
far.rotateLeft(12);
assert.deepEqual(far.toArray(), [3, 4, 5, 1, 2]);
const right = new RotatedArray([1, 2, 3, 4, 5]);
right.rotateLeft(-7);
assert.deepEqual(right.toArray(), [4, 5, 1, 2, 3]);
const empty = new RotatedArray([]); // edge: nothing to rotate
empty.rotateLeft(3);
assert.deepEqual(empty.toArray(), []);

const source = [1, 2, 3];
const copyView = new RotatedArray(source);
source[0] = 99;
assert.equal(copyView.get(0), 1); // the view owns its own copy
console.log('Solution 35: all tests passed');
```

**Approach:** Instead of moving items, remember which physical slot is logical index 0. Rotating left by `steps` moves that slot forward by `steps`, wrapping around the end. In JavaScript the remainder of a negative number is negative (`-2 % 5` is `-2`), so the formula adds `length` before the last `%`, which maps any integer into `0` to `length - 1`. `rotateLeft` does a constant amount of work however long the array is, and `get` reads slot `(offset + index) % length`.

**Dry run:** items `[1, 2, 3, 4, 5]`, `length = 5`:

| Call | Calculation | `offset` | `toArray()` |
|---|---|---|---|
| start | | 0 | `[1, 2, 3, 4, 5]` |
| `rotateLeft(2)` | `((0 + 2) % 5 + 5) % 5` = 2 | 2 | `[3, 4, 5, 1, 2]` |
| `rotateLeft(-1)` | `((2 - 1) % 5 + 5) % 5` = 1 | 1 | `[2, 3, 4, 5, 1]` |
| `get(0)` | slot `(1 + 0) % 5` = 1 | 1 | returns 2 |

**Time complexity:** O(1) for `rotateLeft` and `get`; `toArray` is O(n).

**Space complexity:** O(1) auxiliary per call; the view stores its own O(n) copy of the items.

**Edge cases:** An empty view ignores rotation; steps larger than the length wrap; negative steps rotate right; a full turn (`steps = length`) leaves `offset` unchanged.

**Additional test:** `rotateLeft(-7)` on five items equals rotating right by 2: `[4, 5, 1, 2, 3]` (asserted above).

### Solution 36: Insert Into a Sorted DynamicArray

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  growIfFull() {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
  }

  push(value) {
    this.growIfFull();
    this.storage[this.size] = value;
    this.size += 1;
  }

  insertAt(index, value) {
    this.checkIndex(index, this.size + 1);
    this.growIfFull();
    for (let slot = this.size; slot > index; slot -= 1) {
      this.storage[slot] = this.storage[slot - 1];
    }
    this.storage[index] = value;
    this.size += 1;
  }

  insertSorted(value) {
    let position = 0;
    while (position < this.size && this.storage[position] <= value) {
      position += 1; // skip every item that is smaller than or equal to value
    }
    this.insertAt(position, value);
    return position;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

function dynamicArrayOf(values, capacity = 4) {
  const list = new DynamicArray(capacity);
  for (const value of values) {
    list.push(value);
  }
  return list;
}

const list = dynamicArrayOf([10, 20, 30]);
assert.equal(list.insertSorted(25), 2);
assert.deepEqual(list.toArray(), [10, 20, 25, 30]);
assert.equal(list.insertSorted(20), 2); // equal values go after the existing ones
assert.deepEqual(list.toArray(), [10, 20, 20, 25, 30]);
assert.equal(list.insertSorted(99), 5);
assert.equal(list.insertSorted(1), 0);
assert.deepEqual(list.toArray(), [1, 10, 20, 20, 25, 30, 99]);
assert.equal(dynamicArrayOf([]).insertSorted(7), 0); // edge: empty array
const built = new DynamicArray(); // additional test: build a sorted array one insert at a time
for (const value of [5, 3, 8, 1, 9, 2]) {
  built.insertSorted(value);
}
assert.deepEqual(built.toArray(), [1, 2, 3, 5, 8, 9]);
console.log('Solution 36: all tests passed');
```

**Approach:** The new value belongs just before the first item that is **greater** than it. Scanning forward while the item is `<= value` stops exactly there (or at `size` if nothing is greater, which means append), and puts equal values after the existing ones. The sliding is already written in `insertAt`, so we only find the position and call it. The scan is O(n) and the slide is O(n), so one sorted insert is O(n); a sorted array makes searching quick later (binary search) but inserting is not.

**Dry run:** `insertSorted(25)` into `[10, 20, 30]`:

| Step | `position` | `storage[position]` | `<= 25`? | Action |
|---|---|---|---|---|
| 1 | 0 | 10 | yes | `position = 1` |
| 2 | 1 | 20 | yes | `position = 2` |
| 3 | 2 | 30 | no | stop |
| insert | | | | `insertAt(2, 25)` gives `[10, 20, 25, 30]`, return 2 |

**Time complexity:** O(n), where n is `size`: a scan plus a slide.

**Space complexity:** O(1) auxiliary (a possible resize aside).

**Edge cases:** Smaller than everything inserts at 0; larger than everything appends; an empty array inserts at 0; equal values keep their older neighbours first.

**Additional test:** inserting 5, 3, 8, 1, 9, 2 one by one produces `[1, 2, 3, 5, 8, 9]` (asserted above).

### Solution 37: Swap Remove

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  swapRemove(index) {
    this.checkIndex(index, this.size);
    const removed = this.storage[index];
    this.storage[index] = this.storage[this.size - 1]; // the last item fills the hole
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return removed;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

function dynamicArrayOf(values, capacity = 4) {
  const list = new DynamicArray(capacity);
  for (const value of values) {
    list.push(value);
  }
  return list;
}

const list = dynamicArrayOf(['A', 'B', 'C', 'D']);
assert.equal(list.swapRemove(1), 'B');
assert.deepEqual(list.toArray(), ['A', 'D', 'C']);
assert.equal(list.storage[3], undefined);
assert.equal(list.swapRemove(2), 'C'); // removing the last item is just a pop
assert.deepEqual(list.toArray(), ['A', 'D']);
assert.throws(() => list.swapRemove(5), RangeError);
assert.throws(() => list.swapRemove(2), RangeError);
const front = dynamicArrayOf(['A', 'B', 'C']); // additional test: remove the first item
assert.equal(front.swapRemove(0), 'A');
assert.deepEqual(front.toArray(), ['C', 'B']);
const single = dynamicArrayOf(['only']); // edge: the only item
assert.equal(single.swapRemove(0), 'only');
assert.equal(single.size, 0);
assert.equal(single.storage[0], undefined);
console.log('Solution 37: all tests passed');
```

**Approach:** `removeAt` must keep the order, so it slides every later item. If the order does not matter, the hole can be filled by one item only: the last one. That is one copy and one clear, no loop. The cost no longer depends on the size. Order of operations matters in one case: when `index` is the last slot, the copy writes the item onto itself and the clear then empties the slot, which is the correct result.

**Dry run:** `swapRemove(1)` on `[A, B, C, D]` (`size = 4`):

| Step | `removed` | `storage` | `size` |
|---|---|---|---|
| check: 1 < 4 | | `[A, B, C, D]` | 4 |
| `removed = storage[1]` | B | `[A, B, C, D]` | 4 |
| `storage[1] = storage[3]` | B | `[A, D, C, D]` | 4 |
| `storage[3] = undefined` | B | `[A, D, C, _]` | 4 |
| `size -= 1` | B | `[A, D, C, _]` | 3 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Removing the last item behaves like `pop`; removing the only item leaves an empty array; an index equal to `size` is rejected; the order of the other items changes (that is the price).

**Additional test:** `swapRemove(0)` on `[A, B, C]` gives `[C, B]` (asserted above).

### Solution 38: First Free Run

```js
const assert = require('node:assert/strict');

function firstFreeRun(memory, needed) {
  let run = 0;
  for (let index = 0; index < memory.length; index += 1) {
    if (memory[index] === null) {
      run += 1;
      if (run === needed) {
        return index - needed + 1;
      }
    } else {
      run = 0; // a used cell breaks the run
    }
  }
  return -1;
}

const memory = ['A', 'A', null, null, 'B', null, null, null];
assert.equal(firstFreeRun(memory, 2), 2);
assert.equal(firstFreeRun(memory, 3), 5);
assert.equal(firstFreeRun(memory, 4), -1); // five cells are free, but never four in a row
assert.equal(firstFreeRun([], 1), -1); // edge: no memory at all
assert.equal(firstFreeRun(['A', null], 1), 1); // additional test
assert.equal(firstFreeRun([null, null, null, null], 4), 0); // the whole memory is one run
assert.equal(firstFreeRun([null, 'X', null, null], 2), 2); // the first free cell is too short
console.log('Solution 38: all tests passed');
```

**Approach:** Walk the cells once with a counter of the current run of free cells. A free cell extends the run; a used cell resets it to zero. As soon as the run reaches `needed`, the run started `needed - 1` cells earlier, at `index - needed + 1`. Returning at the first success gives the **first** such run. This is why an array that wants more room cannot always grow in place: the cells just after it may be in use.

**Dry run:** `firstFreeRun(['A', 'A', null, null, 'B', null, null, null], 3)`:

| `index` | Cell | `run` after | Action |
|---|---|---|---|
| 0 | `'A'` | 0 | reset |
| 1 | `'A'` | 0 | reset |
| 2 | null | 1 | |
| 3 | null | 2 | |
| 4 | `'B'` | 0 | reset |
| 5 | null | 1 | |
| 6 | null | 2 | |
| 7 | null | 3 | `run === 3`, return `7 - 3 + 1 = 5` |

**Time complexity:** O(n), where n is `memory.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No memory gives `-1`; `needed` larger than the memory gives `-1`; a run of free cells at the very start returns 0; a short run before a used cell is discarded.

**Additional test:** `firstFreeRun(['A', null], 1)` is `1` (asserted above).

### Solution 39: Array View Without Copying

```js
const assert = require('node:assert/strict');

class ArrayView {
  constructor(storage, start, length) {
    this.storage = storage;
    this.start = start;
    this.length = length;
  }

  checkIndex(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.length) {
      throw new RangeError('index ' + index + ' is outside 0..' + (this.length - 1));
    }
  }

  get(index) {
    this.checkIndex(index);
    return this.storage[this.start + index];
  }

  set(index, value) {
    this.checkIndex(index);
    this.storage[this.start + index] = value;
  }

  slice(from, to) {
    const valid = Number.isInteger(from) && Number.isInteger(to) && from >= 0 && from <= to && to <= this.length;
    if (!valid) {
      throw new RangeError('slice(' + from + ', ' + to + ') is outside a view of length ' + this.length);
    }
    return new ArrayView(this.storage, this.start + from, to - from); // no items are copied
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.length; index += 1) {
      items.push(this.storage[this.start + index]);
    }
    return items;
  }
}

const block = [10, 20, 30, 40, 50];
const whole = new ArrayView(block, 0, 5);
const middle = whole.slice(1, 4);
assert.deepEqual(middle.toArray(), [20, 30, 40]);
middle.set(0, 99);
assert.equal(block[1], 99); // the shared block changed
assert.equal(whole.get(1), 99); // so every view sees it
assert.throws(() => middle.get(3), RangeError);
assert.equal(middle.storage, whole.storage); // the same block object: nothing was copied

const inner = middle.slice(1, 2); // additional test: a slice of a slice
assert.deepEqual(inner.toArray(), [30]);
inner.set(0, 'x');
assert.equal(block[2], 'x');
assert.deepEqual(whole.slice(2, 2).toArray(), []); // edge: an empty slice
assert.throws(() => whole.slice(3, 2), RangeError);
assert.throws(() => whole.slice(0, 6), RangeError);
assert.throws(() => whole.slice(-1, 2), RangeError);
console.log('Solution 39: all tests passed');
```

**Approach:** A view is three facts: which block, where it starts, how long it is. Position `i` of the view is block index `start + i`, which is the same index arithmetic as an address calculation. A slice only needs a new `start` (`this.start + from`) and a new length (`to - from`), so it costs O(1) and copies nothing. The price is sharing: a write through one view is visible through all views of the block, so nothing here protects you from changing data other code reads.

**Dry run:** `block = [10, 20, 30, 40, 50]`, `whole = ArrayView(block, 0, 5)`:

| Call | Result | Block index used |
|---|---|---|
| `whole.slice(1, 4)` | view with `start = 1`, `length = 3` | none yet |
| `middle.get(0)` | 20 | `1 + 0 = 1` |
| `middle.set(0, 99)` | block becomes `[10, 99, 30, 40, 50]` | `1 + 0 = 1` |
| `middle.get(3)` | `RangeError` | `3 >= 3` |

**Time complexity:** O(1) for `get`, `set` and `slice`; `toArray` is O(length).

**Space complexity:** O(1) auxiliary per view; the block is shared, not copied.

**Edge cases:** An empty slice is valid (`from === to`); `from > to`, negative positions and `to > length` are rejected; a slice of a slice adds the starts together.

**Additional test:** a slice of a slice writes through to the original block (asserted above).

### Solution 40: Remove Many Indexes in One Pass

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  resize(newCapacity) {
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  removeIndexes(sortedIndexes) {
    let next = 0; // which entry of sortedIndexes is waiting to be skipped
    let write = 0;
    let moved = 0;
    for (let read = 0; read < this.size; read += 1) {
      if (next < sortedIndexes.length && read === sortedIndexes[next]) {
        next += 1; // this position is removed: skip it
      } else {
        if (write !== read) {
          moved += 1;
        }
        this.storage[write] = this.storage[read];
        write += 1;
      }
    }
    for (let slot = write; slot < this.size; slot += 1) {
      this.storage[slot] = undefined;
    }
    this.size = write;
    return moved;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

function dynamicArrayOf(values, capacity = 8) {
  const list = new DynamicArray(capacity);
  for (const value of values) {
    list.push(value);
  }
  return list;
}

const list = dynamicArrayOf(['a', 'b', 'c', 'd', 'e', 'f']);
assert.equal(list.removeIndexes([1, 3]), 3);
assert.deepEqual(list.toArray(), ['a', 'c', 'e', 'f']);
assert.deepEqual(list.storage.slice(4), [undefined, undefined, undefined, undefined]); // spare again
assert.equal(list.removeIndexes([]), 0);
assert.deepEqual(list.toArray(), ['a', 'c', 'e', 'f']);
const first = dynamicArrayOf(['a', 'b', 'c', 'd', 'e', 'f']); // additional test: removing the first item moves all the rest
assert.equal(first.removeIndexes([0]), 5);
assert.deepEqual(first.toArray(), ['b', 'c', 'd', 'e', 'f']);
const last = dynamicArrayOf(['a', 'b', 'c']);
assert.equal(last.removeIndexes([2]), 0); // removing the last item moves nothing
assert.deepEqual(last.toArray(), ['a', 'b']);
const everything = dynamicArrayOf(['a', 'b', 'c']); // edge: remove every item
assert.equal(everything.removeIndexes([0, 1, 2]), 0);
assert.equal(everything.size, 0);
console.log('Solution 40: all tests passed');
```

**Approach:** One loop over the read positions, with a second counter `next` pointing into the sorted list of positions to drop. When `read` equals the next listed position, skip it. Otherwise copy the item to `write` and advance `write`; because `write <= read` always, nothing unread is overwritten. A kept item "moved" when its write slot differs from its read slot, which is true only after the first removal. Finally the slots from `write` on are cleared and `size` becomes `write`. Repeated `removeAt` would slide the tail once per index.

**Dry run:** `['a', 'b', 'c', 'd', 'e', 'f']`, `removeIndexes([1, 3])`:

| `read` | Item | Listed next? | Action | `write` | `moved` |
|---|---|---|---|---|---|
| 0 | a | no (next is 1) | copy to 0 (same slot) | 1 | 0 |
| 1 | b | yes | skip, `next = 1` | 1 | 0 |
| 2 | c | no (next is 3) | copy to 1 | 2 | 1 |
| 3 | d | yes | skip, `next = 2` | 2 | 1 |
| 4 | e | no | copy to 2 | 3 | 2 |
| 5 | f | no | copy to 3 | 4 | 3 |

Slots 4 and 5 are cleared and `size` becomes 4.

**Time complexity:** O(n + m), where n is `size` and m the number of indexes (at most n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list changes nothing; removing the last item moves nothing; removing every item empties the array; the indexes must be sorted and valid, as promised.

**Additional test:** removing index 0 from six items moves the other five (asserted above).

### Solution 41: Rotate by Cycles

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const remainder = a % b;
    a = b;
    b = remainder;
  }
  return a;
}

function rotateRightByCycles(items, steps) {
  const length = items.length;
  if (length === 0) {
    return 0;
  }
  const k = ((steps % length) + length) % length; // 0 .. length - 1, also for negative steps
  if (k === 0) {
    return 0;
  }
  const cycles = gcd(length, k);
  let writes = 0;
  for (let start = 0; start < cycles; start += 1) {
    let current = start;
    let carried = items[start];
    do {
      const next = (current + k) % length;
      const displaced = items[next];
      items[next] = carried; // the carried item reaches its final slot
      carried = displaced;
      current = next;
      writes += 1;
    } while (current !== start);
  }
  return writes;
}

const a = [1, 2, 3, 4, 5, 6];
assert.equal(rotateRightByCycles(a, 2), 6);
assert.deepEqual(a, [5, 6, 1, 2, 3, 4]);
const b = [1, 2, 3, 4, 5];
assert.equal(rotateRightByCycles(b, 2), 5);
assert.deepEqual(b, [4, 5, 1, 2, 3]);
const c = [1, 2, 3];
assert.equal(rotateRightByCycles(c, 3), 0);
assert.deepEqual(c, [1, 2, 3]);
const left = [1, 2, 3, 4, 5]; // additional test: negative steps rotate left
assert.equal(rotateRightByCycles(left, -1), 5);
assert.deepEqual(left, [2, 3, 4, 5, 1]);
const big = [1, 2, 3, 4, 5, 6];
rotateRightByCycles(big, 8); // 8 % 6 = 2
assert.deepEqual(big, [5, 6, 1, 2, 3, 4]);
const half = [1, 2, 3, 4, 5, 6, 7, 8];
assert.equal(rotateRightByCycles(half, 4), 8); // gcd(8, 4) = 4 cycles of 2 writes
assert.deepEqual(half, [5, 6, 7, 8, 1, 2, 3, 4]);
assert.equal(rotateRightByCycles([], 3), 0); // edge: empty array
console.log('Solution 41: all tests passed');
```

**Approach:** Rotating right by `k` sends the item at slot `i` to slot `(i + k) % n`. From slot `s` we carry the item to its destination, pick up the item that was there, carry it on, and so on until we are back at `s`. Every item on that path is written once, into its final place. If this **cycle** misses some slots, the rest form more cycles of the same length, exactly `gcd(n, k)` in all, so we start one at each of the slots `0` to `gcd - 1`. The total is `n` writes and one carried item of extra space.

**Dry run:** `[1, 2, 3, 4, 5, 6]`, `k = 2`, `gcd(6, 2) = 2` cycles:

| Cycle | Trip | `current` to `next` | Item dropped | `items` after |
|---|---|---|---|---|
| 0 (start 0, carry 1) | 1 | 0 to 2 | 1 (picks up 3) | `[1, 2, 1, 4, 5, 6]` |
| | 2 | 2 to 4 | 3 (picks up 5) | `[1, 2, 1, 4, 3, 6]` |
| | 3 | 4 to 0 | 5 (picks up 1) | `[5, 2, 1, 4, 3, 6]` |
| 1 (start 1, carry 2) | 4 | 1 to 3 | 2 (picks up 4) | `[5, 2, 1, 2, 3, 6]` |
| | 5 | 3 to 5 | 4 (picks up 6) | `[5, 2, 1, 2, 3, 4]` |
| | 6 | 5 to 1 | 6 (picks up 2) | `[5, 6, 1, 2, 3, 4]` |

Six writes, and each cycle stopped when `current` returned to its `start`.

**Time complexity:** O(n) plus the O(log n) gcd: each item is written once.

**Space complexity:** O(1) auxiliary: a few numbers and one carried item.

**Edge cases:** `k = 0` (including full turns) and an empty array return 0 without changing anything; negative steps give `k = n - |steps|`.

**Additional test:** `rotateRightByCycles([1, 2, 3, 4, 5], -1)` gives `[2, 3, 4, 5, 1]` (asserted above).

### Solution 42: Gap Buffer Text Editor

```js
const assert = require('node:assert/strict');

class GapBuffer {
  constructor(capacity = 4) {
    this.storage = new Array(capacity).fill(undefined);
    this.gapStart = 0;
    this.gapEnd = capacity;
  }

  textLength() {
    return this.storage.length - (this.gapEnd - this.gapStart);
  }

  toString() {
    let text = '';
    for (let index = 0; index < this.gapStart; index += 1) {
      text += this.storage[index];
    }
    for (let index = this.gapEnd; index < this.storage.length; index += 1) {
      text += this.storage[index];
    }
    return text;
  }

  growGap() {
    const oldCapacity = this.storage.length;
    const newCapacity = oldCapacity === 0 ? 1 : oldCapacity * 2;
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.gapStart; index += 1) {
      newStorage[index] = this.storage[index]; // the text before the cursor stays at the front
    }
    const rightLength = oldCapacity - this.gapEnd;
    for (let offset = 0; offset < rightLength; offset += 1) {
      newStorage[newCapacity - rightLength + offset] = this.storage[this.gapEnd + offset]; // after the cursor: to the back
    }
    this.gapEnd = newCapacity - rightLength;
    this.storage = newStorage;
  }

  insert(character) {
    if (this.gapStart === this.gapEnd) {
      this.growGap();
    }
    this.storage[this.gapStart] = character;
    this.gapStart += 1;
  }

  moveCursor(position) {
    if (!Number.isInteger(position) || position < 0 || position > this.textLength()) {
      throw new RangeError('cursor ' + position + ' is outside 0..' + this.textLength());
    }
    while (this.gapStart > position) { // move left: one character jumps over the gap
      this.gapStart -= 1;
      this.gapEnd -= 1;
      this.storage[this.gapEnd] = this.storage[this.gapStart];
    }
    while (this.gapStart < position) { // move right: the mirror image
      this.storage[this.gapStart] = this.storage[this.gapEnd];
      this.gapStart += 1;
      this.gapEnd += 1;
    }
  }

  deleteBefore() {
    if (this.gapStart === 0) {
      return undefined;
    }
    this.gapStart -= 1;
    const removed = this.storage[this.gapStart];
    this.storage[this.gapStart] = undefined;
    return removed;
  }
}

const editor = new GapBuffer(4);
for (const character of 'abc') {
  editor.insert(character);
}
editor.moveCursor(1);
editor.insert('X');
assert.equal(editor.toString(), 'aXbc');
assert.equal(editor.deleteBefore(), 'X');
assert.equal(editor.toString(), 'abc');
editor.moveCursor(0);
assert.equal(editor.deleteBefore(), undefined);
assert.equal(editor.toString(), 'abc');
assert.throws(() => editor.moveCursor(4), RangeError);
assert.throws(() => editor.moveCursor(-1), RangeError);

const tiny = new GapBuffer(1); // additional test: growth with text on both sides of the cursor
for (const character of 'hello') {
  tiny.insert(character);
}
tiny.moveCursor(2);
tiny.insert('!');
assert.equal(tiny.toString(), 'he!llo');
assert.equal(tiny.textLength(), 6);
tiny.moveCursor(6);
tiny.insert('?');
assert.equal(tiny.toString(), 'he!llo?');
assert.equal(new GapBuffer(2).toString(), ''); // edge: empty text
console.log('Solution 42: all tests passed');
```

**Approach:** The array holds the text with a hole in it. Typing writes into the first slot of the hole and shrinks it by one, so typing costs O(1) however long the text is. Moving the cursor left makes each passed character hop across the hole (from the end of the left part to the start of the right part), and moving right does the opposite, so the cost is the distance moved. Only when the hole is used up does `insert` pay O(n): it doubles the array, keeps the left text at the front and puts the right text at the very end, leaving a fresh hole in between. The amortized argument is the same as for a dynamic array.

**Dry run:** typing `abc` into a buffer of 4 (`[a, b, c, _]`, `gapStart = 3`, `gapEnd = 4`), then `moveCursor(1)` and `insert('X')`:

| Step | `gapStart` | `gapEnd` | `storage` | Text |
|---|---|---|---|---|
| after typing | 3 | 4 | `[a, b, c, _]` | `abc` |
| move left, trip 1 | 2 | 3 | `[a, b, c, c]` | `abc` |
| move left, trip 2 | 1 | 2 | `[a, b, b, c]` | `abc` |
| `insert('X')` | 2 | 2 | `[a, X, b, c]` | `aXbc` |

Text is read as `storage[0 .. gapStart - 1]` followed by `storage[gapEnd ..]`, so the stale characters inside the gap are never shown.

**Time complexity:** `insert` amortized O(1); `moveCursor` O(distance moved); `deleteBefore` O(1).

**Space complexity:** O(capacity) for the array, at most about twice the text length; O(1) auxiliary per call.

**Edge cases:** Deleting at the start returns `undefined`; the cursor may be at 0 or at `textLength()`; a buffer created with capacity 1 grows on the second character; an invalid cursor throws before anything moves.

**Additional test:** growth with text on both sides of the cursor produces `'he!llo'` and later `'he!llo?'` (asserted above).

### Solution 43: Resize a Ring Buffer

```js
const assert = require('node:assert/strict');

class RingBuffer {
  constructor(capacity) {
    this.capacity = capacity;
    this.storage = new Array(capacity).fill(undefined);
    this.start = 0;
    this.size = 0;
  }

  add(value) {
    if (this.size < this.capacity) {
      this.storage[(this.start + this.size) % this.capacity] = value;
      this.size += 1;
    } else {
      this.storage[this.start] = value;
      this.start = (this.start + 1) % this.capacity;
    }
  }

  resize(newCapacity) {
    if (!Number.isInteger(newCapacity) || newCapacity < 1) {
      throw new RangeError('capacity must be a whole number of at least 1');
    }
    const keep = Math.min(this.size, newCapacity);
    const dropped = this.size - keep; // the oldest items are lost when shrinking
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let offset = 0; offset < keep; offset += 1) {
      newStorage[offset] = this.storage[(this.start + dropped + offset) % this.capacity];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
    this.start = 0;
    this.size = keep;
  }

  toArray() {
    const items = [];
    for (let offset = 0; offset < this.size; offset += 1) {
      items.push(this.storage[(this.start + offset) % this.capacity]);
    }
    return items;
  }
}

const ring = new RingBuffer(3);
for (let value = 1; value <= 5; value += 1) {
  ring.add(value);
}
assert.deepEqual(ring.storage, [4, 5, 3]); // wrapped: the oldest item is at slot 2
ring.resize(5);
assert.deepEqual(ring.toArray(), [3, 4, 5]);
assert.equal(ring.start, 0);
assert.deepEqual(ring.storage, [3, 4, 5, undefined, undefined]);
ring.resize(2);
assert.deepEqual(ring.toArray(), [4, 5]); // the oldest item was dropped
assert.throws(() => ring.resize(0), RangeError);
assert.throws(() => ring.resize(1.5), RangeError);
assert.deepEqual(ring.toArray(), [4, 5]); // refused resizes changed nothing

const grown = new RingBuffer(3); // additional test: keep adding after growing
for (let value = 1; value <= 5; value += 1) {
  grown.add(value);
}
grown.resize(5);
grown.add(6);
grown.add(7);
grown.add(8); // now full again: evicts 3
assert.deepEqual(grown.toArray(), [4, 5, 6, 7, 8]);
const empty = new RingBuffer(2); // edge: resizing an empty ring
empty.resize(4);
assert.equal(empty.size, 0);
assert.equal(empty.capacity, 4);
console.log('Solution 43: all tests passed');
```

**Approach:** A ring's meaning is its logical order: the item at offset `o` is at slot `(start + o) % capacity`. A resize must rebuild that order in the new block. Copy offset 0, 1, 2, ... into new slots 0, 1, 2, ..., which "unwraps" the ring and lets `start` return to 0. When shrinking below the number of items, skip the `dropped` oldest offsets and keep the newest ones, as a ring would do by overwriting. Validate before building anything, so a refused call changes nothing.

**Dry run:** ring of capacity 3 after adding 1 to 5 (`storage = [4, 5, 3]`, `start = 2`, `size = 3`), `resize(5)`:

| `offset` | Slot read `(2 + 0 + offset) % 3` | Item | `newStorage` after |
|---|---|---|---|
| 0 | 2 | 3 | `[3, _, _, _, _]` |
| 1 | 0 | 4 | `[3, 4, _, _, _]` |
| 2 | 1 | 5 | `[3, 4, 5, _, _]` |

Then `start = 0`, `capacity = 5`, `size = 3`.

**Time complexity:** O(min(size, newCapacity)) to copy, plus O(newCapacity) to create the block.

**Space complexity:** O(newCapacity) for the new block.

**Edge cases:** An empty ring can resize to any capacity of at least 1; shrinking to the current size keeps everything; a capacity below 1 or a fraction is refused.

**Additional test:** after growing, three more `add` calls fill the ring again and then evict the oldest item (asserted above).

### Solution 44: Grow a Block in Memory

```js
const assert = require('node:assert/strict');

function growBlock(memory, id, extraCells) {
  let start = 0;
  while (memory[start] !== id) {
    start += 1;
  }
  let end = start; // first cell after the block
  while (end < memory.length && memory[end] === id) {
    end += 1;
  }
  const blockLength = end - start;

  let roomAfter = end + extraCells <= memory.length;
  for (let cell = end; roomAfter && cell < end + extraCells; cell += 1) {
    if (memory[cell] !== null) {
      roomAfter = false;
    }
  }
  if (roomAfter) {
    for (let cell = end; cell < end + extraCells; cell += 1) {
      memory[cell] = id; // grow in place: nothing is copied
    }
    return start;
  }

  const needed = blockLength + extraCells;
  let run = 0;
  for (let cell = 0; cell < memory.length; cell += 1) {
    run = memory[cell] === null ? run + 1 : 0;
    if (run === needed) {
      const newStart = cell - needed + 1;
      for (let index = start; index < end; index += 1) {
        memory[index] = null; // release the old cells
      }
      for (let index = newStart; index < newStart + needed; index += 1) {
        memory[index] = id; // claim the new run
      }
      return newStart;
    }
  }
  return -1;
}

const first = ['A', 'A', null, null, 'B', null, null, null];
assert.equal(growBlock(first, 'A', 2), 0);
assert.deepEqual(first, ['A', 'A', 'A', 'A', 'B', null, null, null]);

const second = ['A', 'A', null, 'B', null, null, null, null];
assert.equal(growBlock(second, 'A', 2), 4);
assert.deepEqual(second, [null, null, null, 'B', 'A', 'A', 'A', 'A']);

const third = ['A', 'A', null, null, 'B', null, null, null];
assert.equal(growBlock(third, 'A', 3), -1);
assert.deepEqual(third, ['A', 'A', null, null, 'B', null, null, null]); // unchanged

const atEnd = ['B', null, null, null, 'A', 'A']; // additional test: the block touches the end of memory
assert.equal(growBlock(atEnd, 'A', 1), 1);
assert.deepEqual(atEnd, ['B', 'A', 'A', 'A', null, null]);
const middle = ['A', 'B', 'B', null, null, null]; // edge: another block before it does not matter
assert.equal(growBlock(middle, 'B', 1), 1);
assert.deepEqual(middle, ['A', 'B', 'B', 'B', null, null]);
console.log('Solution 44: all tests passed');
```

**Approach:** Locate the block: `start` is its first cell and `end` the first cell after it. Growing in place needs the `extraCells` cells after `end` to exist and be free, because an array needs **contiguous** cells; then they are simply claimed. Otherwise the block must move. Its new home needs `blockLength + extraCells` free cells in a row, and the block's own cells do not count as free, because the old copy still exists while we copy. A run counter finds the first such place; then the old cells are freed and the new run is claimed. This is the memory picture behind a dynamic array's resize: the answer to "can I grow here?" is often no, so it moves house.

**Dry run:** `['A', 'A', null, 'B', null, null, null, null]`, `growBlock(memory, 'A', 2)`:

| Step | Value |
|---|---|
| `start`, `end`, `blockLength` | 0, 2, 2 |
| room after: cells 2 and 3 | cell 2 is `null`, cell 3 is `'B'`, so no |
| `needed` | 2 + 2 = 4 |
| run counter over cells 0 to 7 | 0, 0, 1, 0, 1, 2, 3, 4 (reaches 4 at cell 7) |
| `newStart` | `7 - 4 + 1` = 4 |
| old cells 0 and 1 | set to `null` |
| new cells 4 to 7 | set to `'A'` |

The result is `[null, null, null, 'B', 'A', 'A', 'A', 'A']` and the function returns 4.

**Time complexity:** O(n), where n is `memory.length`: a few linear passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A block touching the end of memory cannot grow in place; free cells that are not adjacent do not help; when no run is long enough the memory is left unchanged and `-1` is returned.

**Additional test:** a block at the end of memory relocates into the free run at the front (asserted above).

### Solution 45: Chunked Array

```js
const assert = require('node:assert/strict');

class ChunkedArray {
  constructor(chunkSize) {
    this.chunkSize = chunkSize;
    this.chunks = [];
    this.size = 0;
  }

  checkIndex(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.size) {
      throw new RangeError('index ' + index + ' is outside 0..' + (this.size - 1));
    }
  }

  push(value) {
    if (this.size === this.chunks.length * this.chunkSize) {
      this.chunks.push(new Array(this.chunkSize).fill(undefined)); // a new chunk: nothing else moves
    }
    this.chunks[Math.floor(this.size / this.chunkSize)][this.size % this.chunkSize] = value;
    this.size += 1;
  }

  get(index) {
    this.checkIndex(index);
    return this.chunks[Math.floor(index / this.chunkSize)][index % this.chunkSize];
  }

  set(index, value) {
    this.checkIndex(index);
    this.chunks[Math.floor(index / this.chunkSize)][index % this.chunkSize] = value;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.chunks[Math.floor(index / this.chunkSize)][index % this.chunkSize]);
    }
    return items;
  }
}

const list = new ChunkedArray(4);
for (let value = 0; value < 10; value += 1) {
  list.push(value);
}
assert.equal(list.chunks.length, 3);
assert.equal(list.get(9), 9);
assert.throws(() => list.get(10), RangeError);
assert.deepEqual(list.toArray(), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);

const firstChunk = list.chunks[0]; // additional test: growing never moves existing chunks
for (let value = 10; value < 100; value += 1) {
  list.push(value);
}
assert.equal(list.chunks[0], firstChunk);
assert.equal(list.chunks.length, 25);
list.set(50, 'x');
assert.equal(list.get(50), 'x');
assert.equal(list.chunks[12][2], 'x'); // item 50: chunk 12, slot 2
assert.throws(() => new ChunkedArray(3).get(0), RangeError); // edge: empty array
console.log('Solution 45: all tests passed');
```

**Approach:** Items live in chunks of `chunkSize` slots. Item `i` is in chunk `Math.floor(i / chunkSize)` at slot `i % chunkSize`, the same idea as row and column in a grid. When every chunk is full (`size === chunks.length * chunkSize`) `push` adds a fresh chunk and writes the item there. No existing chunk is copied or moved, so no single push ever copies the items: the worst-case cost is O(1) (apart from adding one reference to the short `chunks` list). The price is that the items are not contiguous (a worse fit for caches and for typed arrays) and that every access does a division and a remainder.

**Dry run:** `chunkSize = 4`, pushing 0 to 9, then `get(9)`:

| Push | `size` before | New chunk? | Written at |
|---|---|---|---|
| 0 | 0 | yes (`0 === 0 * 4`) | chunk 0, slot 0 |
| 3 | 3 | no | chunk 0, slot 3 |
| 4 | 4 | yes (`4 === 1 * 4`) | chunk 1, slot 0 |
| 8 | 8 | yes (`8 === 2 * 4`) | chunk 2, slot 0 |
| 9 | 9 | no | chunk 2, slot 1 |

`get(9)` reads chunk `Math.floor(9 / 4) = 2`, slot `9 % 4 = 1`: the value 9.

**Time complexity:** O(1) for `get`, `set` and `push` (no copying of items).

**Space complexity:** O(n) for the items, plus up to `chunkSize - 1` unused slots in the last chunk, plus one reference per chunk.

**Edge cases:** An empty array has no valid index; a push right after a chunk fills creates a new chunk; the existing chunk objects stay identical.

**Additional test:** after 100 pushes there are 25 chunks and the first chunk is still the same object (asserted above).

### Solution 46: Thrash Test for Shrink Policies

```js
const assert = require('node:assert/strict');

function countResizes(operations, shrinkDivisor) {
  let capacity = 4;
  let size = 0;
  let resizes = 0;
  for (const operation of operations) {
    if (operation === 'p') {
      if (size === capacity) {
        capacity *= 2;
        resizes += 1;
      }
      size += 1;
    } else if (size > 0) {
      size -= 1;
      if (size * shrinkDivisor <= capacity && capacity > 4) {
        capacity = Math.max(4, Math.floor(capacity / 2));
        resizes += 1;
      }
    }
  }
  return resizes;
}

const pattern = 'pppppppp' + 'po'.repeat(10);
assert.equal(countResizes(pattern, 2), 21);
assert.equal(countResizes(pattern, 4), 2);
assert.equal(countResizes('ppppp', 4), 1);
assert.equal(countResizes('', 4), 0); // edge: no operations
assert.equal(countResizes('ooo', 4), 0); // popping an empty array does nothing
const drain = 'p'.repeat(16) + 'o'.repeat(16); // additional test: a plain fill and drain
assert.equal(countResizes(drain, 2), 4);
assert.equal(countResizes(drain, 4), 4); // both policies agree when there is no back and forth
const longRun = 'pppppppp' + 'po'.repeat(1000);
assert.equal(countResizes(longRun, 2), 2001); // a resize on almost every operation
assert.equal(countResizes(longRun, 4), 2); // two resizes in total
console.log('Solution 46: all tests passed');
```

**Approach:** Simulate exactly the two numbers the rules describe. A push resizes when the array is full; a pop on a non-empty array lowers `size` and then asks "is the array empty enough to shrink?" with `size * shrinkDivisor <= capacity`. The interesting case is an array sitting right at a growth boundary. With divisor 2, a push doubles the capacity and the next pop leaves the array exactly half full, which triggers a shrink, so every pair of operations costs two resizes of O(size) each. With divisor 4, the array has to become a quarter full before shrinking, and after a shrink it is half full, so it takes about `capacity / 4` operations to force the next resize in either direction.

**Dry run:** `'pppppppp' + 'popo'` with `shrinkDivisor = 2`:

| Operation | `size` | `capacity` | Resize? | `resizes` |
|---|---|---|---|---|
| 5th `p` | 5 | 8 | yes, doubled from 4 | 1 |
| 8th `p` | 8 | 8 | no | 1 |
| `p` | 9 | 16 | yes, doubled | 2 |
| `o` | 8 | 8 | yes, `8 * 2 <= 16`, halved | 3 |
| `p` | 9 | 16 | yes, doubled | 4 |
| `o` | 8 | 8 | yes, halved | 5 |

With divisor 4 the first `o` finds `8 * 4 = 32 > 16` and nothing shrinks, so the same input needs only 2 resizes.

**Time complexity:** O(n), where n is `operations.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty string and pops on an empty array count as 0; the capacity never shrinks below 4; a plain fill-then-drain gives the same count for both divisors, so the difference only shows when pushes and pops alternate near a boundary.

**Additional test:** 1,000 push-pop pairs cost 2,001 resizes at half full and still 2 at quarter full (asserted above).

### Solution 47: Insert a Column Into a Flat Grid

```js
const assert = require('node:assert/strict');

function insertColumnInPlace(flat, rows, columns, fillValue) {
  for (let extra = 0; extra < rows; extra += 1) {
    flat.push(fillValue); // make room: one extra cell per row
  }
  const newColumns = columns + 1;
  for (let row = rows - 1; row >= 0; row -= 1) {
    for (let column = columns - 1; column >= 0; column -= 1) {
      flat[row * newColumns + column] = flat[row * columns + column];
    }
    flat[row * newColumns + columns] = fillValue;
  }
  return newColumns;
}

const flat = [1, 2, 3, 4, 5, 6];
assert.equal(insertColumnInPlace(flat, 2, 3, 0), 4);
assert.deepEqual(flat, [1, 2, 3, 0, 4, 5, 6, 0]);
const column = [1, 2, 3];
assert.equal(insertColumnInPlace(column, 3, 1, 'x'), 2);
assert.deepEqual(column, [1, 'x', 2, 'x', 3, 'x']);

const grid = []; // additional test: three rows of four cells
for (let value = 0; value < 12; value += 1) {
  grid.push(value);
}
const sameArray = grid;
assert.equal(insertColumnInPlace(grid, 3, 4, -1), 5);
assert.deepEqual(grid, [0, 1, 2, 3, -1, 4, 5, 6, 7, -1, 8, 9, 10, 11, -1]);
assert.equal(sameArray, grid); // the very same array object: nothing was copied elsewhere
const none = []; // edge: no rows
assert.equal(insertColumnInPlace(none, 0, 3, 0), 4);
assert.deepEqual(none, []);
const single = [7]; // edge: one cell
assert.equal(insertColumnInPlace(single, 1, 1, 0), 2);
assert.deepEqual(single, [7, 0]);
console.log('Solution 47: all tests passed');
```

**Approach:** The cell `(row, column)` moves from `row * columns + column` to `row * (columns + 1) + column`: the old index plus `row`, never smaller. Starting from the **last** cell and working backwards, every write lands at an index at least as large as the one just read, and above every item not yet moved, so nothing unread is overwritten. First `push` extends the array by `rows` slots; then each row, last to first, moves its cells (last column first) and receives its new last cell. Working from the front would overwrite cells before they moved, the same reason `insertAt` slides from the back.

**Dry run:** `[1, 2, 3, 4, 5, 6]`, `rows = 2`, `columns = 3`; after the pushes `flat = [1, 2, 3, 4, 5, 6, 0, 0]`:

| Step | Action | `flat` after |
|---|---|---|
| row 1, column 2 | `flat[1*4 + 2] = flat[1*3 + 2]`: index 6 gets 6 | `[1, 2, 3, 4, 5, 6, 6, 0]` |
| row 1, column 1 | `flat[5] = flat[4]` | `[1, 2, 3, 4, 5, 5, 6, 0]` |
| row 1, column 0 | `flat[4] = flat[3]` | `[1, 2, 3, 4, 4, 5, 6, 0]` |
| row 1, new cell | `flat[1*4 + 3] = 0`: index 7 | `[1, 2, 3, 4, 4, 5, 6, 0]` |
| row 0, columns 2 to 0 | each index copies itself | `[1, 2, 3, 4, 4, 5, 6, 0]` |
| row 0, new cell | `flat[3] = 0` | `[1, 2, 3, 0, 4, 5, 6, 0]` |

The function returns 4.

**Time complexity:** O(rows * columns): every cell moves at most once.

**Space complexity:** O(1) auxiliary; the array grows by `rows` cells, which is output space.

**Edge cases:** No rows leaves the array empty and still returns `columns + 1`; a single cell becomes two; row 0 never moves its cells.

**Additional test:** a 3 by 4 grid becomes a 3 by 5 grid with `-1` in every last column (asserted above).

### Solution 48: Lower-Triangular Storage

```js
const assert = require('node:assert/strict');

class TriangleStore {
  constructor(size) {
    this.size = size;
    this.cells = new Array((size * (size + 1)) / 2).fill(0);
    this.slotCount = this.cells.length;
  }

  checkCell(row, column) {
    const rowOk = Number.isInteger(row) && row >= 0 && row < this.size;
    const columnOk = Number.isInteger(column) && column >= 0 && column < this.size;
    if (!rowOk || !columnOk) {
      throw new RangeError('cell (' + row + ', ' + column + ') is outside the matrix');
    }
  }

  slotOf(row, column) {
    return (row * (row + 1)) / 2 + column; // cells in the rows above, plus the column
  }

  get(row, column) {
    this.checkCell(row, column);
    if (column > row) {
      return 0; // above the diagonal: always zero, never stored
    }
    return this.cells[this.slotOf(row, column)];
  }

  set(row, column, value) {
    this.checkCell(row, column);
    if (column > row) {
      if (value !== 0) {
        throw new RangeError('cell (' + row + ', ' + column + ') is above the diagonal and must stay 0');
      }
      return;
    }
    this.cells[this.slotOf(row, column)] = value;
  }
}

const store = new TriangleStore(4);
assert.equal(store.slotCount, 10);
store.set(3, 1, 7);
assert.equal(store.get(3, 1), 7);
assert.equal(store.cells[7], 7);
assert.equal(store.get(1, 3), 0);
assert.throws(() => store.set(1, 3, 5), RangeError);
store.set(1, 3, 0); // writing 0 above the diagonal is allowed and does nothing
assert.throws(() => store.get(4, 0), RangeError);
assert.throws(() => store.get(0, -1), RangeError);
store.set(0, 0, 'a'); // additional test: the first and the last cells of the storage
store.set(3, 3, 'z');
assert.equal(store.cells[0], 'a');
assert.equal(store.cells[9], 'z'); // (3, 3) is index 6 + 3
assert.equal(new TriangleStore(0).slotCount, 0); // edge: an empty matrix
assert.equal(new TriangleStore(1).slotCount, 1);
console.log('Solution 48: all tests passed');
```

**Approach:** Row `k` holds `k + 1` stored cells, so the `r` rows above row `r` hold `1 + 2 + ... + r = r * (r + 1) / 2` cells. That count is where row `r` begins in the flat array, and the column is the offset inside the row. The formula assumes `column <= row`, so the diagonal test comes first: above the diagonal nothing is stored, a read returns 0 and a write is only accepted if it writes 0. The total storage is `n * (n + 1) / 2` slots, about half of `n * n`.

**Dry run:** `TriangleStore(4)` has 10 slots: row 0 at index 0, row 1 at 1 to 2, row 2 at 3 to 5, row 3 at 6 to 9.

| Call | Above diagonal? | Index | Result |
|---|---|---|---|
| `set(3, 1, 7)` | no (`1 <= 3`) | `3 * 4 / 2 + 1 = 7` | `cells[7] = 7` |
| `get(3, 1)` | no | 7 | 7 |
| `get(1, 3)` | yes (`3 > 1`) | none | 0 |
| `set(1, 3, 5)` | yes, value is not 0 | none | `RangeError` |

**Time complexity:** O(1) per call.

**Space complexity:** O(n squared) for the storage, roughly half of a full matrix; O(1) auxiliary per call.

**Edge cases:** The diagonal cell `(r, r)` is stored (it is the last cell of its row); a size-0 store has no valid cell; writing `0` above the diagonal is accepted silently.

**Additional test:** the last cell `(3, 3)` is at index 9, the last slot (asserted above).

### Solution 49: Sparse Vector

```js
const assert = require('node:assert/strict');

class SparseVector {
  constructor(length) {
    this.length = length;
    this.entries = new Map();
  }

  storedCount() {
    return this.entries.size;
  }

  checkIndex(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.length) {
      throw new RangeError('index ' + index + ' is outside 0..' + (this.length - 1));
    }
  }

  set(index, value) {
    this.checkIndex(index);
    if (value === 0) {
      this.entries.delete(index); // zeros are never stored
    } else {
      this.entries.set(index, value);
    }
  }

  get(index) {
    this.checkIndex(index);
    return this.entries.has(index) ? this.entries.get(index) : 0;
  }

  dot(other) {
    if (other.length !== this.length) {
      throw new RangeError('vectors must have the same length');
    }
    const smaller = this.entries.size <= other.entries.size ? this : other;
    const larger = smaller === this ? other : this;
    let total = 0;
    for (const [index, value] of smaller.entries) {
      total += value * larger.get(index); // a missing entry in the larger one reads as 0
    }
    return total;
  }

  toDense() {
    const dense = [];
    for (let index = 0; index < this.length; index += 1) {
      dense.push(this.get(index));
    }
    return dense;
  }
}

const a = new SparseVector(1000);
a.set(3, 2);
a.set(500, 5);
const b = new SparseVector(1000);
b.set(3, 4);
b.set(7, 1);
assert.equal(a.dot(b), 8);
assert.equal(a.storedCount(), 2);
assert.equal(a.get(4), 0);
a.set(3, 0); // storing 0 removes the entry
assert.equal(a.storedCount(), 1);
assert.equal(a.dot(b), 0);
assert.throws(() => a.get(1000), RangeError);
assert.throws(() => a.dot(new SparseVector(5)), RangeError);

const small = new SparseVector(5); // additional test: converting to a dense array
small.set(1, 2);
small.set(4, 5);
assert.deepEqual(small.toDense(), [0, 2, 0, 0, 5]);
const huge = new SparseVector(1000000); // a million positions, two stored numbers
huge.set(999999, 3);
huge.set(0, 2);
const other = new SparseVector(1000000);
other.set(999999, 4);
assert.equal(huge.dot(other), 12); // fast: only one entry is multiplied
assert.equal(new SparseVector(3).dot(new SparseVector(3)), 0); // edge: two empty vectors
console.log('Solution 49: all tests passed');
```

**Approach:** Store only what is not zero. A missing entry means 0, so `get` returns 0 for it, and `set` with 0 deletes the entry to keep the map free of zeros. In a dot product every position where either vector is 0 contributes nothing, so it is enough to visit the entries of one vector and look the same index up in the other. Choosing the one with **fewer** entries makes the work depend on the smaller non-zero count, not on `length`. The trade-off: random access costs a map lookup instead of an index calculation, and a vector that is mostly non-zero is cheaper as a plain array.

**Dry run:** `a` has entries `{3: 2, 500: 5}` and `b` has `{3: 4, 7: 1}`; `a.dot(b)`:

| Step | Detail | `total` |
|---|---|---|
| choose | both have 2 entries, so `smaller` is `a` (the first on a tie) | 0 |
| entry `(3, 2)` | `b.get(3)` is 4, add `2 * 4` | 8 |
| entry `(500, 5)` | `b.get(500)` is 0 (missing), add `5 * 0` | 8 |

The method returns 8.

**Time complexity:** `get` and `set` O(1) on average; `dot` O(k), where k is the smaller number of stored entries; `toDense` O(length).

**Space complexity:** O(k) for k stored entries, instead of O(length) for a dense array.

**Edge cases:** Two empty vectors have dot product 0; storing 0 over an existing entry removes it; vectors of different lengths are rejected; an index equal to `length` is invalid.

**Additional test:** a million-position vector with two stored entries still answers a dot product instantly (asserted above).

### Solution 50: Design a DynamicArray Class

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
    this.resizeCount = 0;
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  get(index) {
    this.checkIndex(index, this.size);
    return this.storage[index];
  }

  set(index, value) {
    this.checkIndex(index, this.size);
    this.storage[index] = value;
  }

  resize(newCapacity) {
    if (newCapacity < this.size) {
      throw new RangeError('capacity ' + newCapacity + ' cannot hold ' + this.size + ' items');
    }
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
    this.resizeCount += 1;
  }

  growIfFull() {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
    }
  }

  shrinkIfSparse() {
    if (this.size * 4 <= this.capacity && this.capacity > 4) {
      this.resize(Math.max(4, Math.floor(this.capacity / 2)));
    }
  }

  push(value) {
    this.growIfFull();
    this.storage[this.size] = value;
    this.size += 1;
  }

  pop() {
    if (this.size === 0) {
      return undefined;
    }
    const last = this.storage[this.size - 1];
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    this.shrinkIfSparse();
    return last;
  }

  insertAt(index, value) {
    this.checkIndex(index, this.size + 1);
    this.growIfFull();
    for (let slot = this.size; slot > index; slot -= 1) {
      this.storage[slot] = this.storage[slot - 1];
    }
    this.storage[index] = value;
    this.size += 1;
  }

  removeAt(index) {
    this.checkIndex(index, this.size);
    const removed = this.storage[index];
    for (let slot = index; slot < this.size - 1; slot += 1) {
      this.storage[slot] = this.storage[slot + 1];
    }
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    this.shrinkIfSparse();
    return removed;
  }

  indexOf(value) {
    for (let index = 0; index < this.size; index += 1) {
      if (this.storage[index] === value) {
        return index;
      }
    }
    return -1;
  }

  clear() {
    for (let index = 0; index < this.size; index += 1) {
      this.storage[index] = undefined;
    }
    this.size = 0;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const list = new DynamicArray(1);
for (let item = 1; item <= 20; item += 1) {
  list.push(item);
}
assert.equal(list.capacity, 32);
assert.equal(list.resizeCount, 5);
for (let call = 1; call <= 14; call += 1) {
  list.pop();
}
assert.equal(list.size, 6);
assert.equal(list.capacity, 16);
assert.equal(list.resizeCount, 6);
assert.deepEqual(list.toArray(), [1, 2, 3, 4, 5, 6]);
assert.throws(() => list.removeAt(100), RangeError);
assert.throws(() => list.insertAt(7, 'x'), RangeError); // only 0..size is valid
assert.throws(() => list.resize(5), RangeError); // 6 items do not fit in 5 slots
assert.equal(list.size, 6); // refused calls changed nothing

list.insertAt(0, 0); // inserting, removing and searching
assert.equal(list.indexOf(4), 4);
assert.equal(list.indexOf('missing'), -1);
assert.equal(list.removeAt(0), 0);
assert.equal(list.get(0), 1);
list.set(0, 'first');
assert.equal(list.get(0), 'first');

while (list.size > 0) {
  list.pop(); // pop everything: the capacity ends at the minimum of 4
}
assert.equal(list.capacity, 4);
assert.equal(list.pop(), undefined);

const big = new DynamicArray(32); // additional test: removeAt shrinks too, and clear keeps the capacity
for (let item = 1; item <= 9; item += 1) {
  big.push(item);
}
big.removeAt(0); // 8 items left in 32 slots
assert.equal(big.capacity, 16);
big.clear();
assert.equal(big.size, 0);
assert.equal(big.capacity, 16);
assert.deepEqual(big.storage, new Array(16).fill(undefined));
const empty = new DynamicArray(0); // edge: capacity 0 grows on the first push
empty.push('x');
assert.equal(empty.capacity, 1);
console.log('Solution 50: all tests passed');
```

**Approach:** Each method is the piece you wrote earlier, with one shared helper for each repeated rule. `checkIndex(index, limit)` is called with `size` for reads, writes and removals, and with `size + 1` for inserts, **before** any change, so refused calls leave the array untouched. `growIfFull` grows before a write (`0` becomes `1`). `shrinkIfSparse` runs after `pop` and `removeAt` have lowered `size`: it halves at a quarter full and never goes below 4. Every capacity change goes through `resize`, so `resizeCount` stays honest. The invariants `0 <= size <= capacity` and "slots from `size` on are `undefined`" hold after every method.

**Dry run:** `new DynamicArray(1)`, 20 pushes, then pops (only the interesting rows):

| Moment | `size` | `capacity` | `resizeCount` |
|---|---|---|---|
| after push 1 | 1 | 1 | 0 |
| after push 2 | 2 | 2 | 1 |
| after push 3 | 3 | 4 | 2 |
| after push 5 | 5 | 8 | 3 |
| after push 9 | 9 | 16 | 4 |
| after push 17 | 17 | 32 | 5 |
| after push 20 | 20 | 32 | 5 |
| pop to size 9 | 9 | 32 | 5 (`36 > 32`, no shrink) |
| pop to size 8 | 8 | 16 | 6 (`32 <= 32`, shrink) |
| pop to size 6 | 6 | 16 | 6 (`24 > 16`) |

**Time complexity:** `get`, `set` and `pop` (apart from a shrink) O(1); `push` amortized O(1); `insertAt`, `removeAt` and `indexOf` O(n); `resize` O(n); `clear` O(n).

**Space complexity:** O(capacity), which stays within a constant factor of `size` (at most 4 times for large arrays, because shrinking waits until a quarter full).

**Edge cases:** Capacity 0 grows to 1; popping an empty array returns `undefined` and does not shrink; the capacity never drops below 4 through shrinking; `insertAt(size, value)` appends; refused calls change nothing.

**Additional test:** `removeAt` also triggers the shrink rule, and `clear` keeps the capacity (asserted above).

