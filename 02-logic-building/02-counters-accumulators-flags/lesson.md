# Counters, Accumulators, Flags and State Variables

> **Phase 2 · Topic 2 of 9 · Level 1 · Estimated time: 9 hours**
> **Prerequisites:** [Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A loop looks at **one item per trip**. Most useful questions, though, are about the **whole list**: how many items qualify, what is the total, did anything go wrong, which is the biggest, how long was the longest streak? On any single trip the loop cannot answer those, because the earlier items are already gone. To answer them, the loop must **remember something** from trip to trip.

What a program remembers while it runs is its **state**. A variable that holds one remembered fact between trips is a **state variable**. Here is the smallest example. Notice that `total` is created *before* the loop and survives every trip:

```js
const scores = [4, 9, 2, 7];
let total = 0;
for (const score of scores) {
  total = total + score;
}
console.log(total);
```

```output
22
```

This lesson names the few kinds of state variable that appear in almost every program:

- **In real programs.** A game keeps a score and a "lives left" number. A shopping cart keeps a running total. A login page counts failed attempts and flips into a "locked" mode.
- **In data structures and algorithms (DSA).** A running sum is the idea behind prefix sums. "Best so far plus a reset" is the heart of the famous best-stretch algorithm (Problem 48), and a candidate plus a count solves the majority vote in one pass (Problem 49). A flag is how a search remembers "found it". Named states are how parsers and game rules are written.
- **In the topics ahead.** Digit problems, counting problems, two pointers and dynamic programming all begin with the same question: "what do I need to remember between trips?"

## B. Prerequisites

- You can draw a **trace table** for a loop ([Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md)). Section C4 adds one rule.
- You can write `for`, `while` and `break`, and you know why an accumulator is created before its loop ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md)).
- You can read `numbers[i]` and `.length` and visit an array with `for...of` ([Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)).
- You can use `&&`, `||`, `!` ([Operators](../../01-javascript-fundamentals/04-operators/lesson.md)) and `if / else if / else` ([Conditionals](../../01-javascript-fundamentals/06-conditionals/lesson.md)).
- You can write a function with parameters and `return` ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)). A few problems return a small object such as `{ smallest: 2, largest: 9 }` ([Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).

## C. Explanation from zero

### C1. A loop has a short memory

Picture a cashier scanning a basket. The cashier looks at **one item at a time** and does not memorise the basket. Yet at the end the till can say "4 items, 48 pounds", because it keeps two numbers up to date after every scan: an item counter and a money total. The loop is the cashier; the state variables are the numbers on the till display.

Every state variable has the same three-part life:

1. **Created before the loop**, holding a start value that means "nothing seen yet".
2. **Updated inside the loop**, from the current item and sometimes from its own old value.
3. **Read after the loop** (sometimes during it) to give the answer.

A variable created *inside* the loop body is created again, from scratch, on every trip, so it forgets. State must live **outside** the loop.

### C2. The seven kinds of state variable

Almost every state variable is one of these seven. A new problem is usually a mix of two or three.

| Kind | It answers | Starts as | What a trip does |
|---|---|---|---|
| **Counter** | How many? | `0` | add 1 when the item qualifies |
| **Accumulator** | What is the total, product, text or list so far? | `0`, `1`, `''` or `[]` | combine the item into it |
| **Flag** | Did something happen? Is everything fine? | `false` or `true` | switch it when evidence appears |
| **Best so far** | Which is biggest, smallest, closest? | the first item (or `null`) | replace it when the item beats it |
| **Previous** | How does this item compare with the one before? | the first item (or "none") | store the item, **last** in the body |
| **Streak** | How long has the current run lasted? | `0` | add 1 while it continues, back to `0` when broken |
| **State** | Which mode are we in? | one named mode, like `'locked'` | change mode by a rule |

A counter is an accumulator that adds 1. A **running average** is a counter and a total used together (C8).

### C3. Initial values: "nothing seen yet"

The start value is the answer for an **empty list**, and it must not disturb the first real item. Choose the value that changes nothing when the first item is combined with it.

| Job | Start | Why it is safe | Empty list gives |
|---|---|---|---|
| total | `0` | `0 + x` is `x` | `0` |
| product | `1` | `1 * x` is `x`; a `0` would wipe out everything | `1` |
| count | `0` | nothing has qualified yet | `0` |
| text | `''` | `'' + 'a'` is `'a'` | `''` |
| "is there any ...?" flag | `false` | no evidence yet | `false` |
| "are all ...?" flag | `true` | no counterexample yet | `true` |
| largest or smallest | the **first item** | it is a real candidate | no answer: you decide |

Two rows surprise people. "Are all students passing?" is `true` for an **empty** class, because nobody has failed. And a largest or smallest has **no safe made-up start**: a "largest" that starts at `0` fails when every value is negative (Mistake 1). Start from the first item, or from `-Infinity` (`Infinity` for a smallest), which every real number beats. For a possibly empty list, `null` ("no answer") is a common result.

### C4. Trace tables with one column per state variable

For state variables use one rule: **one column per state variable, one row for the start and one row per trip, showing the values after the body ran.** Here is the till from Example 1:

| Trip | `price` | `count` | `total` |
|---|---|---|---|
| start | | 0 | 0 |
| 1 | 12 | 1 | 12 |
| 2 | 8 | 2 | 20 |
| 3 | 22 | 3 | 42 |
| 4 | 6 | 4 | 48 |

Read a column downward to see the life of one variable. A variable that did not change on a trip keeps its old value in the row, because "did not change" is information. The last row holds the answers, and the first row where a column goes wrong points at the bug.

### C5. Flags: any, all and switches

A **flag** is a variable holding `true` or `false`. It records one yes-or-no fact. Three uses cover almost everything:

- **"Any" flag** (*did at least one item match?*). Start `false`. Set it to `true` when an item matches. Never set it back: one match is enough forever.
- **"All" flag** (*did every item pass?*). Start `true`. Set it to `false` when an item fails. Never set it back: one failure is enough forever.
- **Switch.** A flag that flips, like a lamp. `isOn = !isOn;` turns `true` into `false` and back. It marks a mode such as "inside the quotes".

The classic flag bugs are a wrong start value and **writing the opposite value back** in an `else`, which erases the evidence (Mistake 5). When a function only has to return the answer, an early `return true` on the first match needs no flag at all; use a flag when the answer must wait for the end of the loop.

### C6. Best so far, and where it happened

Keep a box `highest` and replace it whenever an item is bigger. After the last trip it holds the largest. Three details matter:

- **Start from the first item** (or `-Infinity`), as in C3.
- **Ties.** With `>` an equal value does not replace the box, so the **first** largest wins. With `>=` the **last** wins.
- **Remember where, not only what.** For the position keep a second box `highestDay` and update **both inside the same `if`**, so they never disagree.

### C7. Previous and streaks

Many questions compare each item with its neighbour: "did it rise?", "is it still sorted?" A **previous** box remembers the item before. Two rules keep it correct:

1. **The first item has no previous.** Start the loop at position 1 with `previous = items[0]`, or start `previous` as `null` and skip the comparison while it is `null`.
2. **Update `previous` last**, after its old value has been used (Mistake 6).

A **streak** is a counter with a reset. Keep `currentStreak` (the run lasting right now) and `bestStreak` (the longest seen). While the run continues add 1 to `currentStreak`; when it breaks, set it back to `0`. Then, **after every trip**, compare it with `bestStreak`. Doing this on every trip, not only when a run ends, counts a run that lasts to the last item (Mistake 4).

### C8. Running averages

The average is the total divided by the count. Keep those two ingredients, not the average itself, and divide when you need the answer: once after the loop, or on every trip for a "running average". Guard the empty list: `0 / 0` is `NaN` ("not a number"), so check `count === 0` first and return a value you chose.

### C9. State machines

Sometimes what you remember is a **mode**, not a number. A turnstile is *locked* or *unlocked*, and what a coin does depends on the mode. That is a **state machine**: a variable `state` holds one of a few named modes, and each event is handled **according to the current mode**. Write the rules as a table first:

| State now | Event | New state | Also |
|---|---|---|---|
| `locked` | `coin` | `unlocked` | |
| `locked` | `push` | `locked` | (the bar does not move) |
| `unlocked` | `push` | `locked` | one person passed |
| `unlocked` | `coin` | `unlocked` | (the extra coin changes nothing) |

The code has the shape of the table: an outer `if` on the state, an inner `if` on the event. Name states with short exact strings and compare them with `===`; a typo such as `'unlocekd'` creates a mode that no rule handles, and nothing warns you.

### C10. Resetting state, and the last group

Some state belongs to a **group**: one van's load, one run's length, one round's points. When a group ends, **use** its value (compare it with the best, save it) and then **reset** it, in that order. The trap is at the end: the last group often has no end marker, because the input just stops, so after the loop you must handle the group that is still open. Example 6 shows both.

## D. Syntax and rules

### D1. Changing a variable from its own value

```text
count = count + 1;       same as  count++;
total = total + x;       same as  total += x;
product = product * x;   same as  product *= x;
text = text + letter;    same as  text += letter;
found = true;            isOn = !isOn;      (flags; ! means "the opposite of")
```

The right side is worked out first, with the **old** value, and the result is stored back. State variables are declared with `let` because they change. A name filled once per trip, like `const today = closing[day];`, can be `const`. Remember that `=` stores and `===` compares: `if (state = 'locked')` stores `'locked'` and is always true (Mistake 7).

### D2. Order of updates

When several state variables change on one trip, each line sees what earlier lines stored, so the order matters:

- To keep the two largest values, move the old largest into `second` **before** storing the new one in `largest`.
- Update `previous` as the **last** line.
- Use a group's value **before** you reset it.

### D3. Loop shape and return value

Use `for (const item of items)` when only the items matter, and an index loop `for (let i = 1; i < items.length; i++)` when you need a position, want to start at 1, or compare `items[i]` with `items[i - 1]`. A function returns one value, but it can be a small object, `return { smallest: smallest, largest: largest };`, when one pass keeps two answers.

### D4. The template

```text
let state1 = <start value>;       // created before the loop
let state2 = <start value>;
for (each item) {
  1. decide, using the item and the state so far
  2. update the state variables (in a safe order)
  3. update "previous" last
}
handle any group that is still open     // only when groups are used
return <the answer, built from the state>;
```

### D5. Five questions to ask before writing

1. What do I need to remember between trips? Name each thing.
2. What kind is each one, and what does it start as?
3. What changes it, and when?
4. When must it reset, and is there a last group after the loop?
5. What should the function return for an empty list?

## E. Code examples

### Example 1: The till (a counter, an accumulator and a running average)

**Problem in words.** A shop scans the prices 12, 8, 22 and 6. Show the item count, total and average after each scan.

**Plan.** Keep `count` and `total`, both starting at 0. Each trip adds 1 to the count and the price to the total; the average is `total / count`.

```js
const prices = [12, 8, 22, 6];
let count = 0; // how many items so far
let total = 0; // money so far
for (const price of prices) {
  count = count + 1;
  total = total + price;
  console.log('item', count, 'price', price, 'total', total, 'average', total / count);
}
```

```output
item 1 price 12 total 12 average 12
item 2 price 8 total 20 average 10
item 3 price 22 total 42 average 14
item 4 price 6 total 48 average 12
```

**Line by line.**

1. `let count = 0;` and `let total = 0;` create the two state variables **before** the loop, holding "no items yet".
2. `for (const price of prices) {` visits the prices in order.
3. `count = count + 1;` and `total = total + price;` update both boxes. The second line reads the old total, adds the price and stores it back.
4. `total / count` is the average **so far**: after trip 2 it is `20 / 2`.

### Example 2: Best so far, with its position

**Problem in words.** The temperatures on four winter days are -5, -2, -9 and -3. Find the warmest temperature and its day (counting from day 0), then see what a start value of 0 does.

**Plan.** Start from the first item (day 0), visit days 1 to 3, and when a day beats `highest`, store its value and day **together**.

```js
const temperatures = [-5, -2, -9, -3];

let highest = temperatures[0]; // start from a real value, not from 0
let highestDay = 0;
for (let day = 1; day < temperatures.length; day++) {
  if (temperatures[day] > highest) {
    highest = temperatures[day];
    highestDay = day;
  }
}
console.log('Highest:', highest, 'on day', highestDay);

let wrongHighest = 0; // 0 is bigger than every temperature here
for (const temperature of temperatures) {
  if (temperature > wrongHighest) {
    wrongHighest = temperature;
  }
}
console.log('Wrong start gives:', wrongHighest);
```

```output
Highest: -2 on day 1
Wrong start gives: 0
```

**Line by line.**

1. `let highest = temperatures[0];` makes the first item the first candidate, and `let highestDay = 0;` records where it lives.
2. `for (let day = 1; ...` starts at 1 because day 0 is already the candidate. An index loop gives us the position.
3. `if (temperatures[day] > highest) {` asks whether this day beats the best so far. The two assignments inside it update value and position together.
4. The second loop starts at `0`, which beats every temperature, so nothing replaces it and it ends as `0`, a temperature that never happened. Dry run 2 traces both.

### Example 3: Flags, any and all

**Problem in words.** For the ages 21, 34, 17 and 40, is anyone under 18, and is everyone an adult? Then ask both questions about nobody at all.

**Plan.** Both questions look for the same evidence, an age under 18. "Any" starts `false` and becomes `true` on evidence; "all" starts `true` and becomes `false` on it.

```js
const ages = [21, 34, 17, 40];
let anyUnder18 = false; // "any": no evidence yet
let allAdults = true; // "all": no counterexample yet
for (const age of ages) {
  if (age < 18) {
    anyUnder18 = true;
    allAdults = false;
  }
}
console.log('Anyone under 18?', anyUnder18);
console.log('Everyone an adult?', allAdults);

const nobody = [];
let anyOfNobody = false;
let allOfNobody = true;
for (const age of nobody) {
  if (age < 18) {
    anyOfNobody = true;
    allOfNobody = false;
  }
}
console.log('Empty list:', anyOfNobody, allOfNobody);
```

```output
Anyone under 18? true
Everyone an adult? false
Empty list: false true
```

**Line by line.**

1. `let anyUnder18 = false;` means "none found yet". `let allAdults = true;` means "no child found yet".
2. `if (age < 18) {` is the shared evidence test. Each flag moves **one way only** and is never set back.
3. The empty-list loop runs zero times, so both flags keep their start values. `false true` is the right answer, which shows why the start values matter.

### Example 4: A previous value and a streak that resets

**Problem in words.** The closing prices of a share on eight days are 10, 12, 13, 11, 12, 14, 15 and 15. What is the longest run of days in a row on which the price **rose** compared with the day before?

**Plan.** Three state variables: `previous` (yesterday), `currentStreak` and `bestStreak`. Compare with `previous`; a rise adds 1, anything else resets to 0; then update the best; then move `previous` forward.

```js
const closing = [10, 12, 13, 11, 12, 14, 15, 15];
let previous = closing[0];
let currentStreak = 0; // rising days in a row, ending today
let bestStreak = 0;
for (let day = 1; day < closing.length; day++) {
  const today = closing[day];
  if (today > previous) {
    currentStreak = currentStreak + 1;
  } else {
    currentStreak = 0;
  }
  if (currentStreak > bestStreak) {
    bestStreak = currentStreak;
  }
  previous = today; // last line: it is the "yesterday" of the next trip
}
console.log('Best rising streak:', bestStreak);
```

```output
Best rising streak: 3
```

**Line by line.**

1. `let previous = closing[0];` gives day 1 a "yesterday". Day 0 has none, so the loop starts at 1.
2. `if (today > previous) {` is the "rose" test. It is strict, so a flat day (15 after 15) is not a rise. A rise extends `currentStreak`, and the `else` **resets** it to `0`.
3. `if (currentStreak > bestStreak) {` runs on **every** trip, so a final run is never missed.
4. `previous = today;` is the **last** line, so it runs after the comparison used the old value.

### Example 5: A state machine, the turnstile

**Problem in words.** A turnstile starts `'locked'`. For the events `push`, `coin`, `push`, `coin`, `coin`, `push`, `push`, find how many people passed, using the table in C9.

**Plan.** Two state variables: `state` (a mode) and `passed` (a counter). For each event look at the state first, then at the event.

```js
const events = ['push', 'coin', 'push', 'coin', 'coin', 'push', 'push'];
let state = 'locked';
let passed = 0;
for (const event of events) {
  if (state === 'locked') {
    if (event === 'coin') {
      state = 'unlocked';
    }
  } else if (state === 'unlocked') {
    if (event === 'push') {
      state = 'locked';
      passed = passed + 1;
    }
  }
  console.log(event, '->', state);
}
console.log('People who passed:', passed);
```

```output
push -> locked
coin -> unlocked
push -> locked
coin -> unlocked
coin -> unlocked
push -> locked
push -> locked
People who passed: 2
```

**Line by line.**

1. `let state = 'locked';` is the start mode, and `let passed = 0;` a counter beside it.
2. `if (state === 'locked') {` handles events that arrive while locked. Only a `coin` changes anything.
3. `} else if (state === 'unlocked') {` handles events while unlocked. Only a `push` matters, and it changes the mode **and** the counter.
4. Events with no rule (a `push` while locked, a `coin` while unlocked) fall through and change nothing, like the "changes nothing" rows of the table.

### Example 6: Resetting per group, and the last group

**Problem in words.** A depot loads parcels onto vans. In `[3, 4, 0, 5, 0, 2, 6]` the numbers are parcel weights and a `0` means "this van is full, start the next". Find the weight of the heaviest van. The list does not end with a `0`.

**Plan.** `vanTotal` accumulates the open van and resets at each `0`; `heaviestVan` is the best so far. At a `0`, **use** the van (compare), then **reset** it. After the loop one van is still open, so compare it too.

```js
const weights = [3, 4, 0, 5, 0, 2, 6];
let vanTotal = 0;
let heaviestVan = 0;
for (const weight of weights) {
  if (weight === 0) {
    if (vanTotal > heaviestVan) {
      heaviestVan = vanTotal;
    }
    vanTotal = 0;
  } else {
    vanTotal = vanTotal + weight;
  }
}
if (vanTotal > heaviestVan) {
  heaviestVan = vanTotal;
}
console.log('Heaviest van:', heaviestVan);
```

```output
Heaviest van: 8
```

**Line by line.**

1. Zero is a safe start for both boxes because weights are positive.
2. `if (weight === 0) {` recognises the end of a group. The inner `if` **uses** the finished van, then `vanTotal = 0;` **resets** it. Reset first and you would compare a zero.
3. After the loop the last van (2 + 6 = 8) is still open, so the final `if` compares it. Without that `if` the answer would be 7.

## F. Manual dry runs

### Dry run 1: The rising streak

This traces Example 4. Every column except `today` shows the state after the body ran.

| Trip (day) | `today` | `today > previous`? | `currentStreak` | `bestStreak` | `previous` |
|---|---|---|---|---|---|
| start | | | 0 | 0 | 10 |
| 1 | 12 | yes | 1 | 1 | 12 |
| 2 | 13 | yes | 2 | 2 | 13 |
| 3 | 11 | no | 0 | 2 | 11 |
| 4 | 12 | yes | 1 | 2 | 12 |
| 5 | 14 | yes | 2 | 2 | 14 |
| 6 | 15 | yes | 3 | 3 | 15 |
| 7 | 15 | no | 0 | 3 | 15 |

`currentStreak` falls to `0` on trips 3 and 7, while `bestStreak` only ever grows. The answer, 3, was set on trip 6.

### Dry run 2: Starting a "highest" at 0

This traces Example 2 on `[-5, -2, -9, -3]`. First the correct loop, which starts from the first item:

| Trip (day) | `temperatures[day]` | beats `highest`? | `highest` | `highestDay` |
|---|---|---|---|---|
| start | | | -5 | 0 |
| 1 | -2 | yes | -2 | 1 |
| 2 | -9 | no | -2 | 1 |
| 3 | -3 | no | -2 | 1 |

The wrong loop starts `wrongHighest` at `0` and visits all four items. Its column would read `0, 0, 0, 0, 0`: none of -5, -2, -9 or -3 is above 0, so it never moves. A state variable that no trip ever changes is the symptom to look for, and the cause is a start value that was never a real candidate yet can win.

### Dry run 3: Reset per group

This traces Example 6 on `[3, 4, 0, 5, 0, 2, 6]`.

| Trip | `weight` | What happens | `vanTotal` | `heaviestVan` |
|---|---|---|---|---|
| start | | | 0 | 0 |
| 1 | 3 | add | 3 | 0 |
| 2 | 4 | add | 7 | 0 |
| 3 | 0 | van ends: compare, then reset | 0 | 7 |
| 4 | 5 | add | 5 | 7 |
| 5 | 0 | van ends: 5 is not above 7, reset | 0 | 7 |
| 6 | 2 | add | 2 | 7 |
| 7 | 6 | add | 8 | 7 |
| after loop | | open van: 8 beats 7 | 8 | 8 |

The last row is not a trip. It is the extra step after the loop that handles the open group.

## G. Common mistakes

### Mistake 1: A start value that can win by itself

**What you will see.** An answer that is not in the data. This should find the lowest temperature:

```js
const temperatures = [4, 9, 6];
let lowest = 0;
for (const temperature of temperatures) {
  if (temperature < lowest) {
    lowest = temperature;
  }
}
console.log(lowest);
```

```output
0
```

**Why.** `0` is smaller than every value, so nothing ever replaces it. A "highest" that starts at `0` fails the same way when all values are negative.

**Fix.** Start from the first item (`let lowest = temperatures[0];`) or from `Infinity`.

### Mistake 2: Resetting at the wrong moment

**What you will see.** A total that equals only the last item.

```js
let total = 0;
for (const price of [5, 6, 7]) {
  total = 0;
  total = total + price;
}
console.log(total);
```

```output
7
```

**Why.** `total = 0;` inside the body wipes the memory on every trip. Declaring the box inside the loop has the same effect.

**Fix.** Set the start value once, **before** the loop. Reset inside the loop only when a group really ends.

### Mistake 3: Forgetting to reset a streak

**What you will see.** A "longest streak" that is just the count of matching items.

```js
const warm = [true, true, false, true];
let current = 0;
for (const isWarm of warm) {
  if (isWarm) {
    current = current + 1;
  }
}
console.log(current);
```

```output
3
```

**Why.** With no `else` to reset `current` when the run breaks, it counts across the gap. The longest streak is 2, not 3.

**Fix.** Add `else { current = 0; }` and keep a separate `best`.

### Mistake 4: The last group is never used

**What you will see.** An answer too small by exactly the last group. This is Example 6 without its final `if`:

```js
const weights = [3, 4, 0, 5, 0, 2, 6];
let vanTotal = 0;
let heaviestVan = 0;
for (const weight of weights) {
  if (weight === 0) {
    if (vanTotal > heaviestVan) {
      heaviestVan = vanTotal;
    }
    vanTotal = 0;
  } else {
    vanTotal = vanTotal + weight;
  }
}
console.log(heaviestVan);
```

```output
7
```

**Why.** The comparison only happens when a `0` arrives, and no `0` follows the last van.

**Fix.** After the loop, compare the open group once more. For a streak, compare on every trip instead.

### Mistake 5: A flag that gets overwritten

**What you will see.** A flag whose answer depends only on the last item.

```js
const numbers = [4, -2, 6];
let allPositive = true;
for (const number of numbers) {
  if (number > 0) {
    allPositive = true;
  } else {
    allPositive = false;
  }
}
console.log(allPositive);
```

```output
true
```

**Why.** The `-2` set the flag to `false`, but the `6` set it back to `true`. Each trip overwrites the last verdict.

**Fix.** An "all" flag moves one way only: `if (number <= 0) { allPositive = false; }`, with no `else`.

### Mistake 6: Updating `previous` too early

**What you will see.** A count of rises that is always 0. The correct answer here is 2 (3 to 5, and 4 to 8).

```js
const levels = [3, 5, 4, 8];
let previous = levels[0];
let rises = 0;
for (let index = 1; index < levels.length; index++) {
  const level = levels[index];
  previous = level;
  if (level > previous) {
    rises = rises + 1;
  }
}
console.log(rises);
```

```output
0
```

**Why.** `previous = level;` ran **before** the comparison, so the test became `level > level`, which is never true. Leaving the line out completely is the opposite slip (Guided exercise 2).

**Fix.** Make `previous = level;` the **last** line of the body.

### Mistake 7: `=` where `===` was meant

**What you will see.** A branch that always runs, and a state that changed on its own.

```js
let state = 'unlocked';
if (state = 'locked') {
  console.log('state is now', state);
}
```

```output
state is now locked
```

**Why.** `state = 'locked'` is an assignment. It stores the text and then counts as true, because non-empty text is truthy.

**Fix.** Compare with three equals signs: `if (state === 'locked')`.

## H. Guided exercises

Try each exercise on paper first, with a trace table, then open the answer.

### Guided exercise 1: Predict the output

What does this program print? Make one column each for `previous`, `changes` and `biggestDrop`.

```js
const readings = [5, 8, 8, 3, 6];
let previous = readings[0];
let changes = 0;
let biggestDrop = 0;
for (let index = 1; index < readings.length; index++) {
  const current = readings[index];
  if (current !== previous) {
    changes = changes + 1;
  }
  if (previous - current > biggestDrop) {
    biggestDrop = previous - current;
  }
  previous = current;
}
console.log(changes, biggestDrop);
```

<details>
<summary>Check your answer</summary>

It prints `3 5`.

| Trip | `current` | `changes` | `biggestDrop` | `previous` |
|---|---|---|---|---|
| start | | 0 | 0 | 5 |
| 1 | 8 | 1 | 0 | 8 |
| 2 | 8 | 1 | 0 | 8 |
| 3 | 3 | 2 | 5 | 3 |
| 4 | 6 | 3 | 5 | 6 |

The drop on trip 3 is `8 - 3 = 5`. On the other trips `previous - current` is zero or negative, so it never beats `0`.

</details>

### Guided exercise 2: Find and fix the bug

`countRepeats('aabbb')` should return `3`: the second `a`, the second `b` and the third `b` each equal the letter before them. The function returns `1`.

```text
function countRepeats(text) {
  let previous = text[0];
  let repeats = 0;
  for (let index = 1; index < text.length; index++) {
    const letter = text[index];
    if (letter === previous) {
      repeats = repeats + 1;
    }
  }
  return repeats;
}
```

<details>
<summary>Check your answer</summary>

Nothing ever moves `previous`, so every letter is compared with the first letter. Add `previous = letter;` as the **last** line of the body:

```js
const assert = require('node:assert/strict');

function countRepeats(text) {
  let previous = text[0];
  let repeats = 0;
  for (let index = 1; index < text.length; index++) {
    const letter = text[index];
    if (letter === previous) {
      repeats = repeats + 1;
    }
    previous = letter;
  }
  return repeats;
}

assert.equal(countRepeats('aabbb'), 3);
assert.equal(countRepeats('abc'), 0);
assert.equal(countRepeats('a'), 0);
console.log('countRepeats works');
```

```output
countRepeats works
```

For an empty string the loop never runs, so the function returns `0`.

</details>

### Guided exercise 3: Fill in the template

A lamp starts off and every press flips it. Complete `timesTurnedOn(presses)` so that it returns how many presses turned the lamp **on**. `timesTurnedOn(5)` is `3` (on, off, on, off, on).

```js
function timesTurnedOn(presses) {
  // TODO: keep a switch flag and a counter; flip the flag on every press
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function timesTurnedOn(presses) {
  let isOn = false;
  let turnedOn = 0;
  for (let press = 1; press <= presses; press++) {
    isOn = !isOn;
    if (isOn) {
      turnedOn = turnedOn + 1;
    }
  }
  return turnedOn;
}

assert.equal(timesTurnedOn(5), 3);
assert.equal(timesTurnedOn(0), 0);
assert.equal(timesTurnedOn(2), 1);
console.log('timesTurnedOn works');
```

```output
timesTurnedOn works
```

`isOn = !isOn;` flips the switch on every press, and `if (isOn)` after the flip counts only the presses that left the lamp on. For 0 presses the start value `0` is returned.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with one state variable at a time, combine them (best with its position, streaks, running averages), add resets and small state machines, and end with classic one-pass algorithms such as the best stretch and the majority vote.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Before each problem in **21 to 30**, answer the five questions in D5 and draw a trace table. For **31 to 50**, name every state variable and its start value on paper before writing code.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can name the kind of each state variable in a problem and give its start value.
- [ ] I can explain why a product starts at `1`, an "any" flag at `false` and an "all" flag at `true`.
- [ ] I can find the largest or smallest value without a wrong start value, and keep its position in step with it.
- [ ] I can compare each item with the previous one and update `previous` in the right place.
- [ ] I can keep a current streak and a best streak, and still count a streak that runs to the end.
- [ ] I can compute an average from a total and a count and guard the empty case.
- [ ] I can turn a rules table into a state machine with an `if` on the state and an `if` on the event.
- [ ] I can reset a group's state when the group ends and handle the last open group after the loop.
- [ ] I can draw a trace table with one column per state variable and find the first row where a column goes wrong.

## K. Revision

### Recap

A **state variable** is created before a loop and carries one fact from trip to trip: a **counter**, **accumulator**, **flag**, **best-so-far**, **previous** value, **streak** or named **state**. Each needs a start value meaning "nothing seen yet", which is also the answer for an empty list.

### Rules to remember

- State variables live **outside** the loop; a variable made inside the body forgets on every trip.
- Start values: total `0`, product `1`, count `0`, text `''`, "any" flag `false`, "all" flag `true`.
- A largest or smallest starts from the **first item** (or `-Infinity` / `Infinity`), never from a made-up `0`.
- An "any" flag only moves to `true`; an "all" flag only moves to `false`.
- Update a best and its position together, and update `previous` as the **last** line of the body.
- Compare the current streak with the best streak on every trip.
- Use a group's value, then reset it, and handle the last open group after the loop.
- Guard `total / count` when `count` can be `0`, and compare states with `===`.

### Self-test

**1.** What should these start as: a product of all the numbers, a flag for "every score is at least 50", and a flag for "some score is above 90"?

<details>
<summary>Answer</summary>

The product starts at `1`, the "every score" flag (an "all" flag) at `true`, and the "some score" flag (an "any" flag) at `false`.

</details>

**2.** Why does `let highest = 0;` give the wrong answer for the temperatures `[-5, -2, -9]`, and how do you fix it?

<details>
<summary>Answer</summary>

`0` is bigger than every temperature, so nothing replaces it and the function returns `0`, a value not in the data. Start from the first item or from `-Infinity`.

</details>

**3.** In a streak loop, why compare `currentStreak` with `bestStreak` after every trip instead of only when the run breaks?

<details>
<summary>Answer</summary>

A run that lasts to the last item never "breaks", so a comparison made only on a break would miss it. Comparing after every trip counts it.

</details>

**4.** A turnstile starts `'locked'` and receives `['coin', 'coin', 'push', 'push']`, using the rules in C9. What is the final state, and how many people passed?

<details>
<summary>Answer</summary>

The first `coin` unlocks it, the second changes nothing, the first `push` lets one person pass and locks it, and the second `push` does nothing. The final state is `'locked'` and 1 person passed.

</details>

**5.** `let total = 0; let count = 0;` and the list is empty. What does `total / count` give, and how do you handle it safely?

<details>
<summary>Answer</summary>

It gives `NaN`, because `0 / 0` is not a number. Check `if (count === 0)` first and return a value you chose, for example `0` or `null`.

</details>

**Previous:** [Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md) · **Next:** [Number and Digit Manipulation](../03-digit-manipulation/lesson.md)
