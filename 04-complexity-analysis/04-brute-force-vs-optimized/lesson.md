# Brute Force vs Optimized Solutions

> **Phase 4 · Topic 4 of 4 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine a shop website with 200,000 products. A visitor types a word into the search box, and your code checks every product name, one by one. With 200 products nobody notices. With 200,000 products and a thousand visitors a minute, the page freezes. The code is correct. It simply does far more work than it needs to.

The same story appears everywhere:

- A **spell checker** that scans the whole dictionary for every word you type.
- A **nightly report** that re-adds the same sales figures for each of its ten thousand questions ("how much did we sell between day 12 and day 40?").
- A **game** that compares every character with every other character, every frame, to detect collisions.
- A **coding interview**, where the interviewer says "that works, can you do better?" as soon as you finish your first answer.

This lesson teaches one habit that answers all of them. First write the **brute-force** solution: the direct way that tries everything. Then find *where the work is wasted* and remove the waste with one of a small set of tools, which we call **levers**. Finally, **prove** that the faster version gives the same answers, and **count** how much work it saved.

In DSA this is the thread that connects what follows. A hash table makes look-ups cheap. Sorting puts related items side by side. Binary search skips half the work because the data is sorted. Each later topic is one of this lesson's levers, studied in depth, and Phase 7 revisits them pattern by pattern. Here you meet each lever once, to feel what it buys and what it costs.

## B. Prerequisites

You should already understand these ideas. Each item links to the lesson that taught it.

- Counting steps with a counter variable, and growth words such as linear and quadratic: [Measuring Efficiency](../../04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md), [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md).
- Nested loops, and leaving them early with `return`: [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Functions, including passing a function into another function: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md) and [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md).
- Arrays and sorting a copy with a comparator: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md).
- Objects, `Map` and `Set` as look-up tables: [Objects as Lookup Tables](../../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md) and [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Recursion with a base case: [Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md).
- Edge cases: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).

## C. Explanation from zero

### C.1 The first working answer: brute force

**Brute force** means solving a problem in the most direct way, by trying every possibility or doing every step, with no cleverness.

Analogy: you have lost your keys. The brute-force plan is to check every room, every pocket and every drawer. It will find the keys if they are in the house. It may take all evening.

Why write it first, even when you suspect it is slow?

1. **It is usually correct.** The direct idea leaves little room for subtle mistakes.
2. **It is a reference.** You will later write a faster version. How do you know it is right? You compare its answers with the brute force on many inputs. Without the reference you can only hope.
3. **It shows where the time goes.** Its inner loop usually points at the wasted work.
4. **Sometimes it is enough.** For 30 items the brute force finishes instantly, and a clever version only adds risk.

### C.2 Where the waste hides

1. **Work after the answer is known.** You found the keys in the kitchen and kept searching the garage. In code: a loop that keeps going after it has what it needs.
2. **The same work done again.** A café owner is asked ten times a day "how many cups did we sell this week?" Re-counting every receipt each time is wasteful: count once and write the number on a board. In code: re-adding the same numbers, recomputing an average inside a loop, calling a function with the same arguments again and again.
3. **Work that cannot matter.** In an alphabetical phone book, once you pass the place where a name would be, you can stop: the order proves the remaining names do not matter. In code: comparing items that a known property (such as sorted order) rules out.
4. **Hidden loops.** Some single lines contain a loop. `list.includes(x)` looks at the items one by one, so calling it inside a loop over `n` items makes a loop inside a loop. A line that looks like one step can cost `n` steps.

### C.3 The workflow

Use the same seven steps for every problem in this topic.

```text
1. Say the task in words and write a small example with its answer.
2. Write the brute force. Test it on the example.
3. Count its steps on small and then bigger inputs.
4. Find the wasted work: what does the inner loop repeat, or do after the answer is known?
5. Choose a lever (section C.4) and write the optimized version. Keep the brute force in the file.
6. Verify: both versions must agree on many inputs, including edge cases.
7. Count again and decide: is the gain big enough, for the sizes that matter, to justify the extra code?
```

### C.4 The seven levers

A **lever** is a general way to remove one kind of waste. Each has an everyday picture and a price.

| Lever | Everyday picture | Waste it removes | What it costs |
|---|---|---|---|
| **Early exit** | Stop reading the menu once you find a dish you like | Work after the answer is known | Nothing, but the *worst* case is unchanged |
| **Precomputation** | The index at the back of a book | The same work repeated for every question | Time to build it once, memory to keep it |
| **Sorting** | An alphabetical phone book | Comparing items that order rules out; puts related items side by side | O(n log n) time, plus a copy if the original must stay unchanged |
| **Hashing** | A coat-check ticket: hand it over, get the coat, no searching | Scanning to find an item | O(n) memory for the `Set` or `Map` |
| **Prefix sums** | A car's odometer: the distance between two points is one subtraction | Re-adding the same numbers for each range question | O(n) memory for the running totals |
| **Two indexes** | Two fingers walking in from both ends of a sorted list | A loop inside a loop, when order lets you discard items | Needs sorted data |
| **Caching** | A sticky note with answers you already worked out | Calling a function with the same input again | One stored answer per distinct input |

Four notes. **Early exit** helps the lucky and typical case, but if the thing you look for is absent you still read everything. **Precomputation** pays off when you ask *many* questions about the *same* data; for one question you pay for the index and never reuse it. **Sorting** is not a speed-up by itself: it arranges the data so that something cheaper becomes possible (neighbours, early stopping, two indexes), and `sort()` changes the array it is called on. **Caching** of a recursive function is also called **memoization**. Prefix sums and two indexes are a first look here; each is a whole pattern in Phase 7.

### C.5 Time versus space

None of the levers is free: hashing needs a `Set`, prefix sums need an array, caching needs a table, sorting without damaging the input needs a copy. You are **spending memory to buy speed**, a **time-space trade-off**. **Auxiliary space** is the *extra* memory your algorithm creates (total space also counts the input and output); "O(n) space" for a `Set` below means auxiliary space.

The same task, "does this list contain a repeated value?", solved three ways:

| Approach | Time | Auxiliary space | Note |
|---|---|---|---|
| Compare every pair | O(n²) | O(1) | Simplest. Early exit helps if a repeat is near the start. |
| Sort a copy, compare neighbours | O(n log n) | O(n) | Repeats become neighbours after sorting. |
| Keep a `Set` of values seen | O(n) average | O(n) | Fastest, uses the most memory. |

There is no single best row. For 20 items the first row is perfect. If speed matters most, the last.

### C.6 Reading the constraints: is it worth it?

An optimization has a price: more code, more chances for bugs, more memory. So ask first: **is the brute force fast enough for the input sizes I will really get?**

For planning, assume a computer performs about **100 million simple steps per second** (a rough rule of thumb; real speed depends on the machine, the engine and the code). If the problem allows about a second, you can afford roughly 100 million steps. This code compares two growth rates with that budget:

```js
const budget = 100000000;
const sizes = [1000, 100000, 1000000];

for (const n of sizes) {
  const nLogN = Math.round(n * Math.log2(n));
  const nSquared = n * n;
  const verdictQuadratic = nSquared <= budget ? 'fits' : 'too slow';
  const verdictLinearithmic = nLogN <= budget ? 'fits' : 'too slow';
  console.log('n = ' + n + ': n log n = ' + nLogN + ' (' + verdictLinearithmic + '), n squared = ' + nSquared + ' (' + verdictQuadratic + ')');
}
```

```output
n = 1000: n log n = 9966 (fits), n squared = 1000000 (fits)
n = 100000: n log n = 1660964 (fits), n squared = 10000000000 (too slow)
n = 1000000: n log n = 19931569 (fits), n squared = 1000000000000 (too slow)
```

With 1,000 items the brute-force pairs idea needs about a million steps, which is instant: do not optimize it. With 100,000 items it needs ten billion steps, which takes minutes: you must redesign. That is why problem statements list limits such as "`n` is at most 100,000": the limit tells you which growth rate you can afford.

Other reasons the brute force can win:

- **Few questions.** Building an index costs about `n` steps, so for a single question the plain scan is cheaper overall.
- **Changing data.** A precomputed table goes out of date, and rebuilding it can cancel the saving.
- **Tiny inputs.** A `Set` has an overhead that a short loop does not.
- **Readability.** A clear 5-line brute force that runs in a millisecond beats a clever 30-line version nobody can maintain.

### C.7 Verify the fast version and count the work

**Verification.** A faster function with a wrong answer is worse than a slow correct one. Run both versions on many inputs and compare. For small inputs you can be **exhaustive**: try *every* list up to some small length and value range. Bugs usually show up on tiny inputs (an empty list, one item, all items equal, a repeat at the very end). When the versions disagree, an exhaustive search in order of size also gives you the **smallest failing input**, the best starting point for debugging.

**Counting, not timing.** A stopwatch gives a different number on each run and each computer. A **step counter** (a variable you add to each time the basic operation happens) gives the same number every time. Every example and solution in this topic uses one. You decide what a step is (a comparison, a look-up, an addition, a call) and say so in a comment next to the `+= 1`.

## D. Syntax and rules

There is no brand-new syntax. These are the small tools used in every example, so learn them as a kit.

### D.1 The step counter and the `measure` helper

```js
let steps = 0; // total number of basic operations since the last reset

function measure(run) {
  steps = 0; // start counting from zero
  const answer = run(); // run the function we want to measure
  return { answer: answer, steps: steps };
}

function countUp(limit) {
  let total = 0;
  for (let value = 1; value <= limit; value += 1) {
    steps += 1; // one addition
    total += value;
  }
  return total;
}

const result = measure(() => countUp(10));
console.log(result.answer, result.steps);
```

```output
55 10
```

Piece by piece:

1. `let steps = 0;` sits outside every function, so all functions can add to it. It is `let` because the value changes.
2. `measure` receives a function `run` (such as `() => countUp(10)`), resets `steps`, calls it, and returns the answer and the step count together.
3. `steps += 1;` inside `countUp` is the instrumentation. It does not change what the function returns.

### D.2 Set and Map, in one glance

- `const seen = new Set();` makes an empty set. `seen.add(value)` stores a value. `seen.has(value)` answers `true` or `false` in about one step.
- `const table = new Map();` makes an empty map. `table.set(key, value)`, `table.get(key)` and `table.has(key)` work the same way with key-value pairs.

### D.3 The prefix-sum table

For `numbers` of length `n`, build `prefix` of length `n + 1`:

```text
prefix[0] = 0
prefix[i + 1] = prefix[i] + numbers[i]
```

`prefix[i]` is the total of the first `i` numbers. The total of `numbers[from]` to `numbers[to]` (both included) is:

```text
prefix[to + 1] - prefix[from]
```

The extra `0` at the front is there so that a range starting at index 0 needs no special case: `prefix[from]` is `prefix[0]`, which is 0.

### D.4 The cache pattern

```text
function slowThing(input):
    if cache has input: return the stored answer
    answer = do the real work
    store answer in cache under input
    return answer
```

The cache is created **outside** the recursion (or passed down), so that every call shares the same one. The key must identify the arguments **exactly**: two different calls must never share a key.

### D.5 Sorting a copy

```js
const prices = [30, 5, 12];
const sortedPrices = prices.slice().sort((a, b) => a - b);
console.log(prices.join(' '), '|', sortedPrices.join(' '));
```

```output
30 5 12 | 5 12 30
```

`slice()` with no arguments makes a copy. `sort` changes the array it is called on (and also returns it), so sorting the copy leaves the original alone. Without a comparator, `sort` compares values as **text**, which puts `100` before `25`. For numbers, pass `(a, b) => a - b`.

### Rules of the topic, with reasons

1. **Brute force first, and keep it.** It is both your first answer and your referee.
2. **Name what one step is** in a comment next to each `steps += 1`. "Steps" means nothing until you say what you count.
3. **Compare, never assume.** Test the optimized version against the brute force on many inputs, including the empty list, one item and all-equal items.
4. **State the price of every lever:** extra memory, extra setup time, or a precondition such as sorted input.
5. **Count honestly.** Include the cost of building the table, the set or the sorted copy, and do not change the caller's array (sort a copy).
6. **Check the limits before optimizing.** If the brute force already fits the budget, stop. Say what `n` is in every complexity statement.

## E. Code examples

### Example 1: Duplicate check, pairs against a Set

**The problem in words.** A list of guest names is given. Does any name appear twice?

**The plan.**

```text
Brute force: for every pair (first, second) with first before second:
                 if the two names are equal, return true   (early exit)
             return false
Fast:        keep a set of names seen so far
             for each name: if it is in the set, return true; otherwise add it
             return false
```

**The code and its verified output.**

```js
let steps = 0;

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasRepeatBrute(names) {
  for (let first = 0; first < names.length; first += 1) {
    for (let second = first + 1; second < names.length; second += 1) {
      steps += 1; // one comparison of two names
      if (names[first] === names[second]) {
        return true; // early exit: the answer is known
      }
    }
  }
  return false;
}

function hasRepeatSet(names) {
  const seen = new Set();
  for (const name of names) {
    steps += 1; // one look-up in the set
    if (seen.has(name)) {
      return true;
    }
    seen.add(name);
  }
  return false;
}

const distinct = [];
for (let value = 0; value < 1000; value += 1) {
  distinct.push(value);
}
const repeatAtStart = distinct.slice();
repeatAtStart[1] = repeatAtStart[0];
const repeatAtEnd = distinct.slice();
repeatAtEnd[999] = repeatAtEnd[998];

const cases = [
  ['repeat at the start', repeatAtStart],
  ['no repeat', distinct],
  ['repeat at the end', repeatAtEnd],
];
for (const item of cases) {
  const brute = measure(() => hasRepeatBrute(item[1]));
  const fast = measure(() => hasRepeatSet(item[1]));
  console.log(item[0] + ': brute ' + brute.steps + ' steps, set ' + fast.steps + ' steps, same answer ' + (brute.answer === fast.answer));
}
```

```output
repeat at the start: brute 1 steps, set 2 steps, same answer true
no repeat: brute 499500 steps, set 1000 steps, same answer true
repeat at the end: brute 499500 steps, set 1000 steps, same answer true
```

**Line by line.**

1. `let steps = 0;` and `measure` are the kit from section D.1.
2. `hasRepeatBrute` has a loop inside a loop. The inner index starts at `first + 1`, so every pair is looked at once and no name is compared with itself. `steps += 1;` counts each comparison, and `return true;` inside the loops is the **early exit**.
3. `hasRepeatSet` visits each name once. `seen.has(name)` asks "have I met this name before?" in about one step. `seen.add(name);` runs only for names not yet in the set, so the set holds exactly the names seen so far.
4. The `for` loop with `push` builds the numbers 0 to 999 (no repeats). The two `slice()` copies are changed so that a repeat sits at the start or at the end.
5. The `cases` loop measures both versions on each list and prints the step counts and whether the answers agree.

**Reading the result.** When the repeat sits at the start, the brute force wins with **1** step against 2. On the other two lines it needs 499,500 steps (that is 1000 × 999 / 2) against 1,000. Early exit helps only the lucky cases. The set version is the safe choice for large inputs, and it pays with O(n) memory.

### Example 2: Many range totals, with prefix sums

**The problem in words.** A shop has the sales of 1,000 days. A manager asks 500 questions of the form "what is the total from day `a` to day `b`?". Answer all of them.

**The plan.**

```text
Brute force: for each question, add up the days from a to b.
Prefix sums: build the table prefix once (one pass over the days).
             answer each question as prefix[b + 1] - prefix[a].
```

**The code and its verified output.**

```js
let steps = 0;

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function rangeTotalsBrute(numbers, ranges) {
  const totals = [];
  for (const range of ranges) {
    let total = 0;
    for (let index = range[0]; index <= range[1]; index += 1) {
      steps += 1; // one addition
      total += numbers[index];
    }
    totals.push(total);
  }
  return totals;
}

function rangeTotalsPrefix(numbers, ranges) {
  const prefix = [0];
  for (let index = 0; index < numbers.length; index += 1) {
    steps += 1; // one addition while building the table
    prefix.push(prefix[index] + numbers[index]);
  }
  const totals = [];
  for (const range of ranges) {
    steps += 1; // one subtraction to answer a question
    totals.push(prefix[range[1] + 1] - prefix[range[0]]);
  }
  return totals;
}

const sales = [];
for (let day = 1; day <= 1000; day += 1) {
  sales.push(day % 7);
}
const questions = [];
for (let start = 0; start < 500; start += 1) {
  questions.push([start, 999 - start]);
}

const slow = measure(() => rangeTotalsBrute(sales, questions));
const fast = measure(() => rangeTotalsPrefix(sales, questions));
console.log('brute force steps: ' + slow.steps);
console.log('prefix sums steps: ' + fast.steps);
console.log('same answers: ' + (slow.answer.join(',') === fast.answer.join(',')));
console.log('first three totals: ' + slow.answer.slice(0, 3).join(' '));
```

```output
brute force steps: 250500
prefix sums steps: 1500
same answers: true
first three totals: 3003 2996 2989
```

**Line by line.**

1. `rangeTotalsBrute` adds the numbers of each range from scratch. A question that covers 1,000 days costs 1,000 additions.
2. `rangeTotalsPrefix` first builds `prefix` (1,000 additions, counted), then answers each question with one subtraction (500 steps).
3. The questions `[start, 999 - start]` cover 1,000, 998, 996, ... days, so the brute force adds 250,500 numbers in total.
4. `slow.answer.join(',') === fast.answer.join(',')` compares the two answer lists as text. `===` on two different arrays is always `false`, because it compares identity.

**Reading the result.** The setup (1,000 steps) is paid once, then each question costs one step. With a single question the brute force would cost at most 1,000 and the prefix version 1,001. **Precomputation pays when many questions share the same data.**

### Example 3: Caching, the same call again and again

**The problem in words.** A child climbs a staircase taking 1 or 2 stairs at a time. How many different ways are there to reach stair `n`? To reach stair `n` the child came from stair `n - 1` (one step) or from stair `n - 2` (two steps), so `ways(n) = ways(n - 1) + ways(n - 2)`, with 1 way for stairs 0 and 1.

**The plan.**

```text
Plain:  ways(n) = ways(n - 1) + ways(n - 2)             (recursion)
Cached: before computing ways(n), look in the cache; after computing it, store it.
```

**The code and its verified output.**

```js
let steps = 0;

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function waysPlain(stairs) {
  steps += 1; // one call
  if (stairs <= 1) {
    return 1;
  }
  return waysPlain(stairs - 1) + waysPlain(stairs - 2);
}

function waysCached(stairs, cache) {
  steps += 1; // one call
  if (stairs <= 1) {
    return 1;
  }
  if (cache.has(stairs)) {
    return cache.get(stairs);
  }
  const answer = waysCached(stairs - 1, cache) + waysCached(stairs - 2, cache);
  cache.set(stairs, answer);
  return answer;
}

for (const stairs of [4, 10, 20]) {
  const plain = measure(() => waysPlain(stairs));
  const cached = measure(() => waysCached(stairs, new Map()));
  console.log('stairs ' + stairs + ': answer ' + plain.answer + ', plain ' + plain.steps + ' calls, cached ' + cached.steps + ' calls, same answer ' + (plain.answer === cached.answer));
}
```

```output
stairs 4: answer 5, plain 9 calls, cached 7 calls, same answer true
stairs 10: answer 89, plain 177 calls, cached 19 calls, same answer true
stairs 20: answer 10946, plain 21891 calls, cached 39 calls, same answer true
```

**Line by line.**

1. `waysPlain` is the recursive definition written directly. `steps += 1;` at the top counts every call.
2. `waysCached` has the same base case, then checks `cache.has(stairs)` before any recursion. After computing `answer`, `cache.set(stairs, answer)` stores it.
3. `new Map()` inside `measure(...)` gives each measurement a fresh cache, so measurements do not help each other.

**Reading the result.** The plain version recomputes the same small staircases again and again (the dry run below shows this for 4 stairs), so its calls grow by about 1.6 times for each extra stair. The cached version computes each stair once and its calls grow by 2 per stair. That is the difference between exponential and linear growth, bought with one stored answer per stair (O(n) memory).

### Example 4: One task, three levers

**The problem in words.** Prices are sorted from cheapest to dearest. Is there a pair of **different** items whose prices add up to exactly the gift-card balance `target`?

**The plan.**

```text
Brute force:    try every pair.
Hashing:        for each price, ask the set "have I already seen target - price?"
Two indexes:    left at the cheapest, right at the dearest (needs SORTED prices):
                sum too small -> left moves right; sum too big -> right moves left.
```

**The code and its verified output.**

```js
let steps = 0;

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function pairBrute(prices, target) {
  for (let first = 0; first < prices.length; first += 1) {
    for (let second = first + 1; second < prices.length; second += 1) {
      steps += 1; // one pair checked
      if (prices[first] + prices[second] === target) {
        return true;
      }
    }
  }
  return false;
}

function pairSet(prices, target) {
  const seen = new Set();
  for (const price of prices) {
    steps += 1; // one look-up
    if (seen.has(target - price)) {
      return true;
    }
    seen.add(price);
  }
  return false;
}

function pairTwoIndexes(sortedPrices, target) {
  let left = 0;
  let right = sortedPrices.length - 1;
  while (left < right) {
    steps += 1; // one pair checked
    const sum = sortedPrices[left] + sortedPrices[right];
    if (sum === target) {
      return true;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return false;
}

const prices = [];
for (let item = 1; item <= 2000; item += 1) {
  prices.push(item * 3);
}

for (const target of [3001, 9]) {
  const brute = measure(() => pairBrute(prices, target));
  const hashed = measure(() => pairSet(prices, target));
  const indexed = measure(() => pairTwoIndexes(prices, target));
  console.log('target ' + target + ' -> ' + brute.answer + ' | brute ' + brute.steps + ' | set ' + hashed.steps + ' | two indexes ' + indexed.steps);
}
```

```output
target 3001 -> false | brute 1999000 | set 2000 | two indexes 1999
target 9 -> true | brute 1 | set 2 | two indexes 1999
```

**Line by line.**

1. `pairBrute` checks every pair, with early exit when the sum matches.
2. `pairSet`: if some earlier price equals `target - price`, then that earlier price plus this one equals `target`. Adding to the set *after* the check stops a price from pairing with itself.
3. `pairTwoIndexes` starts at the two ends. A sum that is too small means the left price is too cheap even with the dearest remaining partner, so it can never be part of an answer: move `left`. A sum that is too big means the right price is too dear even with the cheapest partner: move `right`. This only works because the prices are sorted.
4. The prices are the multiples of 3 from 3 to 6000. Target 3001 is not a multiple of 3, so no pair works and every version does all its work. Target 9 is `3 + 6`, which the brute force finds at once.

**Reading the result.** Each version has a different best case. For target 9 the brute force wins with 1 step, while the two-index version needs 1,999 because it starts from the far ends. On the "no pair" input the brute force needs about two million steps and the others about two thousand. Memory: brute force O(1), the set O(n), and two indexes O(1) auxiliary (but it needs sorted input, and sorting costs O(n log n)).

### Example 5: Verify by trying every small input

**The problem in words.** We have three versions of the pair search. Does each agree with the brute force on **every** small input? The two-index version assumes sorted prices. What happens on unsorted lists?

**The plan.**

```text
allLists(maxLength, maxValue): build every list with length 0 to maxLength
                               and values 0 to maxValue.
for every list and every target: compare each fast version with the brute force.
count the disagreements and remember the first (smallest) failing input.
```

**The code and its verified output.**

```js
function pairBrute(prices, target) {
  for (let first = 0; first < prices.length; first += 1) {
    for (let second = first + 1; second < prices.length; second += 1) {
      if (prices[first] + prices[second] === target) {
        return true;
      }
    }
  }
  return false;
}

function pairSet(prices, target) {
  const seen = new Set();
  for (const price of prices) {
    if (seen.has(target - price)) {
      return true;
    }
    seen.add(price);
  }
  return false;
}

function pairTwoIndexes(sortedPrices, target) {
  let left = 0;
  let right = sortedPrices.length - 1;
  while (left < right) {
    const sum = sortedPrices[left] + sortedPrices[right];
    if (sum === target) {
      return true;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return false;
}

// Every list with 0..maxLength items, each item between 0 and maxValue.
function allLists(maxLength, maxValue) {
  const lists = [[]];
  const base = maxValue + 1;
  for (let length = 1; length <= maxLength; length += 1) {
    const total = base ** length;
    for (let code = 0; code < total; code += 1) {
      const list = [];
      let rest = code;
      for (let slot = 0; slot < length; slot += 1) {
        list.push(rest % base); // read the code like a number written in this base
        rest = Math.floor(rest / base);
      }
      lists.push(list);
    }
  }
  return lists;
}

const lists = allLists(4, 3);
let checks = 0;
let setDisagreements = 0;
let indexDisagreements = 0;
let firstFailure = null;

for (const list of lists) {
  for (let target = 0; target <= 6; target += 1) {
    checks += 1;
    const expected = pairBrute(list, target);
    if (pairSet(list, target) !== expected) {
      setDisagreements += 1;
    }
    if (pairTwoIndexes(list, target) !== expected) {
      indexDisagreements += 1;
      if (firstFailure === null) {
        firstFailure = 'list ' + list.join(',') + ' with target ' + target;
      }
    }
  }
}

console.log('lists to try: ' + lists.length + ', checks: ' + checks);
console.log('set version disagreed: ' + setDisagreements + ' times');
console.log('two indexes on unsorted lists disagreed: ' + indexDisagreements + ' times');
console.log('smallest failing input: ' + firstFailure);
```

```output
lists to try: 341, checks: 2387
set version disagreed: 0 times
two indexes on unsorted lists disagreed: 334 times
smallest failing input: list 1,0,0 with target 0
```

**Line by line.**

1. The three pair functions are the ones from Example 4, without the counters (verification only cares about answers).
2. `allLists(4, 3)` builds the empty list plus every list of length 1 to 4 with values 0 to 3. There are `4 ** length` lists of each length, so 1 + 4 + 16 + 64 + 256 = 341 in total. For each list, `code` counts up from 0, and `code % base` and `Math.floor(rest / base)` read it like a number written in base 4, one "digit" per slot. Different codes give different lists, so nothing is missed or repeated.
3. For every list and every target from 0 to 6, the brute force is the referee. Each disagreement is counted.
4. Lists are generated from short to long, so the first failure recorded is the **smallest**: `1,0,0` with target 0. The pair of zeros exists, but the unsorted two-index walk discards the 0 on the right at once (see Mistake 1).

**Reading the result.** The `Set` version agrees everywhere. The two-index version fails 334 times, because these lists are not sorted. Exhaustive checking on tiny inputs finds most bugs in seconds (Problem 41 asks you to hunt one).

## F. Manual dry runs

### Dry run 1: Building and using a prefix table

Input: `numbers = [3, 1, 4, 1, 5]`, question: the total of positions 1 to 3.

| index | numbers[index] | prefix after the step |
|---|---|---|
| start | | [0] |
| 0 | 3 | [0, 3] |
| 1 | 1 | [0, 3, 4] |
| 2 | 4 | [0, 3, 4, 8] |
| 3 | 1 | [0, 3, 4, 8, 9] |
| 4 | 5 | [0, 3, 4, 8, 9, 14] |

The question `[1, 3]` is answered by `prefix[3 + 1] - prefix[1] = 9 - 3 = 6`. Check by hand: `1 + 4 + 1 = 6`. The building cost 5 steps, and each question costs 1 step.

### Dry run 2: The calls for `waysCached(4, cache)`

The cache starts empty. Calls with `stairs` 0 or 1 return 1 at once.

| Call number | Call | What happens | cache after |
|---|---|---|---|
| 1 | `waysCached(4)` | not cached, calls 3 and then 2 | empty |
| 2 | `waysCached(3)` | not cached, calls 2 and then 1 | empty |
| 3 | `waysCached(2)` | not cached, calls 1 and then 0 | empty |
| 4 | `waysCached(1)` | base case, returns 1 | empty |
| 5 | `waysCached(0)` | base case, returns 1 | empty |
| | back in the call for 2 | 1 + 1 = 2, stored | 2 → 2 |
| 6 | `waysCached(1)` | base case, returns 1 | 2 → 2 |
| | back in the call for 3 | 2 + 1 = 3, stored | 2 → 2, 3 → 3 |
| 7 | `waysCached(2)` | **found in the cache**, returns 2 with no recursion | 2 → 2, 3 → 3 |
| | back in the call for 4 | 3 + 2 = 5, stored | 2 → 2, 3 → 3, 4 → 5 |

Total: 7 calls. The plain version would repeat the whole call for 2 (calls for 2, 1 and 0), which is why it needs 9.

## G. Common mistakes

### Mistake 1: Using a lever without its precondition

**What you will see.** The optimized version gives a wrong answer on some inputs but passes the examples you tried.

```js
function pairTwoIndexes(prices, target) {
  let left = 0;
  let right = prices.length - 1;
  while (left < right) {
    const sum = prices[left] + prices[right];
    if (sum === target) {
      return true;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return false;
}

// 6 + 2 = 8 exists, but this list is NOT sorted.
console.log(pairTwoIndexes([6, 9, 2, 1], 8));
```

```output
false
```

**Why it happens.** "Too big, so the right item is useless" is only true when everything to its left is smaller. On unsorted data the walk throws away items that were needed.

**How to fix it.** Check the precondition, or sort a copy first and add that cost to your complexity. Or choose a lever that needs no order, such as a `Set`.

### Mistake 2: Off by one in the prefix table

**What you will see.** Every range total is wrong by the value of one item.

```js
const numbers = [3, 1, 4, 1, 5];
const prefix = [0];
for (let index = 0; index < numbers.length; index += 1) {
  prefix.push(prefix[index] + numbers[index]);
}

const from = 1;
const to = 3;
console.log('wrong:', prefix[to] - prefix[from]);
console.log('right:', prefix[to + 1] - prefix[from]);
```

```output
wrong: 5
right: 6
```

**Why it happens.** `prefix[i]` is the total of positions `0` to `i - 1`, so `prefix[to]` leaves out `numbers[to]`.

**How to fix it.** Use `prefix[to + 1] - prefix[from]` when both ends are included. Test a one-item range and a range that starts at 0.

### Mistake 3: A cache key that two different calls share

**What you will see.** The cached function returns an answer that belongs to a different call.

```js
const cache = {};

function cachedMultiply(first, second) {
  const key = '' + first + second; // 1 and 23 -> "123", and 12 and 3 -> "123"
  if (key in cache) {
    return cache[key];
  }
  const answer = first * second;
  cache[key] = answer;
  return answer;
}

console.log(cachedMultiply(1, 23));
console.log(cachedMultiply(12, 3));
```

```output
23
23
```

**Why it happens.** Gluing the numbers together loses the boundary between them, so `(1, 23)` and `(12, 3)` both become `"123"`.

**How to fix it.** Put a separator in the key that cannot appear in the data: `first + ',' + second`.

### Mistake 4: Using a precomputed table after the data changed

**What you will see.** Answers that are correct for the old data and wrong for the new data.

```js
const sales = [3, 1, 4];
const prefix = [0, 3, 4, 8]; // built once, from the old sales

sales[1] = 10; // the data changed, but prefix did not

console.log('total of all three days from the table:', prefix[3] - prefix[0]);
console.log('real total of all three days:', sales[0] + sales[1] + sales[2]);
```

```output
total of all three days from the table: 8
real total of all three days: 17
```

**Why it happens.** The table is a **copy** of facts about the data, and the copy does not follow later changes.

**How to fix it.** Rebuild the table after changes. If the data changes often, count the cost of the rebuilds: precomputation may not be worth it (Problem 49).

### Mistake 5: A hidden loop inside a loop

**What you will see.** A function that looks like one loop, yet slows down sharply as the list grows.

```js
function uniqueItemsSlow(items) {
  const unique = [];
  for (const item of items) {
    if (!unique.includes(item)) { // includes scans `unique` from the start
      unique.push(item);
    }
  }
  return unique;
}

console.log(uniqueItemsSlow([4, 7, 4, 9, 7]).join(' '));
```

```output
4 7 9
```

**Why it happens.** One `includes` call can cost up to `unique.length` steps, so inside a loop over `n` items the total is O(n²), even though only one loop is written.

**How to fix it.** Keep a `Set` next to the array and ask `seen.has(item)` (about one step). Whenever you call `includes`, `indexOf`, `slice` or `[...list, item]` inside a loop, ask what it costs.

### Mistake 6: An early exit that exits too early

**What you will see.** A function returns `true` (or `false`) before it has seen enough.

```js
function allPositiveWrong(numbers) {
  for (const number of numbers) {
    if (number > 0) {
      return true; // wrong: one positive number proves nothing about the others
    }
  }
  return false;
}

console.log(allPositiveWrong([5, -2, 7]));
```

```output
true
```

**Why it happens.** An early exit is safe only when one observation settles the question. For "all items are positive" the settling evidence is a **non-positive** item (answer `false`). Finding a positive item settles nothing.

**How to fix it.** Ask "what single observation proves my answer?" and exit on that one. Return the opposite answer only after the whole loop has finished.

### Mistake 7: Sorting the caller's array

**What you will see.** The array outside the function changes its order after the call.

```js
function cheapestPrice(prices) {
  prices.sort((a, b) => a - b); // changes the array that the caller passed in
  return prices[0];
}

const basket = [30, 5, 12];
console.log(cheapestPrice(basket));
console.log(basket.join(' '));
```

```output
5
5 12 30
```

**Why it happens.** `sort` rearranges the array it is called on instead of building a new one.

**How to fix it.** Sort a copy, `prices.slice().sort((a, b) => a - b)`, and count it as O(n) auxiliary space. (For this task a single pass tracking the smallest value avoids both the copy and the sort.)

## H. Guided exercises

### Guided exercise 1: Find the repeated work

This function counts how many numbers are above the average.

```js
function countAboveAverage(numbers) {
  let count = 0;
  for (const number of numbers) {
    let total = 0;
    for (const other of numbers) {
      total += other;
    }
    if (number > total / numbers.length) {
      count += 1;
    }
  }
  return count;
}
```

What work is repeated, how many additions does it do for `n` numbers, and how would you fix it?

<details><summary>Check your answer</summary>

The inner loop recomputes the **total** for every number, although the total never changes. That is `n * n` additions. Compute the total once before the outer loop (`n` additions), then compare each number with `total / numbers.length`. The cost falls from O(n²) to O(n), and the extra memory stays O(1). This is the simplest form of precomputation: do a repeated piece of work once, before the loop.

</details>

### Guided exercise 2: Fill in the prefix formula

For `numbers = [2, 5, 1, 3]` the prefix table is `[0, 2, 7, 8, 11]`. Write the total of positions 1 to 2 as a subtraction, and say why the table has one more entry than `numbers`.

<details><summary>Check your answer</summary>

Positions 1 to 2 hold `5` and `1`, so the total is 6. With the formula: `prefix[2 + 1] - prefix[1] = 8 - 2 = 6`. The leading 0 makes `prefix[0]` mean "the total of no numbers", so a range that begins at position 0 needs no special case.

</details>

### Guided exercise 3: Which plans fit the budget?

Use a budget of 100 million steps. Which of these brute-force plans are fast enough?

1. `n = 300`, three nested loops (about `n * n * n` steps).
2. `n = 50,000`, a loop inside a loop (about `n * n` steps).
3. `n = 1,000,000`, a sort followed by one pass (about `n * log2(n)` steps, and `log2(1,000,000)` is about 20).

<details><summary>Check your answer</summary>

1. `300 * 300 * 300 = 27,000,000`: fits, so the brute force is fine.
2. `50,000 * 50,000 = 2,500,000,000`: 25 times over the budget. Look for a lever that removes the inner loop.
3. About `1,000,000 * 20 = 20,000,000`: fits.

The limit decides the plan, not a feeling that "nested loops are bad".

</details>

### Guided exercise 4: Predict both counts

For the list `['a', 'b', 'a', 'c']`, how many steps do `hasRepeatBrute` and `hasRepeatSet` (Example 1) take?

<details><summary>Check your answer</summary>

The brute force compares `(a, b)` and then `(a, a)`, which matches: 2 steps. The set version looks up `a` (add), `b` (add), `a` (found): 3 steps. On a short list with an early repeat the brute force does less work. Counting reveals this; a sweeping statement such as "sets are faster" does not.

</details>

## I. Practice problems

The file [problems.md](./problems.md) has 50 problems. Every solution shows the brute force first, then an **improved approach** as its own complete program, with step counts for both versions, a time and space statement for each, and a **Trade-offs** paragraph.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson. Write the brute force, then say in words what it wastes.
2. Re-read section G, then attempt 11 to 20.
3. For problems 21 to 30, write the brute force *and* a check that compares it with your faster version.
4. For problems 31 to 40, choose the lever yourself before you open the hints.
5. Treat problems 41 to 50 as design practice: decide whether the optimization is worth it, then prove it with counts.
6. Attempt every problem before opening its solution, then compare your step counts with the solution's.

## J. Mastery checklist

- [ ] I can write a brute-force solution and use it as the reference for a faster one.
- [ ] I can point at a loop and say whether it repeats work, continues after the answer is known, or hides a loop inside a built-in call.
- [ ] I can name the seven levers and give the price (memory, setup time or precondition) of each.
- [ ] I can add a step counter to a function, say exactly what one step is, and measure two versions with `measure`.
- [ ] I can build a prefix-sum table and answer a range question with one subtraction, without an off-by-one error.
- [ ] I can write a cache whose key identifies the arguments exactly, and show with a call count that it works.
- [ ] I can verify an optimized function against the brute force on every small input and report the smallest failing input.
- [ ] I can read a size limit (such as `n` up to 100,000) and decide whether a quadratic brute force is acceptable.
- [ ] I can explain when an optimization is **not** worth it (few questions, tiny inputs, changing data, readability).
- [ ] I can state the time and the auxiliary space of both versions, and say what `n` is.

## K. Revision

### Recap

Brute force is the direct solution that tries everything. Write it first: it is probably correct, it shows where time is wasted, and it becomes the referee for the faster version. Waste comes in a few kinds: work after the answer is known, the same work repeated, work that order or structure rules out, and loops hidden in built-in calls. Seven levers remove it: early exit, precomputation, sorting, hashing, prefix sums, two indexes and caching, each with a price in memory, setup time or a precondition. Verify every optimization against the brute force, count steps instead of timing, and read the input limits to decide whether the optimization is needed at all.

### Rules to remember

- Write the brute force first, test it, and keep it as the reference.
- Count steps with a counter and say what one step is. Never trust a stopwatch.
- Early exit helps the lucky case. It does not change the worst case.
- Precomputation pays only when many questions share the same data and the data does not change in between.
- Every lever has a price: memory, setup time, or a precondition such as sorted input.
- A cache key must tell different calls apart.
- Compare the fast version with the brute force on every small input and report the smallest failing input.
- About 100 million simple steps per second is a rough planning budget.

### Self-test

1. Why write the brute force first, even when you expect it to be too slow?

<details><summary>Answer</summary>

It is probably correct, it shows where the work is wasted, and it becomes the reference that the faster version is checked against. Without a trusted reference you cannot tell whether the optimization is right.

</details>

2. A function sums the same list of 1,000 numbers for each of 1,000 questions. Roughly how many additions happen, and which lever fixes it?

<details><summary>Answer</summary>

About 1,000 × 1,000 = 1,000,000 additions. A prefix-sum table fixes it: 1,000 additions to build it, then one subtraction per question (about 2,000 steps in total). The price is O(n) extra memory.

</details>

3. Does early exit make the worst case faster? Explain with the duplicate check.

<details><summary>Answer</summary>

No. When the list has no repeat the loops must look at every pair anyway, so the worst case stays at about n × (n − 1) / 2 comparisons. Early exit helps only when the answer appears early.

</details>

4. The set version of the duplicate check is faster than the pair version. What did it cost?

<details><summary>Answer</summary>

Memory: the set holds up to `n` values, so the auxiliary space is O(n) instead of O(1). It is also slower when a repeat sits right at the start (2 steps against 1 in Example 1), and for tiny lists its overhead is not worth it.

</details>

5. Your optimized function passes the three examples in the problem. Why is that not enough, and what should you do?

<details><summary>Answer</summary>

Three examples cover only three situations. Bugs hide in the others (empty list, one item, all equal, a repeat at the end, unsorted input where sorted was assumed). Compare the optimized function with the brute force on every small input and print the smallest input on which they disagree.

</details>

**Previous:** [Analyzing Loops and Recursion](../03-analyzing-loops-and-recursion/lesson.md) · **Next:** [Phase 4 checkpoint](../../assessments/phase-4-checkpoint.md)
