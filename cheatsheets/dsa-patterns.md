# DSA Patterns Guide

A pattern is a reusable way of thinking about a problem. This page helps you **recognise** which pattern to try. Each pattern is taught fully in [Phase 7](../07-problem-solving-patterns/README.md); the templates here are reminders, not replacements for the lessons.

## How to use this page

1. Restate the problem and write down the constraints (sizes, whether data is sorted, whether order matters).
2. Write the brute-force idea in one sentence and its cost. This is your baseline.
3. Look through the clues table below for words and shapes that match.
4. Try the matching pattern on a tiny example by hand before writing code.
5. After solving, write one line in your notebook: *pattern, clue, complexity*.

## Clue table: from the problem to the pattern

| Clue in the problem | Try | Why |
|---|---|---|
| "Have I seen this before?", find a duplicate, find a pair adding to a target (unsorted) | [Hash map / set](../07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md) | Trade memory for O(1) lookups instead of re-scanning |
| Sorted array, pair or triple with a target sum, palindrome, merge two sorted lists | [Two pointers](../07-problem-solving-patterns/02-two-pointers/lesson.md) | Sortedness lets you move pointers inward with confidence |
| Longest/shortest **contiguous** subarray or substring satisfying a condition | [Sliding window](../07-problem-solving-patterns/03-sliding-window/lesson.md) | Reuse the previous window's work |
| Many range-sum (or range-count) queries; subarray with a given sum | [Prefix sums](../07-problem-solving-patterns/04-prefix-sums/lesson.md) | Precompute once, answer each query in O(1) |
| Linked list: cycle, middle, n-th from the end | [Fast and slow pointers](../07-problem-solving-patterns/05-fast-and-slow-pointers/lesson.md) | Two speeds reveal structure without extra memory |
| Sorted data, or "minimise the maximum" / "maximise the minimum", yes/no check that is monotonic | [Binary search](../06-searching-and-sorting/02-binary-search/lesson.md) / [on the answer](../07-problem-solving-patterns/06-binary-search-on-answer-space/lesson.md) | Halve a range every step |
| "All subsets / permutations / combinations", "generate all", small n (about 20 or less) | [Backtracking](../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md) | Explore choices and undo them |
| The problem splits into independent halves, and combining two answers is a short, known step | [Divide and conquer](../07-problem-solving-patterns/08-divide-and-conquer/lesson.md) | Solve smaller copies, then combine |
| "Maximum number of ...", scheduling, "earliest finish", locally best choice that never hurts | [Greedy](../07-problem-solving-patterns/09-greedy-algorithms/lesson.md) | Make the best choice now, no backtracking |
| Fewest steps in an unweighted graph or grid, level by level, nearest | [BFS](../07-problem-solving-patterns/10-breadth-first-search/lesson.md) | Explores in order of distance |
| Explore everything reachable, connected components, paths, cycles, flood fill | [DFS](../07-problem-solving-patterns/11-depth-first-search/lesson.md) | Go deep, then back up |
| Count ways / min cost / max value and the same sub-question repeats | [DP memoization](../07-problem-solving-patterns/12-dp-memoization/lesson.md) / [tabulation](../07-problem-solving-patterns/13-dp-tabulation/lesson.md) | Remember answers to repeated sub-problems |
| Ranges `[start, end]`, overlapping meetings, merging | [Intervals](../07-problem-solving-patterns/14-intervals-and-merging/lesson.md) | Sort by start, then sweep |
| Grid layouts, spirals, rotations, neighbours | [Matrix traversal](../07-problem-solving-patterns/15-matrix-traversal/lesson.md) | Direction vectors and boundaries |
| "Next greater/smaller element", "span", histogram rectangles, window maximum | [Monotonic stack/queue](../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md) | Each element enters and leaves once |
| Top k, kth largest, running minimum or median, "schedule by priority" | [Heap](../05-data-structures/09-heaps-and-priority-queues/lesson.md) | Fast access to the extreme |
| Matching brackets, undo, "most recent first" | [Stack](../05-data-structures/04-stacks/lesson.md) | Last in, first out |
| Order of arrival matters, simulation of waiting lines | [Queue](../05-data-structures/05-queues-and-deques/lesson.md) | First in, first out |
| Sort first makes the problem simple (closest pair, duplicates, grouping) | [Sorting as a tool](../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md) | O(n log n) sort, then a linear sweep |

## Templates

### Hash map: complement lookup

```js
function twoSum(numbers, target) {
  const seen = new Map(); // value -> index
  for (let i = 0; i < numbers.length; i += 1) {
    const needed = target - numbers[i];
    if (seen.has(needed)) {
      return [seen.get(needed), i];
    }
    seen.set(numbers[i], i);
  }
  return [];
}
```

Time O(n), space O(n). Brute force: O(n²) time, O(1) space.

### Two pointers (opposite ends, sorted input)

```js
function hasPairWithSum(sorted, target) {
  let left = 0;
  let right = sorted.length - 1;
  while (left < right) {
    const sum = sorted[left] + sorted[right];
    if (sum === target) return true;
    if (sum < target) left += 1; // need a bigger sum
    else right -= 1;             // need a smaller sum
  }
  return false;
}
```

Time O(n), space O(1).

### Sliding window (variable size)

```js
function longestWithoutRepeat(text) {
  const lastSeen = new Map();
  let start = 0;
  let best = 0;
  for (let end = 0; end < text.length; end += 1) {
    const letter = text[end];
    if (lastSeen.has(letter) && lastSeen.get(letter) >= start) {
      start = lastSeen.get(letter) + 1; // shrink past the repeat
    }
    lastSeen.set(letter, end);
    best = Math.max(best, end - start + 1);
  }
  return best;
}
```

Time O(n), space O(k) for k distinct characters.

### Prefix sums

```js
function buildPrefix(numbers) {
  const prefix = [0]; // prefix[i] = sum of the first i numbers
  for (const value of numbers) {
    prefix.push(prefix[prefix.length - 1] + value);
  }
  return prefix;
}
// sum of numbers[left..right] inclusive = prefix[right + 1] - prefix[left]
```

### Binary search (lower bound: first index with value >= target)

```js
function lowerBound(sorted, target) {
  let low = 0;
  let high = sorted.length; // high is one past the last candidate
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sorted[mid] < target) low = mid + 1;
    else high = mid;
  }
  return low;
}
```

### Binary search on the answer

```js
function smallestFeasible(low, high, isFeasible) {
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (isFeasible(mid)) high = mid; // mid works, try smaller
    else low = mid + 1;              // mid fails, need bigger
  }
  return low;
}
```

### Backtracking (choose, explore, un-choose)

```js
function subsets(items) {
  const result = [];
  const current = [];
  function explore(index) {
    if (index === items.length) {
      result.push([...current]);
      return;
    }
    explore(index + 1);          // skip items[index]
    current.push(items[index]);  // choose it
    explore(index + 1);
    current.pop();               // un-choose
  }
  explore(0);
  return result;
}
```

### BFS on a graph (adjacency list)

```js
function bfsDistances(graph, start) {
  const distance = new Map([[start, 0]]);
  const queue = [start];
  let head = 0; // index instead of shift(), so dequeue is O(1)
  while (head < queue.length) {
    const node = queue[head];
    head += 1;
    for (const neighbour of graph.get(node) ?? []) {
      if (!distance.has(neighbour)) {
        distance.set(neighbour, distance.get(node) + 1);
        queue.push(neighbour);
      }
    }
  }
  return distance;
}
```

Time O(V + E), space O(V).

### DFS on a graph (recursive)

```js
function dfs(graph, node, visited = new Set()) {
  visited.add(node);
  for (const neighbour of graph.get(node) ?? []) {
    if (!visited.has(neighbour)) {
      dfs(graph, neighbour, visited);
    }
  }
  return visited;
}
```

### Dynamic programming (top-down with a cache)

```js
function climbStairs(n, memo = new Map()) {
  if (n <= 1) return 1;
  if (memo.has(n)) return memo.get(n);
  const ways = climbStairs(n - 1, memo) + climbStairs(n - 2, memo);
  memo.set(n, ways);
  return ways;
}
```

### Dynamic programming (bottom-up table)

```js
function climbStairsTable(n) {
  const ways = [1, 1];
  for (let step = 2; step <= n; step += 1) {
    ways[step] = ways[step - 1] + ways[step - 2];
  }
  return ways[n];
}
```

### Merge intervals

```js
function mergeIntervals(intervals) {
  const sorted = [...intervals].sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (const [start, end] of sorted) {
    const last = merged[merged.length - 1];
    if (last && start <= last[1]) last[1] = Math.max(last[1], end);
    else merged.push([start, end]);
  }
  return merged;
}
```

### Monotonic stack (next greater element)

```js
function nextGreater(numbers) {
  const answer = new Array(numbers.length).fill(-1);
  const stack = []; // indexes whose values are still waiting, values decreasing
  for (let i = 0; i < numbers.length; i += 1) {
    while (stack.length > 0 && numbers[stack[stack.length - 1]] < numbers[i]) {
      answer[stack.pop()] = numbers[i];
    }
    stack.push(i);
  }
  return answer;
}
```

### Fast and slow pointers (cycle in a linked list)

```js
function hasCycle(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) return true;
  }
  return false;
}
```

## When a pattern does not apply

- **Two pointers** on **unsorted** data usually needs sorting first (cost O(n log n)) or a hash map instead.
- **Sliding window** needs the condition to change monotonically as the window grows or shrinks. With negative numbers and a "sum equals k" condition, use prefix sums and a hash map.
- **Greedy** is only right when a local choice can never be regretted. If a counter-example appears (coin change with unusual coins), switch to DP.
- **Binary search** needs a **monotonic** property: every value on one side is "no", on the other "yes".
- **DP** is worth it only when sub-problems really repeat. If they do not, plain recursion or a loop is simpler.
- **Backtracking** is exponential; use pruning, or look for DP if the same sub-states repeat.

## Choosing the data structure

| You need to ... | Reach for |
|---|---|
| look up by key quickly | `Map` / object |
| remember what has been seen | `Set` |
| process most recent first | stack (array with `push`/`pop`) |
| process in arrival order | queue (array with a head index, or linked list) |
| repeatedly take the smallest or largest | heap / priority queue |
| keep data sorted and insert often | balanced BST (or sorted array if inserts are rare) |
| model connections | graph (adjacency list for sparse graphs) |
| count items | `Map` of counts |

The [Complexity Reference](complexity-reference.md) lists the costs of each operation.
