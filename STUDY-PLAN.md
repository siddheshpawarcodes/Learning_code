# Study Plan

A plan is only useful if you can actually follow it, so this one is built around **1-2 hours a day**, with practice, revision and rest, and it does not pretend you can become an expert in a few weeks.

## The honest picture first

The course contains a lot of practice (see the totals in the table below). That is deliberate: skill in programming comes from solving many different problems, and every problem here has a hint ladder and a full solution so you are never stranded. But it means a complete run through takes **many months**, not weeks. Plan for that, and then notice that you do not have to finish everything to become useful:

- After **Phase 2** you can write real programs and solve everyday logic problems.
- After **Phase 4** you understand how to judge whether code is fast enough.
- After **Phase 7** you can handle most standard data-structure and algorithm questions.
- **Phase 8** polishes this into interview-style fluency.

Time depends heavily on you. People with a maths or logic background tend to move faster in Phase 2; people with prior coding experience move faster in Phases 1-3. Do not compare yourself with anyone else's pace.

## Weekly rhythm

| Day | What | Time |
|---|---|---|
| Monday to Friday | New material: a lesson, or a block of problems, from the schedule below | 1-2 hours |
| Saturday | Revision: re-solve three problems from earlier weeks without hints; re-read the "Common mistakes" of this week's lesson | 1-1.5 hours |
| Sunday | **Rest.** No coding. Rest is when understanding settles | none |

Inside a 1.5-hour session:

1. **5 minutes:** re-read yesterday's notes or the last problem you solved.
2. **60-70 minutes:** new work (lesson reading, then problems).
3. **10-15 minutes:** write three lines in a notebook: what you learned, what confused you, what you will do first tomorrow.

Stop when you are tired. A focused 60 minutes beats a foggy 3 hours.

## The two-pass strategy

Every topic has 50 problems. Instead of doing all 50 at once and moving on, split them:

- **Pass 1: problems 01-30** (Beginner and Basic). You learn the idea and its edge cases. Do this for a group of up to four topics in a row.
- **Pass 2: problems 31-50** (Intermediate and Medium). Return to the same group of topics after Pass 1. The gap helps memory, and the harder problems are far more approachable once the idea has settled.

The generated schedule below uses this pattern. If you only have time for Pass 1 on everything, you still cover every idea in the course.

## Revision (spaced repetition)

Re-visiting something shortly before you would forget it is the most efficient way to remember it. A simple version:

- **The day after:** re-solve any problem you needed a solution for, from a blank file.
- **After one week (Saturdays):** pick three solved problems from last week, re-solve them without hints, and tick "Revised" in [PROGRESS-TRACKER.md](PROGRESS-TRACKER.md) only if it went well.
- **After one month:** re-read the lesson's *Revision* section (K) for the topics you studied then, and redo its self-test.
- **Before every checkpoint:** re-do the previous checkpoint's questions you got wrong.

## Rest and catch-up

- **Sunday is a rest day.** Take it.
- **Every sixth week is a catch-up week.** No new topics: clear the backlog, redo problems you skipped, and rest. If you are on schedule, spend it on extra revision.
- **If you miss days or weeks,** do not try to make up the lost hours. Re-read your last notes, redo the last problem you solved, and continue from there. Consistency over many months matters more than any single week.

## How long will it take?

<!-- BEGIN:time-estimates -->
| Study time per day | Pass 1 only (problems 01-30 of every topic) | Everything (all 50 problems of every topic) |
|---|---|---|
| 1 hour | about 104 weeks (24 months) | about 168 weeks (39 months) |
| 1.5 hours | about 70 weeks (16 months) | about 112 weeks (26 months) |
| 2 hours | about 52 weeks (12 months) | about 84 weeks (19 months) |

These numbers assume five study days a week and do **not** include catch-up weeks. They are estimates of effort (about 518 hours for Pass 1 and 838 hours for everything), not promises about how skilled you will be at the end.
<!-- END:time-estimates -->

## Week-by-week schedule

The schedule below is for **1.5 hours a day, Monday to Friday** (7.5 new hours a week), with the two-pass strategy and a catch-up week after every five study weeks. Saturdays are for revision and are not counted. If you study 1 hour a day, stretch each week into about 1.5 weeks; at 2 hours a day, compress it to about 0.75.

<!-- BEGIN:schedule -->
<details>
<summary><strong>Phase 0: Getting Started</strong> (weeks 1-1)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 1 | Phase 0: Getting started; `values-and-variables`, Pass 1 (problems 01-30) |

</details>

<details>
<summary><strong>Phase 1: JavaScript Fundamentals</strong> (weeks 1-21)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 1 | Phase 0: Getting started; `values-and-variables`, Pass 1 (problems 01-30) |
| 2 | `values-and-variables`, Pass 1 (problems 01-30) (continued); `primitive-data-types`, Pass 1 (problems 01-30) |
| 3 | `primitive-data-types`, Pass 1 (problems 01-30) (continued); `type-conversion-and-coercion`, Pass 1 (problems 01-30); `operators`, Pass 1 (problems 01-30) |
| 4 | `operators`, Pass 1 (problems 01-30) (continued); `values-and-variables`, Pass 2 (problems 31-50); `primitive-data-types`, Pass 2 (problems 31-50) |
| 5 | `primitive-data-types`, Pass 2 (problems 31-50) (continued); `type-conversion-and-coercion`, Pass 2 (problems 31-50); `operators`, Pass 2 (problems 31-50) |
| 6 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 7 | `operators`, Pass 2 (problems 31-50) (continued); `strings-and-template-literals`, Pass 1 (problems 01-30); `conditionals`, Pass 1 (problems 01-30) |
| 8 | `conditionals`, Pass 1 (problems 01-30) (continued); `loops`, Pass 1 (problems 01-30) |
| 9 | `loops`, Pass 1 (problems 01-30) (continued); `nested-loops`, Pass 1 (problems 01-30) |
| 10 | `nested-loops`, Pass 1 (problems 01-30) (continued); `strings-and-template-literals`, Pass 2 (problems 31-50); `conditionals`, Pass 2 (problems 31-50); `loops`, Pass 2 (problems 31-50) |
| 11 | `loops`, Pass 2 (problems 31-50) (continued); `nested-loops`, Pass 2 (problems 31-50) |
| 12 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 13 | `functions`, Pass 1 (problems 01-30); `scope-and-arrow-functions`, Pass 1 (problems 01-30) |
| 14 | `scope-and-arrow-functions`, Pass 1 (problems 01-30) (continued); `arrays-basics`, Pass 1 (problems 01-30) |
| 15 | `arrays-basics`, Pass 1 (problems 01-30) (continued); `objects-basics`, Pass 1 (problems 01-30) |
| 16 | `objects-basics`, Pass 1 (problems 01-30) (continued); `functions`, Pass 2 (problems 31-50); `scope-and-arrow-functions`, Pass 2 (problems 31-50) |
| 17 | `scope-and-arrow-functions`, Pass 2 (problems 31-50) (continued); `arrays-basics`, Pass 2 (problems 31-50); `objects-basics`, Pass 2 (problems 31-50) |
| 18 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 19 | `objects-basics`, Pass 2 (problems 31-50) (continued); `input-and-output`, Pass 1 (problems 01-30); `error-handling-and-debugging`, Pass 1 (problems 01-30) |
| 20 | `error-handling-and-debugging`, Pass 1 (problems 01-30) (continued); `input-and-output`, Pass 2 (problems 31-50); `error-handling-and-debugging`, Pass 2 (problems 31-50) |
| 21 | `error-handling-and-debugging`, Pass 2 (problems 31-50) (continued); Phase 1 checkpoint and review |

</details>

<details>
<summary><strong>Phase 2: Logic Building and Computational Thinking</strong> (weeks 22-35)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 22 | `pseudocode-and-dry-runs`, Pass 1 (problems 01-30); `counters-accumulators-flags`, Pass 1 (problems 01-30) |
| 23 | `counters-accumulators-flags`, Pass 1 (problems 01-30) (continued); `digit-manipulation`, Pass 1 (problems 01-30) |
| 24 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 25 | `digit-manipulation`, Pass 1 (problems 01-30) (continued); `counting-problems`, Pass 1 (problems 01-30); `pseudocode-and-dry-runs`, Pass 2 (problems 31-50) |
| 26 | `pseudocode-and-dry-runs`, Pass 2 (problems 31-50) (continued); `counters-accumulators-flags`, Pass 2 (problems 31-50); `digit-manipulation`, Pass 2 (problems 31-50) |
| 27 | `digit-manipulation`, Pass 2 (problems 31-50) (continued); `counting-problems`, Pass 2 (problems 31-50); `pattern-printing`, Pass 1 (problems 01-30) |
| 28 | `pattern-printing`, Pass 1 (problems 01-30) (continued); `arithmetic-patterns-and-math`, Pass 1 (problems 01-30) |
| 29 | `arithmetic-patterns-and-math`, Pass 1 (problems 01-30) (continued); `primes-factors-gcd-lcm`, Pass 1 (problems 01-30) |
| 30 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 31 | `primes-factors-gcd-lcm`, Pass 1 (problems 01-30) (continued); `recursion-intuition`, Pass 1 (problems 01-30); `pattern-printing`, Pass 2 (problems 31-50) |
| 32 | `pattern-printing`, Pass 2 (problems 31-50) (continued); `arithmetic-patterns-and-math`, Pass 2 (problems 31-50); `primes-factors-gcd-lcm`, Pass 2 (problems 31-50) |
| 33 | `primes-factors-gcd-lcm`, Pass 2 (problems 31-50) (continued); `recursion-intuition`, Pass 2 (problems 31-50); `test-cases-and-edge-cases`, Pass 1 (problems 01-30) |
| 34 | `test-cases-and-edge-cases`, Pass 1 (problems 01-30) (continued); `test-cases-and-edge-cases`, Pass 2 (problems 31-50) |
| 35 | `test-cases-and-edge-cases`, Pass 2 (problems 31-50) (continued); Phase 2 checkpoint and review; `array-traversal-and-mutation`, Pass 1 (problems 01-30) |

</details>

<details>
<summary><strong>Phase 3: Strong JavaScript Foundations for DSA</strong> (weeks 35-55)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 35 | `test-cases-and-edge-cases`, Pass 2 (problems 31-50) (continued); Phase 2 checkpoint and review; `array-traversal-and-mutation`, Pass 1 (problems 01-30) |
| 36 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 37 | `array-traversal-and-mutation`, Pass 1 (problems 01-30) (continued); `searching-and-filtering`, Pass 1 (problems 01-30) |
| 38 | `searching-and-filtering`, Pass 1 (problems 01-30) (continued); `sorting-basics`, Pass 1 (problems 01-30); `strings-and-character-processing`, Pass 1 (problems 01-30) |
| 39 | `strings-and-character-processing`, Pass 1 (problems 01-30) (continued); `array-traversal-and-mutation`, Pass 2 (problems 31-50) |
| 40 | `array-traversal-and-mutation`, Pass 2 (problems 31-50) (continued); `searching-and-filtering`, Pass 2 (problems 31-50); `sorting-basics`, Pass 2 (problems 31-50) |
| 41 | `sorting-basics`, Pass 2 (problems 31-50) (continued); `strings-and-character-processing`, Pass 2 (problems 31-50); `objects-as-lookup-tables`, Pass 1 (problems 01-30) |
| 42 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 43 | `objects-as-lookup-tables`, Pass 1 (problems 01-30) (continued); `map-and-set`, Pass 1 (problems 01-30) |
| 44 | `map-and-set`, Pass 1 (problems 01-30) (continued); `frequency-counters`, Pass 1 (problems 01-30); `matrices-and-2d-arrays`, Pass 1 (problems 01-30) |
| 45 | `matrices-and-2d-arrays`, Pass 1 (problems 01-30) (continued); `objects-as-lookup-tables`, Pass 2 (problems 31-50) |
| 46 | `objects-as-lookup-tables`, Pass 2 (problems 31-50) (continued); `map-and-set`, Pass 2 (problems 31-50); `frequency-counters`, Pass 2 (problems 31-50) |
| 47 | `frequency-counters`, Pass 2 (problems 31-50) (continued); `matrices-and-2d-arrays`, Pass 2 (problems 31-50); `references-copying-and-mutability`, Pass 1 (problems 01-30) |
| 48 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 49 | `references-copying-and-mutability`, Pass 1 (problems 01-30) (continued); `helpers-and-function-composition`, Pass 1 (problems 01-30) |
| 50 | `helpers-and-function-composition`, Pass 1 (problems 01-30) (continued); `recursion-and-the-call-stack`, Pass 1 (problems 01-30) |
| 51 | `javascript-pitfalls`, Pass 1 (problems 01-30); `references-copying-and-mutability`, Pass 2 (problems 31-50) |
| 52 | `references-copying-and-mutability`, Pass 2 (problems 31-50) (continued); `helpers-and-function-composition`, Pass 2 (problems 31-50); `recursion-and-the-call-stack`, Pass 2 (problems 31-50) |
| 53 | `recursion-and-the-call-stack`, Pass 2 (problems 31-50) (continued); `javascript-pitfalls`, Pass 2 (problems 31-50); Phase 3 checkpoint and review |
| 54 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 55 | Phase 3 checkpoint and review (continued); `measuring-algorithm-efficiency`, Pass 1 (problems 01-30) |

</details>

<details>
<summary><strong>Phase 4: Complexity Analysis</strong> (weeks 55-62)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 55 | Phase 3 checkpoint and review (continued); `measuring-algorithm-efficiency`, Pass 1 (problems 01-30) |
| 56 | `measuring-algorithm-efficiency`, Pass 1 (problems 01-30) (continued); `big-o-notation`, Pass 1 (problems 01-30); `analyzing-loops-and-recursion`, Pass 1 (problems 01-30) |
| 57 | `analyzing-loops-and-recursion`, Pass 1 (problems 01-30) (continued); `brute-force-vs-optimized`, Pass 1 (problems 01-30) |
| 58 | `brute-force-vs-optimized`, Pass 1 (problems 01-30) (continued); `measuring-algorithm-efficiency`, Pass 2 (problems 31-50); `big-o-notation`, Pass 2 (problems 31-50) |
| 59 | `big-o-notation`, Pass 2 (problems 31-50) (continued); `analyzing-loops-and-recursion`, Pass 2 (problems 31-50) |
| 60 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 61 | `brute-force-vs-optimized`, Pass 2 (problems 31-50); Phase 4 checkpoint and review |
| 62 | Phase 4 checkpoint and review (continued); `arrays-and-dynamic-arrays`, Pass 1 (problems 01-30); `strings-as-data-structures`, Pass 1 (problems 01-30) |

</details>

<details>
<summary><strong>Phase 5: Core Data Structures</strong> (weeks 62-81)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 62 | Phase 4 checkpoint and review (continued); `arrays-and-dynamic-arrays`, Pass 1 (problems 01-30); `strings-as-data-structures`, Pass 1 (problems 01-30) |
| 63 | `strings-as-data-structures`, Pass 1 (problems 01-30) (continued); `linked-lists`, Pass 1 (problems 01-30) |
| 64 | `linked-lists`, Pass 1 (problems 01-30) (continued); `stacks`, Pass 1 (problems 01-30) |
| 65 | `stacks`, Pass 1 (problems 01-30) (continued); `arrays-and-dynamic-arrays`, Pass 2 (problems 31-50) |
| 66 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 67 | `arrays-and-dynamic-arrays`, Pass 2 (problems 31-50) (continued); `strings-as-data-structures`, Pass 2 (problems 31-50); `linked-lists`, Pass 2 (problems 31-50) |
| 68 | `linked-lists`, Pass 2 (problems 31-50) (continued); `stacks`, Pass 2 (problems 31-50); `queues-and-deques`, Pass 1 (problems 01-30) |
| 69 | `queues-and-deques`, Pass 1 (problems 01-30) (continued); `hash-tables-and-sets`, Pass 1 (problems 01-30) |
| 70 | `hash-tables-and-sets`, Pass 1 (problems 01-30) (continued); `trees-and-binary-trees`, Pass 1 (problems 01-30) |
| 71 | `trees-and-binary-trees`, Pass 1 (problems 01-30) (continued); `binary-search-trees`, Pass 1 (problems 01-30) |
| 72 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 73 | `binary-search-trees`, Pass 1 (problems 01-30) (continued); `queues-and-deques`, Pass 2 (problems 31-50); `hash-tables-and-sets`, Pass 2 (problems 31-50) |
| 74 | `hash-tables-and-sets`, Pass 2 (problems 31-50) (continued); `trees-and-binary-trees`, Pass 2 (problems 31-50) |
| 75 | `trees-and-binary-trees`, Pass 2 (problems 31-50) (continued); `binary-search-trees`, Pass 2 (problems 31-50); `heaps-and-priority-queues`, Pass 1 (problems 01-30) |
| 76 | `heaps-and-priority-queues`, Pass 1 (problems 01-30) (continued); `graph-fundamentals`, Pass 1 (problems 01-30) |
| 77 | `graph-fundamentals`, Pass 1 (problems 01-30) (continued); `choosing-data-structures`, Pass 1 (problems 01-30) |
| 78 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 79 | `choosing-data-structures`, Pass 1 (problems 01-30) (continued); `heaps-and-priority-queues`, Pass 2 (problems 31-50) |
| 80 | `heaps-and-priority-queues`, Pass 2 (problems 31-50) (continued); `graph-fundamentals`, Pass 2 (problems 31-50); `choosing-data-structures`, Pass 2 (problems 31-50) |
| 81 | `choosing-data-structures`, Pass 2 (problems 31-50) (continued); Phase 5 checkpoint and review |

</details>

<details>
<summary><strong>Phase 6: Searching and Sorting Algorithms</strong> (weeks 82-95)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 82 | `linear-search`, Pass 1 (problems 01-30); `binary-search`, Pass 1 (problems 01-30) |
| 83 | `binary-search`, Pass 1 (problems 01-30) (continued); `binary-search-variations`, Pass 1 (problems 01-30) |
| 84 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 85 | `binary-search-variations`, Pass 1 (problems 01-30) (continued); `elementary-sorts`, Pass 1 (problems 01-30) |
| 86 | `elementary-sorts`, Pass 1 (problems 01-30) (continued); `linear-search`, Pass 2 (problems 31-50); `binary-search`, Pass 2 (problems 31-50) |
| 87 | `binary-search`, Pass 2 (problems 31-50) (continued); `binary-search-variations`, Pass 2 (problems 31-50) |
| 88 | `binary-search-variations`, Pass 2 (problems 31-50) (continued); `elementary-sorts`, Pass 2 (problems 31-50); `merge-sort`, Pass 1 (problems 01-30) |
| 89 | `merge-sort`, Pass 1 (problems 01-30) (continued); `quicksort`, Pass 1 (problems 01-30) |
| 90 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 91 | `quicksort`, Pass 1 (problems 01-30) (continued); `counting-sort`, Pass 1 (problems 01-30) |
| 92 | `counting-sort`, Pass 1 (problems 01-30) (continued); `sorting-based-problem-solving`, Pass 1 (problems 01-30) |
| 93 | `sorting-based-problem-solving`, Pass 1 (problems 01-30) (continued); `merge-sort`, Pass 2 (problems 31-50); `quicksort`, Pass 2 (problems 31-50) |
| 94 | `quicksort`, Pass 2 (problems 31-50) (continued); `counting-sort`, Pass 2 (problems 31-50); `sorting-based-problem-solving`, Pass 2 (problems 31-50) |
| 95 | `sorting-based-problem-solving`, Pass 2 (problems 31-50) (continued); Phase 6 checkpoint and review; `hash-map-and-set-techniques`, Pass 1 (problems 01-30) |

</details>

<details>
<summary><strong>Phase 7: Essential Problem-Solving Patterns</strong> (weeks 95-124)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 95 | `sorting-based-problem-solving`, Pass 2 (problems 31-50) (continued); Phase 6 checkpoint and review; `hash-map-and-set-techniques`, Pass 1 (problems 01-30) |
| 96 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 97 | `hash-map-and-set-techniques`, Pass 1 (problems 01-30) (continued); `two-pointers`, Pass 1 (problems 01-30) |
| 98 | `two-pointers`, Pass 1 (problems 01-30) (continued); `sliding-window`, Pass 1 (problems 01-30) |
| 99 | `sliding-window`, Pass 1 (problems 01-30) (continued); `prefix-sums`, Pass 1 (problems 01-30) |
| 100 | `prefix-sums`, Pass 1 (problems 01-30) (continued); `hash-map-and-set-techniques`, Pass 2 (problems 31-50); `two-pointers`, Pass 2 (problems 31-50) |
| 101 | `two-pointers`, Pass 2 (problems 31-50) (continued); `sliding-window`, Pass 2 (problems 31-50) |
| 102 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 103 | `sliding-window`, Pass 2 (problems 31-50) (continued); `prefix-sums`, Pass 2 (problems 31-50); `fast-and-slow-pointers`, Pass 1 (problems 01-30) |
| 104 | `fast-and-slow-pointers`, Pass 1 (problems 01-30) (continued); `binary-search-on-answer-space`, Pass 1 (problems 01-30) |
| 105 | `binary-search-on-answer-space`, Pass 1 (problems 01-30) (continued); `recursion-and-backtracking`, Pass 1 (problems 01-30) |
| 106 | `recursion-and-backtracking`, Pass 1 (problems 01-30) (continued); `divide-and-conquer`, Pass 1 (problems 01-30) |
| 107 | `divide-and-conquer`, Pass 1 (problems 01-30) (continued); `fast-and-slow-pointers`, Pass 2 (problems 31-50); `binary-search-on-answer-space`, Pass 2 (problems 31-50) |
| 108 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 109 | `binary-search-on-answer-space`, Pass 2 (problems 31-50) (continued); `recursion-and-backtracking`, Pass 2 (problems 31-50); `divide-and-conquer`, Pass 2 (problems 31-50) |
| 110 | `divide-and-conquer`, Pass 2 (problems 31-50) (continued); `greedy-algorithms`, Pass 1 (problems 01-30) |
| 111 | `greedy-algorithms`, Pass 1 (problems 01-30) (continued); `breadth-first-search`, Pass 1 (problems 01-30) |
| 112 | `breadth-first-search`, Pass 1 (problems 01-30) (continued); `depth-first-search`, Pass 1 (problems 01-30) |
| 113 | `depth-first-search`, Pass 1 (problems 01-30) (continued); `dp-memoization`, Pass 1 (problems 01-30) |
| 114 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 115 | `dp-memoization`, Pass 1 (problems 01-30) (continued); `greedy-algorithms`, Pass 2 (problems 31-50); `breadth-first-search`, Pass 2 (problems 31-50) |
| 116 | `breadth-first-search`, Pass 2 (problems 31-50) (continued); `depth-first-search`, Pass 2 (problems 31-50) |
| 117 | `depth-first-search`, Pass 2 (problems 31-50) (continued); `dp-memoization`, Pass 2 (problems 31-50); `dp-tabulation`, Pass 1 (problems 01-30) |
| 118 | `dp-tabulation`, Pass 1 (problems 01-30) (continued); `intervals-and-merging`, Pass 1 (problems 01-30) |
| 119 | `intervals-and-merging`, Pass 1 (problems 01-30) (continued); `matrix-traversal`, Pass 1 (problems 01-30) |
| 120 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 121 | `matrix-traversal`, Pass 1 (problems 01-30) (continued); `monotonic-stacks-and-queues`, Pass 1 (problems 01-30) |
| 122 | `monotonic-stacks-and-queues`, Pass 1 (problems 01-30) (continued); `dp-tabulation`, Pass 2 (problems 31-50); `intervals-and-merging`, Pass 2 (problems 31-50) |
| 123 | `intervals-and-merging`, Pass 2 (problems 31-50) (continued); `matrix-traversal`, Pass 2 (problems 31-50); `monotonic-stacks-and-queues`, Pass 2 (problems 31-50) |
| 124 | `monotonic-stacks-and-queues`, Pass 2 (problems 31-50) (continued); Phase 7 checkpoint and review |

</details>

<details>
<summary><strong>Phase 8: Applied DSA and Interview Readiness</strong> (weeks 125-134)</summary>

| Week | What to do (about 7.5 hours: 1.5 hours a day, Monday to Friday) |
|---|---|
| 125 | `debugging-and-code-reading`, Pass 1 (problems 01-30); `array-and-string-interview-problems`, Pass 1 (problems 01-30) |
| 126 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 127 | `array-and-string-interview-problems`, Pass 1 (problems 01-30) (continued); `data-structure-interview-problems`, Pass 1 (problems 01-30) |
| 128 | `data-structure-interview-problems`, Pass 1 (problems 01-30) (continued); `algorithm-and-pattern-interview-problems`, Pass 1 (problems 01-30) |
| 129 | `algorithm-and-pattern-interview-problems`, Pass 1 (problems 01-30) (continued); `debugging-and-code-reading`, Pass 2 (problems 31-50) |
| 130 | `debugging-and-code-reading`, Pass 2 (problems 31-50) (continued); `array-and-string-interview-problems`, Pass 2 (problems 31-50); `data-structure-interview-problems`, Pass 2 (problems 31-50) |
| 131 | `data-structure-interview-problems`, Pass 2 (problems 31-50) (continued); `algorithm-and-pattern-interview-problems`, Pass 2 (problems 31-50); `refactoring-and-clean-code`, Pass 1 (problems 01-30) |
| 132 | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |
| 133 | `refactoring-and-clean-code`, Pass 1 (problems 01-30) (continued); `refactoring-and-clean-code`, Pass 2 (problems 31-50) |
| 134 | `refactoring-and-clean-code`, Pass 2 (problems 31-50) (continued); Phase 8 checkpoint and review |

</details>

Total: **134 weeks** at 1.5 hours a day, including a catch-up week after every five study weeks.
<!-- END:schedule -->

## When to move on

Do not use the clock to decide; use the **checkpoints**. Before the next phase:

- [ ] You passed the phase's checkpoint in [assessments/](assessments/phase-assessments.md).
- [ ] Every mastery checklist item in the phase's topics is ticked.
- [ ] You can explain, in your own words, what the phase's main idea is for.

If a checkpoint shows weak spots, return to just those topics, redo problems from the middle of the 50 (21-40), and retake the relevant checkpoint questions in a few days. Revisiting prerequisites is not going backwards; it is how the next phase becomes manageable.
