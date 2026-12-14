# Mixed Algorithm and Pattern Interview Problems: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 8** · **Level 4**
> **Prerequisites:** [Mixed Data Structure Interview Problems](../03-data-structure-interview-problems/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Choose a pattern (BFS, DFS, DP, backtracking, binary search on the answer, greedy, divide and conquer, intervals, matrix traversal, monotonic stack) from an unlabelled statement.
- Say the brute force first, then the pattern, and the property that makes the pattern valid.
- Combine two patterns, such as a binary search with a greedy test, or a DFS with a memo.
- Find a counter-example that breaks a wrong greedy rule.
- Explain a solution in five parts: recognition, approach, complexity, alternative, edge cases.
- Finish a problem under a clock, and name a follow-up variation.

## The concept in brief

No problem here names its pattern. Read the question word ("fewest", "how many ways", "list all", "smallest that works"), the input shape (grid, sorted list, `[start, end]` pairs, tree) and the size limits. Name the brute force. Then name a pattern and test the property that makes it correct. The full clue table is in section C.2 of the [lesson](./lesson.md).

## Syntax and important rules

- Mark a BFS cell as seen when you **push** it, not when you take it out.
- Backtracking is choose, recurse, undo. Store a **copy** of the shared list.
- A DP key holds every fact that changes the future answer.
- A binary search on the answer needs a monotonic yes/no test.
- A greedy rule needs a safe order and a counter-example search.
- Sorting is allowed whenever it is the sensible tool. Every solution states time and space, and says what `n` means.

## Worked examples

### Worked Example 1: Strip Tilings

**Task:** A strip is `length` cells long. Tiles are 1 cell or 2 cells wide. How many ways can the strip be covered?

**Recognition:** "How many ways" and a sub-question that repeats: the last tile is 1 wide (leaving `length - 1` cells) or 2 wide (leaving `length - 2`). That is DP. By hand: length 3 gives 3 ways (1+1+1, 1+2, 2+1).

**Pseudocode:** `ways[0] = 1`, `ways[1] = 1`, then `ways[n] = ways[n - 1] + ways[n - 2]`.

```js
function tileWays(length) {
  const ways = [1, 1];
  for (let n = 2; n <= length; n += 1) {
    ways.push(ways[n - 1] + ways[n - 2]);
  }
  return ways[length];
}

console.log(tileWays(1), tileWays(4), tileWays(10));
```

```output
1 5 89
```

### Worked Example 2: Most Talks in One Room

**Task:** Talks are `[start, end]`. One room. A talk may start the moment another ends. Return the most talks you can host.

**Recognition:** Ranges, and a choice of "which to keep": greedy after sorting. The safe order is earliest **end** first, because finishing early leaves the most room for the rest. Take a talk if it starts at or after the end of the last one taken.

```js
function mostTalks(talks) {
  const sorted = [...talks].sort((a, b) => a[1] - b[1]);
  let count = 0;
  let freeAt = -Infinity;
  for (const [start, end] of sorted) {
    if (start >= freeAt) {
      count += 1;
      freeAt = end;
    }
  }
  return count;
}

console.log(mostTalks([[1, 4], [3, 5], [0, 6], [5, 7], [8, 9]]));
```

```output
3
```

The talks taken are `[1, 4]`, `[5, 7]` and `[8, 9]`. Time O(n log n) for the sort, auxiliary space O(n) for the copy.

## How to use this file

1. Cover the title. Read the statement and write **which pattern you think it is and why** before coding.
2. Say the brute force and its cost. Code the better idea.
3. Use the hints in order only when the clock says so, and tick "Solved without hints" honestly.
4. Open the solution and compare: recognition, approach, complexity, alternative. Try the **Follow-up** yourself.

**Timed sets** (one sitting each, clock running, no hints until the time is up):

| Set | Problems | Time per problem | Total |
|---|---|---|---|
| Warm-up | 01-10 | 8 minutes | 80 minutes |
| Recognition drill | 11-20 | 10 minutes | 100 minutes |
| Core | 21-30 | 15 minutes | 150 minutes |
| Interview round | 31-40 | 20 minutes | 200 minutes |
| Mock interview | any 2 of 41-50 | 25 minutes each | 50 minutes |

Each solution gives a **target time** for that problem. Missing it by a lot means the recognition step needs more practice, not more typing speed.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 01 | Cashier Change Count | Beginner | Greedy: biggest coin first |
| 02 | Where a Score Slots In | Beginner | Binary search for a position |
| 03 | Count Rooms in a Floor Plan | Beginner | DFS flood fill counting regions |
| 04 | Pizza Orders Within Budget | Beginner | Backtracking with a budget prune |
| 05 | Fewest Notes for the Rent | Beginner | DP when greedy fails |
| 06 | One Person, All Sessions | Beginner | Intervals: sort and compare neighbours |
| 07 | Distance to the Next Taller Student | Beginner | Monotonic stack |
| 08 | Who Won the Board | Beginner | Matrix lines |
| 09 | Summit of the Hill | Beginner | Binary search on a shape |
| 10 | Pump Rate to Fill Tanks | Beginner | Binary search on the answer |
| 11 | Hops Between Stations | Beginner | BFS on a graph |
| 12 | Climb Around Broken Steps | Beginner | DP counting ways |
| 13 | Most Gifts Under Budget | Beginner | Greedy after sorting |
| 14 | Last Digits of a Big Power | Beginner | Divide and conquer by halving |
| 15 | Lock Codes With Rising Digits | Beginner | Backtracking: generate combinations |
| 16 | Rotated Shelf Start | Beginner | Binary search on a rotated list |
| 17 | Deepest Folder Depth | Beginner | DFS on a nested structure |
| 18 | Pick Days Without Back-to-Back | Beginner | DP: take or skip |
| 19 | Tidy Up the Timetable | Beginner | Merge intervals |
| 20 | Replace With the Biggest to the Right | Beginner | Right-to-left scan with a running maximum |
| 21 | Fewest Steps Through the Maze | Basic | BFS on a grid |
| 22 | Biggest Cave | Basic | DFS measuring a region |
| 23 | Best Product Streak | Basic | DP with two running values |
| 24 | Cut Ribbon for Most Pieces | Basic | DP: unbounded pieces |
| 25 | Count Seatings Without Neighbours | Basic | Backtracking with a constraint |
| 26 | Quickest Finish for Paint Crews | Basic | Binary search on time |
| 27 | Lifeboat Pairs | Basic | Greedy with two ends |
| 28 | Fewest Rooms for the Talks | Basic | Intervals: sorted starts and ends |
| 29 | Colliding Rocks | Basic | Stack simulation |
| 30 | Fence Length Around Land | Basic | Matrix neighbour counting |
| 31 | Days Until All Fruit Is Ruined | Intermediate | Multi-source BFS |
| 32 | Can Every Task Finish | Intermediate | Cycle check in a directed graph |
| 33 | Open Every Room | Intermediate | DFS with keys |
| 34 | Longest Mirror Word Inside | Intermediate | Expand around a centre |
| 35 | Paint the Row Cheaply | Intermediate | DP with a state per colour |
| 36 | Best Gold Trail | Intermediate | Backtracking on a grid |
| 37 | Find Book on a Rotated Shelf | Intermediate | Binary search with a decision per half |
| 38 | Fewest Slots With Cooldown | Intermediate | Greedy by counts |
| 39 | Bus Seats Along the Route | Intermediate | Intervals with a difference array |
| 40 | Row Smallest, Column Largest | Intermediate | Matrix row and column scans |
| 41 | Spread the Tents Apart | Medium | Binary search plus greedy placement |
| 42 | Shortest Bridge Between Lands | Medium | DFS then BFS |
| 43 | Ways to Roll the Total | Medium | DP counting with several dice |
| 44 | Longest Spread-Limited Run | Medium | Monotonic deques |
| 45 | Rearrange So No Neighbours Match | Medium | Greedy placement by frequency |
| 46 | Rebuild a Tree From Two Walks | Medium | Divide and conquer on a tree |
| 47 | Square From Matchsticks | Medium | Backtracking with pruning |
| 48 | Best Pay for Non-Clashing Jobs | Medium | Sort, DP and binary search |
| 49 | Longest Climb on the Map | Medium | DFS with a memo on a grid |
| 50 | Rob the Street Tree | Medium | Tree DP with two states |

## Problems

### Problem 01: Cashier Change Count

- **Difficulty:** Beginner
- **Concepts:** choosing the biggest piece first
- **Problem description:** A till holds coins worth 25, 10, 5 and 1 (unlimited copies). Return the fewest coins that make up `amount`.
- **Input:** `amount`, a whole number.
- **Output:** The fewest coins, as a number.
- **Constraints:** `0 <= amount <= 100000`.
- **Example:**

  ```text
  Input:  changeCount(41)
  Output: 4
  Input:  changeCount(0)
  Output: 0
  ```

- **Explanation:** 41 = 25 + 10 + 5 + 1, four coins.
- **Hints:**
  - **Hint 1:** What would a cashier hand over first?
  - **Hint 2:** Use division and remainder for each coin value.
  - **Hint 3:** For each coin from biggest to smallest: add `floor(left / coin)` to the count, then `left = left % coin`.
- **Starter code:**

  ```js
  function changeCount(amount) {
    // TODO: return the fewest coins from 25, 10, 5, 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Where a Score Slots In

- **Difficulty:** Beginner
- **Concepts:** position in sorted data
- **Problem description:** High scores are kept in ascending order. A new score arrives. Return the index where it would be inserted so the list stays sorted. If equal scores exist, return the first of them. The list may be very long, so avoid looking at every score.
- **Input:** `sorted` (ascending numbers), `score`.
- **Output:** An index from `0` to `sorted.length`.
- **Constraints:** Up to 1,000,000 scores; the input is sorted.
- **Example:**

  ```text
  Input:  slotIndex([10, 20, 30, 40], 25)
  Output: 2
  Input:  slotIndex([10, 20, 30], 99)
  Output: 3
  ```

- **Explanation:** 25 belongs between 20 (index 1) and 30 (index 2), so it takes index 2.
- **Hints:**
  - **Hint 1:** What does sorted order let you throw away after one look?
  - **Hint 2:** You want the first index whose value is at least `score`.
  - **Hint 3:** `low = 0`, `high = length`. While `low < high`: `mid`; if `sorted[mid] < score` then `low = mid + 1` else `high = mid`. Return `low`.
- **Starter code:**

  ```js
  function slotIndex(sorted, score) {
    // TODO: return the first index whose value is >= score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count Rooms in a Floor Plan

- **Difficulty:** Beginner
- **Concepts:** grid regions
- **Problem description:** A floor plan is rows of text: `.` is open floor and `#` is wall. A room is a group of floor cells joined by up, down, left or right steps. Count the rooms.
- **Input:** `plan`, an array of equal-length strings.
- **Output:** The number of rooms.
- **Constraints:** `0 <= rows, columns <= 100`.
- **Example:**

  ```text
  Input:  countRooms(['..#.', '..#.', '###.'])
  Output: 2
  Input:  countRooms(['###'])
  Output: 0
  ```

- **Explanation:** The left 2 by 2 block is one room, the right column of three cells is another.
- **Hints:**
  - **Hint 1:** If you stand in one room, how would you find all of its cells?
  - **Hint 2:** Keep a `seen` grid so no cell is counted twice.
  - **Hint 3:** For each unseen floor cell: `rooms += 1`, then explore: mark seen and explore the four neighbours that are inside the plan, floor and unseen.
- **Starter code:**

  ```js
  function countRooms(plan) {
    // TODO: count groups of connected '.' cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Pizza Orders Within Budget

- **Difficulty:** Beginner
- **Concepts:** trying every selection
- **Problem description:** A menu lists topping prices. An order is any non-empty selection of different toppings. How many orders cost at most `budget`?
- **Input:** `prices` (positive whole numbers), `budget`.
- **Output:** The number of non-empty selections with total at most `budget`.
- **Constraints:** `prices.length <= 20`.
- **Example:**

  ```text
  Input:  ordersWithin([2, 3, 4], 5)
  Output: 4
  Input:  ordersWithin([5], 4)
  Output: 0
  ```

- **Explanation:** The valid orders are `{2}`, `{3}`, `{4}` and `{2, 3}`.
- **Hints:**
  - **Hint 1:** With at most 20 toppings, how many selections are there?
  - **Hint 2:** Decide topping by topping, and stop growing a selection once it is over budget.
  - **Hint 3:** `explore(start, spent)`: for each `i >= start`, if `spent + prices[i] <= budget`, count one order and `explore(i + 1, spent + prices[i])`.
- **Starter code:**

  ```js
  function ordersWithin(prices, budget) {
    // TODO: count non-empty selections with total <= budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Fewest Notes for the Rent

- **Difficulty:** Beginner
- **Concepts:** best total from smaller totals
- **Problem description:** A cash machine has notes of the given values (unlimited copies of each). Return the fewest notes that add up to exactly `rent`, or `-1` if impossible. Note that the biggest-note-first rule can be wrong here.
- **Input:** `notes` (positive whole numbers), `rent`.
- **Output:** The fewest notes, or `-1`.
- **Constraints:** `0 <= rent <= 10000`, `1 <= notes.length <= 12`.
- **Example:**

  ```text
  Input:  fewestNotes([1, 3, 4], 6)
  Output: 2
  Input:  fewestNotes([5], 3)
  Output: -1
  ```

- **Explanation:** 3 + 3 uses two notes. Taking 4 first would need 4 + 1 + 1.
- **Hints:**
  - **Hint 1:** If the last note is `n`, what is left to pay?
  - **Hint 2:** Build answers for 0, 1, 2, ... up to `rent`.
  - **Hint 3:** `best[0] = 0`; for each total, `best[total] = min(best[total - note] + 1)` over notes that fit; `Infinity` means unreachable.
- **Starter code:**

  ```js
  function fewestNotes(notes, rent) {
    // TODO: return the fewest notes for rent, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: One Person, All Sessions

- **Difficulty:** Beginner
- **Concepts:** ranges in time
- **Problem description:** A conference lists sessions as `[start, end]` pairs in any order. A session may begin at the moment another ends. Can one person attend every session?
- **Input:** `sessions`, an array of `[start, end]` with `start < end`.
- **Output:** `true` or `false`.
- **Constraints:** Up to 100,000 sessions.
- **Example:**

  ```text
  Input:  canAttendAll([[0, 30], [35, 40]])
  Output: true
  Input:  canAttendAll([[1, 5], [4, 8]])
  Output: false
  ```

- **Explanation:** The second pair overlaps between times 4 and 5.
- **Hints:**
  - **Hint 1:** Which pairs of sessions do you need to compare if the list is in the right order?
  - **Hint 2:** Order the sessions by start time.
  - **Hint 3:** Sort a copy by start. For each session after the first, if its start is before the previous end, return `false`. Otherwise return `true`.
- **Starter code:**

  ```js
  function canAttendAll(sessions) {
    // TODO: return true when no two sessions overlap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Distance to the Next Taller Student

- **Difficulty:** Beginner
- **Concepts:** first larger item on the right
- **Problem description:** Students stand in a row. For each student, report how many places to the right the first strictly taller student stands, or `0` if nobody taller stands to the right.
- **Input:** `heights`, an array of numbers.
- **Output:** An array of the same length.
- **Constraints:** Up to 100,000 students.
- **Example:**

  ```text
  Input:  stepsToTaller([3, 1, 2, 5, 4])
  Output: [3, 1, 1, 0, 0]
  Input:  stepsToTaller([2, 2, 2])
  Output: [0, 0, 0]
  ```

- **Explanation:** The 3 sees a 5 three places later. Equal heights are not taller.
- **Hints:**
  - **Hint 1:** Checking every student to the right costs O(n²). What work repeats?
  - **Hint 2:** Keep a stack of students still waiting for someone taller.
  - **Hint 3:** For each index `i`: while the student on top of the stack is shorter than `heights[i]`, pop it and set its answer to `i - popped`. Then push `i`.
- **Starter code:**

  ```js
  function stepsToTaller(heights) {
    // TODO: return how far to the next strictly taller student for each position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Who Won the Board

- **Difficulty:** Beginner
- **Concepts:** lines in a 3 by 3 grid
- **Problem description:** A noughts-and-crosses board is three strings of `X`, `O` or `.` (empty). A player wins with three equal marks in a row, a column or a diagonal. Return the winner. At most one player has a winning line.
- **Input:** `board`, an array of three 3-character strings.
- **Output:** `'X'`, `'O'` or `'none'`.
- **Constraints:** The board is always 3 by 3.
- **Example:**

  ```text
  Input:  boardWinner(['XOX', 'OXO', 'OOX'])
  Output: 'X'
  Input:  boardWinner(['XXO', 'OOX', 'XOX'])
  Output: 'none'
  ```

- **Explanation:** In the first board the main diagonal is all `X`.
- **Hints:**
  - **Hint 1:** How many different winning lines exist?
  - **Hint 2:** Describe each line as three (row, column) cells.
  - **Hint 3:** Build the 8 lines: for each `i` the row `i` and the column `i`, plus the two diagonals. Return the mark of the first line whose three cells are equal and not `.`.
- **Starter code:**

  ```js
  function boardWinner(board) {
    // TODO: return 'X', 'O' or 'none'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Summit of the Hill

- **Difficulty:** Beginner
- **Concepts:** halving a shape
- **Problem description:** Trail heights rise strictly to one summit, then fall strictly. Return the index of the summit. The trail may have a million points, so do better than looking at all of them.
- **Input:** `heights`, at least 3 numbers that rise then fall.
- **Output:** The index of the highest point.
- **Constraints:** No equal neighbours; exactly one summit.
- **Example:**

  ```text
  Input:  summitIndex([1, 3, 5, 4, 2])
  Output: 2
  Input:  summitIndex([0, 10, 5, 2])
  Output: 1
  ```

- **Explanation:** 5 is the highest and sits at index 2.
- **Hints:**
  - **Hint 1:** At a middle point, is the trail still rising or already falling?
  - **Hint 2:** Compare `heights[mid]` with `heights[mid + 1]`.
  - **Hint 3:** `low = 0`, `high = last`. While `low < high`: if `heights[mid] < heights[mid + 1]` the summit is to the right, so `low = mid + 1`; otherwise `high = mid`. Return `low`.
- **Starter code:**

  ```js
  function summitIndex(heights) {
    // TODO: return the index of the summit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Pump Rate to Fill Tanks

- **Difficulty:** Beginner
- **Concepts:** smallest value that still works
- **Problem description:** A pump fills one tank at a time at `rate` litres per hour. In each hour it works on one tank only (leftover capacity of that hour is wasted). All tanks must be full within `hours` hours. Return the smallest whole rate that works.
- **Input:** `tanks` (litres each), `hours` (at least `tanks.length`).
- **Output:** The smallest working rate.
- **Constraints:** Up to 100,000 tanks, each up to `10^9` litres.
- **Example:**

  ```text
  Input:  slowestPumpRate([3, 6, 7, 11], 8)
  Output: 4
  Input:  slowestPumpRate([30, 11, 23, 4, 20], 5)
  Output: 30
  ```

- **Explanation:** At rate 4 the tanks need 1 + 2 + 2 + 3 = 8 hours. At rate 3 they need 10.
- **Hints:**
  - **Hint 1:** If a rate works, does a faster one work too?
  - **Hint 2:** Write a helper that counts the hours for a given rate.
  - **Hint 3:** `low = 1`, `high = largest tank`. While `low < high`: `mid`; if hours at `mid` is at most `hours`, `high = mid`; else `low = mid + 1`.
- **Starter code:**

  ```js
  function slowestPumpRate(tanks, hours) {
    // TODO: return the smallest rate that fills every tank in time
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Hops Between Stations

- **Difficulty:** Beginner
- **Concepts:** fewest links between two places
- **Problem description:** A metro has two-way links between named stations. Every link counts as one hop. Return the fewest hops from `from` to `to`, or `-1` if you cannot get there.
- **Input:** `links` (array of `[stationA, stationB]` strings), `from`, `to`.
- **Output:** The fewest hops, or `-1`.
- **Constraints:** Up to 10,000 links. If `from` equals `to`, the answer is `0`.
- **Example:**

  ```text
  Input:  fewestHops([['A', 'B'], ['B', 'C'], ['A', 'D'], ['D', 'C'], ['C', 'E']], 'A', 'E')
  Output: 3
  Input:  fewestHops([['A', 'B']], 'A', 'Z')
  Output: -1
  ```

- **Explanation:** `A -> B -> C -> E` (or via `D`) takes three hops.
- **Hints:**
  - **Hint 1:** Which stations can you reach in one hop, then in two?
  - **Hint 2:** First turn the links into a list of neighbours per station.
  - **Hint 3:** Queue the start with distance 0. Take the front station, and for each neighbour not yet recorded, record `distance + 1` and queue it. Return the distance when `to` is reached.
- **Starter code:**

  ```js
  function fewestHops(links, from, to) {
    // TODO: return the fewest hops, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Climb Around Broken Steps

- **Difficulty:** Beginner
- **Concepts:** counting routes
- **Problem description:** A staircase has `n` steps. You climb 1 or 2 steps at a time, starting on the ground (step 0). Some steps are broken and you cannot land on them. Count the ways to reach step `n`.
- **Input:** `n`, `broken` (array of step numbers).
- **Output:** The number of ways.
- **Constraints:** `1 <= n <= 40`.
- **Example:**

  ```text
  Input:  climbWays(5, [])
  Output: 8
  Input:  climbWays(4, [2])
  Output: 1
  ```

- **Explanation:** With step 2 broken the only route is `0, 1, 3, 4`.
- **Hints:**
  - **Hint 1:** From which steps can you arrive at step `k`?
  - **Hint 2:** The answers for smaller steps repeat, so store them.
  - **Hint 3:** `ways[0] = 1`. For each step: `0` if broken, otherwise `ways[step - 1] + ways[step - 2]` (ignore the second term below step 2).
- **Starter code:**

  ```js
  function climbWays(n, broken) {
    // TODO: count the ways to reach step n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Most Gifts Under Budget

- **Difficulty:** Beginner
- **Concepts:** choosing items to maximise a count
- **Problem description:** You have a budget and a list of gift prices. Each gift can be bought once. Return the largest number of gifts you can afford.
- **Input:** `prices` (positive numbers), `budget`.
- **Output:** The largest number of gifts.
- **Constraints:** Up to 100,000 gifts.
- **Example:**

  ```text
  Input:  mostGifts([1, 12, 5, 111, 200, 1000, 10], 50)
  Output: 4
  Input:  mostGifts([60], 50)
  Output: 0
  ```

- **Explanation:** The four cheapest cost 1 + 5 + 10 + 12 = 28, and adding 111 would pass 50.
- **Hints:**
  - **Hint 1:** To fit as many as possible, which gifts do you want?
  - **Hint 2:** Look at the cheapest first.
  - **Hint 3:** Sort a copy ascending. Add prices one by one while the running total stays within the budget, and count them.
- **Starter code:**

  ```js
  function mostGifts(prices, budget) {
    // TODO: return the largest number of gifts that fit in the budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Last Digits of a Big Power

- **Difficulty:** Beginner
- **Concepts:** shrinking a huge exponent
- **Problem description:** Return `base` raised to `exponent`, remainder `modulus`. The exponent can be up to a billion, so multiplying `exponent` times is too slow.
- **Input:** `base`, `exponent`, `modulus`, whole numbers with `base >= 0`, `exponent >= 0`, `modulus >= 1`.
- **Output:** `(base ** exponent) % modulus`.
- **Constraints:** `modulus <= 1,000,000` (so a product of two remainders stays exact), `exponent <= 10^9`.
- **Example:**

  ```text
  Input:  powerMod(2, 10, 1000)
  Output: 24
  Input:  powerMod(3, 0, 7)
  Output: 1
  ```

- **Explanation:** `2^10 = 1024`, and `1024 % 1000 = 24`.
- **Hints:**
  - **Hint 1:** What is `base^10` in terms of `base^5`?
  - **Hint 2:** Solve for half the exponent, then combine.
  - **Hint 3:** `half = powerMod(base, floor(exponent / 2))`; result is `half * half`; if the exponent is odd multiply once more by `base`; take `% modulus` after every product. Exponent 0 returns `1 % modulus`.
- **Starter code:**

  ```js
  function powerMod(base, exponent, modulus) {
    // TODO: return (base ** exponent) % modulus without multiplying exponent times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Lock Codes With Rising Digits

- **Difficulty:** Beginner
- **Concepts:** generating every valid code
- **Problem description:** A lock uses digits from `1` to `maxDigit`. A valid code has exactly `length` digits, strictly increasing from left to right. List all valid codes in ascending order.
- **Input:** `maxDigit` (1 to 9), `length` (at least 1).
- **Output:** An array of code strings in ascending order.
- **Constraints:** Return `[]` when no code exists.
- **Example:**

  ```text
  Input:  risingCodes(4, 2)
  Output: ['12', '13', '14', '23', '24', '34']
  Input:  risingCodes(3, 4)
  Output: []
  ```

- **Explanation:** Each code picks 2 different digits and writes them in increasing order.
- **Hints:**
  - **Hint 1:** After choosing a digit, which digits may come next?
  - **Hint 2:** Build the code one digit at a time.
  - **Hint 3:** `build(nextDigit, code)`: if the code has `length` digits, save it. Otherwise for each digit from `nextDigit` to `maxDigit`, call `build(digit + 1, code + digit)`.
- **Starter code:**

  ```js
  function risingCodes(maxDigit, length) {
    // TODO: return every strictly increasing code
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Rotated Shelf Start

- **Difficulty:** Beginner
- **Concepts:** sorted list that was rotated
- **Problem description:** Books were sorted by number on a shelf, then the shelf was rotated so the sequence starts somewhere in the middle (for example `4 5 6 1 2 3`). All numbers are different. Return the index of the smallest book, without scanning all of them.
- **Input:** `shelf`, a non-empty array of different numbers.
- **Output:** The index of the smallest value.
- **Constraints:** Up to 1,000,000 books. A shelf that was not rotated is allowed.
- **Example:**

  ```text
  Input:  shelfStart([4, 5, 6, 1, 2, 3])
  Output: 3
  Input:  shelfStart([1, 2, 3])
  Output: 0
  ```

- **Explanation:** The smallest value is 1, at index 3.
- **Hints:**
  - **Hint 1:** Compare the middle with the last book. What does each outcome tell you?
  - **Hint 2:** If the middle is bigger than the last, the drop happens to the right of the middle.
  - **Hint 3:** `low = 0`, `high = last`. While `low < high`: if `shelf[mid] > shelf[high]` then `low = mid + 1`, else `high = mid`. Return `low`.
- **Starter code:**

  ```js
  function shelfStart(shelf) {
    // TODO: return the index of the smallest value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Deepest Folder Depth

- **Difficulty:** Beginner
- **Concepts:** nested structures
- **Problem description:** A folder is an object `{ name, children }`, where `children` is an array of folders. A folder with no children has depth 1. Return the depth of the deepest folder, counting the top folder.
- **Input:** `folder`, the top folder object.
- **Output:** The deepest depth.
- **Constraints:** Fewer than 1,000 levels.
- **Example:**

  ```text
  Input:  folderDepth({ name: 'a', children: [{ name: 'b', children: [{ name: 'c', children: [] }] }, { name: 'd', children: [] }] })
  Output: 3
  Input:  folderDepth({ name: 'x', children: [] })
  Output: 1
  ```

- **Explanation:** The chain `a`, `b`, `c` has three levels.
- **Hints:**
  - **Hint 1:** If you knew the depth of each child, what would the depth of this folder be?
  - **Hint 2:** A folder is one level plus its deepest child.
  - **Hint 3:** `depth(folder) = 1 + max(depth(child) over all children)`, with `0` as the max when there are no children.
- **Starter code:**

  ```js
  function folderDepth(folder) {
    // TODO: return the deepest depth
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Pick Days Without Back-to-Back

- **Difficulty:** Beginner
- **Concepts:** take or skip decisions
- **Problem description:** Each day of a training camp is worth some points. You may attend any days, but never two days in a row. Return the most points you can collect.
- **Input:** `points`, an array of non-negative numbers (one per day).
- **Output:** The maximum total.
- **Constraints:** Up to 100,000 days.
- **Example:**

  ```text
  Input:  bestTraining([2, 7, 9, 3, 1])
  Output: 12
  Input:  bestTraining([])
  Output: 0
  ```

- **Explanation:** Days worth 2, 9 and 1 give 12. Taking 7 and 3 gives only 10.
- **Hints:**
  - **Hint 1:** For today, you either attend or you do not. What does each choice depend on?
  - **Hint 2:** Remember the best total if yesterday was skipped, and if yesterday was taken.
  - **Hint 3:** For each day: `newTake = skipLast + points`; `newSkip = max(skipLast, takeLast)`. Return `max(skipLast, takeLast)` at the end.
- **Starter code:**

  ```js
  function bestTraining(points) {
    // TODO: return the best total with no two attended days adjacent
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Tidy Up the Timetable

- **Difficulty:** Beginner
- **Concepts:** combining ranges
- **Problem description:** A timetable lists blocks `[start, end]` in any order. Blocks that overlap or touch (one ends exactly when the next starts) should be shown as one block. Return the tidy timetable, sorted by start. Do not change the input.
- **Input:** `blocks`, an array of `[start, end]` with `start <= end`.
- **Output:** An array of merged blocks.
- **Constraints:** Up to 100,000 blocks.
- **Example:**

  ```text
  Input:  tidyTimetable([[1, 3], [2, 6], [8, 10], [15, 18]])
  Output: [[1, 6], [8, 10], [15, 18]]
  Input:  tidyTimetable([[1, 4], [4, 5]])
  Output: [[1, 5]]
  ```

- **Explanation:** `[1, 3]` and `[2, 6]` overlap, and `[1, 4]` touches `[4, 5]`.
- **Hints:**
  - **Hint 1:** In what order would neighbours be the only blocks that can overlap?
  - **Hint 2:** Sort a copy by start, then keep the block you are building.
  - **Hint 3:** If the next start is at most the current end, extend the end to the larger of the two ends. Otherwise save the current block and start a new one.
- **Starter code:**

  ```js
  function tidyTimetable(blocks) {
    // TODO: return the merged blocks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Replace With the Biggest to the Right

- **Difficulty:** Beginner
- **Concepts:** one pass from the end
- **Problem description:** Return a new array in which every value is replaced by the greatest value to its right. The last position becomes `-1`.
- **Input:** `values`, an array of positive numbers.
- **Output:** A new array of the same length.
- **Constraints:** Up to 100,000 values.
- **Example:**

  ```text
  Input:  biggestToRight([17, 18, 5, 4, 6, 1])
  Output: [18, 6, 6, 6, 1, -1]
  Input:  biggestToRight([5])
  Output: [-1]
  ```

- **Explanation:** To the right of `17` the biggest is 18. To the right of `5` the biggest is 6.
- **Hints:**
  - **Hint 1:** Rescanning to the right for every position costs O(n²). What do you already know from the position after?
  - **Hint 2:** Walk from the right end and remember the biggest value seen so far.
  - **Hint 3:** `biggest = -1`; for `i` from the end to 0: `result[i] = biggest`, then `biggest = max(biggest, values[i])`.
- **Starter code:**

  ```js
  function biggestToRight(values) {
    // TODO: return the new array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Fewest Steps Through the Maze

- **Difficulty:** Basic
- **Concepts:** shortest route on a map
- **Problem description:** A maze is rows of text. `S` is the start, `E` is the exit, `.` is open and `#` is a wall. You move one step up, down, left or right. Return the fewest steps from `S` to `E`, or `-1` if the exit cannot be reached.
- **Input:** `maze`, an array of equal-length strings with exactly one `S` and one `E`.
- **Output:** The fewest steps, or `-1`.
- **Constraints:** Up to 200 rows and 200 columns.
- **Example:**

  ```text
  Input:  mazeSteps(['S.#', '..#', '#.E'])
  Output: 4
  Input:  mazeSteps(['S#E'])
  Output: -1
  ```

- **Explanation:** One shortest route is down, right, down, right.
- **Hints:**
  - **Hint 1:** Where could you be after exactly 1 step? After 2?
  - **Hint 2:** Record the step count for each cell the first time you reach it.
  - **Hint 3:** Queue `S` with 0 steps. Take the front cell; for each open, unrecorded neighbour inside the grid, record `steps + 1` and queue it. Return the count when `E` is taken.
- **Starter code:**

  ```js
  function mazeSteps(maze) {
    // TODO: return the fewest steps from S to E, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Biggest Cave

- **Difficulty:** Basic
- **Concepts:** measuring connected regions
- **Problem description:** A cave map is rows of text: `.` is open space and `#` is rock. A cave is a group of open cells joined up, down, left or right. Return the number of cells in the biggest cave, or `0` if there is none. Avoid recursion, because a cave can have 40,000 cells.
- **Input:** `grid`, an array of equal-length strings.
- **Output:** The size of the largest cave.
- **Constraints:** Up to 200 by 200 cells.
- **Example:**

  ```text
  Input:  biggestCave(['..#.', '.##.', '..#.'])
  Output: 5
  Input:  biggestCave(['##'])
  Output: 0
  ```

- **Explanation:** The left cave has 5 cells and the right column has 3.
- **Hints:**
  - **Hint 1:** Once you find an open cell, how do you collect its whole cave?
  - **Hint 2:** Use your own stack instead of recursion, and a `seen` grid.
  - **Hint 3:** For each unseen open cell: mark it seen and push it. While the stack is not empty: pop a cell, count it, and push every open unseen neighbour after marking it seen. Keep the largest count.
- **Starter code:**

  ```js
  function biggestCave(grid) {
    // TODO: return the size of the largest cave
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Best Product Streak

- **Difficulty:** Basic
- **Concepts:** best run when signs can flip
- **Problem description:** Return the largest product of any non-empty run of neighbouring numbers. Negative numbers can turn the smallest product into the largest.
- **Input:** `numbers`, a non-empty array of whole numbers.
- **Output:** The largest product of a contiguous run.
- **Constraints:** Up to 10,000 numbers; the products fit in a normal number.
- **Example:**

  ```text
  Input:  bestProduct([2, 3, -2, 4])
  Output: 6
  Input:  bestProduct([-2, 3, -4])
  Output: 24
  ```

- **Explanation:** In the second example the whole run is `(-2) * 3 * (-4) = 24`.
- **Hints:**
  - **Hint 1:** If you know the best product of a run ending at the previous number, can you extend it?
  - **Hint 2:** A very negative product times a negative number becomes very positive, so track the smallest as well.
  - **Hint 3:** For each number `n`: candidates are `n`, `bigEnding * n`, `smallEnding * n`. The new `bigEnding` is their max, the new `smallEnding` their min. Keep the best `bigEnding` seen.
- **Starter code:**

  ```js
  function bestProduct(numbers) {
    // TODO: return the largest product of a contiguous run
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Cut Ribbon for Most Pieces

- **Difficulty:** Basic
- **Concepts:** best count from exact totals
- **Problem description:** A ribbon of `length` is cut into pieces whose sizes are taken from `sizes`, any size any number of times. The whole ribbon must be used with nothing left over. Return the largest possible number of pieces, or `-1` if the ribbon cannot be cut exactly.
- **Input:** `length` (whole number), `sizes` (positive whole numbers).
- **Output:** The largest number of pieces, or `-1`.
- **Constraints:** `0 <= length <= 10000`; up to 10 sizes.
- **Example:**

  ```text
  Input:  mostPieces(7, [2, 3])
  Output: 3
  Input:  mostPieces(5, [2])
  Output: -1
  ```

- **Explanation:** `7 = 2 + 2 + 3` gives three pieces, and `3 + 2 + 2` is the same cut.
- **Hints:**
  - **Hint 1:** If the last piece has size `s`, what remains?
  - **Hint 2:** Solve all smaller lengths first and store them.
  - **Hint 3:** `pieces[0] = 0`, other entries start at "impossible". For each length, try each size that fits: `pieces[length - size] + 1`, but only when that smaller length is possible.
- **Starter code:**

  ```js
  function mostPieces(length, sizes) {
    // TODO: return the largest number of pieces, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Count Seatings Without Neighbours

- **Difficulty:** Basic
- **Concepts:** orderings with a rule
- **Problem description:** Guests numbered `1` to `n` sit in a row. Two guests whose numbers differ by exactly 1 dislike each other and cannot sit side by side. Count the different seatings.
- **Input:** `n`, the number of guests.
- **Output:** The number of valid orders.
- **Constraints:** `1 <= n <= 9`.
- **Example:**

  ```text
  Input:  countSeatings(4)
  Output: 2
  Input:  countSeatings(3)
  Output: 0
  ```

- **Explanation:** For 4 guests the valid rows are `2 4 1 3` and `3 1 4 2`.
- **Hints:**
  - **Hint 1:** Build the row one seat at a time.
  - **Hint 2:** Keep track of who is already seated and who sits in the previous seat.
  - **Hint 3:** `place(previous, placed)`: if `placed === n`, count one. Otherwise for each unused guest whose number differs from `previous` by something other than 1: mark used, recurse, unmark.
- **Starter code:**

  ```js
  function countSeatings(n) {
    // TODO: return the number of valid orders
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Quickest Finish for Paint Crews

- **Difficulty:** Basic
- **Concepts:** earliest time that is enough
- **Problem description:** Each paint crew takes a fixed number of minutes to paint one wall (`crews[i]`) and then immediately starts another. The crews work at the same time. Return the fewest whole minutes needed to paint `walls` walls in total. A crew only counts walls it finishes completely.
- **Input:** `crews` (positive whole numbers), `walls` (at least 1).
- **Output:** The fewest minutes.
- **Constraints:** Up to 100,000 crews; `walls` up to `10^9`; the answer fits in a normal number.
- **Example:**

  ```text
  Input:  quickestFinish([2, 3], 6)
  Output: 8
  Input:  quickestFinish([5], 1)
  Output: 5
  ```

- **Explanation:** In 8 minutes the first crew finishes 4 walls and the second finishes 2.
- **Hints:**
  - **Hint 1:** If you are told a number of minutes, can you count the walls done?
  - **Hint 2:** More minutes never gives fewer walls.
  - **Hint 3:** `low = 1`, `high = fastest crew * walls`. While `low < high`: `mid`; if the walls done in `mid` minutes (the sum of `floor(mid / crew)`) is at least `walls`, `high = mid`, else `low = mid + 1`.
- **Starter code:**

  ```js
  function quickestFinish(crews, walls) {
    // TODO: return the fewest minutes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Lifeboat Pairs

- **Difficulty:** Basic
- **Concepts:** pairing with a limit
- **Problem description:** People wait for lifeboats. Each boat carries at most two people, and their combined weight must not exceed `limit`. Return the fewest boats that carry everyone.
- **Input:** `weights` (one per person), `limit`.
- **Output:** The fewest boats.
- **Constraints:** Every single weight is at most `limit`; up to 100,000 people.
- **Example:**

  ```text
  Input:  fewestBoats([3, 2, 2, 1], 3)
  Output: 3
  Input:  fewestBoats([1, 2], 3)
  Output: 1
  ```

- **Explanation:** In the first example the best is `{1, 2}`, `{2}`, `{3}`.
- **Hints:**
  - **Hint 1:** Who is hardest to place?
  - **Hint 2:** The heaviest person wants the lightest partner.
  - **Hint 3:** Sort ascending. With `light` at the start and `heavy` at the end: if they fit together, move `light` forward. Always move `heavy` backward and count a boat. Stop when `light > heavy`.
- **Starter code:**

  ```js
  function fewestBoats(weights, limit) {
    // TODO: return the fewest boats
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Fewest Rooms for the Talks

- **Difficulty:** Basic
- **Concepts:** how many overlap at once
- **Problem description:** Talks are `[start, end]` pairs. A talk ending at time `t` and another starting at `t` can use the same room. Return the fewest rooms that hold all talks.
- **Input:** `talks`, an array of `[start, end]` with `start < end`.
- **Output:** The fewest rooms.
- **Constraints:** Up to 100,000 talks.
- **Example:**

  ```text
  Input:  roomsNeeded([[0, 30], [5, 10], [15, 20]])
  Output: 2
  Input:  roomsNeeded([[7, 10], [2, 4]])
  Output: 1
  ```

- **Explanation:** The first talk is still running when the other two start, but those two never overlap each other.
- **Hints:**
  - **Hint 1:** The answer is the largest number of talks running at the same moment.
  - **Hint 2:** Sort the starts and the ends separately.
  - **Hint 3:** For each start in order: if it is at least the earliest unused end, a room is freed (advance the end pointer). Otherwise a new room is needed (`rooms += 1`).
- **Starter code:**

  ```js
  function roomsNeeded(talks) {
    // TODO: return the fewest rooms
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Colliding Rocks

- **Difficulty:** Basic
- **Concepts:** things cancelling each other
- **Problem description:** Rocks move along a line, all at the same speed. The sign of a number gives its direction (positive moves right, negative moves left) and its size is the absolute value. When a right-moving rock meets a left-moving rock, the smaller one is destroyed, and both are destroyed if equal. Rocks moving the same way never meet. Return the rocks left after all collisions, in order.
- **Input:** `rocks`, an array of non-zero whole numbers.
- **Output:** The surviving rocks.
- **Constraints:** Up to 100,000 rocks.
- **Example:**

  ```text
  Input:  survivingRocks([5, 10, -5])
  Output: [5, 10]
  Input:  survivingRocks([8, -8])
  Output: []
  ```

- **Explanation:** The `-5` is smaller than the `10` it meets, so it is destroyed.
- **Hints:**
  - **Hint 1:** Which rock can a new left-moving rock hit first?
  - **Hint 2:** Keep the survivors in a stack. Only a right-moving rock on top can collide.
  - **Hint 3:** For a negative rock: while the top is positive and smaller, pop it. If the top is equal, pop it and discard the new rock. If the top is bigger, discard the new rock. Otherwise push the rock.
- **Starter code:**

  ```js
  function survivingRocks(rocks) {
    // TODO: return the surviving rocks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Fence Length Around Land

- **Difficulty:** Basic
- **Concepts:** counting edges on a grid
- **Problem description:** A map has land `L` and water `.`. A fence is needed along every side of a land cell that touches water or the edge of the map. Return the total fence length (each cell side counts 1).
- **Input:** `grid`, an array of equal-length strings.
- **Output:** The total fence length.
- **Constraints:** Up to 100 by 100 cells.
- **Example:**

  ```text
  Input:  fenceLength(['.L..', 'LLL.', '.L..'])
  Output: 12
  Input:  fenceLength(['L'])
  Output: 4
  ```

- **Explanation:** Five land cells have 20 sides, and four shared sides (counted twice) are not fenced: `20 - 8 = 12`.
- **Hints:**
  - **Hint 1:** Look at one land cell. Which of its sides need a fence?
  - **Hint 2:** A side needs a fence when the neighbour on that side is water or outside.
  - **Hint 3:** For each land cell and each of the four directions, add 1 when the neighbour is outside the grid or is not land.
- **Starter code:**

  ```js
  function fenceLength(grid) {
    // TODO: return the total fence length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Days Until All Fruit Is Ruined

- **Difficulty:** Intermediate
- **Concepts:** spreading from several starting points
- **Problem description:** A crate grid holds fresh fruit `F`, rotten fruit `R` and empty slots `.`. Each day, every fresh fruit that touches a rotten one (up, down, left, right) becomes rotten. Return the number of days until no fresh fruit is left, or `-1` if some fresh fruit can never rot. If there is no fresh fruit at the start, return `0`.
- **Input:** `grid`, an array of equal-length strings.
- **Output:** The number of days, or `-1`.
- **Constraints:** Up to 100 by 100 cells.
- **Example:**

  ```text
  Input:  daysUntilAllRuined(['RFF', 'FF.', '.FF'])
  Output: 4
  Input:  daysUntilAllRuined(['RF.', '..F'])
  Output: -1
  ```

- **Explanation:** In the first crate the last fruit, bottom right, rots on day 4. In the second, the bottom-right fruit has no fruit beside it.
- **Hints:**
  - **Hint 1:** Which fruit rots on day 1? On day 2?
  - **Hint 2:** All rotten fruit spread at the same time, so start with all of them.
  - **Hint 3:** Put every `R` in a list. Repeat: build the next list from fresh neighbours of the current list (marking them rotten and decreasing the fresh count), and add one day. Stop when the list is empty or no fresh remain.
- **Starter code:**

  ```js
  function daysUntilAllRuined(grid) {
    // TODO: return the number of days, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Can Every Task Finish

- **Difficulty:** Intermediate
- **Concepts:** dependencies that may loop
- **Problem description:** A project has `taskCount` tasks numbered from `0`. Each pair `[task, prerequisite]` says `prerequisite` must be finished before `task` can start. Can all tasks be finished?
- **Input:** `taskCount`, `needs` (array of `[task, prerequisite]`).
- **Output:** `true` if some order finishes everything, otherwise `false`.
- **Constraints:** Up to 10,000 tasks and 100,000 pairs.
- **Example:**

  ```text
  Input:  canFinishAll(2, [[1, 0]])
  Output: true
  Input:  canFinishAll(2, [[1, 0], [0, 1]])
  Output: false
  ```

- **Explanation:** In the second example each task waits for the other.
- **Hints:**
  - **Hint 1:** Which tasks can start immediately?
  - **Hint 2:** Finishing a task may unlock others. Count how many prerequisites each task still waits for.
  - **Hint 3:** Queue every task with 0 waiting. Take one, count it finished, reduce the waiting count of each task that needs it, and queue those that reach 0. All finish when the finished count equals `taskCount`.
- **Starter code:**

  ```js
  function canFinishAll(taskCount, needs) {
    // TODO: return true when every task can be finished
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Open Every Room

- **Difficulty:** Intermediate
- **Concepts:** reachability with unlocking
- **Problem description:** A building has rooms `0` to `n - 1`. Room `0` is open and every other room is locked. Inside room `i` you find keys, `keys[i]`, each opening one room. You may walk freely between opened rooms. Can you open every room?
- **Input:** `keys`, an array where `keys[i]` is an array of room numbers.
- **Output:** `true` or `false`.
- **Constraints:** Up to 1,000 rooms.
- **Example:**

  ```text
  Input:  canOpenAll([[1], [2], [3], []])
  Output: true
  Input:  canOpenAll([[1, 3], [3, 0, 1], [2], [0]])
  Output: false
  ```

- **Explanation:** In the second building no key to room 2 can be found, except inside room 2 itself.
- **Hints:**
  - **Hint 1:** Start with room 0 and see which rooms its keys open.
  - **Hint 2:** Remember which rooms you already opened so you do not repeat work.
  - **Hint 3:** Mark room 0 opened and put it on a stack. Pop a room, and for each key whose room is not yet marked, mark it and push it. At the end, check that you opened `n` rooms.
- **Starter code:**

  ```js
  function canOpenAll(keys) {
    // TODO: return true if every room can be opened
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Longest Mirror Word Inside

- **Difficulty:** Intermediate
- **Concepts:** longest symmetric piece of a string
- **Problem description:** Return the longest substring of `text` that reads the same forwards and backwards. If several have the same length, return the one that starts first. For empty text return an empty string.
- **Input:** `text`, a string.
- **Output:** The longest mirror substring.
- **Constraints:** Up to 1,000 characters, so O(n²) is fine.
- **Example:**

  ```text
  Input:  longestMirror('babad')
  Output: 'bab'
  Input:  longestMirror('cbbd')
  Output: 'bb'
  ```

- **Explanation:** `bab` and `aba` both have length 3, and `bab` starts first.
- **Hints:**
  - **Hint 1:** Every mirror has a middle. How many kinds of middle are there?
  - **Hint 2:** Try each position as a centre, and each gap between two letters as a centre.
  - **Hint 3:** Write `expand(left, right)`: while the characters at both ends match and are inside the string, move `left` down and `right` up. Compare the length with the best and keep the start.
- **Starter code:**

  ```js
  function longestMirror(text) {
    // TODO: return the longest palindromic substring (earliest on ties)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Paint the Row Cheaply

- **Difficulty:** Intermediate
- **Concepts:** choices that depend on the previous choice
- **Problem description:** A row of houses is painted red, green or blue. `costs[i]` is `[red, green, blue]` for house `i`. Neighbouring houses must have different colours. Return the lowest total cost.
- **Input:** `costs`, an array of `[red, green, blue]` triples (non-negative).
- **Output:** The lowest total cost (`0` for no houses).
- **Constraints:** Up to 100,000 houses.
- **Example:**

  ```text
  Input:  cheapestPaint([[17, 2, 17], [16, 16, 5], [14, 3, 19]])
  Output: 10
  Input:  cheapestPaint([[1, 2, 3]])
  Output: 1
  ```

- **Explanation:** Green (2), blue (5), green (3) cost 10.
- **Hints:**
  - **Hint 1:** The cheapest cost to paint house `i` red depends on how house `i - 1` was painted.
  - **Hint 2:** Keep three numbers: the best total so far ending in each colour.
  - **Hint 3:** For each house: `red = cost.red + min(previous green, previous blue)`, and likewise for green and blue. The answer is the smallest of the three at the end.
- **Starter code:**

  ```js
  function cheapestPaint(costs) {
    // TODO: return the lowest total cost
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Best Gold Trail

- **Difficulty:** Intermediate
- **Concepts:** trying every trail
- **Problem description:** A mine is a grid of numbers: the gold in each cell, with `0` meaning empty (you cannot enter it). You may start and stop at any cell with gold. You move up, down, left or right, never visit a cell twice in one trail, and collect all gold on the way. Return the most gold one trail can collect.
- **Input:** `grid`, an array of arrays of non-negative whole numbers.
- **Output:** The largest total.
- **Constraints:** Up to 15 by 15 cells with at most 25 cells holding gold.
- **Example:**

  ```text
  Input:  bestGold([[0, 6, 0], [5, 8, 7], [0, 9, 0]])
  Output: 24
  Input:  bestGold([[0]])
  Output: 0
  ```

- **Explanation:** The trail 9, 8, 7 collects 24.
- **Hints:**
  - **Hint 1:** Why can you not simply move to the biggest neighbour each time?
  - **Hint 2:** Try every start, and from each cell try every direction, remembering where you have been.
  - **Hint 3:** `walk(r, c)`: if outside or empty return 0. Save the gold, set the cell to 0, take the best of `walk` over the four neighbours, restore the cell, return gold plus that best.
- **Starter code:**

  ```js
  function bestGold(grid) {
    // TODO: return the largest total collected on one trail
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Find Book on a Rotated Shelf

- **Difficulty:** Intermediate
- **Concepts:** searching rotated sorted data
- **Problem description:** Books with different numbers were sorted ascending and then the shelf was rotated (for example `4 5 6 7 0 1 2`). Return the index of the book numbered `target`, or `-1` if it is not there. Use no more than O(log n) steps.
- **Input:** `shelf` (different numbers, possibly empty), `target`.
- **Output:** The index, or `-1`.
- **Constraints:** Up to 1,000,000 books.
- **Example:**

  ```text
  Input:  findOnShelf([4, 5, 6, 7, 0, 1, 2], 0)
  Output: 4
  Input:  findOnShelf([4, 5, 6, 7, 0, 1, 2], 3)
  Output: -1
  ```

- **Explanation:** The value 0 sits at index 4, and 3 is missing.
- **Hints:**
  - **Hint 1:** After cutting at the middle, one of the two halves is always in normal sorted order.
  - **Hint 2:** Decide which half is sorted, then ask whether the target lies inside it.
  - **Hint 3:** If `shelf[low] <= shelf[mid]` the left half is sorted: when `shelf[low] <= target < shelf[mid]` go left, else right. Otherwise the right half is sorted: when `shelf[mid] < target <= shelf[high]` go right, else left.
- **Starter code:**

  ```js
  function findOnShelf(shelf, target) {
    // TODO: return the index of target, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Fewest Slots With Cooldown

- **Difficulty:** Intermediate
- **Concepts:** scheduling by counts
- **Problem description:** A worker runs tasks named by letters, one per time slot, or idles for a slot. Two runs of the **same** task must have at least `cooldown` slots between them. Different tasks may follow each other at once. Return the fewest slots to run all tasks, in any order.
- **Input:** `tasks` (an array of letters), `cooldown` (0 or more).
- **Output:** The fewest slots.
- **Constraints:** Up to 10,000 tasks.
- **Example:**

  ```text
  Input:  fewestSlots(['A', 'A', 'A', 'B', 'B', 'B'], 2)
  Output: 8
  Input:  fewestSlots(['A', 'A', 'A', 'B', 'B', 'B'], 0)
  Output: 6
  ```

- **Explanation:** One schedule is `A B _ A B _ A B`.
- **Hints:**
  - **Hint 1:** Which task forces the most idle time?
  - **Hint 2:** Build a frame from the most frequent task: copies separated by `cooldown` gaps.
  - **Hint 3:** With `maxCount` copies of the most frequent task and `withMax` tasks sharing that count: frame = `(maxCount - 1) * (cooldown + 1) + withMax`. The answer is the larger of the frame and the number of tasks.
- **Starter code:**

  ```js
  function fewestSlots(tasks, cooldown) {
    // TODO: return the fewest slots
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Bus Seats Along the Route

- **Difficulty:** Intermediate
- **Concepts:** load over ranges
- **Problem description:** A bus has `seats` seats and drives past stops numbered upwards. A trip is `[passengers, from, to]`: those passengers board at stop `from` and leave at stop `to`. At a stop, people leaving make room before people boarding sit down. Can the bus carry every trip?
- **Input:** `trips` (array of `[passengers, from, to]` with `from < to`), `seats`.
- **Output:** `true` or `false`.
- **Constraints:** Stops are numbered from 0 to 1,000; up to 10,000 trips.
- **Example:**

  ```text
  Input:  canCarryAll([[2, 1, 5], [3, 3, 7]], 4)
  Output: false
  Input:  canCarryAll([[2, 1, 5], [3, 5, 7]], 3)
  Output: true
  ```

- **Explanation:** In the first example 5 people are aboard between stops 3 and 5. In the second, the first group leaves at stop 5 as the second boards.
- **Hints:**
  - **Hint 1:** What is the number of people aboard right after each stop?
  - **Hint 2:** Record how the count changes at each stop: plus at `from`, minus at `to`.
  - **Hint 3:** Make an array of changes by stop. Walk the stops in order with a running total and return `false` when it exceeds `seats`.
- **Starter code:**

  ```js
  function canCarryAll(trips, seats) {
    // TODO: return true if the bus never carries more than seats people
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Row Smallest, Column Largest

- **Difficulty:** Intermediate
- **Concepts:** row and column extremes
- **Problem description:** In a grid of different numbers, a lucky number is the smallest in its row and the largest in its column at the same time. Return all lucky numbers in ascending order.
- **Input:** `grid`, a rectangular array of different numbers (possibly empty).
- **Output:** An ascending array of lucky numbers.
- **Constraints:** Up to 50 by 50 cells.
- **Example:**

  ```text
  Input:  luckyNumbers([[3, 7, 8], [9, 11, 13], [15, 16, 17]])
  Output: [15]
  Input:  luckyNumbers([[7, 8], [1, 2]])
  Output: [7]
  ```

- **Explanation:** 15 is the smallest of its row and the largest of the first column.
- **Hints:**
  - **Hint 1:** Checking a whole row and column for every cell repeats work.
  - **Hint 2:** Compute each row minimum and each column maximum once.
  - **Hint 3:** `rowMin[r]` and `colMax[c]` first. A cell is lucky when it equals both its `rowMin` and its `colMax`.
- **Starter code:**

  ```js
  function luckyNumbers(grid) {
    // TODO: return the lucky numbers in ascending order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Spread the Tents Apart

- **Difficulty:** Medium
- **Concepts:** largest value that still works, with a placement check
- **Problem description:** Campsite spots lie along a road at the given positions (any order, all different). You must pitch `tents` tents on different spots, and you want the closest pair of tents to be as far apart as possible. Return that largest possible smallest distance.
- **Input:** `spots` (positions), `tents` (at least 2, at most `spots.length`).
- **Output:** The largest achievable smallest gap.
- **Constraints:** Up to 100,000 spots, positions up to `10^9`.
- **Example:**

  ```text
  Input:  widestTentGap([1, 2, 3, 4, 7], 3)
  Output: 3
  Input:  widestTentGap([1, 2], 2)
  Output: 1
  ```

- **Explanation:** Tents at 1, 4 and 7 are 3 apart from each other.
- **Hints:**
  - **Hint 1:** If someone told you a gap `g`, could you tell whether `tents` tents fit?
  - **Hint 2:** After sorting, place a tent at the first spot, then at every next spot at least `g` beyond the last tent.
  - **Hint 3:** Binary search `g` from 1 to `max - min`: `mid = ceil((low + high) / 2)`; if the placement fits, `low = mid`, else `high = mid - 1`. Return `low`.
- **Starter code:**

  ```js
  function widestTentGap(spots, tents) {
    // TODO: return the largest possible smallest distance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Shortest Bridge Between Lands

- **Difficulty:** Medium
- **Concepts:** finding a region, then measuring outwards
- **Problem description:** A map has land `L` and water `.`. There are exactly two islands (groups of land joined up, down, left or right). Return the fewest water cells to turn into land so the two islands become connected.
- **Input:** `grid`, an array of equal-length strings with exactly two islands.
- **Output:** The fewest water cells to flip.
- **Constraints:** Up to 100 by 100 cells.
- **Example:**

  ```text
  Input:  shortestBridge(['.L', 'L.'])
  Output: 1
  Input:  shortestBridge(['L..', '...', '..L'])
  Output: 3
  ```

- **Explanation:** In the first map, flipping either water cell joins the two diagonal lands.
- **Hints:**
  - **Hint 1:** Two jobs: find one whole island, then find the distance to the other.
  - **Hint 2:** Explore the first island completely, then grow outwards over water one ring at a time.
  - **Hint 3:** DFS from the first land cell, marking the island and listing its cells. Then BFS rings: the neighbours that are water form the next ring (mark them). When a ring cell touches `L`, return the number of rings so far.
- **Starter code:**

  ```js
  function shortestBridge(grid) {
    // TODO: return the fewest water cells to flip
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Ways to Roll the Total

- **Difficulty:** Medium
- **Concepts:** counting outcomes of several steps
- **Problem description:** You roll `dice` dice, each with faces `1` to `sides`. Count the ordered outcomes whose faces add up to `total`.
- **Input:** `dice` (at least 1), `sides` (at least 1), `total`.
- **Output:** The number of ordered outcomes.
- **Constraints:** `dice <= 30`, `sides <= 30`, `total <= 1000`; the result fits in a normal number.
- **Example:**

  ```text
  Input:  rollWays(2, 6, 7)
  Output: 6
  Input:  rollWays(1, 6, 7)
  Output: 0
  ```

- **Explanation:** For two dice: 1+6, 2+5, 3+4, 4+3, 5+2, 6+1.
- **Hints:**
  - **Hint 1:** If you knew how many ways `d - 1` dice make each smaller sum, how would you get the ways for `d` dice?
  - **Hint 2:** The last die shows a face from 1 to `sides`.
  - **Hint 3:** `ways[0] = 1` for zero dice. For each die, build `next[sum + face] += ways[sum]` over every sum and face, never past `total`. Return `ways[total]` after the last die.
- **Starter code:**

  ```js
  function rollWays(dice, sides, total) {
    // TODO: return the number of ordered outcomes that add up to total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Longest Spread-Limited Run

- **Difficulty:** Medium
- **Concepts:** largest and smallest inside a moving range
- **Problem description:** Return the length of the longest run of neighbouring readings in which the largest and smallest reading differ by at most `limit`.
- **Input:** `values` (numbers, possibly empty), `limit` (0 or more).
- **Output:** The length of the longest valid run (`0` for no readings).
- **Constraints:** Up to 100,000 readings, so an O(n²) check of all runs is too slow.
- **Example:**

  ```text
  Input:  longestWithinSpread([8, 2, 4, 7], 4)
  Output: 2
  Input:  longestWithinSpread([10, 1, 2, 4, 7, 2], 5)
  Output: 4
  ```

- **Explanation:** In the second example `2, 4, 7, 2` has spread `7 - 2 = 5`.
- **Hints:**
  - **Hint 1:** A moving range with a rule suggests growing the right end and shrinking the left end.
  - **Hint 2:** The rule needs the current maximum and minimum, so keep them cheaply as items enter and leave.
  - **Hint 3:** Keep two lists of indexes: one with decreasing values (front is the maximum) and one with increasing values (front is the minimum). Pop from the back while the new value beats the back item. After adding, while max - min exceeds `limit`, move `left` forward and drop front indexes that left.
- **Starter code:**

  ```js
  function longestWithinSpread(values, limit) {
    // TODO: return the length of the longest run with spread at most limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Rearrange So No Neighbours Match

- **Difficulty:** Medium
- **Concepts:** spacing out the most frequent item
- **Problem description:** Rearrange the letters of `text` so that no two neighbouring letters are equal. Return any valid arrangement, or the empty string `''` if none exists.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A rearrangement using exactly the same letters, or `''`.
- **Constraints:** Up to 500 letters. Any valid arrangement is accepted (tests check validity).
- **Example:**

  ```text
  Input:  rearrange('aab')
  Output: 'aba'
  Input:  rearrange('aaab')
  Output: ''
  ```

- **Explanation:** Three `a`s cannot be separated by a single `b`.
- **Hints:**
  - **Hint 1:** Which letter is the hardest to separate?
  - **Hint 2:** When is it impossible? Think about the most frequent letter and the length.
  - **Hint 3:** If the biggest count exceeds `ceil(length / 2)`, return `''`. Otherwise sort letters by count (biggest first) and write them into positions 0, 2, 4, ... then 1, 3, 5, ... one letter group at a time.
- **Starter code:**

  ```js
  function rearrange(text) {
    // TODO: return a valid arrangement or ''
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Rebuild a Tree From Two Walks

- **Difficulty:** Medium
- **Concepts:** splitting a problem by a known middle
- **Problem description:** A binary tree has different values. Its **preorder** walk lists a node, then its left subtree, then its right subtree. Its **inorder** walk lists the left subtree, then the node, then the right subtree. Given both lists, rebuild the tree. A node is an object `{ value, left, right }` and a missing child is `null`.
- **Input:** `preorder`, `inorder` (arrays of the same different values; possibly empty).
- **Output:** The root node, or `null` for empty input.
- **Constraints:** Up to 3,000 nodes.
- **Example:**

  ```text
  Input:  rebuildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
  Output: 3 with left child 9, and right child 20 (whose children are 15 and 7)
  Input:  rebuildTree([], [])
  Output: null
  ```

- **Explanation:** The first preorder value, 3, is the root. In the inorder list, `9` is left of `3` and `15 20 7` are right of it.
- **Hints:**
  - **Hint 1:** Which single value in the preorder list do you know for sure?
  - **Hint 2:** Finding that value in the inorder list splits it into a left part and a right part.
  - **Hint 3:** `build(low, high)` over inorder positions: if empty return `null`; take the next preorder value as the node; find its inorder position (use a `Map` for O(1)); build the left part first, then the right part.
- **Starter code:**

  ```js
  function rebuildTree(preorder, inorder) {
    // TODO: return the root node of the rebuilt tree
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Square From Matchsticks

- **Difficulty:** Medium
- **Concepts:** splitting items into equal groups
- **Problem description:** Matchsticks have the given lengths. Using every stick exactly once and without breaking any, can you form a square? A side may be made of several sticks laid end to end.
- **Input:** `sticks`, an array of positive whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** Up to 15 sticks, each up to `10^8`.
- **Example:**

  ```text
  Input:  canFormSquare([1, 1, 2, 2, 2])
  Output: true
  Input:  canFormSquare([3, 3, 3, 3, 4])
  Output: false
  ```

- **Explanation:** In the first example the sides are `2`, `2`, `2` and `1 + 1`. In the second the total 16 gives sides of 4, but the 3s cannot make 4.
- **Hints:**
  - **Hint 1:** What must the total be, and how long is one side?
  - **Hint 2:** Give each stick to one of four sides and reject any side that gets too long.
  - **Hint 3:** Check the total is divisible by 4. Sort sticks longest first. `place(i)`: try each side where the stick still fits; skip a side whose current length equals one already tried for this stick; recurse; undo.
- **Starter code:**

  ```js
  function canFormSquare(sticks) {
    // TODO: return true if all sticks can form the four sides of a square
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Best Pay for Non-Clashing Jobs

- **Difficulty:** Medium
- **Concepts:** choosing ranges with different values
- **Problem description:** A freelancer is offered jobs `[start, end, pay]`. Two jobs clash if they overlap in time, but a job may start exactly when another ends. Return the most pay for a set of non-clashing jobs.
- **Input:** `jobs`, an array of `[start, end, pay]` with `start < end`.
- **Output:** The largest total pay.
- **Constraints:** Up to 50,000 jobs.
- **Example:**

  ```text
  Input:  bestPay([[1, 3, 50], [2, 4, 10], [3, 5, 40], [3, 6, 70]])
  Output: 120
  Input:  bestPay([[1, 2, 5], [1, 2, 6]])
  Output: 6
  ```

- **Explanation:** Taking `[1, 3, 50]` and `[3, 6, 70]` pays 120.
- **Hints:**
  - **Hint 1:** Why is "take the job that ends first" no longer enough?
  - **Hint 2:** Sort by end time. For each job, either skip it or take it together with the best result among jobs that end before it starts.
  - **Hint 3:** `best[k]` is the best pay among the first `k` jobs by end time. For job `i`: `best[i + 1] = max(best[i], pay + best[j])`, where `j` is how many earlier jobs end at or before this job's start (binary search over the sorted ends).
- **Starter code:**

  ```js
  function bestPay(jobs) {
    // TODO: return the largest total pay of non-clashing jobs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Longest Climb on the Map

- **Difficulty:** Medium
- **Concepts:** longest path that always goes up
- **Problem description:** A map holds a height in every cell. From a cell you may step up, down, left or right, but only onto a cell with a **strictly greater** height. Return the number of cells in the longest such climb (starting anywhere).
- **Input:** `heights`, an array of arrays of numbers (possibly empty).
- **Output:** The length of the longest climb (`0` for an empty map).
- **Constraints:** Up to 100 by 100 cells.
- **Example:**

  ```text
  Input:  longestClimb([[9, 9, 4], [6, 6, 8], [2, 1, 1]])
  Output: 4
  Input:  longestClimb([[1]])
  Output: 1
  ```

- **Explanation:** The climb `1, 2, 6, 9` has four cells.
- **Hints:**
  - **Hint 1:** The longest climb from a cell uses the longest climbs from its higher neighbours.
  - **Hint 2:** A climb never returns to a cell, because heights only grow, so no visited marks are needed.
  - **Hint 3:** `climb(r, c)` returns `1 + max(climb(neighbour))` over strictly higher neighbours (or 1). Store each result in a `memo` grid and return it when it is already known.
- **Starter code:**

  ```js
  function longestClimb(heights) {
    // TODO: return the length of the longest strictly rising path
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Rob the Street Tree

- **Difficulty:** Medium
- **Concepts:** best choice in a tree with a conflict rule
- **Problem description:** Houses form a tree: each node `{ value, left, right }` is a house with some cash, and `null` is no house. A thief cannot rob two houses that are directly linked (a parent and its child). Return the most cash that can be stolen.
- **Input:** `root`, the top node, or `null`.
- **Output:** The largest total.
- **Constraints:** Up to 10,000 houses; values are non-negative.
- **Example:**

  ```text
  Input:  robTree(root)   // 3 with left 2 (right child 3) and right 3 (right child 1)
  Output: 7
  Input:  robTree(null)
  Output: 0
  ```

- **Explanation:** The root 3, the 3 below the left child and the 1 below the right child give 7.
- **Hints:**
  - **Hint 1:** For each house, how many different choices does the thief have, and what do they force on its children?
  - **Hint 2:** Compute two numbers for every subtree: best when its root is robbed, and best when it is skipped.
  - **Hint 3:** `take = value + left.skip + right.skip`; `skip = max(left.skip, left.take) + max(right.skip, right.take)`. An empty node gives `[0, 0]`. Answer: the larger of the two at the root.
- **Starter code:**

  ```js
  function robTree(root) {
    // TODO: return the largest cash that can be stolen
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can pick a likely pattern from the question word, the input shape and the size limit, and say why.
- [ ] I can state a brute force and its cost before improving it.
- [ ] I can write BFS and DFS on a grid or graph with the visited mark in the right place.
- [ ] I can write a binary search on the answer and justify that its test is monotonic.
- [ ] I can write backtracking with choose, recurse, undo, and a prune.
- [ ] I can name the state of a DP and fill it top-down or bottom-up.
- [ ] I can break a wrong greedy rule with a counter-example.
- [ ] I can explain any solution in five parts and name a follow-up.
- [ ] I can finish a medium problem within the 25-minute plan.

## Solutions and Explanations

### Solution 01: Cashier Change Count

```js
const assert = require('node:assert/strict');

function changeCount(amount) {
  const coins = [25, 10, 5, 1];
  let left = amount;
  let count = 0;
  for (const coin of coins) {
    count += Math.floor(left / coin);
    left %= coin;
  }
  return count;
}

assert.equal(changeCount(41), 4);
assert.equal(changeCount(0), 0);
assert.equal(changeCount(99), 9); // 25*3 + 10*2 + 4*1
console.log('Solution 01: all tests passed');
```

**Approach:** "Fewest coins" with a coin set where each value is a multiple-friendly step is a greedy question: take as many of the biggest coin as fit, then move on. It is safe here because each coin is at least as good as any combination of smaller ones can do for the same amount (checked on small counter-examples). Alternative: a DP table, which works for any coin set (Problem 05).

**Dry run (call `changeCount(41)`):**

| coin | `floor(left / coin)` | count | left after |
|---|---|---|---|
| 25 | 1 | 1 | 16 |
| 10 | 1 | 2 | 6 |
| 5 | 1 | 3 | 1 |
| 1 | 1 | 4 | 0 |

**Time complexity:** O(1), four coins and no loop over the amount.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Amount 0 gives 0.

**Additional test:** `changeCount(99)` returns `9`. **Follow-up:** change the coin set to `[1, 3, 4]` and watch the rule fail. Target time: 5 minutes.

### Solution 02: Where a Score Slots In

```js
const assert = require('node:assert/strict');

function slotIndex(sorted, score) {
  let low = 0;
  let high = sorted.length;
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (sorted[mid] < score) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

assert.equal(slotIndex([10, 20, 30, 40], 25), 2);
assert.equal(slotIndex([10, 20, 30], 99), 3);
assert.equal(slotIndex([], 5), 0);
assert.equal(slotIndex([10, 20, 20, 20, 30], 20), 1); // first equal one
console.log('Solution 02: all tests passed');
```

**Approach:** Sorted input plus "where does it go" and a large size is binary search. The question "is `sorted[i] >= score`?" reads no, no, yes, yes, so we look for the first yes. `high` starts at `length` because "after everything" is a valid answer. Alternative: a linear scan, O(n), correct but slow for a million scores.

**Dry run (`[10, 20, 30, 40]`, 25):**

| low | high | mid | `sorted[mid] < 25`? | next |
|---|---|---|---|---|
| 0 | 4 | 2 | 30, no | high = 2 |
| 0 | 2 | 1 | 20, yes | low = 2 |
| 2 | 2 | | | return 2 |

**Time complexity:** O(log n), `n` = number of scores.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list returns 0; a score above all returns the length; duplicates return the first.

**Additional test:** `[10, 20, 20, 20, 30]` with 20 returns `1`. **Follow-up:** count how many scores equal a value (two searches). Target time: 8 minutes.

### Solution 03: Count Rooms in a Floor Plan

```js
const assert = require('node:assert/strict');

function countRooms(plan) {
  const seen = plan.map((row) => row.split('').map(() => false));
  function fill(r, c) {
    if (r < 0 || r >= plan.length || c < 0 || c >= plan[0].length) {
      return;
    }
    if (plan[r][c] === '#' || seen[r][c]) {
      return;
    }
    seen[r][c] = true;
    fill(r + 1, c);
    fill(r - 1, c);
    fill(r, c + 1);
    fill(r, c - 1);
  }
  let rooms = 0;
  for (let r = 0; r < plan.length; r += 1) {
    for (let c = 0; c < plan[r].length; c += 1) {
      if (plan[r][c] === '.' && !seen[r][c]) {
        rooms += 1;
        fill(r, c);
      }
    }
  }
  return rooms;
}

assert.equal(countRooms(['..#.', '..#.', '###.']), 2);
assert.equal(countRooms(['###']), 0);
assert.equal(countRooms([]), 0);
assert.equal(countRooms(['.#.', '#.#', '.#.']), 5); // diagonals do not join
console.log('Solution 03: all tests passed');
```

**Approach:** A grid plus "groups of connected cells" is a graph question with cells as vertices. A depth-first fill from the first unseen floor cell marks one whole room, so each fill is one room. Alternative: BFS with a queue, which avoids deep recursion on a huge room.

**Dry run (`['..#.', '..#.', '###.']`):**

| Scan reaches | Action | rooms |
|---|---|---|
| (0,0) | unseen floor, fill 4 cells | 1 |
| (0,1) to (1,1) | already seen | 1 |
| (0,3) | unseen floor, fill 3 cells | 2 |
| rest | walls or seen | 2 |

**Time complexity:** O(R · C), every cell is filled once and scanned once.

**Space complexity:** O(R · C) for `seen`, plus recursion depth up to R · C in the worst case.

**Edge cases:** No rows, all walls, diagonal-only contact (not joined).

**Additional test:** `['.#.', '#.#', '.#.']` returns `5`. **Follow-up:** return the biggest room (Problem 22). Target time: 10 minutes.

### Solution 04: Pizza Orders Within Budget

```js
const assert = require('node:assert/strict');

function ordersWithin(prices, budget) {
  let count = 0;
  function explore(start, spent) {
    for (let i = start; i < prices.length; i += 1) {
      if (spent + prices[i] <= budget) {
        count += 1;
        explore(i + 1, spent + prices[i]);
      }
    }
  }
  explore(0, 0);
  return count;
}

assert.equal(ordersWithin([2, 3, 4], 5), 4);
assert.equal(ordersWithin([5], 4), 0);
assert.equal(ordersWithin([], 10), 0);
assert.equal(ordersWithin([1, 1, 1], 3), 7); // every non-empty selection
console.log('Solution 04: all tests passed');
```

**Approach:** "Every selection" with at most 20 items (a million or so selections) is backtracking. Starting each loop at `start` means every selection is built in one order only. Because prices are positive, a selection over budget can never be fixed by adding more, so the `if` prunes whole branches. Alternative: a DP over totals counts selections in O(n · budget), better when the budget is small.

**Dry run (`[2, 3, 4]`, budget 5):**

| Call | Item tried | spent after | Counted? |
|---|---|---|---|
| explore(0, 0) | 2 | 2 | yes (1) |
| explore(1, 2) | 3 | 5 | yes (2) |
| explore(2, 5) | 4 | 9 | no |
| explore(0, 0) | 3 | 3 | yes (3) |
| explore(0, 0) | 4 | 4 | yes (4) |

**Time complexity:** O(2^n) worst case, `n` = number of prices; pruning shrinks typical runs.

**Space complexity:** O(n) auxiliary for the recursion.

**Edge cases:** Empty menu, nothing affordable.

**Additional test:** `[1, 1, 1]` with budget 3 returns `7`. **Follow-up:** return the orders themselves, then the cheapest order that has at least `k` toppings. Target time: 10 minutes.

### Solution 05: Fewest Notes for the Rent

```js
const assert = require('node:assert/strict');

function fewestNotes(notes, rent) {
  const best = new Array(rent + 1).fill(Infinity);
  best[0] = 0;
  for (let total = 1; total <= rent; total += 1) {
    for (const note of notes) {
      if (note <= total && best[total - note] + 1 < best[total]) {
        best[total] = best[total - note] + 1;
      }
    }
  }
  return best[rent] === Infinity ? -1 : best[rent];
}

assert.equal(fewestNotes([1, 3, 4], 6), 2);
assert.equal(fewestNotes([5], 3), -1);
assert.equal(fewestNotes([2, 5], 0), 0);
assert.equal(fewestNotes([2, 5], 11), 4); // 5 + 2 + 2 + 2
console.log('Solution 05: all tests passed');
```

**Approach:** "Fewest" plus "exact total" looks greedy, but `[1, 3, 4]` with 6 shows a greedy counter-example (4+1+1 uses three notes). The best answer for a total is one note plus the best answer for a smaller total, and those smaller answers repeat, so DP fits. Alternative: BFS over amounts, where each note is a step of cost 1.

**Dry run (notes `[1, 3, 4]`, rent 6):**

| total | best |
|---|---|
| 0 | 0 |
| 1, 2 | 1, 2 |
| 3, 4 | 1, 1 |
| 5 | 2 |
| 6 | 2 (3 + 3) |

**Time complexity:** O(rent · k), `k` = number of note kinds.

**Space complexity:** O(rent) for the table.

**Edge cases:** Rent 0 returns 0; unreachable totals stay `Infinity` and return `-1`.

**Additional test:** `fewestNotes([2, 5], 11)` returns `4`. **Follow-up:** count the number of different ways to pay, or print which notes. Target time: 12 minutes.

### Solution 06: One Person, All Sessions

```js
const assert = require('node:assert/strict');

function canAttendAll(sessions) {
  const sorted = [...sessions].sort((a, b) => a[0] - b[0]);
  for (let i = 1; i < sorted.length; i += 1) {
    if (sorted[i][0] < sorted[i - 1][1]) {
      return false;
    }
  }
  return true;
}

assert.equal(canAttendAll([[0, 30], [35, 40]]), true);
assert.equal(canAttendAll([[1, 5], [4, 8]]), false);
assert.equal(canAttendAll([]), true);
assert.equal(canAttendAll([[5, 8], [1, 5]]), true); // touching is fine, input unsorted
console.log('Solution 06: all tests passed');
```

**Approach:** Pairs of `[start, end]` and an "overlap" question are intervals. After sorting by start, if any session overlaps an earlier one, it also overlaps the session right before it, so comparing neighbours is enough. Alternative: compare every pair, O(n²).

**Dry run (`[[5, 8], [1, 5]]`):**

| Step | sorted | check | result |
|---|---|---|---|
| sort | `[[1, 5], [5, 8]]` | | |
| i = 1 | | `5 < 5`? no | continue |
| end | | | return `true` |

**Time complexity:** O(n log n) for the sort, `n` = sessions.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No sessions, one session, touching sessions.

**Additional test:** `[[5, 8], [1, 5]]` returns `true`. **Follow-up:** report which two sessions clash, then count the rooms needed (Problem 28). Target time: 6 minutes.

### Solution 07: Distance to the Next Taller Student

```js
const assert = require('node:assert/strict');

function stepsToTaller(heights) {
  const result = heights.map(() => 0);
  const waiting = [];
  for (let i = 0; i < heights.length; i += 1) {
    while (waiting.length > 0 && heights[waiting[waiting.length - 1]] < heights[i]) {
      const earlier = waiting.pop();
      result[earlier] = i - earlier;
    }
    waiting.push(i);
  }
  return result;
}

assert.deepEqual(stepsToTaller([3, 1, 2, 5, 4]), [3, 1, 1, 0, 0]);
assert.deepEqual(stepsToTaller([2, 2, 2]), [0, 0, 0]);
assert.deepEqual(stepsToTaller([]), []);
assert.deepEqual(stepsToTaller([1, 2, 3, 4]), [1, 1, 1, 0]);
console.log('Solution 07: all tests passed');
```

**Approach:** "Next bigger item to the right" is the signature of a monotonic stack. The stack holds indexes of students still waiting, with heights never rising from bottom to top. A new student settles everyone shorter than them. Each index is pushed and popped once. Alternative: scan right for each student, O(n²).

**Dry run (`[3, 1, 2, 5, 4]`):**

| i | height | pops (answer) | stack after |
|---|---|---|---|
| 0 | 3 | none | [0] |
| 1 | 1 | none | [0, 1] |
| 2 | 2 | 1 gets 1 | [0, 2] |
| 3 | 5 | 2 gets 1, 0 gets 3 | [3] |
| 4 | 4 | none | [3, 4] |

**Time complexity:** O(n), each index pushed and popped at most once.

**Space complexity:** O(n) for the stack (plus the output).

**Edge cases:** Empty row, equal heights, strictly rising row.

**Additional test:** `[1, 2, 3, 4]` returns `[1, 1, 1, 0]`. **Follow-up:** report the height of the next taller student, or look to the left. Target time: 8 minutes.

### Solution 08: Who Won the Board

```js
const assert = require('node:assert/strict');

function boardWinner(board) {
  const lines = [];
  for (let i = 0; i < 3; i += 1) {
    lines.push([[i, 0], [i, 1], [i, 2]]);
    lines.push([[0, i], [1, i], [2, i]]);
  }
  lines.push([[0, 0], [1, 1], [2, 2]]);
  lines.push([[0, 2], [1, 1], [2, 0]]);
  for (const line of lines) {
    const [a, b, c] = line.map(([r, col]) => board[r][col]);
    if (a !== '.' && a === b && b === c) {
      return a;
    }
  }
  return 'none';
}

assert.equal(boardWinner(['XOX', 'OXO', 'OOX']), 'X');
assert.equal(boardWinner(['XXO', 'OOX', 'XOX']), 'none');
assert.equal(boardWinner(['...', '...', '...']), 'none');
assert.equal(boardWinner(['OOO', 'XX.', 'X..']), 'O');
console.log('Solution 08: all tests passed');
```

**Approach:** A fixed small grid and "three in a line" is matrix traversal with a fixed set of lines. Listing the 8 lines as coordinates turns eight special cases into one loop. Alternative: write the eight comparisons by hand, which is shorter for 3 by 3 but does not scale to an n by n board.

**Dry run (`['XOX', 'OXO', 'OOX']`):**

| Lines checked | Marks | Win? |
|---|---|---|
| row 0 | X, O, X | no |
| column 0 | X, O, O | no |
| rows 1, 2 and columns 1, 2 | no three equal | no |
| main diagonal | X, X, X | yes, return `X` |

**Time complexity:** O(1), always 8 lines of 3 cells (O(n²) if the board were n by n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty board; a line of `.` is not a win.

**Additional test:** `['OOO', 'XX.', 'X..']` returns `'O'`. **Follow-up:** report a draw or an unfinished game, or support an n by n board. Target time: 8 minutes.

### Solution 09: Summit of the Hill

```js
const assert = require('node:assert/strict');

function summitIndex(heights) {
  let low = 0;
  let high = heights.length - 1;
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (heights[mid] < heights[mid + 1]) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

assert.equal(summitIndex([1, 3, 5, 4, 2]), 2);
assert.equal(summitIndex([0, 10, 5, 2]), 1);
assert.equal(summitIndex([1, 2, 1]), 1);
assert.equal(summitIndex([1, 2, 3, 4, 5, 6, 2]), 5);
console.log('Solution 09: all tests passed');
```

**Approach:** One scan is O(n), but the question "rising or falling here?" reads rising, rising, falling, falling, which is the shape binary search needs. If the slope at `mid` is rising the summit lies to the right, otherwise it is at `mid` or to the left. Alternative: a linear scan for the first drop.

**Dry run (`[1, 3, 5, 4, 2]`):**

| low | high | mid | `h[mid] < h[mid + 1]`? | next |
|---|---|---|---|---|
| 0 | 4 | 2 | 5 < 4, no | high = 2 |
| 0 | 2 | 1 | 3 < 5, yes | low = 2 |
| 2 | 2 | | | return 2 |

**Time complexity:** O(log n), `n` = number of points.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Summit at index 1 or at the second-last index.

**Additional test:** `[1, 2, 3, 4, 5, 6, 2]` returns `5`. **Follow-up:** allow equal neighbours (the search needs care), or find any local peak in an unsorted list. Target time: 8 minutes.

### Solution 10: Pump Rate to Fill Tanks

```js
const assert = require('node:assert/strict');

function hoursNeeded(tanks, rate) {
  let hours = 0;
  for (const tank of tanks) {
    hours += Math.ceil(tank / rate);
  }
  return hours;
}

function slowestPumpRate(tanks, hours) {
  let low = 1;
  let high = Math.max(...tanks);
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (hoursNeeded(tanks, mid) <= hours) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(slowestPumpRate([3, 6, 7, 11], 8), 4);
assert.equal(slowestPumpRate([30, 11, 23, 4, 20], 5), 30);
assert.equal(slowestPumpRate([30, 11, 23, 4, 20], 6), 23);
assert.equal(slowestPumpRate([5], 1), 5);
console.log('Solution 10: all tests passed');
```

**Approach:** "Smallest rate that still finishes in time" has a yes/no test (`hoursNeeded <= hours`) that reads no, no, yes, yes: a faster pump never needs more hours. That is binary search on the answer, between 1 and the largest tank. Alternative: try rates 1, 2, 3, ... in order, which works but costs up to `max(tanks)` tests.

**Dry run (`[3, 6, 7, 11]`, 8 hours):**

| low | high | mid | hours needed | next |
|---|---|---|---|---|
| 1 | 11 | 6 | 6 | high = 6 |
| 1 | 6 | 3 | 10 | low = 4 |
| 4 | 6 | 5 | 8 | high = 5 |
| 4 | 5 | 4 | 8 | high = 4 |
| 4 | 4 | | | return 4 |

**Time complexity:** O(n · log M), `n` tanks, `M` the largest tank.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One tank (answer is its size when `hours` is 1), `hours` equal to the tank count.

**Additional test:** `slowestPumpRate([30, 11, 23, 4, 20], 6)` returns `23`. **Follow-up:** the same idea for maximising the smallest gap (Problem 41). Target time: 12 minutes.

### Solution 11: Hops Between Stations

```js
const assert = require('node:assert/strict');

function fewestHops(links, from, to) {
  if (from === to) {
    return 0;
  }
  const neighbours = new Map();
  for (const [a, b] of links) {
    if (!neighbours.has(a)) neighbours.set(a, []);
    if (!neighbours.has(b)) neighbours.set(b, []);
    neighbours.get(a).push(b);
    neighbours.get(b).push(a);
  }
  const hops = new Map([[from, 0]]);
  const queue = [from];
  let head = 0;
  while (head < queue.length) {
    const station = queue[head];
    head += 1;
    for (const next of neighbours.get(station) || []) {
      if (!hops.has(next)) {
        hops.set(next, hops.get(station) + 1);
        if (next === to) {
          return hops.get(next);
        }
        queue.push(next);
      }
    }
  }
  return -1;
}

const metro = [['A', 'B'], ['B', 'C'], ['A', 'D'], ['D', 'C'], ['C', 'E']];
assert.equal(fewestHops(metro, 'A', 'E'), 3);
assert.equal(fewestHops([['A', 'B']], 'A', 'Z'), -1);
assert.equal(fewestHops(metro, 'C', 'C'), 0);
assert.equal(fewestHops([['A', 'B'], ['C', 'D']], 'A', 'D'), -1); // two separate networks
console.log('Solution 11: all tests passed');
```

**Approach:** "Fewest hops" where every link costs one is BFS: stations are reached in order of distance, so the first time `to` is seen is the shortest. The `hops` map doubles as the visited record and is set when a station is queued. Alternative: DFS exploring all routes and keeping the best, which is far slower.

**Dry run (`A` to `E`):**

| Taken | Newly queued (hops) | Queue after |
|---|---|---|
| A | B (1), D (1) | B, D |
| B | C (2) | D, C |
| D | none (C already known) | C |
| C | E (3), found | return 3 |

**Time complexity:** O(V + E), `V` stations and `E` links, each looked at a constant number of times.

**Space complexity:** O(V + E) for the neighbour lists, the map and the queue.

**Edge cases:** Same station, unknown station, separate networks.

**Additional test:** two separate networks return `-1`. **Follow-up:** return the route itself (store the previous station), or give links different travel times (needs a weighted search, a later topic). Target time: 10 minutes.

### Solution 12: Climb Around Broken Steps

```js
const assert = require('node:assert/strict');

function climbWays(n, broken) {
  const blocked = new Set(broken);
  const ways = new Array(n + 1).fill(0);
  ways[0] = 1;
  for (let step = 1; step <= n; step += 1) {
    if (!blocked.has(step)) {
      const fromOneBelow = ways[step - 1];
      const fromTwoBelow = step >= 2 ? ways[step - 2] : 0;
      ways[step] = fromOneBelow + fromTwoBelow;
    }
  }
  return ways[n];
}

assert.equal(climbWays(5, []), 8);
assert.equal(climbWays(4, [2]), 1);
assert.equal(climbWays(3, [1, 2]), 0);
assert.equal(climbWays(1, [1]), 0);
console.log('Solution 12: all tests passed');
```

**Approach:** "How many ways" where the last move is one of two choices and the earlier counts repeat is DP. `ways[step]` is the sum of the counts for the two steps below it, and a broken step stays at 0 so nothing flows through it. Alternative: backtracking that enumerates every route, O(2^n) calls, only sensible for tiny `n`.

**Dry run (`n = 4`, broken `[2]`):**

| step | broken? | calculation | ways |
|---|---|---|---|
| 0 | | base | 1 |
| 1 | no | ways[0] | 1 |
| 2 | yes | skipped | 0 |
| 3 | no | ways[2] + ways[1] = 0 + 1 | 1 |
| 4 | no | ways[3] + ways[2] = 1 + 0 | 1 |

**Time complexity:** O(n + b), `b` = number of broken steps (building the set).

**Space complexity:** O(n) for the table (O(1) with two rolling variables).

**Edge cases:** Broken last step gives 0; `n` of 1.

**Additional test:** `climbWays(3, [1, 2])` returns `0`. **Follow-up:** allow steps of 1, 2 or 3 (Problem 24 shape), or return the answer modulo a prime. Target time: 10 minutes.

### Solution 13: Most Gifts Under Budget

```js
const assert = require('node:assert/strict');

function mostGifts(prices, budget) {
  const sorted = [...prices].sort((a, b) => a - b);
  let spent = 0;
  let count = 0;
  for (const price of sorted) {
    if (spent + price > budget) {
      break;
    }
    spent += price;
    count += 1;
  }
  return count;
}

assert.equal(mostGifts([1, 12, 5, 111, 200, 1000, 10], 50), 4);
assert.equal(mostGifts([60], 50), 0);
assert.equal(mostGifts([], 50), 0);
assert.equal(mostGifts([5, 5, 5], 10), 2);
console.log('Solution 13: all tests passed');
```

**Approach:** Maximising a *count* under a budget is a greedy choice: any set of `k` gifts costs at least as much as the `k` cheapest, so the cheapest-first order is safe (swap any pricier gift for a cheaper unused one and the cost does not rise). Alternative: DP or backtracking over subsets, which gives the same answer much more slowly.

**Dry run (budget 50):**

| price (sorted) | spent + price | action | count |
|---|---|---|---|
| 1 | 1 | take | 1 |
| 5 | 6 | take | 2 |
| 10 | 16 | take | 3 |
| 12 | 28 | take | 4 |
| 111 | 139 > 50 | stop | 4 |

**Time complexity:** O(n log n) for the sort, `n` = number of gifts.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No gifts, nothing affordable, equal prices.

**Additional test:** `[5, 5, 5]` with budget 10 returns `2`. **Follow-up:** maximise the total value instead of the count (greedy fails, see knapsack in DP topics). Target time: 6 minutes.

### Solution 14: Last Digits of a Big Power

```js
const assert = require('node:assert/strict');

function powerMod(base, exponent, modulus) {
  if (exponent === 0) {
    return 1 % modulus;
  }
  const half = powerMod(base, Math.floor(exponent / 2), modulus);
  let result = (half * half) % modulus;
  if (exponent % 2 === 1) {
    result = (result * (base % modulus)) % modulus;
  }
  return result;
}

assert.equal(powerMod(2, 10, 1000), 24);
assert.equal(powerMod(3, 0, 7), 1);
assert.equal(powerMod(5, 3, 13), 8);
assert.equal(powerMod(2, 30, 1000000), 741824);
assert.equal(powerMod(7, 1000000000, 1), 0);
console.log('Solution 14: all tests passed');
```

**Approach:** An exponent in the billions rules out a loop, and `base^e` splits into two equal halves: `base^e = base^(e/2) * base^(e/2)`, times one more `base` when `e` is odd. That is divide and conquer with one subproblem, so about 30 calls handle a billion. Taking `% modulus` after each product keeps numbers small. Alternative: an iterative loop over the bits of the exponent.

**Dry run (`2^10 mod 1000`):**

| call (exponent) | half | result |
|---|---|---|
| 0 | | 1 |
| 1 | 1 | 1 * 1 = 1, odd so 2 |
| 2 | 2 | 4 |
| 5 | 4 | 16, odd so 32 |
| 10 | 32 | 1024 % 1000 = 24 |

**Time complexity:** O(log e), `e` = the exponent.

**Space complexity:** O(log e) for the recursion depth.

**Edge cases:** Exponent 0, modulus 1 (everything is 0), base larger than the modulus.

**Additional test:** `powerMod(2, 30, 1000000)` returns `741824`. **Follow-up:** negative exponents with a modular inverse, or raising a matrix to a power. Target time: 10 minutes.

### Solution 15: Lock Codes With Rising Digits

```js
const assert = require('node:assert/strict');

function risingCodes(maxDigit, length) {
  const codes = [];
  function build(nextDigit, code) {
    if (code.length === length) {
      codes.push(code);
      return;
    }
    for (let digit = nextDigit; digit <= maxDigit; digit += 1) {
      build(digit + 1, code + digit);
    }
  }
  build(1, '');
  return codes;
}

assert.deepEqual(risingCodes(4, 2), ['12', '13', '14', '23', '24', '34']);
assert.deepEqual(risingCodes(3, 4), []);
assert.deepEqual(risingCodes(3, 3), ['123']);
assert.deepEqual(risingCodes(3, 1), ['1', '2', '3']);
console.log('Solution 15: all tests passed');
```

**Approach:** "List every valid code" is backtracking. The rule "strictly increasing" is enforced by only offering digits after the last one chosen, so no code is built twice. The code is a string, so no explicit undo is needed (each call gets its own longer string). Alternative: generate all `maxDigit^length` strings and filter, which wastes work.

**Dry run (`maxDigit = 4`, `length = 2`):**

| Call | Digit tried | Result |
|---|---|---|
| build(1, '') | 1 | build(2, '1') adds 12, 13, 14 |
| build(1, '') | 2 | build(3, '2') adds 23, 24 |
| build(1, '') | 3 | build(4, '3') adds 34 |
| build(1, '') | 4 | build(5, '4'): loop is empty |

**Time complexity:** O(C(m, k) · k) for the codes produced plus some dead-end calls, `m` = `maxDigit`, `k` = `length`.

**Space complexity:** O(k) auxiliary for the recursion, plus the output.

**Edge cases:** Length longer than `maxDigit` returns `[]`.

**Additional test:** `risingCodes(3, 1)` returns `['1', '2', '3']`. **Follow-up:** stop early when too few digits remain, or allow repeated digits. Target time: 8 minutes.

### Solution 16: Rotated Shelf Start

```js
const assert = require('node:assert/strict');

function shelfStart(shelf) {
  let low = 0;
  let high = shelf.length - 1;
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (shelf[mid] > shelf[high]) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

assert.equal(shelfStart([4, 5, 6, 1, 2, 3]), 3);
assert.equal(shelfStart([1, 2, 3]), 0);
assert.equal(shelfStart([2, 1]), 1);
assert.equal(shelfStart([5]), 0);
console.log('Solution 16: all tests passed');
```

**Approach:** A sorted list that has been rotated still has structure, and a "million books" limit asks for O(log n): binary search. Comparing `shelf[mid]` with `shelf[high]` tells which half holds the drop: if the middle is bigger, the smallest is strictly to its right. Alternative: scan once for the place where a value is smaller than its left neighbour, O(n).

**Dry run (`[4, 5, 6, 1, 2, 3]`):**

| low | high | mid | `shelf[mid] > shelf[high]`? | next |
|---|---|---|---|---|
| 0 | 5 | 2 | 6 > 3, yes | low = 3 |
| 3 | 5 | 4 | 2 > 3, no | high = 4 |
| 3 | 4 | 3 | 1 > 2, no | high = 3 |
| 3 | 3 | | | return 3 |

**Time complexity:** O(log n), `n` = number of books.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Not rotated, one book, two books.

**Additional test:** `[5]` returns `0`. **Follow-up:** search for a given number in the rotated shelf (Problem 37), or allow duplicates (worst case becomes O(n)). Target time: 10 minutes.

### Solution 17: Deepest Folder Depth

```js
const assert = require('node:assert/strict');

function folderDepth(folder) {
  let deepestChild = 0;
  for (const child of folder.children) {
    deepestChild = Math.max(deepestChild, folderDepth(child));
  }
  return 1 + deepestChild;
}

const dir = (name, ...children) => ({ name, children });
assert.equal(folderDepth(dir('a', dir('b', dir('c')), dir('d'))), 3);
assert.equal(folderDepth(dir('x')), 1);
assert.equal(folderDepth(dir('r', dir('s'), dir('t'))), 2);
assert.equal(folderDepth(dir('1', dir('2', dir('3', dir('4'))))), 4);
console.log('Solution 17: all tests passed');
```

**Approach:** Objects that contain objects of the same shape are a tree, and "how deep" is answered by depth-first search: a folder is one level plus its deepest child, and each child answers the same question. Alternative: BFS level by level, counting levels until the queue is empty.

**Dry run (`a` with `b -> c` and `d`):**

| Call | Children results | Returns |
|---|---|---|
| depth(c) | none | 1 |
| depth(b) | c gives 1 | 2 |
| depth(d) | none | 1 |
| depth(a) | b gives 2, d gives 1 | 3 |

**Time complexity:** O(n), `n` = total folders, each visited once.

**Space complexity:** O(h) recursion depth, `h` = tree height.

**Edge cases:** A single folder, a very wide folder with no depth.

**Additional test:** the 4-level chain returns `4`. **Follow-up:** list the path to the deepest folder, or count the folders at each level. Target time: 6 minutes.

### Solution 18: Pick Days Without Back-to-Back

```js
const assert = require('node:assert/strict');

function bestTraining(points) {
  let skipLast = 0;
  let takeLast = 0;
  for (const dayPoints of points) {
    const newTake = skipLast + dayPoints;
    skipLast = Math.max(skipLast, takeLast);
    takeLast = newTake;
  }
  return Math.max(skipLast, takeLast);
}

assert.equal(bestTraining([2, 7, 9, 3, 1]), 12);
assert.equal(bestTraining([]), 0);
assert.equal(bestTraining([5]), 5);
assert.equal(bestTraining([4, 1, 1, 4]), 8);
console.log('Solution 18: all tests passed');
```

**Approach:** "Best total" with a take-or-skip choice per item, where today's options depend only on yesterday's choice, is DP with a two-value state. Greedy ("take the biggest day") fails: `[4, 1, 1, 4]` shows that grabbing in score order can block better pairs. Alternative: a plain table `best[i]` of the answer for the first `i` days.

**Dry run (`[2, 7, 9, 3, 1]`):**

| day points | newTake | skipLast | takeLast |
|---|---|---|---|
| start | | 0 | 0 |
| 2 | 2 | 0 | 2 |
| 7 | 7 | 2 | 7 |
| 9 | 11 | 7 | 11 |
| 3 | 10 | 11 | 10 |
| 1 | 12 | 10 | 12 |

The answer is `max(10, 12) = 12`.

**Time complexity:** O(n), `n` = number of days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No days, one day, all zeros.

**Additional test:** `[4, 1, 1, 4]` returns `8`. **Follow-up:** days arranged in a circle, or a minimum gap of two days. Target time: 10 minutes.

### Solution 19: Tidy Up the Timetable

```js
const assert = require('node:assert/strict');

function tidyTimetable(blocks) {
  const sorted = [...blocks].sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (const [start, end] of sorted) {
    const last = merged[merged.length - 1];
    if (last && start <= last[1]) {
      last[1] = Math.max(last[1], end);
    } else {
      merged.push([start, end]);
    }
  }
  return merged;
}

assert.deepEqual(tidyTimetable([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]]);
assert.deepEqual(tidyTimetable([[1, 4], [4, 5]]), [[1, 5]]);
assert.deepEqual(tidyTimetable([]), []);
const original = [[5, 6], [1, 9]];
assert.deepEqual(tidyTimetable(original), [[1, 9]]);
assert.deepEqual(original, [[5, 6], [1, 9]]); // input not changed
console.log('Solution 19: all tests passed');
```

**Approach:** `[start, end]` pairs and "combine overlapping" is the intervals pattern: sort by start, then every block either extends the current merged block or starts a new one. The `Math.max` handles a block fully inside the current one. The pushed pair is a fresh array, so the input is never changed. Alternative: mark every time unit on a number line, which only works for small ranges.

**Dry run (`[[1, 3], [2, 6], [8, 10], [15, 18]]`):**

| block | last merged | action | merged after |
|---|---|---|---|
| [1,3] | none | push | [1,3] |
| [2,6] | [1,3] | 2 <= 3, end = 6 | [1,6] |
| [8,10] | [1,6] | 8 > 6, push | [1,6] [8,10] |
| [15,18] | [8,10] | 15 > 10, push | three blocks |

**Time complexity:** O(n log n), the sort dominates; `n` = blocks.

**Space complexity:** O(n) auxiliary for the copy and the result.

**Edge cases:** Empty list, touching blocks, one block inside another.

**Additional test:** the input array is unchanged after the call. **Follow-up:** insert one new block into an already tidy timetable in O(n), or find the free gaps. Target time: 10 minutes.

### Solution 20: Replace With the Biggest to the Right

```js
const assert = require('node:assert/strict');

function biggestToRight(values) {
  const result = new Array(values.length);
  let biggest = -1;
  for (let i = values.length - 1; i >= 0; i -= 1) {
    result[i] = biggest;
    biggest = Math.max(biggest, values[i]);
  }
  return result;
}

assert.deepEqual(biggestToRight([17, 18, 5, 4, 6, 1]), [18, 6, 6, 6, 1, -1]);
assert.deepEqual(biggestToRight([5]), [-1]);
assert.deepEqual(biggestToRight([]), []);
assert.deepEqual(biggestToRight([1, 2, 3]), [3, 3, -1]);
console.log('Solution 20: all tests passed');
```

**Approach:** The answer for each position depends only on what lies to its right, and the answer for position `i` is built from the answer for `i + 1`. So walking from the right with one running maximum replaces the O(n²) rescans. It is the simplest member of the "settle each item from the other side" family that monotonic stacks grow from. Alternative: precompute a suffix maximum array, which uses extra space for the same result.

**Dry run (`[17, 18, 5, 4, 6, 1]`, right to left):**

| i | values[i] | result[i] | biggest after |
|---|---|---|---|
| 5 | 1 | -1 | 1 |
| 4 | 6 | 1 | 6 |
| 3 | 4 | 6 | 6 |
| 2 | 5 | 6 | 6 |
| 1 | 18 | 6 | 18 |
| 0 | 17 | 18 | 18 |

**Time complexity:** O(n), one pass; `n` = number of values.

**Space complexity:** O(n) for the output, O(1) auxiliary beyond it.

**Edge cases:** Empty array, a single value.

**Additional test:** `[1, 2, 3]` returns `[3, 3, -1]`. **Follow-up:** replace with the next *strictly bigger* value to the right (Problem 07 shape). Target time: 6 minutes.

### Solution 21: Fewest Steps Through the Maze

```js
const assert = require('node:assert/strict');

function mazeSteps(maze) {
  let start = null;
  let end = null;
  for (let r = 0; r < maze.length; r += 1) {
    for (let c = 0; c < maze[r].length; c += 1) {
      if (maze[r][c] === 'S') start = [r, c];
      if (maze[r][c] === 'E') end = [r, c];
    }
  }
  const steps = maze.map((row) => row.split('').map(() => -1));
  steps[start[0]][start[1]] = 0;
  const queue = [start];
  let head = 0;
  while (head < queue.length) {
    const [r, c] = queue[head];
    head += 1;
    if (r === end[0] && c === end[1]) {
      return steps[r][c];
    }
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nr = r + dr;
      const nc = c + dc;
      const inside = nr >= 0 && nr < maze.length && nc >= 0 && nc < maze[0].length;
      if (inside && maze[nr][nc] !== '#' && steps[nr][nc] === -1) {
        steps[nr][nc] = steps[r][c] + 1;
        queue.push([nr, nc]);
      }
    }
  }
  return -1;
}

assert.equal(mazeSteps(['S.#', '..#', '#.E']), 4);
assert.equal(mazeSteps(['S#E']), -1);
assert.equal(mazeSteps(['SE']), 1);
assert.equal(mazeSteps(['S...E']), 4);
console.log('Solution 21: all tests passed');
```

**Approach:** "Fewest steps" on a map where each move costs one is BFS, with cells as vertices. Layers of the queue are cells that are 0, 1, 2, ... steps away, so the first time `E` is taken is the shortest route. Marking `steps` on push keeps every cell queued once. Alternative: DFS with a best-so-far, which tries far more routes.

**Dry run (`['S.#', '..#', '#.E']`):**

| Layer (steps) | Cells |
|---|---|
| 0 | (0,0) |
| 1 | (0,1), (1,0) |
| 2 | (1,1) |
| 3 | (2,1) |
| 4 | (2,2) = `E`, return 4 |

**Time complexity:** O(R · C), `R` rows and `C` columns.

**Space complexity:** O(R · C) for `steps` and the queue.

**Edge cases:** Exit walled off, neighbouring start and exit, one row.

**Additional test:** `['S...E']` returns `4`. **Follow-up:** print the route (store the previous cell), or let the player break one wall (a harder variant that needs a two-part state). Target time: 15 minutes.

### Solution 22: Biggest Cave

```js
const assert = require('node:assert/strict');

function biggestCave(grid) {
  const seen = grid.map((row) => row.split('').map(() => false));
  let biggest = 0;
  for (let r = 0; r < grid.length; r += 1) {
    for (let c = 0; c < grid[r].length; c += 1) {
      if (grid[r][c] === '.' && !seen[r][c]) {
        let size = 0;
        const stack = [[r, c]];
        seen[r][c] = true;
        while (stack.length > 0) {
          const [cr, cc] = stack.pop();
          size += 1;
          for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
            const nr = cr + dr;
            const nc = cc + dc;
            const inside = nr >= 0 && nr < grid.length && nc >= 0 && nc < grid[0].length;
            if (inside && grid[nr][nc] === '.' && !seen[nr][nc]) {
              seen[nr][nc] = true;
              stack.push([nr, nc]);
            }
          }
        }
        biggest = Math.max(biggest, size);
      }
    }
  }
  return biggest;
}

assert.equal(biggestCave(['..#.', '.##.', '..#.']), 5);
assert.equal(biggestCave(['##']), 0);
assert.equal(biggestCave([]), 0);
assert.equal(biggestCave(['....']), 4);
console.log('Solution 22: all tests passed');
```

**Approach:** Connected groups of cells on a grid, measured by size, is a flood fill: depth-first search that counts cells. An explicit stack replaces recursion, because 40,000 nested calls could overflow the call stack. Cells are marked seen at push time, so each is counted once. Alternative: recursive DFS (shorter code) or BFS with a queue, which gives the same size.

**Dry run (`['..#.', '.##.', '..#.']`):**

| Scan reaches | Fill result | biggest |
|---|---|---|
| (0,0) | cave of 5 cells: (0,0),(0,1),(1,0),(2,0),(2,1) | 5 |
| (0,3) | cave of 3 cells in the right column | 5 |
| all others | rock or seen | 5 |

**Time complexity:** O(R · C), each cell pushed and popped once.

**Space complexity:** O(R · C) for `seen`, and up to O(R · C) for the stack.

**Edge cases:** Empty grid, all rock, one big open grid.

**Additional test:** `['....']` returns `4`. **Follow-up:** return the cells of the biggest cave, or count caves touching the border. Target time: 12 minutes.

### Solution 23: Best Product Streak

```js
const assert = require('node:assert/strict');

function bestProduct(numbers) {
  let bigEnding = numbers[0];
  let smallEnding = numbers[0];
  let best = numbers[0];
  for (let i = 1; i < numbers.length; i += 1) {
    const n = numbers[i];
    const candidates = [n, bigEnding * n, smallEnding * n];
    bigEnding = Math.max(...candidates);
    smallEnding = Math.min(...candidates);
    best = Math.max(best, bigEnding);
  }
  return best;
}

assert.equal(bestProduct([2, 3, -2, 4]), 6);
assert.equal(bestProduct([-2, 3, -4]), 24);
assert.equal(bestProduct([-2, 0, -1]), 0);
assert.equal(bestProduct([-3]), -3);
console.log('Solution 23: all tests passed');
```

**Approach:** "Best run" resembles the max-sum run problem, where one running value is enough, which is a DP state of "best run ending here". With products, a negative number swaps big and small, so two states are needed: the largest and the smallest product of a run ending at this number. Each number either starts a new run or extends one of the two. Alternative: try every run, O(n²).

**Dry run (`[2, 3, -2, 4]`):**

| n | bigEnding | smallEnding | best |
|---|---|---|---|
| 2 | 2 | 2 | 2 |
| 3 | 6 | 3 | 6 |
| -2 | -2 | -12 | 6 |
| 4 | 4 | -48 | 6 |

**Time complexity:** O(n), `n` = number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single negative number, zeros reset the runs, an even count of negatives.

**Additional test:** `[-2, 0, -1]` returns `0`. **Follow-up:** return the start and end of the best run, or do the same for sums with a length limit. Target time: 15 minutes.

### Solution 24: Cut Ribbon for Most Pieces

```js
const assert = require('node:assert/strict');

function mostPieces(length, sizes) {
  const pieces = new Array(length + 1).fill(-Infinity);
  pieces[0] = 0;
  for (let total = 1; total <= length; total += 1) {
    for (const size of sizes) {
      if (size <= total && pieces[total - size] + 1 > pieces[total]) {
        pieces[total] = pieces[total - size] + 1;
      }
    }
  }
  return pieces[length] === -Infinity ? -1 : pieces[length];
}

assert.equal(mostPieces(7, [2, 3]), 3);
assert.equal(mostPieces(5, [2]), -1);
assert.equal(mostPieces(4, [1, 3]), 4);
assert.equal(mostPieces(0, [2]), 0);
console.log('Solution 24: all tests passed');
```

**Approach:** "Largest count" with an exact total and unlimited reuse of sizes is the unbounded DP shape, the mirror of Problem 05 (fewest). `pieces[total]` is the best count for that length, and `-Infinity` marks "impossible" so that impossible plus one stays impossible. Greedy (largest piece first) is wrong, because small pieces give more pieces. Alternative: BFS or backtracking over remaining length, much slower.

**Dry run (`length = 7`, sizes `[2, 3]`):**

| total | best count | reason |
|---|---|---|
| 1 | impossible | no size fits |
| 2, 3 | 1, 1 | one piece |
| 4 | 2 | 2 + 2 |
| 5 | 2 | 2 + 3 |
| 6 | 3 | 2 + 2 + 2 |
| 7 | 3 | 2 + 2 + 3 |

**Time complexity:** O(length · k), `k` = number of sizes.

**Space complexity:** O(length) for the table.

**Edge cases:** Length 0 gives 0; no size fits gives `-1`.

**Additional test:** `mostPieces(4, [1, 3])` returns `4`. **Follow-up:** count the number of different cuts, or require at least 2 pieces. Target time: 12 minutes.

### Solution 25: Count Seatings Without Neighbours

```js
const assert = require('node:assert/strict');

function countSeatings(n) {
  const used = new Array(n + 1).fill(false);
  let count = 0;
  function place(previous, placed) {
    if (placed === n) {
      count += 1;
      return;
    }
    for (let guest = 1; guest <= n; guest += 1) {
      const clash = previous !== null && Math.abs(guest - previous) === 1;
      if (!used[guest] && !clash) {
        used[guest] = true;
        place(guest, placed + 1);
        used[guest] = false;
      }
    }
  }
  place(null, 0);
  return count;
}

assert.equal(countSeatings(4), 2);
assert.equal(countSeatings(3), 0);
assert.equal(countSeatings(1), 1);
assert.equal(countSeatings(5), 14);
assert.equal(countSeatings(6), 90);
console.log('Solution 25: all tests passed');
```

**Approach:** "Count every arrangement" with `n <= 9` (at most 362,880 orders) and a rule that can be checked seat by seat is backtracking. The rule is tested before a guest is seated, so a bad branch dies at once (pruning). `used` is switched back after the recursive call, which is the undo step. Alternative: generate all orders and filter, which does the same checks without early cuts.

**Dry run (`n = 4`):**

| First guest | What follows | Result |
|---|---|---|
| 1 | 3 or 4 first, then every remaining guest clashes | dead ends |
| 2 | 4, then 1, then 3 | complete: `2 4 1 3` |
| 3 | 1, then 4, then 2 | complete: `3 1 4 2` |
| 4 | 1 or 2 first, then clashes | dead ends |

**Time complexity:** O(n!) worst case, `n` = guests; pruning cuts most of it.

**Space complexity:** O(n) auxiliary for `used` and the recursion.

**Edge cases:** `n = 1` has one seating, `n = 2` and `n = 3` have none.

**Additional test:** `countSeatings(5)` returns `14`. **Follow-up:** return one valid row, or change the rule to "differ by at most 2". Target time: 15 minutes.

### Solution 26: Quickest Finish for Paint Crews

```js
const assert = require('node:assert/strict');

function quickestFinish(crews, walls) {
  function wallsDone(minutes) {
    let total = 0;
    for (const crew of crews) {
      total += Math.floor(minutes / crew);
    }
    return total;
  }
  let low = 1;
  let high = Math.min(...crews) * walls;
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (wallsDone(mid) >= walls) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(quickestFinish([2, 3], 6), 8);
assert.equal(quickestFinish([5], 1), 5);
assert.equal(quickestFinish([1, 1, 1], 7), 3);
assert.equal(quickestFinish([4, 2], 3), 4);
console.log('Solution 26: all tests passed');
```

**Approach:** "Fewest minutes that are enough" has a counting test: given `minutes`, count the finished walls. More minutes never means fewer walls, so the test reads no, no, yes, yes: binary search on the answer. The upper bound is the fastest crew working alone. Alternative: simulate minute by minute, which is too slow when `walls` is a billion.

**Dry run (`[2, 3]`, 6 walls):**

| low | high | mid | walls done | next |
|---|---|---|---|---|
| 1 | 12 | 6 | 3 + 2 = 5 | low = 7 |
| 7 | 12 | 9 | 4 + 3 = 7 | high = 9 |
| 7 | 9 | 8 | 4 + 2 = 6 | high = 8 |
| 7 | 8 | 7 | 3 + 2 = 5 | low = 8 |

**Time complexity:** O(k · log(min · walls)), `k` = number of crews.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One crew; many identical crews.

**Additional test:** `quickestFinish([4, 2], 3)` returns `4`. **Follow-up:** crews that need a rest between walls, or the least number of crews for a deadline. Target time: 15 minutes.

### Solution 27: Lifeboat Pairs

```js
const assert = require('node:assert/strict');

function fewestBoats(weights, limit) {
  const sorted = [...weights].sort((a, b) => a - b);
  let light = 0;
  let heavy = sorted.length - 1;
  let boats = 0;
  while (light <= heavy) {
    if (sorted[light] + sorted[heavy] <= limit) {
      light += 1;
    }
    heavy -= 1;
    boats += 1;
  }
  return boats;
}

assert.equal(fewestBoats([3, 2, 2, 1], 3), 3);
assert.equal(fewestBoats([1, 2], 3), 1);
assert.equal(fewestBoats([3, 5, 3, 4], 5), 4);
assert.equal(fewestBoats([], 5), 0);
console.log('Solution 27: all tests passed');
```

**Approach:** Pairs with a limit and a "fewest" goal after sorting is a greedy two-ended choice. The heaviest person is the hardest to place, and if even the lightest partner is too heavy, nobody fits with them, so they go alone. If the lightest fits, taking them together is never worse. Alternative: DP over subsets, which is far more work for the same answer.

**Dry run (`[3, 2, 2, 1]`, limit 3, sorted `[1, 2, 2, 3]`):**

| light | heavy | pair sum | action | boats |
|---|---|---|---|---|
| 0 (1) | 3 (3) | 4 > 3 | heavy alone | 1 |
| 0 (1) | 2 (2) | 3 fits | both go | 2 |
| 1 (2) | 1 (2) | 4 > 3 | alone | 3 |
| 2 | 0 | | stop | 3 |

**Time complexity:** O(n log n), sort plus one pass; `n` = people.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No people, one person, everyone heavy.

**Additional test:** `fewestBoats([3, 5, 3, 4], 5)` returns `4`. **Follow-up:** boats carry three people (greedy needs more care), or return which people share a boat. Target time: 10 minutes.

### Solution 28: Fewest Rooms for the Talks

```js
const assert = require('node:assert/strict');

function roomsNeeded(talks) {
  const starts = talks.map((talk) => talk[0]).sort((a, b) => a - b);
  const ends = talks.map((talk) => talk[1]).sort((a, b) => a - b);
  let endIndex = 0;
  let rooms = 0;
  for (const start of starts) {
    if (start >= ends[endIndex]) {
      endIndex += 1;
    } else {
      rooms += 1;
    }
  }
  return rooms;
}

assert.equal(roomsNeeded([[0, 30], [5, 10], [15, 20]]), 2);
assert.equal(roomsNeeded([[7, 10], [2, 4]]), 1);
assert.equal(roomsNeeded([]), 0);
assert.equal(roomsNeeded([[1, 2], [1, 2], [1, 2]]), 3);
console.log('Solution 28: all tests passed');
```

**Approach:** Overlapping ranges and "how many at the same time" is the intervals pattern, answered by sweeping through sorted starts and sorted ends. Each start either reuses a room freed by the earliest unused end, or needs a new room. Sorting starts and ends separately is safe because only the counts matter, not which talk uses which room. Alternative: sort talks by start and keep a min-heap of end times.

**Dry run (starts `0, 5, 15`; ends `10, 20, 30`):**

| start | earliest unused end | action | rooms |
|---|---|---|---|
| 0 | 10 | 0 < 10, new room | 1 |
| 5 | 10 | 5 < 10, new room | 2 |
| 15 | 10 | 15 >= 10, reuse, end pointer moves | 2 |

**Time complexity:** O(n log n), `n` = talks.

**Space complexity:** O(n) auxiliary for the two sorted arrays.

**Edge cases:** No talks, identical talks, back-to-back talks (share a room).

**Additional test:** three identical talks need `3` rooms. **Follow-up:** report which room each talk uses, or add a cleaning gap between talks. Target time: 15 minutes.

### Solution 29: Colliding Rocks

```js
const assert = require('node:assert/strict');

function survivingRocks(rocks) {
  const stack = [];
  for (const rock of rocks) {
    let alive = true;
    while (alive && rock < 0 && stack.length > 0 && stack[stack.length - 1] > 0) {
      const top = stack[stack.length - 1];
      if (top < -rock) {
        stack.pop();
      } else {
        if (top === -rock) {
          stack.pop();
        }
        alive = false;
      }
    }
    if (alive) {
      stack.push(rock);
    }
  }
  return stack;
}

assert.deepEqual(survivingRocks([5, 10, -5]), [5, 10]);
assert.deepEqual(survivingRocks([8, -8]), []);
assert.deepEqual(survivingRocks([10, 2, -5]), [10]);
assert.deepEqual(survivingRocks([-2, -1, 1, 2]), [-2, -1, 1, 2]);
console.log('Solution 29: all tests passed');
```

**Approach:** Items that cancel against the most recent survivor, where only the newest one can be hit, is a stack. A collision happens only when the top is moving right and the newcomer is moving left. A smaller top is popped and the newcomer keeps going, so the `while` repeats. Each rock is pushed and popped at most once. Alternative: repeatedly rescan the list for a colliding pair, O(n²).

**Dry run (`[10, 2, -5]`):**

| rock | action | stack |
|---|---|---|
| 10 | push | [10] |
| 2 | push (same direction) | [10, 2] |
| -5 | top 2 < 5, pop 2 | [10] |
| -5 | top 10 > 5, new rock destroyed | [10] |

**Time complexity:** O(n), `n` = rocks.

**Space complexity:** O(n) for the stack.

**Edge cases:** Equal sizes (both vanish), all moving apart, empty input.

**Additional test:** `[-2, -1, 1, 2]` loses nothing. **Follow-up:** count the collisions, or let the survivor of an equal collision be the left-moving rock. Target time: 15 minutes.

### Solution 30: Fence Length Around Land

```js
const assert = require('node:assert/strict');

function fenceLength(grid) {
  let fence = 0;
  for (let r = 0; r < grid.length; r += 1) {
    for (let c = 0; c < grid[r].length; c += 1) {
      if (grid[r][c] === 'L') {
        for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
          const nr = r + dr;
          const nc = c + dc;
          const insideLand = nr >= 0 && nr < grid.length &&
            nc >= 0 && nc < grid[nr].length && grid[nr][nc] === 'L';
          if (!insideLand) {
            fence += 1;
          }
        }
      }
    }
  }
  return fence;
}

assert.equal(fenceLength(['.L..', 'LLL.', '.L..']), 12);
assert.equal(fenceLength(['L']), 4);
assert.equal(fenceLength([]), 0);
assert.equal(fenceLength(['LL']), 6);
console.log('Solution 30: all tests passed');
```

**Approach:** A grid question about neighbours of each cell is matrix traversal with a direction list. Each land cell contributes one unit per side whose neighbour is water or off the map, so no search is needed, only a local look at four neighbours. Alternative: count `4 * land cells` and subtract `2` for every pair of touching land cells.

**Dry run (`['.L..', 'LLL.', '.L..']`):**

| Land cell | Sides needing fence | Total so far |
|---|---|---|
| (0,1) | up, left, right | 3 |
| (1,0) | up, left, down | 6 |
| (1,1) | none, all four are land | 6 |
| (1,2) | up, right, down | 9 |
| (2,1) | left, right, down | 12 |

**Time complexity:** O(R · C), `R` rows, `C` columns.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty grid, a single cell, all water.

**Additional test:** `['LL']` returns `6`. **Follow-up:** count only the outer boundary (ignore lakes inside), which needs a flood fill. Target time: 10 minutes.

### Solution 31: Days Until All Fruit Is Ruined

```js
const assert = require('node:assert/strict');

function daysUntilAllRuined(grid) {
  const board = grid.map((row) => row.split(''));
  let current = [];
  let fresh = 0;
  for (let r = 0; r < board.length; r += 1) {
    for (let c = 0; c < board[r].length; c += 1) {
      if (board[r][c] === 'R') current.push([r, c]);
      if (board[r][c] === 'F') fresh += 1;
    }
  }
  let days = 0;
  while (current.length > 0 && fresh > 0) {
    const next = [];
    for (const [r, c] of current) {
      for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const nr = r + dr;
        const nc = c + dc;
        if (nr >= 0 && nr < board.length && nc >= 0 && nc < board[0].length &&
            board[nr][nc] === 'F') {
          board[nr][nc] = 'R';
          fresh -= 1;
          next.push([nr, nc]);
        }
      }
    }
    current = next;
    days += 1;
  }
  return fresh === 0 ? days : -1;
}

assert.equal(daysUntilAllRuined(['RFF', 'FF.', '.FF']), 4);
assert.equal(daysUntilAllRuined(['RF.', '..F']), -1);
assert.equal(daysUntilAllRuined(['R']), 0);
assert.equal(daysUntilAllRuined(['F']), -1);
assert.equal(daysUntilAllRuined([]), 0);
console.log('Solution 31: all tests passed');
```

**Approach:** Something that spreads one step per day, from several sources at once, and asks "how many days" is BFS where the whole queue starts with every source (multi-source BFS). Processing the queue one layer at a time makes each layer one day. Alternative: run a separate BFS from each rotten fruit and take the earliest, which repeats work.

**Dry run (`['RFF', 'FF.', '.FF']`):**

| Day | Newly rotten | Fresh left |
|---|---|---|
| 0 | start `R` at (0,0) | 6 |
| 1 | (0,1), (1,0) | 4 |
| 2 | (0,2), (1,1) | 2 |
| 3 | (2,1) | 1 |
| 4 | (2,2) | 0, return 4 |

**Time complexity:** O(R · C), each cell turns rotten at most once.

**Space complexity:** O(R · C) for the working copy and the layers.

**Edge cases:** No fresh fruit (0), no rotten fruit with fresh fruit (-1), blocked fruit.

**Additional test:** `['F']` returns `-1`. **Follow-up:** also report the day each fruit rots, or let a rotten fruit spread diagonally. Target time: 20 minutes.

### Solution 32: Can Every Task Finish

```js
const assert = require('node:assert/strict');

function canFinishAll(taskCount, needs) {
  const waitingOn = new Array(taskCount).fill(0);
  const unlocks = Array.from({ length: taskCount }, () => []);
  for (const [task, prerequisite] of needs) {
    waitingOn[task] += 1;
    unlocks[prerequisite].push(task);
  }
  const ready = [];
  for (let task = 0; task < taskCount; task += 1) {
    if (waitingOn[task] === 0) {
      ready.push(task);
    }
  }
  let head = 0;
  while (head < ready.length) {
    const task = ready[head];
    head += 1;
    for (const next of unlocks[task]) {
      waitingOn[next] -= 1;
      if (waitingOn[next] === 0) {
        ready.push(next);
      }
    }
  }
  return ready.length === taskCount;
}

assert.equal(canFinishAll(2, [[1, 0]]), true);
assert.equal(canFinishAll(2, [[1, 0], [0, 1]]), false);
assert.equal(canFinishAll(3, []), true);
assert.equal(canFinishAll(4, [[1, 0], [2, 1], [3, 2]]), true);
assert.equal(canFinishAll(3, [[0, 0]]), false);
console.log('Solution 32: all tests passed');
```

**Approach:** "A before B" rules form a directed graph, and an order exists exactly when the graph has no cycle. The queue method (often called Kahn's algorithm) starts from tasks that wait for nothing and repeatedly unlocks others. A task in a cycle never reaches zero waiting, so the number of tasks that got ready is less than `taskCount`. Alternative: DFS with three marks (unseen, in progress, done) that detects a back edge.

**Dry run (`taskCount = 3`, `needs = [[1, 0], [2, 1]]`):**

| Step | Task taken | Unlocked | ready list |
|---|---|---|---|
| start | | | [0] |
| 1 | 0 | task 1 reaches 0 waiting | [0, 1] |
| 2 | 1 | task 2 reaches 0 waiting | [0, 1, 2] |
| 3 | 2 | none | length 3, return `true` |

**Time complexity:** O(T + P), `T` tasks and `P` pairs.

**Space complexity:** O(T + P) for the lists.

**Edge cases:** No pairs, a task needing itself, two separate chains.

**Additional test:** `[[0, 0]]` (a task needs itself) returns `false`. **Follow-up:** return one valid order (the `ready` list is one), or report which tasks are stuck. Target time: 20 minutes.

### Solution 33: Open Every Room

```js
const assert = require('node:assert/strict');

function canOpenAll(keys) {
  const opened = new Array(keys.length).fill(false);
  const stack = [0];
  opened[0] = true;
  let count = 0;
  while (stack.length > 0) {
    const room = stack.pop();
    count += 1;
    for (const key of keys[room]) {
      if (!opened[key]) {
        opened[key] = true;
        stack.push(key);
      }
    }
  }
  return count === keys.length;
}

assert.equal(canOpenAll([[1], [2], [3], []]), true);
assert.equal(canOpenAll([[1, 3], [3, 0, 1], [2], [0]]), false);
assert.equal(canOpenAll([[]]), true);
assert.equal(canOpenAll([[2], [], [1]]), true);
console.log('Solution 33: all tests passed');
```

**Approach:** "Can I reach everything" where each room gives access to others is graph reachability: rooms are vertices and keys are directed edges. A depth-first walk from room 0, marking rooms when they are first unlocked, reaches exactly the rooms that can be opened. Counting the visited rooms answers the question. Alternative: BFS with a queue, which gives the same reachable set.

**Dry run (`[[1], [2], [3], []]`):**

| Pop | Keys found | New rooms pushed | count |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 1 | 2 | 2 | 2 |
| 2 | 3 | 3 | 3 |
| 3 | none | none | 4, equals 4 rooms |

**Time complexity:** O(n + k), `n` rooms and `k` keys in total.

**Space complexity:** O(n) auxiliary for `opened` and the stack.

**Edge cases:** One room, a key to an already opened room, a key loop.

**Additional test:** `[[2], [], [1]]` returns `true`. **Follow-up:** return which rooms stay locked, or the fewest rooms you must enter to open all. Target time: 12 minutes.

### Solution 34: Longest Mirror Word Inside

```js
const assert = require('node:assert/strict');

function longestMirror(text) {
  let bestStart = 0;
  let bestLength = text.length === 0 ? 0 : 1;
  function expand(left, right) {
    while (left >= 0 && right < text.length && text[left] === text[right]) {
      left -= 1;
      right += 1;
    }
    const length = right - left - 1;
    if (length > bestLength) {
      bestLength = length;
      bestStart = left + 1;
    }
  }
  for (let centre = 0; centre < text.length; centre += 1) {
    expand(centre, centre);
    expand(centre, centre + 1);
  }
  return text.slice(bestStart, bestStart + bestLength);
}

assert.equal(longestMirror('babad'), 'bab');
assert.equal(longestMirror('cbbd'), 'bb');
assert.equal(longestMirror('a'), 'a');
assert.equal(longestMirror(''), '');
assert.equal(longestMirror('abcde'), 'a'); // first on ties
console.log('Solution 34: all tests passed');
```

**Approach:** "Longest symmetric piece" can be answered by DP over all substrings, but the symmetric shape suggests growing outwards from each possible centre (a letter for odd lengths, a gap for even lengths). Each expansion stops at the first mismatch. With `n <= 1000`, O(n²) is fine. Alternative: a DP table `isMirror[i][j]` filled by length, which needs O(n²) space.

**Dry run (`'babad'`):**

| centre | odd expansion | even expansion | best so far |
|---|---|---|---|
| 0 (b) | `b` | none | `b` (start 0) |
| 1 (a) | `bab` | none | `bab` |
| 2 (b) | `aba` (not longer) | none | `bab` |
| 3 (a) | `a` | none | `bab` |
| 4 (d) | `d` | none | `bab` |

**Time complexity:** O(n²), `n` = text length (2n centres, each expands up to n/2 steps).

**Space complexity:** O(1) auxiliary besides the returned slice.

**Edge cases:** Empty text, all different letters (first letter), the whole text is a mirror.

**Additional test:** `'abcde'` returns `'a'`. **Follow-up:** count all mirror substrings, or do it in O(n) (a specialised algorithm, beyond this topic). Target time: 20 minutes.

### Solution 35: Paint the Row Cheaply

```js
const assert = require('node:assert/strict');

function cheapestPaint(costs) {
  let previous = [0, 0, 0];
  for (const [red, green, blue] of costs) {
    previous = [
      red + Math.min(previous[1], previous[2]),
      green + Math.min(previous[0], previous[2]),
      blue + Math.min(previous[0], previous[1]),
    ];
  }
  return Math.min(...previous);
}

assert.equal(cheapestPaint([[17, 2, 17], [16, 16, 5], [14, 3, 19]]), 10);
assert.equal(cheapestPaint([[1, 2, 3]]), 1);
assert.equal(cheapestPaint([]), 0);
assert.equal(cheapestPaint([[5, 5, 5], [5, 5, 5]]), 10);
console.log('Solution 35: all tests passed');
```

**Approach:** "Lowest total" where each house's options depend only on the previous house's colour is DP with a three-value state: the best total so far if the last house is red, green or blue. A colour at house `i` may follow either of the other two colours at house `i - 1`. Greedy (cheapest colour each time) fails, because a cheap choice can force an expensive neighbour. Alternative: memoised recursion on `(house, last colour)`.

**Dry run (the example):**

| house | red | green | blue |
|---|---|---|---|
| 0 | 17 | 2 | 17 |
| 1 | 16 + min(2, 17) = 18 | 16 + min(17, 17) = 33 | 5 + min(17, 2) = 7 |
| 2 | 14 + min(33, 7) = 21 | 3 + min(18, 7) = 10 | 19 + min(18, 33) = 37 |

The answer is `min(21, 10, 37) = 10`.

**Time complexity:** O(n), `n` = houses.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No houses (0), one house, all costs equal.

**Additional test:** two houses costing `[5, 5, 5]` each give `10`. **Follow-up:** `k` colours instead of three (track the two smallest previous totals), or rebuild the colours used. Target time: 15 minutes.

### Solution 36: Best Gold Trail

```js
const assert = require('node:assert/strict');

function bestGold(grid) {
  function walk(r, c) {
    const outside = r < 0 || r >= grid.length || c < 0 || c >= grid[0].length;
    if (outside || grid[r][c] === 0) {
      return 0;
    }
    const gold = grid[r][c];
    grid[r][c] = 0; // choose: this cell is used on the current trail
    let bestNext = 0;
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      bestNext = Math.max(bestNext, walk(r + dr, c + dc));
    }
    grid[r][c] = gold; // undo
    return gold + bestNext;
  }
  let best = 0;
  for (let r = 0; r < grid.length; r += 1) {
    for (let c = 0; c < grid[r].length; c += 1) {
      best = Math.max(best, walk(r, c));
    }
  }
  return best;
}

assert.equal(bestGold([[0, 6, 0], [5, 8, 7], [0, 9, 0]]), 24);
assert.equal(bestGold([[0]]), 0);
assert.equal(bestGold([[1, 0, 7], [2, 0, 6], [3, 4, 5], [0, 3, 0], [9, 0, 20]]), 28);
const grid = [[0, 6, 0], [5, 8, 7], [0, 9, 0]];
bestGold(grid);
assert.deepEqual(grid, [[0, 6, 0], [5, 8, 7], [0, 9, 0]]); // restored
console.log('Solution 36: all tests passed');
```

**Approach:** "No cell twice on one trail" and "best over every possible trail" with at most 25 gold cells is backtracking on a grid: choose a cell, explore four directions, undo. Setting the cell to 0 doubles as the visited mark, and restoring it lets other trails reuse the cell. Greedy fails because a rich neighbour can lead into a dead end. Alternative: a separate `visited` grid, which leaves the input untouched while running.

**Dry run (start at the 9 in `[[0, 6, 0], [5, 8, 7], [0, 9, 0]]`):**

| Step | Cell | Action | Result |
|---|---|---|---|
| 1 | 9 | take 9, only 8 is open | go to 8 |
| 2 | 8 | take 8, try 6, 5, 7 | each is a dead end |
| 3 | 7, 6, 5 | return 7, 6, 5 | best next is 7 |
| 4 | back at 8 | restore 8 | returns 8 + 7 = 15 |
| 5 | back at 9 | restore 9 | returns 9 + 15 = 24 |

**Time complexity:** O(G · 3^G) worst case, `G` = number of gold cells (each step has at most 3 new directions).

**Space complexity:** O(G) auxiliary for the recursion.

**Edge cases:** All zeros, a single gold cell, an empty grid.

**Additional test:** the 5-row mine returns `28`, and the grid is restored afterwards. **Follow-up:** return the trail itself, or allow revisiting cells without collecting again. Target time: 20 minutes.

### Solution 37: Find Book on a Rotated Shelf

```js
const assert = require('node:assert/strict');

function findOnShelf(shelf, target) {
  let low = 0;
  let high = shelf.length - 1;
  while (low <= high) {
    const mid = Math.floor((low + high) / 2);
    if (shelf[mid] === target) {
      return mid;
    }
    if (shelf[low] <= shelf[mid]) {
      if (shelf[low] <= target && target < shelf[mid]) {
        high = mid - 1;
      } else {
        low = mid + 1;
      }
    } else if (shelf[mid] < target && target <= shelf[high]) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findOnShelf([4, 5, 6, 7, 0, 1, 2], 0), 4);
assert.equal(findOnShelf([4, 5, 6, 7, 0, 1, 2], 3), -1);
assert.equal(findOnShelf([1], 1), 0);
assert.equal(findOnShelf([], 5), -1);
assert.equal(findOnShelf([3, 1], 1), 1);
console.log('Solution 37: all tests passed');
```

**Approach:** A sorted list in disguise and a log-time requirement call for binary search, with one extra step: whichever half you cut is always sorted on at least one side. Find the sorted half, check whether the target lies in its range, and keep that half or the other. Alternative: first find the rotation point (Problem 16), then run an ordinary binary search on the right part.

**Dry run (`[4, 5, 6, 7, 0, 1, 2]`, target 0):**

| low | high | mid (value) | sorted half | action |
|---|---|---|---|---|
| 0 | 6 | 3 (7) | left (4 <= 7), 0 not in [4, 7) | low = 4 |
| 4 | 6 | 5 (1) | left (0 <= 1), 0 in [0, 1) | high = 4 |
| 4 | 4 | 4 (0) | found | return 4 |

**Time complexity:** O(log n), `n` = books.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty shelf, one book, two books, target at either end.

**Additional test:** `findOnShelf([3, 1], 1)` returns `1`. **Follow-up:** allow duplicates (some steps cannot decide, worst case O(n)). Target time: 20 minutes.

### Solution 38: Fewest Slots With Cooldown

```js
const assert = require('node:assert/strict');

function fewestSlots(tasks, cooldown) {
  const counts = new Map();
  for (const task of tasks) {
    counts.set(task, (counts.get(task) || 0) + 1);
  }
  let maxCount = 0;
  for (const count of counts.values()) {
    maxCount = Math.max(maxCount, count);
  }
  let withMax = 0;
  for (const count of counts.values()) {
    if (count === maxCount) {
      withMax += 1;
    }
  }
  const frame = (maxCount - 1) * (cooldown + 1) + withMax;
  return Math.max(tasks.length, frame);
}

assert.equal(fewestSlots(['A', 'A', 'A', 'B', 'B', 'B'], 2), 8);
assert.equal(fewestSlots(['A', 'A', 'A', 'B', 'B', 'B'], 0), 6);
assert.equal(fewestSlots(['A'], 5), 1);
assert.equal(fewestSlots(['A', 'A'], 2), 4);
assert.equal(fewestSlots([], 3), 0);
console.log('Solution 38: all tests passed');
```

**Approach:** Scheduling where the most frequent task is the bottleneck is greedy by counts: lay out the most frequent task with `cooldown` gaps, which creates a frame, and fit all other tasks into the gaps. If there are more tasks than the frame has room for, no idle time is needed and the answer is the task count. Alternative: simulate with a max-heap of counts, picking the biggest available task each slot.

**Dry run (A three times, B three times, cooldown 2):**

| Step | Value |
|---|---|
| counts | A: 3, B: 3 |
| `maxCount` | 3 |
| `withMax` | 2 (A and B) |
| frame | (3 - 1) * 3 + 2 = 8 |
| tasks | 6, so the answer is `max(6, 8)` = 8 |

**Time complexity:** O(n), `n` = number of tasks.

**Space complexity:** O(d) for the counts, `d` = distinct tasks.

**Edge cases:** No tasks, cooldown 0, one task type.

**Additional test:** `fewestSlots(['A', 'A'], 2)` returns `4` (`A _ _ A`). **Follow-up:** print one valid schedule (use the heap simulation). Target time: 20 minutes.

### Solution 39: Bus Seats Along the Route

```js
const assert = require('node:assert/strict');

function canCarryAll(trips, seats) {
  let lastStop = 0;
  for (const trip of trips) {
    lastStop = Math.max(lastStop, trip[2]);
  }
  const change = new Array(lastStop + 1).fill(0);
  for (const [people, from, to] of trips) {
    change[from] += people;
    change[to] -= people;
  }
  let onBoard = 0;
  for (const delta of change) {
    onBoard += delta;
    if (onBoard > seats) {
      return false;
    }
  }
  return true;
}

assert.equal(canCarryAll([[2, 1, 5], [3, 3, 7]], 4), false);
assert.equal(canCarryAll([[2, 1, 5], [3, 3, 7]], 5), true);
assert.equal(canCarryAll([], 1), true);
assert.equal(canCarryAll([[2, 1, 5], [3, 5, 7]], 3), true);
console.log('Solution 39: all tests passed');
```

**Approach:** Ranges that add a load to every point inside them are intervals, handled with a difference array: add at the start, subtract at the end, then one running sum gives the load after each stop. Because the leaving amount sits at the same index as the boarding amount at that stop, they cancel before the check, matching "leave before board". Alternative: add the people to every stop of the range, O(trips · stops).

**Dry run (`[[2, 1, 5], [3, 3, 7]]`, 4 seats):**

| Stop | change | onBoard | over 4? |
|---|---|---|---|
| 0 | 0 | 0 | no |
| 1 | +2 | 2 | no |
| 3 | +3 | 5 | yes, return `false` |

**Time complexity:** O(T + S), `T` trips and `S` stops.

**Space complexity:** O(S) for the change array.

**Edge cases:** No trips, trips that touch at one stop, a trip with more people than seats.

**Additional test:** the touching trips `[[2, 1, 5], [3, 5, 7]]` with 3 seats return `true`. **Follow-up:** report the first stop that overflows, or the most people ever aboard. Target time: 15 minutes.

### Solution 40: Row Smallest, Column Largest

```js
const assert = require('node:assert/strict');

function luckyNumbers(grid) {
  if (grid.length === 0) {
    return [];
  }
  const rowMin = grid.map((row) => Math.min(...row));
  const colMax = grid[0].map((_, c) => Math.max(...grid.map((row) => row[c])));
  const lucky = [];
  for (let r = 0; r < grid.length; r += 1) {
    for (let c = 0; c < grid[r].length; c += 1) {
      if (grid[r][c] === rowMin[r] && grid[r][c] === colMax[c]) {
        lucky.push(grid[r][c]);
      }
    }
  }
  return lucky.sort((a, b) => a - b);
}

assert.deepEqual(luckyNumbers([[3, 7, 8], [9, 11, 13], [15, 16, 17]]), [15]);
assert.deepEqual(luckyNumbers([[7, 8], [1, 2]]), [7]);
assert.deepEqual(luckyNumbers([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]), [12]);
assert.deepEqual(luckyNumbers([]), []);
console.log('Solution 40: all tests passed');
```

**Approach:** A grid question about rows and columns is matrix traversal. Looking along a row and a column for every cell repeats work, so compute each row minimum and column maximum once, then test each cell against two stored numbers. Alternative: only test row minimums (one per row) against their column, which skips most cells.

**Dry run (`[[3, 7, 8], [9, 11, 13], [15, 16, 17]]`):**

| Line | Value |
|---|---|
| `rowMin` | [3, 9, 15] |
| `colMax` | [15, 16, 17] |
| cell 3 at column 0 | 3 equals row min, column max is 15: no |
| cell 9 at column 0 | 9 equals row min, column max is 15: no |
| cell 15 at column 0 | equals both: lucky |

**Time complexity:** O(R · C), `R` rows and `C` columns.

**Space complexity:** O(R + C) for the two helper arrays.

**Edge cases:** Empty grid, one row, one column, no lucky number.

**Additional test:** the 3 by 4 grid returns `[12]`. **Follow-up:** allow repeated numbers, or find the saddle point of a large sorted matrix. Target time: 10 minutes.

### Solution 41: Spread the Tents Apart

```js
const assert = require('node:assert/strict');

function canPlace(sorted, tents, gap) {
  let placed = 1;
  let last = sorted[0];
  for (const spot of sorted) {
    if (spot - last >= gap) {
      placed += 1;
      last = spot;
    }
  }
  return placed >= tents;
}

function widestTentGap(spots, tents) {
  const sorted = [...spots].sort((a, b) => a - b);
  let low = 1;
  let high = sorted[sorted.length - 1] - sorted[0];
  while (low < high) {
    const mid = Math.ceil((low + high) / 2);
    if (canPlace(sorted, tents, mid)) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(widestTentGap([1, 2, 3, 4, 7], 3), 3);
assert.equal(widestTentGap([1, 2], 2), 1);
assert.equal(widestTentGap([5, 4, 3, 2, 1, 1000000000], 2), 999999999);
assert.equal(widestTentGap([1, 3, 5, 7], 4), 2);
console.log('Solution 41: all tests passed');
```

**Approach:** "Largest smallest distance" is a maximise-the-minimum question. Given a gap `g`, a greedy scan (take the first spot, then every spot at least `g` beyond the last tent) tells whether `tents` tents fit, and a bigger gap never fits more, so the test reads yes, yes, no, no. That is binary search on the answer with a greedy check. The `ceil` in `mid` stops the loop when `low = mid` would not move. Alternative: try every gap from 1 upwards, too slow for gaps near a billion.

**Dry run (`[1, 2, 3, 4, 7]`, 3 tents):**

| low | high | mid | tents placed | next |
|---|---|---|---|---|
| 1 | 6 | 4 | 1 and 7: 2 | high = 3 |
| 1 | 3 | 2 | 1, 3, 7: 3 | low = 2 |
| 2 | 3 | 3 | 1, 4, 7: 3 | low = 3 |

**Time complexity:** O(n log n + n log D), `n` spots, `D` the span of positions.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Exactly two spots, tents equal to spots (the smallest neighbour gap).

**Additional test:** `[1, 3, 5, 7]` with 4 tents gives `2`. **Follow-up:** the mirror problem of minimising the largest gap, or placing tents on any real position. Target time: 25 minutes.

### Solution 42: Shortest Bridge Between Lands

```js
const assert = require('node:assert/strict');

function shortestBridge(grid) {
  const board = grid.map((row) => row.split(''));
  const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
  const inside = (r, c) => r >= 0 && r < board.length && c >= 0 && c < board[0].length;

  function firstLand() {
    for (let r = 0; r < board.length; r += 1) {
      for (let c = 0; c < board[r].length; c += 1) {
        if (board[r][c] === 'L') return [r, c];
      }
    }
    return null;
  }

  let frontier = [];
  const stack = [firstLand()];
  board[stack[0][0]][stack[0][1]] = 'X';
  while (stack.length > 0) {
    const [r, c] = stack.pop();
    frontier.push([r, c]);
    for (const [dr, dc] of dirs) {
      if (inside(r + dr, c + dc) && board[r + dr][c + dc] === 'L') {
        board[r + dr][c + dc] = 'X';
        stack.push([r + dr, c + dc]);
      }
    }
  }

  let flips = 0;
  while (frontier.length > 0) {
    const next = [];
    for (const [r, c] of frontier) {
      for (const [dr, dc] of dirs) {
        const nr = r + dr;
        const nc = c + dc;
        if (inside(nr, nc) && board[nr][nc] === 'L') return flips;
        if (inside(nr, nc) && board[nr][nc] === '.') {
          board[nr][nc] = 'X';
          next.push([nr, nc]);
        }
      }
    }
    frontier = next;
    flips += 1;
  }
  return -1;
}

assert.equal(shortestBridge(['.L', 'L.']), 1);
assert.equal(shortestBridge(['L..', '...', '..L']), 3);
assert.equal(shortestBridge(['LLLLL', 'L...L', 'L.L.L', 'L...L', 'LLLLL']), 1);
assert.equal(shortestBridge(['L.L']), 1);
console.log('Solution 42: all tests passed');
```

**Approach:** Two jobs hide in one sentence. "Which cells form the first island" is a region search (DFS). "Fewest water cells to the other island" is a fewest-steps question on equal costs (BFS). The island's cells become the starting layer of the BFS, and each ring of water is one flip. Both searches mark cells as `X` when they are first reached. Alternative: BFS from every cell of the first island separately, which repeats work.

**Dry run (`['L..', '...', '..L']`):**

| Phase | State |
|---|---|
| DFS | island 1 is just (0,0); frontier = [(0,0)] |
| flips 0 | ring 1: (0,1), (1,0) |
| flips 1 | ring 2: (0,2), (1,1), (2,0) |
| flips 2 | ring 3: (1,2), (2,1) |
| flips 3 | ring 3 cells touch (2,2) = `L`, return 3 |

**Time complexity:** O(R · C), each cell is marked once.

**Space complexity:** O(R · C) for the board copy and the rings.

**Edge cases:** Islands touching diagonally, a long thin island, an island enclosing the other.

**Additional test:** `['L.L']` returns `1`. **Follow-up:** islands joined through cells with different costs (a weighted search), or any number of islands. Target time: 30 minutes.

### Solution 43: Ways to Roll the Total

```js
const assert = require('node:assert/strict');

function rollWays(dice, sides, total) {
  let ways = new Array(total + 1).fill(0);
  ways[0] = 1;
  for (let die = 1; die <= dice; die += 1) {
    const next = new Array(total + 1).fill(0);
    for (let sum = 0; sum <= total; sum += 1) {
      for (let face = 1; face <= sides && sum + face <= total; face += 1) {
        next[sum + face] += ways[sum];
      }
    }
    ways = next;
  }
  return ways[total];
}

assert.equal(rollWays(2, 6, 7), 6);
assert.equal(rollWays(1, 6, 7), 0);
assert.equal(rollWays(3, 4, 5), 6);
assert.equal(rollWays(1, 6, 6), 1);
console.log('Solution 43: all tests passed');
```

**Approach:** "Count ordered outcomes" over a sequence of identical steps, where the future depends only on the running sum, is DP. `ways[sum]` holds the number of ways to reach `sum` with the dice rolled so far, and each new die spreads every count to the six (or `sides`) next sums. Alternative: backtracking over every roll, `sides^dice` calls, far too many for 30 dice.

**Dry run (`dice = 2`, `sides = 6`, `total = 7`):**

| After | Non-zero entries of `ways` |
|---|---|
| 0 dice | sum 0: 1 |
| 1 die | sums 1 to 6: 1 each |
| 2 dice | sum 7: 6 (from 1+6, 2+5, 3+4, 4+3, 5+2, 6+1) |

**Time complexity:** O(dice · total · sides).

**Space complexity:** O(total) for two arrays.

**Edge cases:** Total too small or too large gives 0; one die.

**Additional test:** `rollWays(3, 4, 5)` returns `6`. **Follow-up:** return the answer modulo `10^9 + 7`, or use dice with different numbers of faces. Target time: 20 minutes.

### Solution 44: Longest Spread-Limited Run

```js
const assert = require('node:assert/strict');

function longestWithinSpread(values, limit) {
  const maxIdx = []; // indexes, values decreasing: front is the window maximum
  const minIdx = []; // indexes, values increasing: front is the window minimum
  let maxHead = 0;
  let minHead = 0;
  let left = 0;
  let best = 0;
  for (let right = 0; right < values.length; right += 1) {
    while (maxIdx.length > maxHead && values[maxIdx[maxIdx.length - 1]] <= values[right]) {
      maxIdx.pop();
    }
    maxIdx.push(right);
    while (minIdx.length > minHead && values[minIdx[minIdx.length - 1]] >= values[right]) {
      minIdx.pop();
    }
    minIdx.push(right);
    while (values[maxIdx[maxHead]] - values[minIdx[minHead]] > limit) {
      left += 1;
      if (maxIdx[maxHead] < left) maxHead += 1;
      if (minIdx[minHead] < left) minHead += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(longestWithinSpread([8, 2, 4, 7], 4), 2);
assert.equal(longestWithinSpread([10, 1, 2, 4, 7, 2], 5), 4);
assert.equal(longestWithinSpread([4, 2, 2, 2, 4, 4, 2, 2], 0), 3);
assert.equal(longestWithinSpread([], 3), 0);
console.log('Solution 44: all tests passed');
```

**Approach:** "Longest run where a rule holds" and a rule that only gets harder as the run grows is a variable window. This rule needs the maximum and minimum of the window, which a running total cannot give, so two monotonic deques of indexes keep them: the front of each is the answer, and weaker items are popped from the back. Each index enters and leaves each deque once. Alternative: recompute max and min for each window, O(n²).

**Dry run (`[8, 2, 4, 7]`, limit 4):**

| right | value | window | max - min | best |
|---|---|---|---|---|
| 0 | 8 | [8] | 0 | 1 |
| 1 | 2 | [8, 2] too wide, left = 1 | 6, then 0 | 1 |
| 2 | 4 | [2, 4] | 2 | 2 |
| 3 | 7 | [2, 4, 7] too wide, left = 2 | 5, then 3 | 2 |

**Time complexity:** O(n), `n` = readings.

**Space complexity:** O(n) worst case for the two index lists.

**Edge cases:** Empty input, limit 0, all equal values (whole array).

**Additional test:** `[4, 2, 2, 2, 4, 4, 2, 2]` with limit 0 gives `3`. **Follow-up:** count the runs that satisfy the rule (add `right - left + 1` each step), or return the run's start index. Target time: 30 minutes.

### Solution 45: Rearrange So No Neighbours Match

```js
const assert = require('node:assert/strict');

function rearrange(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) || 0) + 1);
  }
  const byCount = [...counts.entries()].sort((a, b) => b[1] - a[1]);
  if (byCount.length > 0 && byCount[0][1] > Math.ceil(text.length / 2)) {
    return '';
  }
  const result = new Array(text.length);
  let slot = 0;
  for (const [letter, count] of byCount) {
    for (let i = 0; i < count; i += 1) {
      result[slot] = letter;
      slot += 2;
      if (slot >= text.length) {
        slot = 1;
      }
    }
  }
  return result.join('');
}

function isValid(original, answer) {
  const sameLetters = [...original].sort().join('') === [...answer].sort().join('');
  for (let i = 1; i < answer.length; i += 1) {
    if (answer[i] === answer[i - 1]) return false;
  }
  return sameLetters;
}

assert.equal(rearrange('aab'), 'aba');
assert.equal(rearrange('aaab'), '');
assert.equal(isValid('vvvlo', rearrange('vvvlo')), true);
assert.equal(isValid('aabbcc', rearrange('aabbcc')), true);
assert.equal(rearrange(''), '');
console.log('Solution 45: all tests passed');
```

**Approach:** Keeping equal items apart is a greedy question about the most frequent item: it needs every other slot, so it fits only if its count is at most `ceil(length / 2)`. Writing the most frequent letter into slots 0, 2, 4, ... first, then continuing into 1, 3, 5, ... with the other letters, keeps equal letters apart. Alternative: always take the most frequent letter that differs from the last one, using a max-heap of counts, O(n log k).

**Dry run (`'aab'`):**

| Step | Letter | `slot` used | result so far |
|---|---|---|---|
| counts | a: 2, b: 1 | | |
| 1 | a | 0 | `a _ _` |
| 2 | a | 2 (then wraps to 1) | `a _ a` |
| 3 | b | 1 | `a b a` |

**Time complexity:** O(n + k log k), `n` letters, `k` different letters.

**Space complexity:** O(n) for the result and O(k) for the counts.

**Edge cases:** Empty text, one letter, exactly `ceil(n / 2)` copies of one letter.

**Additional test:** `rearrange('aabbcc')` is checked for validity. **Follow-up:** require equal letters to be at least `k` apart (needs a heap and a waiting queue). Target time: 25 minutes.

### Solution 46: Rebuild a Tree From Two Walks

```js
const assert = require('node:assert/strict');

function rebuildTree(preorder, inorder) {
  const position = new Map();
  inorder.forEach((value, index) => position.set(value, index));
  let next = 0;
  function build(low, high) {
    if (low > high) {
      return null;
    }
    const value = preorder[next];
    next += 1;
    const middle = position.get(value);
    const left = build(low, middle - 1);
    const right = build(middle + 1, high);
    return { value, left, right };
  }
  return build(0, inorder.length - 1);
}

const leaf = (value) => ({ value, left: null, right: null });
const expected = {
  value: 3,
  left: leaf(9),
  right: { value: 20, left: leaf(15), right: leaf(7) },
};
assert.deepEqual(rebuildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]), expected);
assert.equal(rebuildTree([], []), null);
assert.deepEqual(rebuildTree([1], [1]), leaf(1));
assert.deepEqual(rebuildTree([1, 2], [2, 1]), { value: 1, left: leaf(2), right: null });
console.log('Solution 46: all tests passed');
```

**Approach:** A known middle that splits the rest into independent left and right parts is divide and conquer. The first unused preorder value is the root of the current part, and its inorder position splits that part. Building the left part before the right part consumes the preorder list in the right order. The `Map` replaces a search through `inorder` each time. Alternative: slice both arrays for each call, which is simpler but copies O(n²) values.

**Dry run (`preorder [3, 9, 20, 15, 7]`, `inorder [9, 3, 15, 20, 7]`):**

| Call (inorder range) | Root taken | Splits into |
|---|---|---|
| build(0, 4) | 3 (index 1) | left 0 to 0, right 2 to 4 |
| build(0, 0) | 9 | two empty parts |
| build(2, 4) | 20 (index 3) | left 2 to 2, right 4 to 4 |
| build(2, 2) | 15 | leaf |
| build(4, 4) | 7 | leaf |

**Time complexity:** O(n), `n` = nodes; each node is created once and looked up in O(1).

**Space complexity:** O(n) for the `Map`, plus O(h) recursion depth (`h` is the height).

**Edge cases:** Empty lists, a single node, a tree that is a chain.

**Additional test:** `rebuildTree([1, 2], [2, 1])` has a left child only. **Follow-up:** rebuild from inorder and postorder instead, or check that two walks belong to a valid tree. Target time: 25 minutes.

### Solution 47: Square From Matchsticks

```js
const assert = require('node:assert/strict');

function canFormSquare(sticks) {
  const total = sticks.reduce((sum, stick) => sum + stick, 0);
  if (sticks.length < 4 || total % 4 !== 0) {
    return false;
  }
  const side = total / 4;
  const sorted = [...sticks].sort((a, b) => b - a);
  if (sorted[0] > side) {
    return false;
  }
  const sides = [0, 0, 0, 0];
  function place(i) {
    if (i === sorted.length) {
      return true; // total is 4 * side and no side passed it, so all equal side
    }
    const tried = new Set();
    for (let s = 0; s < 4; s += 1) {
      if (sides[s] + sorted[i] <= side && !tried.has(sides[s])) {
        tried.add(sides[s]);
        sides[s] += sorted[i];
        if (place(i + 1)) {
          return true;
        }
        sides[s] -= sorted[i];
      }
    }
    return false;
  }
  return place(0);
}

assert.equal(canFormSquare([1, 1, 2, 2, 2]), true);
assert.equal(canFormSquare([3, 3, 3, 3, 4]), false);
assert.equal(canFormSquare([5, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3]), true);
assert.equal(canFormSquare([1, 2, 3]), false);
assert.equal(canFormSquare([2, 2, 2, 2]), true);
console.log('Solution 47: all tests passed');
```

**Approach:** "Split all items into equal groups" with at most 15 items is backtracking: each stick goes to one of four sides. Three prunes keep it fast: total divisible by 4, longest sticks first (they fail early), and skipping a side whose length equals one already tried (placing there gives the same situation). Alternative: bitmask DP over subsets of sticks, O(2^n · n), which avoids repeated work but is harder to write.

**Dry run (`[1, 1, 2, 2, 2]`, side 2, sorted `[2, 2, 2, 1, 1]`):**

| Stick | Side chosen | sides after |
|---|---|---|
| 2 | side 0 | [2, 0, 0, 0] |
| 2 | side 1 (side 0 is full) | [2, 2, 0, 0] |
| 2 | side 2 | [2, 2, 2, 0] |
| 1 | side 3 | [2, 2, 2, 1] |
| 1 | side 3 | [2, 2, 2, 2], return `true` |

**Time complexity:** O(4^n) worst case, `n` = sticks; the prunes cut most branches.

**Space complexity:** O(n) auxiliary for the recursion and the `tried` sets.

**Edge cases:** Fewer than 4 sticks, a stick longer than a side, total not divisible by 4.

**Additional test:** `[2, 2, 2, 2]` returns `true`. **Follow-up:** split into `k` equal-sum groups (the same code with `k` sides), or use at most the sticks you choose. Target time: 30 minutes.

### Solution 48: Best Pay for Non-Clashing Jobs

```js
const assert = require('node:assert/strict');

function bestPay(jobs) {
  const sorted = [...jobs].sort((a, b) => a[1] - b[1]);
  const best = [0]; // best[k]: most pay using only the first k jobs by end time
  for (let i = 0; i < sorted.length; i += 1) {
    const start = sorted[i][0];
    const pay = sorted[i][2];
    let low = 0;
    let high = i;
    while (low < high) {
      const mid = Math.floor((low + high) / 2);
      if (sorted[mid][1] <= start) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    best.push(Math.max(best[i], best[low] + pay));
  }
  return best[sorted.length];
}

assert.equal(bestPay([[1, 3, 50], [2, 4, 10], [3, 5, 40], [3, 6, 70]]), 120);
assert.equal(bestPay([[1, 2, 5], [1, 2, 6]]), 6);
assert.equal(bestPay([]), 0);
assert.equal(bestPay([[1, 10, 100], [1, 4, 30], [4, 10, 30]]), 100);
console.log('Solution 48: all tests passed');
```

**Approach:** Ranges with values mean "take the most talks" greedy no longer works (a short job may pay little), so this is the intervals pattern sorted by end time plus DP. For job `i` the choice is skip (`best[i]`) or take (its pay plus the best result among jobs ending at or before its start). Those jobs form a prefix of the sorted list, so a binary search finds the prefix length. Alternative: a linear scan backwards for the compatible job, O(n²).

**Dry run (sorted by end: `[1,3,50]`, `[2,4,10]`, `[3,5,40]`, `[3,6,70]`):**

| Job | Jobs ending at or before its start (`low`) | `best` after |
|---|---|---|
| [1,3,50] | 0 | 50 |
| [2,4,10] | 0 | 50 (skip) |
| [3,5,40] | 1 | 90 |
| [3,6,70] | 1 | 120 |

**Time complexity:** O(n log n), the sort plus a binary search per job; `n` = jobs.

**Space complexity:** O(n) for `best` and the sorted copy.

**Edge cases:** No jobs, identical times, a job that starts exactly when another ends.

**Additional test:** one job paying 100 beats two paying 30 each. **Follow-up:** return which jobs were taken, or add a rest time between jobs. Target time: 30 minutes.

### Solution 49: Longest Climb on the Map

```js
const assert = require('node:assert/strict');

function longestClimb(heights) {
  if (heights.length === 0) {
    return 0;
  }
  const rows = heights.length;
  const cols = heights[0].length;
  const memo = heights.map((row) => row.map(() => 0));
  function climb(r, c) {
    if (memo[r][c] > 0) {
      return memo[r][c];
    }
    let best = 1;
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nr = r + dr;
      const nc = c + dc;
      if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && heights[nr][nc] > heights[r][c]) {
        best = Math.max(best, 1 + climb(nr, nc));
      }
    }
    memo[r][c] = best;
    return best;
  }
  let longest = 0;
  for (let r = 0; r < rows; r += 1) {
    for (let c = 0; c < cols; c += 1) {
      longest = Math.max(longest, climb(r, c));
    }
  }
  return longest;
}

assert.equal(longestClimb([[9, 9, 4], [6, 6, 8], [2, 1, 1]]), 4);
assert.equal(longestClimb([[1]]), 1);
assert.equal(longestClimb([[3, 4, 5], [3, 2, 6], [2, 2, 1]]), 4);
assert.equal(longestClimb([]), 0);
console.log('Solution 49: all tests passed');
```

**Approach:** A path through a grid is DFS. Because heights must strictly rise, the path can never loop, so it is a DAG (a graph with no cycles) and the longest climb from each cell is computed once and reused: DFS plus memoisation, which is top-down DP. Without the memo the same cells would be walked again from many starting points. Alternative: process cells in increasing height order and fill a table bottom-up.

**Dry run (`[[9, 9, 4], [6, 6, 8], [2, 1, 1]]`, the climb from the bottom 1 at (2,1)):**

| Call | Higher neighbour used | Stored |
|---|---|---|
| climb(0,0) = 9 | none | 1 |
| climb(1,0) = 6 | 9 above | 2 |
| climb(2,0) = 2 | 6 above | 3 |
| climb(2,1) = 1 | 2 on its left | 4 |

**Time complexity:** O(R · C), each cell computed once with four neighbour checks.

**Space complexity:** O(R · C) for the memo, and recursion depth up to R · C.

**Edge cases:** Empty map, all heights equal (1), a long spiral climb.

**Additional test:** `[[3, 4, 5], [3, 2, 6], [2, 2, 1]]` returns `4`. **Follow-up:** return the path, or allow stepping to equal heights (cycles appear, so memo alone no longer works). Target time: 30 minutes.

### Solution 50: Rob the Street Tree

```js
const assert = require('node:assert/strict');

function robTree(root) {
  function best(node) {
    if (node === null) {
      return [0, 0]; // [skip, take]
    }
    const [leftSkip, leftTake] = best(node.left);
    const [rightSkip, rightTake] = best(node.right);
    const take = node.value + leftSkip + rightSkip;
    const skip = Math.max(leftSkip, leftTake) + Math.max(rightSkip, rightTake);
    return [skip, take];
  }
  const [skip, take] = best(root);
  return Math.max(skip, take);
}

const node = (value, left = null, right = null) => ({ value, left, right });
const first = node(3, node(2, null, node(3)), node(3, null, node(1)));
const second = node(3, node(4, node(1), node(3)), node(5, null, node(1)));
assert.equal(robTree(first), 7);
assert.equal(robTree(second), 9);
assert.equal(robTree(null), 0);
assert.equal(robTree(node(5)), 5);
console.log('Solution 50: all tests passed');
```

**Approach:** A tree plus a rule between a parent and its children is DFS combined with DP, where each node returns two answers instead of one: best if skipped, best if taken. A taken node forces both children to be skipped. A skipped node lets each child choose freely. Computing both numbers once per node makes it O(n). Alternative: memoise on the node itself, which stores the same two numbers.

**Dry run (the `second` tree, 3 with children 4 (1, 3) and 5 (right child 1)):**

| Node | `[skip, take]` |
|---|---|
| 1 and 3 under the 4 | [0, 1] and [0, 3] |
| 4 | take = 4 + 0 + 0 = 4, skip = 1 + 3 = 4, so [4, 4] |
| 1 under the 5 | [0, 1] |
| 5 | take = 5, skip = 1, so [1, 5] |
| 3 (root) | take = 3 + 4 + 1 = 8, skip = 4 + 5 = 9, so [9, 8] |

The answer is `max(9, 8) = 9`.

**Time complexity:** O(n), `n` = houses, each visited once.

**Space complexity:** O(h) recursion depth, `h` = tree height.

**Edge cases:** Empty tree, a single house, a chain of houses.

**Additional test:** the single house `5` returns `5`. **Follow-up:** houses in a circle (Problem 18 on a ring), or return which houses were robbed. Target time: 30 minutes.

