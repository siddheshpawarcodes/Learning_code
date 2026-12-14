# Counting and Basic Frequency Problems

> **Phase 2 · Topic 4 of 9 · Level 1 · Estimated time: 9 hours**
> **Prerequisites:** [Number and Digit Manipulation](../03-digit-manipulation/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

"How many?" is the question programs answer more often than any other. How many unread messages are waiting? How many items in the basket cost more than 20? How many seats are still free? Each one is a **counting problem**: look at a collection of things, decide which ones qualify, and report the size of that group.

You already know the tool, the counter variable from [Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md). This topic is about the **shapes** that "how many?" questions take. The counter is only half the skill. The other half is deciding what to look at, what the rule is, and how many counters you need.

- **In real programs.** A web dashboard counts visits per page. A spam filter counts suspicious words. A survey tool counts how many people chose each answer, a **frequency**: the number of times something happens.
- **In data structures and algorithms (DSA).** Classic interview questions are counting questions: count the pairs that add up to a target, the inversions in a list, the ways to make change. Counting pairs leads to nested loops, and nested loops lead to "how slow is this?" (Phase 4).
- **In the topics ahead.** Phase 3 builds frequency counters with objects and maps. Here you meet the fixed-size versions: a few named counters, or an array of counters where the **position** is the thing being counted.
- **In correctness.** Counting is where off-by-one errors live. A pair counted twice gives an answer that looks reasonable and is wrong, so you will learn to sanity-check a count.

## B. Prerequisites

- Counters, starting at `0` and `count += 1`: [Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md).
- Digits with `% 10` and `Math.floor(n / 10)`: [Number and Digit Manipulation](../03-digit-manipulation/lesson.md).
- Tracing code in a table: [Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md).
- Loops, and loops inside loops: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md) and [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- `if / else if / else`, `&&` and `||`: [Conditional Statements](../../01-javascript-fundamentals/06-conditionals/lesson.md).
- `%` and `Math.floor`: [Operators](../../01-javascript-fundamentals/04-operators/lesson.md).
- `length`, `text[index]`, `toLowerCase`, `indexOf` and `includes` on strings: [Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md).
- Arrays: `items[index]`, `length`, `push` and `join`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Functions with parameters and `return`: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).

## C. Explanation from zero

### C1. Three decisions before any code

A person at a shop door holds a clicker and presses it once for every customer who walks in. Before the shop opens, three decisions are already made:

1. **What do I look at?** Everyone who walks through the door. This is the **universe** of the problem: the numbers in a range, the characters of a string, the elements of an array, or the pairs of elements.
2. **Which ones count?** Maybe everyone, maybe only people carrying a bag. This is the **rule** (also called the condition or the test).
3. **Where do I keep the tally?** On one clicker, on several, or on a row of labelled sheets.

Say the first two out loud before typing: "I look at each *character*, and it counts if it is a *vowel*." A counting question also differs from two cousins:

| Question | What you keep | Example |
|---|---|---|
| Is there at least one? | a yes-or-no flag | Does the text contain a vowel? |
| What is the total? | an accumulator that adds values | What do the prices add up to? |
| **How many?** | a counter that goes up by 1 | How many prices are above 20? |

If you catch yourself adding the *value* of an item, you are summing, not counting.

### C2. Count by looking, or count by arithmetic

A loop looks at every item. Sometimes arithmetic gives the same answer without looking. How many multiples of 6 are there from 1 to 60? Multiples arrive once every 6 numbers (6, 12, 18, ...), so the count is how many times 6 fits into 60: `Math.floor(60 / 6)`, which is 10. `Math.floor` rounds down because a partial group produces no extra multiple: from 1 to 59 the answer is 9.

| Question | Count |
|---|---|
| Whole numbers from `a` to `b`, both ends included | `b - a + 1` |
| Whole numbers from `a` to `b`, the end `b` not included | `b - a` |
| Multiples of `k` from 1 to `n` | `Math.floor(n / k)` |

The first row is the **fence-post rule**: a fence with 5 gaps needs 6 posts. When unsure whether a loop runs the right number of times, test the formula on a tiny range: 3 to 5 holds exactly three numbers.

The loop is the safest first version because it follows the rule word for word. The formula is the faster second version, and the loop is how you check it.

### C3. Several counters in one pass

Now the person at the door holds **three** clickers: adults, children, seniors. Each customer gets exactly one click, on the matching clicker. The three tallies are made in a **single pass**, one walk through the crowd. In code each clicker is its own variable, and an `if / else if / else` chain files each item under exactly one of them:

```text
if the item is a car:        cars = cars + 1
else if the item is a bike:  bikes = bikes + 1
else if the item is a truck: trucks = trucks + 1
else:                        others = others + 1
```

The final `else` is a catch-all, so no item disappears. That gives a free **check**: when the categories do not overlap and none are missing, the counters must add up to the number of items. Separate `if` lines would let an item that fits two rules be counted twice (Section G).

**Most common among a small fixed set.** After the pass, assume the first counter wins and compare it with each other counter in turn. Decide in advance what happens on a **tie**: "the earlier one wins" and "the later one wins" are both fair, but the problem must say which.

### C4. An array of counters: the position is the name

Picture ten jars on a shelf, labelled `0` to `9`. You are given a phone number and drop one bean into the jar matching each digit. At the end, jar 7 holds the number of 7s. You never wrote an `if` per digit, because the jar *is* the category. An array is a row of numbered slots, so it can be that shelf:

```text
counts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]     ten counters, all starting at 0
for each digit:  counts[digit] = counts[digit] + 1
```

The key move is turning an item into a **slot** (a position in the array):

| Items | Slot | Slots needed |
|---|---|---|
| digits `0` to `9` | the digit itself | 10 |
| dice faces `1` to `6` | `face - 1` | 6 |
| letters `a` to `z` | `alphabet.indexOf(letter)`, where `alphabet` is `'abcdefghijklmnopqrstuvwxyz'` | 26 |

`indexOf` returns a character's position in a string, or `-1` if it is absent, so it answers "is this a letter, and which one?" in one step. Once counted, one loop over the slots answers many questions: the **most common** item (largest counter), the **least common** (smallest counter; decide whether items that never occurred may win), and **how many different items** occurred (slots above 0).

The technique needs a small, known set of possible items. Arbitrary words or huge numbers belong to the maps of [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md). Here the array size never depends on the input.

### C5. Counting pairs and combinations

At a party of 4 people everyone shakes hands with everyone else once. Ana shaking hands with Ben is the same handshake as Ben with Ana, so each pair must be counted **once**. The trick is to always pair a person with someone who comes *after* them in the list:

```text
for each first person (position 0, 1, 2, ...):
    for each second person after first (position first + 1, ...):
        count this pair if it passes the rule
```

Starting the inner loop at `first + 1` means nobody is paired with themselves and each pair appears in one order only. A list of `n` items has `n * (n - 1) / 2` pairs: 6 for 4 items, 45 for 10, 4,950 for 100. The count grows much faster than `n`, which is why a loop inside a loop is costly on big inputs.

**Combinations.** With 3 shirts and 4 pairs of trousers there are `3 * 4 = 12` outfits: each shirt pairs with each pair of trousers. This is the **product rule**: independent choices multiply. In code, one loop per choice, nested inside each other, and a counter in the middle counts the combinations that pass a rule.

### C6. Counting words: count the beginnings

How many words are in `'  hi  there '`? Counting spaces fails, because of spaces at the ends and double spaces. Ask instead: **where does a word begin?** A word begins at a character that is not a space and either sits at position 0 or has a space just before it. Each word has exactly one beginning, however many spaces surround it. The same idea counts any group: count the **starts**, not the separators.

### C7. Counting the opposite, and counting different values

Sometimes the opposite is simpler. "How many numbers from 1 to 100 are *not* multiples of 5?" is the total (100) minus the multiples (20), so 80. This is counting the **complement**.

Counting the **different** values in a list needs care: `[4, 7, 4, 4, 9]` has five items but three different values. Count an item only the **first time** it appears, meaning no earlier position holds the same value.

### C8. Check a count before you trust it

1. **Tiny input by hand.** Count a 3 or 4 item input on paper and compare.
2. **Empty input.** Nothing to look at means `0`, not a crash and not `1`.
3. **Bounds.** A count of items is never negative and never above the number of items. A count of pairs never exceeds `n * (n - 1) / 2`. Counters from one pass add up to the number of items.

## D. Syntax and rules

Counting uses no new JavaScript. These are the six templates you will reuse.

### Template 1: one counter

```js
let count = 0;
for (let index = 0; index < items.length; index += 1) {
  if (items[index] > 20) {
    count += 1;
  }
}
// count now holds how many items passed the rule
```

- `let count = 0;` starts the tally at `0` (nothing found yet), **before** the loop so it survives all trips.
- `index < items.length` visits positions `0` to `length - 1`. For a string use `text.length` and `text[index]`.
- `count += 1;` means `count = count + 1`. It sits inside the `if`, so only qualifying items are counted.
- For a range of numbers loop over the numbers: `for (let number = low; number <= high; number += 1)`. Use `<=` to include `high`.

### Template 2: several counters, each item in one place

```js
let cars = 0;
let bikes = 0;
let others = 0;
for (let index = 0; index < log.length; index += 1) {
  if (log[index] === 'c') {
    cars += 1;
  } else if (log[index] === 'b') {
    bikes += 1;
  } else {
    others += 1;
  }
}
```

The chain stops at the first true test, which is why `else if` prevents double counting.

### Template 3: an array of counters

```js
const counts = [0, 0, 0, 0, 0, 0];   // six counters, one per die face
counts[face - 1] += 1;               // add one to this face's counter
```

`counts` names the array, and `[0, 0, 0, 0, 0, 0]` lists six slots each holding `0`. `counts[face - 1]` reads or writes one slot, and the bracket value must be a whole number from `0` to `5`. `const` is fine because we change what is **inside** the array, never which array the name holds. For a long array of zeros use a loop: `for (let slot = 0; slot < 26; slot += 1) { counts.push(0); }`.

### Template 4: the most (or least) common slot

```js
let bestSlot = 0;
for (let slot = 1; slot < counts.length; slot += 1) {
  if (counts[slot] > counts[bestSlot]) {
    bestSlot = slot;
  }
}
// bestSlot has the largest count; on a tie the earlier slot wins
```

The loop starts at `1` because slot `0` is the champion before any comparison. `>` keeps the earlier slot on a tie, while `>=` lets a later slot take over, so one character decides the tie rule. For the **least** common, use `<`.

### Template 5: pairs

```js
for (let first = 0; first < items.length; first += 1) {
  for (let second = first + 1; second < items.length; second += 1) {
    // the pair (items[first], items[second])
  }
}
```

### Template 6: combinations

```js
for (let shirt = 0; shirt < shirts.length; shirt += 1) {
  for (let trousers = 0; trousers < trouserList.length; trousers += 1) {
    // one outfit per trip; count it if it passes the rule
  }
}
```

One loop per independent choice. Both start at `0` because the choices come from different lists, so every shirt really pairs with every pair of trousers.

### Rules, with reasons

1. **Start every counter at `0`, outside the loop.** Inside the loop it would reset on every trip.
2. **Go up by exactly one per qualifying item.** Anything else is not a count.
3. **Decide the end points and letter case first.** Is the last number included? Is `'A'` the same as `'a'`? Convert with `toLowerCase()` when case does not matter.
4. **Use `else if` for categories that exclude each other**, and one combined test for "or".
5. **Empty input returns `0`.** A loop that runs zero times leaves the starting value, so the right start does this for you.
6. **State the tie rule** whenever you pick a "most" or "least".
7. **Complexity.** One pass over `n` items costs O(n) time. A fixed number of counters (3, 10 or 26) is O(1) extra space because it does not grow with the input. Pairs cost O(n²), combinations multiply the loop sizes, and a formula is O(1).

## E. Code examples

### Example 1: Counting multiples by loop and by arithmetic

**The problem in words.** Count the whole numbers from 1 up to `limit` that are divisible by `divisor`. Write a loop, then a formula, and check that they agree.

**The plan.**

```text
loop:    count = 0; for each number from 1 to limit: if number % divisor is 0, count = count + 1
formula: the whole-number part of limit / divisor
```

**The code and its verified output.**

```js
function countDivisibleUpTo(limit, divisor) {
  let count = 0;
  for (let number = 1; number <= limit; number += 1) {
    if (number % divisor === 0) {
      count += 1;
    }
  }
  return count;
}

function countDivisibleByFormula(limit, divisor) {
  return Math.floor(limit / divisor);
}

console.log('1 to 60, loop:', countDivisibleUpTo(60, 6));
console.log('1 to 60, formula:', countDivisibleByFormula(60, 6));
console.log('1 to 59, loop:', countDivisibleUpTo(59, 6));
console.log('1 to 59, formula:', countDivisibleByFormula(59, 6));
console.log('1 to 0, loop:', countDivisibleUpTo(0, 6));
```

```output
1 to 60, loop: 10
1 to 60, formula: 10
1 to 59, loop: 9
1 to 59, formula: 9
1 to 0, loop: 0
```

**Line by line.**

1. `let count = 0;` starts the tally before the loop.
2. `for (let number = 1; number <= limit; number += 1)` visits 1 to `limit`, including `limit` because of `<=`.
3. `number % divisor === 0` is true exactly when `divisor` divides `number` evenly.
4. `count += 1;` counts a passing number. `return count;` hands back the tally.
5. `Math.floor(limit / divisor)` drops the partial group, so 59 / 6 = 9.83 becomes 9.
6. With `limit = 0` the loop never runs, and the starting `0` is the answer.

### Example 2: One pass, several counters

**The problem in words.** A traffic survey writes one letter per vehicle: `'c'` car, `'b'` bike, `'t'` truck, anything else unrecognised. Count each kind in one pass, check the counts add up, and name the busiest of the three kinds (car, then bike, then truck wins a tie).

**The plan.**

```text
four counters, all 0; for each letter: car, else bike, else truck, else others gets one more
busiest: assume the first kind wins; replace it only when a later kind is strictly bigger
```

**The code and its verified output.**

```js
function summariseTraffic(log) {
  let cars = 0;
  let bikes = 0;
  let trucks = 0;
  let others = 0;

  for (let index = 0; index < log.length; index += 1) {
    const vehicle = log[index];
    if (vehicle === 'c') {
      cars += 1;
    } else if (vehicle === 'b') {
      bikes += 1;
    } else if (vehicle === 't') {
      trucks += 1;
    } else {
      others += 1;
    }
  }
  return [cars, bikes, trucks, others];
}

function busiestVehicle(counts) {
  const names = ['car', 'bike', 'truck'];
  let bestIndex = 0;
  for (let index = 1; index < names.length; index += 1) {
    if (counts[index] > counts[bestIndex]) {
      bestIndex = index;
    }
  }
  return names[bestIndex];
}

const log = 'ccbtcbxcct';
const counts = summariseTraffic(log);
console.log('cars, bikes, trucks, others:', counts.join(', '));
console.log('total counted:', counts[0] + counts[1] + counts[2] + counts[3], 'of', log.length);
console.log('busiest:', busiestVehicle(counts));
console.log('busiest on a tie:', busiestVehicle([2, 5, 5]));
console.log('empty log:', summariseTraffic('').join(', '));
```

```output
cars, bikes, trucks, others: 5, 2, 2, 1
total counted: 10 of 10
busiest: car
busiest on a tie: bike
empty log: 0, 0, 0, 0
```

**Line by line.**

1. Four `let` lines make four counters. A function returns one value, so the four tallies travel together in an array, in an order the caller must remember.
2. `log[index]` reads one letter, and the `if / else if / else` chain files it under exactly one counter. The final `else` catches `'x'`.
3. In `busiestVehicle`, `names` lists the kinds in tie-break order and the counter at the same position holds its tally. `bestIndex` starts at `0` (car), and the loop begins at `1`.
4. `>` is strict, so with `[2, 5, 5]` bike keeps the title and truck does not take it.
5. The "total counted" line adds the four counters and compares with `log.length`. Both are 10, so no letter was lost or counted twice.

### Example 3: An array of counters for dice faces

**The problem in words.** Twelve die rolls, each 1 to 6, are in a list. Count each face, draw a bar chart, and find the most and least common face (the smaller face wins a tie, and a face that never appeared may be the least common).

**The plan.**

```text
counts = six zeros (slot 0 is face 1, ..., slot 5 is face 6)
for each roll: counts[roll - 1] = counts[roll - 1] + 1
most / least common: slot with the biggest / smallest count; the face is the slot plus 1
```

**The code and its verified output.**

```js
function countDiceFaces(rolls) {
  const counts = [0, 0, 0, 0, 0, 0];
  for (let index = 0; index < rolls.length; index += 1) {
    const face = rolls[index];
    counts[face - 1] += 1;
  }
  return counts;
}

function mostCommonFace(counts) {
  let bestIndex = 0;
  for (let index = 1; index < counts.length; index += 1) {
    if (counts[index] > counts[bestIndex]) {
      bestIndex = index;
    }
  }
  return bestIndex + 1;
}

function leastCommonFace(counts) {
  let bestIndex = 0;
  for (let index = 1; index < counts.length; index += 1) {
    if (counts[index] < counts[bestIndex]) {
      bestIndex = index;
    }
  }
  return bestIndex + 1;
}

const rolls = [4, 2, 6, 4, 1, 6, 4, 3, 6, 4, 2, 6];
const faceCounts = countDiceFaces(rolls);
console.log(faceCounts.join(' '));
for (let face = 1; face <= 6; face += 1) {
  console.log('face ' + face + ': ' + '#'.repeat(faceCounts[face - 1]));
}
console.log('most common:', mostCommonFace(faceCounts));
console.log('least common:', leastCommonFace(faceCounts));
```

```output
1 2 1 4 0 4
face 1: #
face 2: ##
face 3: #
face 4: ####
face 5: 
face 6: ####
most common: 4
least common: 5
```

**Line by line.**

1. `const counts = [0, 0, 0, 0, 0, 0];` is the shelf of six jars.
2. `counts[face - 1] += 1;` converts the face (1 to 6) into a slot (0 to 5) and adds a bean.
3. `mostCommonFace` is Template 4. It returns `bestIndex + 1` because the answer wanted is a face, not a slot.
4. `leastCommonFace` is the same loop with `<`. Face 5 never appeared, so its `0` beats every other counter.
5. Faces 4 and 6 tie with four each, and `>` keeps the earlier one, so the answer is 4.
6. `'#'.repeat(n)` builds `n` hash characters, a bar for each counter. Face 5 has an empty bar.

### Example 4: Counting pairs

**The problem in words.** How many pairs of numbers in a list have an even sum? Count each pair once, and never pair an element with itself.

**The plan.**

```text
evenPairs = 0
for first from 0 to the last position:
    for second from first + 1 to the last position:
        if numbers[first] + numbers[second] is even: evenPairs = evenPairs + 1
```

**The code and its verified output.**

```js
function countEvenSumPairs(numbers) {
  let evenPairs = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if ((numbers[first] + numbers[second]) % 2 === 0) {
        evenPairs += 1;
      }
    }
  }
  return evenPairs;
}

console.log(countEvenSumPairs([3, 4, 7, 10]));
console.log(countEvenSumPairs([2, 4, 6]));
console.log(countEvenSumPairs([5]));
console.log(countEvenSumPairs([]));
```

```output
2
3
0
0
```

**Line by line.**

1. `first` runs over every position. `second` starts at `first + 1`, so each pair is visited once.
2. `(numbers[first] + numbers[second]) % 2 === 0` adds the pair, then checks for remainder `0` after dividing by 2. The parentheses are needed because `%` is applied before `+`.
3. `[3, 4, 7, 10]` has 6 pairs and only `3 + 7` and `4 + 10` are even (Dry run 2 shows each).
4. A list of one or zero items has no pairs, so the loops never reach the `if`.

### Example 5: Counting combinations with nested loops

**The problem in words.** A lock code is three letters from a set of distinct letters, with no letter used twice in one code. Order matters (`ABC` and `CBA` differ). How many codes exist?

**The plan.**

```text
codes = 0
for each choice of first, second and third letter (by position):
    if all three positions are different: codes = codes + 1
```

**The code and its verified output.**

```js
function countThreeLetterCodes(letters) {
  let codes = 0;
  for (let first = 0; first < letters.length; first += 1) {
    for (let second = 0; second < letters.length; second += 1) {
      for (let third = 0; third < letters.length; third += 1) {
        if (first !== second && first !== third && second !== third) {
          codes += 1;
        }
      }
    }
  }
  return codes;
}

console.log(countThreeLetterCodes('ABCD'));
console.log(countThreeLetterCodes('ABC'));
console.log(countThreeLetterCodes('AB'));
```

```output
24
6
0
```

**Line by line.**

1. Three nested loops give every combination of three positions: with 4 letters, `4 * 4 * 4 = 64` trips (the product rule). Each loop starts at `0` because the three choices are independent.
2. The `if` keeps trips where the three **positions** all differ, so no letter repeats.
3. For `'ABCD'` there are 4 choices for the first letter, then 3, then 2: `4 * 3 * 2 = 24`. The loop and the multiplication agree.
4. With two letters three different positions cannot be filled, so the answer is `0`.

## F. Manual dry runs

### Dry run 1: An array of counters

Input: `countDiceFaces([4, 2, 6, 4, 1])`. The slot is `roll - 1`.

| Step | roll | slot | `counts` after the step |
|---|---|---|---|
| start | | | `[0, 0, 0, 0, 0, 0]` |
| 1 | 4 | 3 | `[0, 0, 0, 1, 0, 0]` |
| 2 | 2 | 1 | `[0, 1, 0, 1, 0, 0]` |
| 3 | 6 | 5 | `[0, 1, 0, 1, 0, 1]` |
| 4 | 4 | 3 | `[0, 1, 0, 2, 0, 1]` |
| 5 | 1 | 0 | `[1, 1, 0, 2, 0, 1]` |

The counters add up to 5, the number of rolls. Face 4 is the most common with 2.

### Dry run 2: Counting pairs

Input: `countEvenSumPairs([3, 4, 7, 10])`, pairs in the order the loops visit them.

| Step | first | second | numbers | sum | even? | `evenPairs` after |
|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 3, 4 | 7 | no | 0 |
| 2 | 0 | 2 | 3, 7 | 10 | yes | 1 |
| 3 | 0 | 3 | 3, 10 | 13 | no | 1 |
| 4 | 1 | 2 | 4, 7 | 11 | no | 1 |
| 5 | 1 | 3 | 4, 10 | 14 | yes | 2 |
| 6 | 2 | 3 | 7, 10 | 17 | no | 2 |

Six rows equals `4 * 3 / 2`, so every pair was visited once. The answer is 2.

### Dry run 3: Counting the beginnings of words

The rule: the character at `index` begins a word when it is not a space and either `index` is `0` or the character before it is a space. Input: `' a bc '` (space, `a`, space, `b`, `c`, space).

| index | character | character before | begins a word? | words after |
|---|---|---|---|---|
| 0 | space | (none) | no, it is a space | 0 |
| 1 | `a` | space | yes | 1 |
| 2 | space | `a` | no | 1 |
| 3 | `b` | space | yes | 2 |
| 4 | `c` | `b` | no, `b` is not a space | 2 |
| 5 | space | `c` | no | 2 |

The answer is 2. Counting spaces and adding one would say 4.

## G. Common mistakes

### Mistake 1: Counting an item twice with separate `if` lines

**What you will see.** A count that is too big. The task: count the numbers from 1 to 12 divisible by 2 **or** 3 (the right answer is 8: 2, 3, 4, 6, 8, 9, 10, 12).

```js
function countTwoOrThreeWrong(limit) {
  let count = 0;
  for (let number = 1; number <= limit; number += 1) {
    if (number % 2 === 0) {
      count += 1;
    }
    if (number % 3 === 0) {
      count += 1;
    }
  }
  return count;
}

console.log(countTwoOrThreeWrong(12));
```

```output
10
```

**Why it happens.** 6 and 12 pass both `if` lines, so each is counted twice.

**How to fix it.** Ask the question once per item: `if (number % 2 === 0 || number % 3 === 0) { count += 1; }`.

### Mistake 2: Stopping one number early

**What you will see.** A count short by one. Multiples of 5 from 1 to 10 should give 2.

```js
function countFivesWrong(limit) {
  let count = 0;
  for (let number = 1; number < limit; number += 1) {
    if (number % 5 === 0) {
      count += 1;
    }
  }
  return count;
}

console.log(countFivesWrong(10));
```

```output
1
```

**Why it happens.** `number < limit` never tests `limit` itself, but "from 1 to 10" includes 10.

**How to fix it.** Use `<=` when the end is included. Test the range 3 to 5, which holds `5 - 3 + 1 = 3` numbers.

### Mistake 3: Starting the inner loop in the wrong place

**What you will see.** Pair counts that are too big. Here we count pairs of equal values in `[5, 5, 7]`, which has exactly one.

```js
function countEqualPairsWrong(items) {
  let pairs = 0;
  for (let first = 0; first < items.length; first += 1) {
    for (let second = first; second < items.length; second += 1) {
      if (items[first] === items[second]) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

console.log(countEqualPairsWrong([5, 5, 7]));
```

```output
4
```

**Why it happens.** `second` starts at `first`, so every element is paired with **itself** and always matches. That adds 3 extra pairs to the real one. Starting at `0` would also pair elements with themselves and count every real pair twice.

**How to fix it.** Start the inner loop at `first + 1`.

### Mistake 4: A slot number outside the array

**What you will see.** A `NaN` at the end of the array and slot `0` never used. Here the faces are used directly as slots.

```js
const counts = [0, 0, 0, 0, 0, 0];
const rolls = [6, 1, 6];
for (let index = 0; index < rolls.length; index += 1) {
  counts[rolls[index]] += 1;
}
console.log(counts.join(' '));
```

```output
0 1 0 0 0 0 NaN
```

**Why it happens.** Slots run `0` to `5`. Face 6 reads slot 6, which is `undefined`, and `undefined + 1` is `NaN` ("not a number"). Storing it creates a seventh slot. Face 1 landed in slot 1 when it belonged in slot 0.

**How to fix it.** Convert first: `counts[rolls[index] - 1] += 1`. A `NaN` count usually means a slot out of range.

### Mistake 5: Forgetting that capital letters are different

**What you will see.** A count that misses capitals. `'Education'` has five vowels.

```js
function countVowelsWrong(text) {
  let count = 0;
  for (let index = 0; index < text.length; index += 1) {
    if ('aeiou'.includes(text[index])) {
      count += 1;
    }
  }
  return count;
}

console.log(countVowelsWrong('Education'));
```

```output
4
```

**Why it happens.** `'aeiou'.includes('E')` is `false`: `'E'` and `'e'` are different characters.

**How to fix it.** Test `text[index].toLowerCase()` instead.

### Mistake 6: Counting words by counting spaces

**What you will see.** Correct for tidy text, wrong for spaces at the ends, double spaces, or no words.

```js
function countWordsBySpaces(text) {
  let spaces = 0;
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === ' ') {
      spaces += 1;
    }
  }
  return spaces + 1;
}

console.log(countWordsBySpaces('red apple'));
console.log(countWordsBySpaces(' a bc '));
console.log(countWordsBySpaces(''));
```

```output
2
4
1
```

**Why it happens.** "Spaces plus one" assumes exactly one space between words and none at the ends. The second text has 2 words and the empty text has 0.

**How to fix it.** Count the beginnings of words (C6 and Dry run 3).

### Mistake 7: A tie rule you did not choose

**What you will see.** The right counts and the wrong winner. For `[2, 5, 5]` the earlier tied slot (index 1) should win.

```js
function indexOfLargest(counts) {
  let bestIndex = 0;
  for (let index = 1; index < counts.length; index += 1) {
    if (counts[index] >= counts[bestIndex]) {
      bestIndex = index;
    }
  }
  return bestIndex;
}

console.log(indexOfLargest([2, 5, 5]));
```

```output
2
```

**Why it happens.** `>=` lets an equal later counter replace the best, so the last tied slot wins.

**How to fix it.** Use `>` to keep the earliest slot, and write the tie rule in a comment above the loop.

## H. Guided exercises

### Guided exercise 1: Predict the count

Work out what this prints, then say why the answer is not `6 + 5`.

```js
let tally = 0;
for (let number = 1; number <= 20; number += 1) {
  if (number % 3 === 0 || number % 4 === 0) {
    tally += 1;
  }
}
console.log(tally);
```

<details><summary>Check your answer</summary>

It prints `10`. There are six multiples of 3 up to 20 (3, 6, 9, 12, 15, 18) and five multiples of 4 (4, 8, 12, 16, 20). The number 12 is in both lists but the `||` test counts each number once, so the answer is `6 + 5 - 1 = 10`.

</details>

### Guided exercise 2: Fill in the star ratings

Fill in the two blanks `___` so that `counts[0]` holds the number of 1-star ratings and `counts[4]` the number of 5-star ratings.

```text
function countStars(ratings) {
  const counts = [0, 0, 0, 0, 0];
  for (let index = 0; index < ratings.length; index += 1) {
    const rating = ratings[index];
    ___[___] += 1;
  }
  return counts;
}
```

<details><summary>Check your answer</summary>

The line is `counts[rating - 1] += 1;`. Rating 1 belongs in slot 0 and rating 5 in slot 4. For `[5, 1, 5]` the function returns `[1, 0, 0, 0, 2]`. Writing `counts[rating]` would read slot 5, which does not exist (Mistake 4).

</details>

### Guided exercise 3: Choose the counting tool

For each question, name the best tool: one counter, several counters, an array of counters, a pairs loop, or a formula.

1. How many students scored above 50?
2. How many of each grade (A, B, C, D, F) were given?
3. How many pairs of students sit in the same row?
4. How many numbers from 1 to 1,000,000 are multiples of 7?
5. How many times does each digit appear in a phone number?

<details><summary>Check your answer</summary>

1. One counter. 2. Several counters in an `if / else if` chain, or an array of five. 3. A pairs loop. 4. A formula, `Math.floor(1000000 / 7)`, which is 142857; a loop would make a million trips. 5. An array of ten counters, because the digit is the slot.

</details>

### Guided exercise 4: Predict the trips

How many times does `trips += 1` run for `size = 5`? Then answer again if the inner loop starts at `first`, and again if it starts at `0`.

```js
let trips = 0;
const size = 5;
for (let first = 0; first < size; first += 1) {
  for (let second = first + 1; second < size; second += 1) {
    trips += 1;
  }
}
console.log(trips);
```

<details><summary>Check your answer</summary>

Starting at `first + 1` gives `4 + 3 + 2 + 1 + 0 = 10`, the number of pairs `5 * 4 / 2`. Starting at `first` adds one trip per outer value, so `15` (each element is paired with itself too). Starting at `0` gives `5 * 5 = 25`, every ordered pair including self-pairs.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems: direct counts, several counters, arrays of counters, pairs, combinations and counting by formula. Each solution has a dry run and a complexity note.

Suggested pacing:

1. Attempt problems 1 to 10 straight after this lesson. Count a tiny input by hand before you code.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, draw a trace table for one input per problem.
4. For 31 to 40, write the straightforward loop first, then look for the faster idea.
5. Treat 41 to 50 as interview practice, and test an empty input and a one-item input.
6. Do not open a solution until you have attempted the problem.

## J. Mastery checklist

- [ ] I can state the universe, the rule and the starting value for any "how many" question.
- [ ] I can count items that satisfy a rule in a range, a string and an array.
- [ ] I can count a range with `b - a + 1` and multiples with `Math.floor(n / k)`, and explain why they agree with the loop.
- [ ] I can tally several categories in one pass with an `if / else if / else` chain and verify the counters add up.
- [ ] I can build an array of counters, convert an item into a slot, and avoid a slot outside the array.
- [ ] I can find the most or least common slot and state my tie rule.
- [ ] I can count pairs by starting the inner loop at `first + 1`, and say how many pairs `n` items have.
- [ ] I can count combinations with nested loops and explain the product rule.
- [ ] I can count words by counting beginnings, and explain why counting spaces fails.
- [ ] I can predict how many trips a nested loop makes on a small input.

## K. Revision

### Recap

A counting problem asks "how many?". Decide what you look at, which items count, and where the tally lives. A few named counters in an `else if` chain tally several categories in one pass and must add up to the number of items. An array of counters turns an item into a slot, so scanning the slots finds the most common, the least common and the number of different items. An inner loop that starts after its outer loop counts pairs, and independent nested loops count combinations. Some counts have a formula, and the loop is how you check it.

### Rules to remember

- Say the universe and the rule before you write code.
- A counter starts at `0` outside the loop and goes up by exactly one per qualifying item.
- Use `else if` for exclusive categories and one combined test for "or".
- A slot number must be a whole number from `0` to `length - 1`.
- `>` keeps the earlier item on a tie and `>=` takes the later one.
- Pairs: the inner loop starts at `first + 1`, and `n` items have `n * (n - 1) / 2` pairs.
- Count the beginnings of words, not the separators.
- One pass is O(n) time, a fixed set of counters is O(1) space, and pairs are O(n²).

### Self-test

1. A list has 6 items. What is the largest number of pairs a pairs loop can count?

<details><summary>Answer</summary>

`6 * 5 / 2 = 15`, because every pair of different positions is visited exactly once.

</details>

2. You count the numbers from 20 to 50 inclusive with a loop and get 30. Is that right?

<details><summary>Answer</summary>

No. The fence-post rule gives `50 - 20 + 1 = 31`. The 30 suggests the loop used `<` and missed 50.

</details>

3. Why is an `if / else if / else` chain safer than three separate `if` statements when each item belongs to one category?

<details><summary>Answer</summary>

The chain stops at the first true test, so an item is counted in at most one category. Separate `if` statements all run, so an item passing two tests is counted twice.

</details>

4. Letters are counted with `counts[alphabet.indexOf(letter)] += 1`. What goes wrong for a space, and how do you avoid it?

<details><summary>Answer</summary>

`indexOf` returns `-1` for a character that is not in the alphabet, and `counts[-1]` is not a valid slot. Compute the slot first and update the counter only when the slot is not `-1`.

</details>

5. Why does `Math.floor(limit / divisor)` count the multiples of `divisor` from 1 to `limit`?

<details><summary>Answer</summary>

Multiples occur once every `divisor` numbers. The number of complete steps of that size that fit into `limit` is `limit / divisor` rounded down, because a partial step reaches no further multiple.

</details>

**Previous:** [Number and Digit Manipulation](../03-digit-manipulation/lesson.md) · **Next:** [Pattern Printing](../05-pattern-printing/lesson.md)
