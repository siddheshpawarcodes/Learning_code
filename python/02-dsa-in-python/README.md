# Track 2: Data structures and algorithms in Python

| # | Lesson | Topics |
|---|---|---|
| 1 | [01_complexity_lists_hashing.py](01_complexity_lists_hashing.py) | Big-O, hashing (`dict`, `set`, `Counter`), two pointers, sliding window, prefix sums |
| 2 | [02_stacks_queues_linked_lists.py](02_stacks_queues_linked_lists.py) | Stack (`list`), queue (`deque`), monotonic stack, linked lists, LRU cache |
| 3 | [03_trees_heaps_graphs.py](03_trees_heaps_graphs.py) | Binary trees, BST, `heapq`, BFS, DFS, islands, topological sort, Dijkstra |
| 4 | [04_sorting_search_recursion_dp.py](04_sorting_search_recursion_dp.py) | Merge/quick sort, binary search (and on the answer), backtracking, dynamic programming, greedy |
| 5 | [05_tries_union_find_prefix_trees_bits.py](05_tries_union_find_prefix_trees_bits.py) | Tries, union-find, prefix sums and difference arrays, Fenwick tree, segment tree, bit tricks, each tested against brute force |
| 6 | [06_weighted_graphs_and_graph_algorithms.py](06_weighted_graphs_and_graph_algorithms.py) | Dijkstra with paths, 0-1 BFS, Bellman-Ford (negative cycles), Floyd-Warshall, Kruskal and Prim, cycles, topological order, strongly connected components, bipartite check |
| 7 | [07_dynamic_programming_and_array_patterns.py](07_dynamic_programming_and_array_patterns.py) | Knapsack, partition, coin combinations, LCS, LIS in O(n log n), decode ways, word break, grid DP, bitmask DP (travelling salesman), interval DP, Kadane, Boyer-Moore, sliding-window maximum |

Every problem is shown as a brute force first and then the optimised version, with asserts proving both agree.

## Python tools worth knowing by name

| Need | Use | Cost |
|---|---|---|
| Stack | `list.append` / `list.pop` | O(1) |
| Queue | `collections.deque` (`popleft`) | O(1) (never `list.pop(0)`: O(n)) |
| Count things | `collections.Counter` | O(n) |
| Group things | `collections.defaultdict(list)` | O(1) per item |
| Min/max heap | `heapq` (min-heap; negate for max) | O(log n) |
| Sorted search | `bisect.bisect_left` | O(log n) |
| Memoise recursion | `functools.lru_cache` | removes repeated work |

## A routine that works

1. Pick one problem from a lesson's `EXERCISES` list and set a 25-minute timer.
2. Restate it, work a tiny example by hand, write the brute force, **then** look for the repeated work.
3. Write your solution in a new file with `assert` tests, including empty input and one-element input.
4. Only then compare with the lesson's approach. Note the pattern name (hash map, two pointers, BFS, DP...).

## Next steps

More practice than the exercises here: the JavaScript course's [problem sets](../../07-problem-solving-patterns/) translate directly to Python, and a curated list such as NeetCode 150 covers the rest of the common interview patterns (tries, union-find, intervals, bit tricks).
