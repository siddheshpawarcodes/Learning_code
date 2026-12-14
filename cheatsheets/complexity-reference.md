# Complexity Reference

A quick reference for Big O (see [Phase 4](../04-complexity-analysis/README.md) for the full explanations). Here `n` is the size of the input: the length of an array or string, the number of nodes, and so on. Always say what `n` means.

## 1. Growth classes

| Notation | Name | Typical code shape | What happens when n doubles |
|---|---|---|---|
| O(1) | constant | one step, array index, `Map.get` (average) | no change |
| O(log n) | logarithmic | halve the range each step (binary search) | one more step |
| O(n) | linear | one loop over the input | about twice the work |
| O(n log n) | linearithmic | merge sort, a good sort | a little more than twice |
| O(n²) | quadratic | loop inside a loop over the input | four times the work |
| O(n³) | cubic | three nested loops | eight times |
| O(2ⁿ) | exponential | try every subset; naive Fibonacci recursion | the work is squared |
| O(n!) | factorial | try every ordering (permutations) | explodes |

Growth in real numbers (verified by running this code):

```js
for (const n of [8, 16, 32]) {
  console.log(`n=${n}: log2=${Math.log2(n)} n*log2=${n * Math.log2(n)} n^2=${n ** 2} 2^n=${2 ** n}`);
}
```

```output
n=8: log2=3 n*log2=24 n^2=64 2^n=256
n=16: log2=4 n*log2=64 n^2=256 2^n=65536
n=32: log2=5 n*log2=160 n^2=1024 2^n=4294967296
```

## 2. How to read the complexity of code

| Code pattern | Cost |
|---|---|
| A fixed number of simple statements | O(1) |
| One loop running n times | O(n) |
| Two loops one after the other | O(n) + O(n) = O(n) (add, then keep the biggest) |
| A loop inside a loop, both running about n times | O(n × n) = O(n²) |
| A loop whose bound depends on the outer index (`j < i`) | about n²/2 steps, so O(n²) |
| A loop that halves (or doubles) its variable each time | O(log n) |
| A loop of n steps that calls a log n operation each time | O(n log n) |
| Recursion that makes one call on size n-1 | O(n) calls, O(n) stack |
| Recursion that makes one call on size n/2 | O(log n) calls |
| Recursion that makes two calls on size n-1 | O(2ⁿ) calls |
| Recursion that makes two calls on size n/2 plus O(n) work | O(n log n) |

Rules of thumb:

1. **Drop constants.** `3n` and `n/2` are both O(n).
2. **Keep only the dominant term.** `n² + 5n + 100` is O(n²).
3. **Different inputs, different letters.** Looping over an array of size `a` and an array of size `b` is O(a + b) (sequential) or O(a × b) (nested), not O(n).
4. **Worst case unless stated.** Say "average" or "best" explicitly when you mean it.

## 3. Common recurrences

| Recurrence | Solves to | Example |
|---|---|---|
| T(n) = T(n-1) + O(1) | O(n) | factorial, sum to n |
| T(n) = T(n-1) + O(n) | O(n²) | selection sort, naive recursive reversal |
| T(n) = T(n/2) + O(1) | O(log n) | binary search |
| T(n) = T(n/2) + O(n) | O(n) | quickselect (average) |
| T(n) = 2T(n/2) + O(1) | O(n) | tree traversal, max of an array by halves |
| T(n) = 2T(n/2) + O(n) | O(n log n) | merge sort |
| T(n) = 2T(n-1) + O(1) | O(2ⁿ) | naive Fibonacci, subsets |

## 4. Space complexity

- **Auxiliary space** is the extra memory your algorithm allocates, not counting the input. **Total space** includes the input and the output.
- A few variables is O(1). A new array or object that grows with the input is O(n). A 2D grid is O(rows × columns).
- **Recursion uses stack space:** depth d costs O(d). A recursive loop over n items with no cleverness uses O(n) stack.
- Memoization trades space for time: a cache of n results is O(n) space.

## 5. Data structure operations

Average case unless stated. "Index" means you already know the position.

| Structure | Access by index | Search | Insert | Delete | Notes |
|---|---|---|---|---|---|
| Array (dynamic) | O(1) | O(n) | end: O(1) amortized; start/middle: O(n) | end: O(1); start/middle: O(n) | contiguous; push is amortized O(1) |
| Singly linked list | O(n) | O(n) | at head: O(1); known node (after): O(1) | after a known node: O(1); by value: O(n) | no random access |
| Doubly linked list | O(n) | O(n) | at either end: O(1) | known node: O(1) | extra pointer per node |
| Stack (array or list) | top only: O(1) | O(n) | push O(1) | pop O(1) | last in, first out |
| Queue (linked list or ring buffer) | front only: O(1) | O(n) | enqueue O(1) | dequeue O(1) | first in, first out. `array.shift()` may be O(n) |
| Hash table / Map / Set | by key: O(1) | O(1) | O(1) | O(1) | worst case O(n) with many collisions; unordered by hash (JS keeps insertion order) |
| Binary search tree (balanced) | n/a | O(log n) | O(log n) | O(log n) | degenerate (sorted input) becomes O(n) |
| Binary heap | min/max: O(1) | O(n) | O(log n) | pop min/max: O(log n) | array stored as a complete tree |
| Graph, adjacency list | n/a | n/a | add edge O(1) | remove edge O(degree) | space O(V + E); check an edge O(degree) |
| Graph, adjacency matrix | n/a | n/a | add edge O(1) | remove edge O(1) | space O(V²); check an edge O(1) |

## 6. Searching and sorting

| Algorithm | Best | Average | Worst | Extra space | Stable? | Notes |
|---|---|---|---|---|---|---|
| Linear search | O(1) | O(n) | O(n) | O(1) | n/a | works on any data |
| Binary search | O(1) | O(log n) | O(log n) | O(1) iterative | n/a | needs sorted data |
| Bubble sort | O(n) with early exit | O(n²) | O(n²) | O(1) | yes | teaching tool |
| Selection sort | O(n²) | O(n²) | O(n²) | O(1) | no (typical form) | few swaps (at most n-1) |
| Insertion sort | O(n) | O(n²) | O(n²) | O(1) | yes | excellent on small or nearly sorted data |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) | yes | predictable; good for linked lists |
| Quicksort | O(n log n) | O(n log n) | O(n²) | O(log n) stack (average) | no | fast in practice; bad pivots cause the worst case |
| Heap sort | O(n log n) | O(n log n) | O(n log n) | O(1) | no | in place |
| Counting sort | O(n + k) | O(n + k) | O(n + k) | O(n + k) | yes (stable version) | only for small integer range k |
| Radix sort | O(d × (n + k)) | O(d × (n + k)) | O(d × (n + k)) | O(n + k) | yes | d = number of digits |

JavaScript's built-in `Array.prototype.sort` is guaranteed stable and runs in O(n log n) time, but sorts as text unless you pass a comparator.

## 7. From constraints to complexity (a rule of thumb)

Programs can do very roughly 10⁷ to 10⁸ simple operations per second in JavaScript. If a problem says the input size is up to `n`, this guides which complexity to aim for:

| n is at most | Aim for | Typical approach |
|---|---|---|
| about 10 | O(n!) or O(2ⁿ × n) | brute force over all orderings or subsets |
| about 20 | O(2ⁿ) | backtracking, bitmask subsets |
| about 500 | O(n³) | three nested loops, some DP |
| about 5,000 | O(n²) | two nested loops, 2D DP |
| about 100,000 | O(n log n) | sorting, heaps, binary search, divide and conquer |
| about 1,000,000 | O(n) or O(n log n) | single pass, hashing, two pointers, sliding window, prefix sums |
| 10⁹ or more | O(log n) or O(1) | binary search on an answer, a formula |

This is a guide, not a law: constant factors, memory, and the JavaScript engine all matter.

## 8. Costs of everyday JavaScript operations

| Operation | Cost | Remark |
|---|---|---|
| `arr[i]`, `arr.length` | O(1) | |
| `arr.push(x)`, `arr.pop()` | O(1) amortized / O(1) | |
| `arr.shift()`, `arr.unshift(x)` | O(n) | every element moves; engines may optimise, so do not rely on it |
| `arr.splice(i, k)` | O(n) | |
| `arr.slice()`, `[...arr]`, `arr.concat(...)` | O(n) | copies |
| `arr.indexOf(x)`, `arr.includes(x)`, `arr.find(...)` | O(n) | linear scan |
| `arr.sort(compare)` | O(n log n) | in place, stable |
| `arr.map/filter/forEach/reduce` | O(n) | times the cost of the callback |
| `str.length`, `str[i]` | O(1) | |
| `str + other`, `str.slice(a, b)`, `str.split('')` | O(length) | strings are immutable; building a long string in a loop with `+=` can be costly in other languages, but engines optimise it. Collect parts in an array and `join` when in doubt |
| `map.get/set/has/delete`, `set.add/has/delete` | O(1) average | |
| `Object.keys(obj)`, `Object.entries(obj)` | O(keys) | |
| `JSON.stringify(x)`, `structuredClone(x)` | O(size of x) | deep copy |

Real running time also depends on the JavaScript engine, caches, memory use and constant factors; Big O describes how the work grows, not the stopwatch time.
