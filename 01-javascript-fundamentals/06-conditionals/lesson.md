# Conditional Statements

> **Phase 1 · Topic 6 of 14 · Level 1 · Estimated time: 9 hours**
> **Prerequisites:** [Strings and Template Literals](../05-strings-and-template-literals/lesson.md) and the four lessons before it
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Until now every program in this course ran every line, once, from top to bottom. Real programs have to **decide**: show an error *or* a welcome message, charge for shipping *or* not, end the game *or* keep playing. A **conditional statement** makes the decision. It asks one yes-or-no question and runs some lines only when the answer is yes.

```js
const lives = 0;

if (lives === 0) {
  console.log('Game over');
} else {
  console.log('Keep playing');
}
```

```output
Game over
```

Decisions are everywhere:

- **In real programs.** A login form asks "does the password match?". A shop asks "is the order big enough for free shipping?". A form asks "is the email box empty?". A game asks "are the lives at zero?".
- **In data structures and algorithms (DSA).** Every algorithm is variables plus decisions. Finding the largest number asks "is this one bigger than the best so far?". Binary search asks "is the middle value too big or too small?". Sorting asks "are these two in the wrong order?". A recursive function asks "have I reached the stopping case?".
- **In bugs.** Most mistakes in decisions sit on a **boundary**: `>` written where `>=` was meant, so exactly 18-year-olds are turned away. This lesson teaches you to test on both sides of every boundary.

## B. Prerequisites

- Variables, `const` and `let`, `===`, and the practice template (a function with a `TODO` body): [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md), especially [section C9](../01-values-and-variables/lesson.md#c9-the-practice-template-a-fill-in-the-blank-box).
- Booleans (`true` and `false`): [Primitive Data Types](../02-primitive-data-types/lesson.md).
- Truthy and falsy values, and why `0` and `''` count as "no": [Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md). Section C9 below recaps what you need.
- Comparison operators, `&&`, `||`, `!`, `%` and operator order: [Operators](../04-operators/lesson.md).
- Text basics: `.length`, `.trim()`, `.toLowerCase()`, `.includes()` and template literals: [Strings and Template Literals](../05-strings-and-template-literals/lesson.md).

Most examples below put one decision inside a practice-template function, so the same decision can be tried on several inputs without copying code.

## C. Explanation from zero

### C1. A fork in the road

Picture getting ready in the morning: *if it is raining, take an umbrella; otherwise, wear sunglasses.* You look at the sky, answer one question, and go down exactly one of two paths. Afterwards both paths lead to the same place: you leave the house.

A conditional is that fork. The computer still reads your lines from top to bottom, but at the fork it asks a question and runs **only the lines on the path whose answer matches**. The other path is skipped as if it were not there.

```text
        earlier lines
              |
              v
     +--------------------+
     |   lives === 0 ?    |
     +--------------------+
        | yes        | no
        v            v
 print 'Game over'   print 'Keep playing'
        |            |
        +-----+------+
              v
        later lines
```

### C2. The question is a condition

The yes-or-no question is a **condition**: any expression that evaluates to a boolean, `true` or `false`. You already know the question-asking operators from the [operators lesson](../04-operators/lesson.md):

| Operator | Asks | Example | Result |
|---|---|---|---|
| `===` | is it exactly equal? | `7 === 7` | `true` |
| `!==` | is it different? | `7 !== 7` | `false` |
| `<` | is it smaller? | `3 < 5` | `true` |
| `<=` | smaller or equal? | `5 <= 5` | `true` |
| `>` | is it bigger? | `3 > 5` | `false` |
| `>=` | bigger or equal? | `5 >= 6` | `false` |

A condition only **asks**. It never changes a variable by itself.

### C3. `if` and `if / else`

An `if` on its own means "do these lines only when the answer is yes". If the answer is no, the lines are skipped and the program carries on:

```js
const temperature = 25;

if (temperature < 10) {
  console.log('Take a coat');
}
console.log('Have a nice day');
```

```output
Have a nice day
```

The lines between `{` and `}` are a **block**. Here the block was skipped because `25 < 10` is `false`. Adding `else` gives the "otherwise" path (the opening example): **exactly one** of the two blocks runs, never both, never neither.

### C4. Several questions in a row: the else-if chain

Many decisions have more than two outcomes. A bouncer at a club asks questions in order and stops at the first one that settles it. In code this is an **else-if chain**. The computer asks the questions from the top, **runs the block of the first "yes", and skips everything below it**.

Take letter grades. Whenever a score reaches the `else if (score >= 80)` line, we already know the answer above was no, so the score is below 90. Each question therefore gets to assume all the earlier "no" answers:

```text
Score range    Grade    Question that picks it (asked from the top)
90 to 100        A      score >= 90
80 to 89         B      score >= 80     (we only get here when the answer above was no)
70 to 79         C      score >= 70
60 to 69         D      score >= 60
below 60         F      no question needed: it is the "otherwise" at the bottom
```

```text
score >= 90 ?  --yes-->  'A'
     | no
score >= 80 ?  --yes-->  'B'
     | no
score >= 70 ?  --yes-->  'C'
     | no
score >= 60 ?  --yes-->  'D'
     | no
     v
    'F'
```

A score of 85 also satisfies `>= 70` and `>= 60`, but the chain never asks those questions, because it already stopped at 80. The **order** of the questions is part of the logic. Write a table like the one above first, then turn each row into a question.

### C5. Combining questions: `&&`, `||`, `!`

Sometimes one question is not enough. Think of a club door: you need a ticket **and** an ID; you may pay with cash **or** card; you must **not** be on the banned list. JavaScript has one operator for each:

| Operator | Reads as | `true` when |
|---|---|---|
| `a && b` | a **and** b | both are `true` |
| `a \|\| b` | a **or** b | at least one is `true` |
| `!a` | **not** a | `a` is `false` |

```text
a       b       a && b    a || b    !a
true    true    true      true      false
true    false   false     true      false
false   true    false     true      true
false   false   false     false     true
```

```js
const hasTicket = true;
const isBanned = false;
console.log(hasTicket && !isBanned);
console.log(hasTicket || isBanned);
console.log(!hasTicket);
```

```output
true
true
false
```

When mixed, `!` is worked out first, then `&&`, then `||`, so `a || b && c` means `a || (b && c)`. Add parentheses whenever a reader could wonder.

### C6. Fork inside a fork, and guard clauses

A block can contain another `if`. This is a **nested** condition, useful when the second question only makes sense after the first answer ("if you have a ticket, then check your age"). The trouble is that each level pushes the code further right, until the useful lines hide at the bottom of a pyramid.

A **guard clause** fixes that. Deal with the unwanted cases first, each with an early `return`, and leave the main path flat. Picture an airport: turn people away at the entrance instead of sending them through every checkpoint first. Example 4 shows the same function both ways.

### C7. `switch`: one value, many exact options

A vending machine keypad is a decision of a different shape: you press `B3` and receive exactly the snack stored at `B3`. There are no ranges, only exact matches. A **`switch`** compares one value against a list of exact options (**cases**) and runs the lines under the match. A `break` (or a `return`) ends the case. Without it the computer **falls through**: it keeps running the next case's lines too, like a row of dominoes. That is a classic bug, but when used on purpose it lets several cases share one answer (Example 5).

### C8. The conditional (ternary) operator

`if` is a statement: it *does* things. Sometimes you only need to **choose a value**, as in "the label is `adult` if the age is 18 or more, otherwise `minor`". The **conditional operator** (also called the **ternary** operator, because it has three parts) is an expression that works out to one of two values:

```js
const age = 20;
const label = age >= 18 ? 'adult' : 'minor';
console.log(label);
```

```output
adult
```

Read it aloud as "age at least 18? then `'adult'`, else `'minor'`".

### C9. Truthiness: any value can be a condition

The parentheses after `if` may hold **any value**, not only a boolean. JavaScript converts it as described in the [type conversion lesson](../03-type-conversion-and-coercion/lesson.md). The values that count as "no" are the **falsy** values: `false`, `0`, `''` (empty text), `null`, `undefined` and `NaN` (plus two rare ones, `-0` and `0n`, that you will not meet here). Everything else is **truthy**, including some surprises.

```js
function describe(value) {
  if (value) {
    return 'truthy';
  }
  return 'falsy';
}

console.log(describe(0), describe(''), describe(' '), describe('0'));
console.log(describe(NaN), describe(null), describe(undefined), describe(-1));
```

```output
falsy falsy truthy truthy
falsy falsy falsy truthy
```

A single space `' '` and the text `'0'` are not empty, so they are truthy. `if (name)` is a handy way to ask "did the user type anything?". It is a trap when `0` is a real answer: a score of `0` is falsy, so `if (score)` treats it as "no score at all".

### C10. Boundaries and decision tables

A **boundary** is a value where the answer changes. For `score >= 90` the boundary sits between 89 and 90. Bugs cluster there, so test **three values around every boundary**: just below, exactly on it, just above (89, 90, 91).

Before writing a decision, write it as a **decision table**: one row per situation, with the answer. Rows turn into branches, and the boundary values of the rows turn into your tests.

## D. Syntax and rules

### D1. `if`, character by character

```text
if (condition) {
  lines that run only when the condition is true
}
```

1. **`if`** is a keyword meaning "run the following block only if".
2. **`( )`** are required. They hold the condition.
3. **`condition`** is any expression. It is evaluated once, then treated as true or false.
4. **`{ }`** hold the **block**. Every line between them is skipped or run together.
5. There is **no semicolon** after `}`. A `;` after `)` is a bug (Mistake 6).

### D2. `else` and `else if`

```text
if (first condition) {
  ...
} else if (second condition) {
  ...
} else {
  ...
}
```

- `else` has **no condition**: it means "none of the questions above said yes".
- At most **one block** of a chain runs. A chain with no final `else` can run **zero** blocks.
- `else if` is just an `else` whose block holds another `if`. Separate `if` statements (no `else`) are different: each one is asked on its own, so several blocks can run.

Always write the braces, even for one line. Without them only the first line after the condition belongs to the `if`, and a second line added later looks as if it belongs but does not.

### D3. Writing conditions

Translate the English carefully:

```text
"at least 18"                   age >= 18
"more than 18"                  age > 18
"at most 12"                    age <= 12
"fewer than 12"                 age < 12
"between 1 and 10, inclusive"   n >= 1 && n <= 10
"outside 1 to 10"               n < 1 || n > 10
"anything except red"           color !== 'red'
```

- Use `===`, never a single `=`. An `=` inside the parentheses stores a value instead of asking (Mistake 1).
- Write a range as two comparisons joined with `&&`. `0 <= x <= 10` is accepted by JavaScript but does not mean what it says (Mistake 2).
- Text comparison is exact: `'Yes' !== 'yes'`, and a trailing space counts. Clean the text first (`.trim().toLowerCase()`) when case and spaces should not matter.
- `&&` and `||` stop early: `denominator !== 0 && total / denominator > 2` never divides when the first part is `false`.

### D4. `return` inside branches

In a function, `return` hands back the answer **and ends the function at once**. So these are two ways to write the same decision:

```js
function sign(number) {
  if (number < 0) {
    return 'negative';
  }
  if (number > 0) {
    return 'positive';
  }
  return 'zero';
}

console.log(sign(-4), sign(9), sign(0));
```

```output
negative positive zero
```

No `else` is needed: if the first block ran, the function has already ended. If **no** `return` is reached, the function ends at the bottom and hands back `undefined` (Mistake 7).

### D5. `switch`, piece by piece

```text
switch (value) {
  case option1:
    lines
    break;
  case option2:
  case option3:
    lines shared by option2 and option3
    break;
  default:
    lines when nothing matched
}
```

1. **`switch (value)`**: the value to examine, worked out once.
2. **`case option:`**: "if the value is exactly this". The comparison uses `===`, so the number `2` does **not** match the text `'2'`.
3. **`break;`** leaves the switch. A `return` does the same job inside a function.
4. **`default:`** runs when no case matched (like a final `else`). It is optional.
5. Stacked labels (`case option2:` directly above `case option3:`) share the lines below them. That is fall-through used on purpose.

A `switch` only tests **equality**. For ranges (`>= 90`) use an else-if chain.

### D6. The conditional operator

```text
condition ? valueIfTrue : valueIfFalse
```

Both values are required, and the whole thing is one value, so it can sit inside `return`, a `const`, or a template literal. Chaining (`a ? x : b ? y : z`) works but is hard to read. Prefer an else-if chain for three or more outcomes.

### D7. Which tool?

| The situation | Use |
|---|---|
| Two outcomes, different **actions** | `if / else` |
| Two outcomes, you only need a **value** | ternary |
| Several outcomes by **range** or by different questions | `else if` chain |
| One value compared with several **exact** options | `switch` |
| Bad or special input to turn away first | guard clauses (`if` plus early `return`) |
| Several **independent** facts, more than one may apply | separate `if` statements |

## E. Code examples

Each example states the problem, the plan, the code, a line-by-line explanation and the verified output. The same ideas, with checks, are in [examples.js](./examples.js).

### Example 1: Free shipping

**Problem in words.** Orders of 50 or more ship free; smaller orders pay 5. Write `shippingMessage(orderTotal)`.

**Plan.**

```text
if orderTotal >= 50 -> 'Free shipping'
otherwise           -> 'Shipping costs 5'
```

```js
function shippingMessage(orderTotal) {
  if (orderTotal >= 50) {
    return 'Free shipping';
  } else {
    return 'Shipping costs 5';
  }
}

console.log(shippingMessage(30));
console.log(shippingMessage(49));
console.log(shippingMessage(50));
console.log(shippingMessage(80));
```

**Line by line.**

1. `function shippingMessage(orderTotal) {` starts the practice template; `orderTotal` is the input box.
2. `if (orderTotal >= 50) {` asks "is the total at least 50?". The `>=` includes 50 itself.
3. `return 'Free shipping';` runs only on yes, and hands the text back.
4. `} else {` opens the "otherwise" block.
5. `return 'Shipping costs 5';` runs only on no.
6. The four calls test 30 and 80 (far from the boundary) and **49 and 50** (on each side of it).

**Verified output.**

```output
Shipping costs 5
Shipping costs 5
Free shipping
Free shipping
```

### Example 2: Letter grades

**Problem in words.** Turn a score from 0 to 100 into a letter using the table from C4.

**Plan.** Ask the strictest question first, so every later question can rely on the earlier "no" answers.

```js
function letterGrade(score) {
  if (score >= 90) {
    return 'A';
  } else if (score >= 80) {
    return 'B';
  } else if (score >= 70) {
    return 'C';
  } else if (score >= 60) {
    return 'D';
  } else {
    return 'F';
  }
}

console.log('95 ->', letterGrade(95));
console.log('90 ->', letterGrade(90));
console.log('89 ->', letterGrade(89));
console.log('60 ->', letterGrade(60));
console.log('59 ->', letterGrade(59));
```

**Line by line.**

1. `if (score >= 90)` is asked first. A yes ends the function with `'A'`.
2. Each `else if` is reached only when every question above said no, so `score >= 80` really means "80 to 89".
3. The final `else` needs no question: everything still unanswered is below 60.
4. The five calls cover the boundaries 89/90 and 59/60 plus one value inside a range.

**Verified output.**

```output
95 -> A
90 -> A
89 -> B
60 -> D
59 -> F
```

### Example 3: Leap year

**Problem in words.** A year is a leap year when it divides by 4, except that years dividing by 100 are not, unless they also divide by 400. So 2024 and 2000 are leap years; 1900 and 2023 are not.

**Plan.** Name each divisibility fact (`%` gives the remainder, so `year % 4 === 0` asks "divides by 4?"), then combine them: leap when (by 4 and not by 100) or by 400.

```text
year   by 4   by 100   by 400   (by 4 and not by 100) or by 400
2024   yes    no       no       leap
1900   yes    yes      no       not leap
2000   yes    yes      yes      leap
2023   no     no       no       not leap
```

```js
function leapYearMessage(year) {
  const dividesBy4 = year % 4 === 0;
  const dividesBy100 = year % 100 === 0;
  const dividesBy400 = year % 400 === 0;

  if ((dividesBy4 && !dividesBy100) || dividesBy400) {
    return `${year} is a leap year`;
  }
  return `${year} is not a leap year`;
}

console.log(leapYearMessage(2024));
console.log(leapYearMessage(1900));
console.log(leapYearMessage(2000));
console.log(leapYearMessage(2023));
```

**Line by line.**

1. The three `const` lines each store a boolean. Named facts read better than one long condition.
2. `(dividesBy4 && !dividesBy100)` is true for 2024 and false for 1900. The parentheses show that `&&` is worked out before `||`.
3. `|| dividesBy400` rescues 2000.
4. `return` inside the `if` ends the function, so the final `return` needs no `else`.
5. The template literal `${year}` puts the number into the text.

**Verified output.**

```output
2024 is a leap year
1900 is not a leap year
2000 is a leap year
2023 is not a leap year
```

### Example 4: Guard clauses

**Problem in words.** A cinema charges by age: invalid ages (below 0) are rejected, under 5 is free, under 18 pays 8, under 65 pays 15, and 65 or more pays 10. First the nested version:

```js
function ticketMessageNested(age) {
  if (age >= 0) {
    if (age < 5) {
      return 'Free ticket';
    } else if (age < 18) {
      return 'Child ticket: 8';
    } else if (age < 65) {
      return 'Adult ticket: 15';
    } else {
      return 'Senior ticket: 10';
    }
  } else {
    return 'Invalid age';
  }
}
```

It works, but the rejection of bad input sits at the very bottom, far from the question that decides it. **Plan:** turn the unwanted case away first, then ask the remaining questions in a flat list, each with its own `return`.

```js
function ticketMessage(age) {
  if (age < 0) {
    return 'Invalid age';
  }
  if (age < 5) {
    return 'Free ticket';
  }
  if (age < 18) {
    return 'Child ticket: 8';
  }
  if (age < 65) {
    return 'Adult ticket: 15';
  }
  return 'Senior ticket: 10';
}

console.log(ticketMessage(-1));
console.log(ticketMessage(0));
console.log(ticketMessage(4));
console.log(ticketMessage(5));
console.log(ticketMessage(17));
console.log(ticketMessage(18));
console.log(ticketMessage(64));
console.log(ticketMessage(65));
```

**Line by line.**

1. `if (age < 0) { return 'Invalid age'; }` is the **guard**: bad input leaves immediately.
2. After it, `age` is known to be 0 or more. After `age < 5` fails, it is known to be 5 or more, and so on. Every `return` ends the function, so no `else` is needed.
3. The last line is the "everything left" case: 65 and above.
4. The eight calls sit on both sides of every boundary: -1/0, 4/5, 17/18 and 64/65.

**Verified output.**

```output
Invalid age
Free ticket
Free ticket
Child ticket: 8
Child ticket: 8
Adult ticket: 15
Adult ticket: 15
Senior ticket: 10
```

### Example 5: `switch` with stacked cases, and a ternary

**Problem in words.** (a) Day numbers 1 to 5 are weekdays and 6 or 7 are the weekend; anything else is not a day. (b) Label a cart: `1 item`, `3 items`, `0 items`.

**Plan.** (a) is an exact-match decision with several values sharing an answer: a `switch` with stacked cases. (b) only chooses a word, so a ternary inside a template literal fits.

```js
function dayType(dayNumber) {
  switch (dayNumber) {
    case 6:
    case 7:
      return 'weekend';
    case 1:
    case 2:
    case 3:
    case 4:
    case 5:
      return 'weekday';
    default:
      return 'not a day number';
  }
}

function cartLabel(count) {
  return `${count} ${count === 1 ? 'item' : 'items'}`;
}

console.log(dayType(7));
console.log(dayType(3));
console.log(dayType(9));
console.log(cartLabel(1));
console.log(cartLabel(3));
console.log(cartLabel(0));
```

**Line by line.**

1. `switch (dayNumber) {` examines the input once.
2. `case 6:` and `case 7:` are stacked: 6 has no lines of its own, so it falls into 7's lines.
3. `return 'weekend';` ends the function, so no `break` is needed.
4. `default:` catches 9, 0, 3.5 and every other value.
5. In `cartLabel`, `${ ... }` holds a ternary: `count === 1 ? 'item' : 'items'` works out to one of two words. Only exactly 1 is singular, so 0 gets `items`.

**Verified output.**

```output
weekend
weekday
not a day number
1 item
3 items
0 items
```

## F. Manual dry runs

A dry run means running the code by hand and writing down what the computer does. With decisions, the useful record is **which question was asked and what the answer was**.

### Dry run 1: `letterGrade(90)`

| Step | Question asked | Answer | What happens |
|---|---|---|---|
| 1 | call `letterGrade(90)` | | `score` holds 90 |
| 2 | `score >= 90` | `true` (90 >= 90) | the first block runs: `return 'A';` |
| 3 | `score >= 80`, `score >= 70`, `score >= 60` | **never asked** | the function already ended at step 2 |

With `>` instead of `>=` in step 2 the answer would be `false`, and 90 would fall to a `'B'`. Now `letterGrade(89)`: `89 >= 90` is `false`, `89 >= 80` is `true`, so it returns `'B'` after two questions.

### Dry run 2: `leapYearMessage(1900)` and `leapYearMessage(2000)`

| Step | Expression | 1900 | 2000 |
|---|---|---|---|
| 1 | `dividesBy4` | `true` | `true` |
| 2 | `dividesBy100` | `true` | `true` |
| 3 | `dividesBy400` | `false` | `true` |
| 4 | `!dividesBy100` | `false` | `false` |
| 5 | `dividesBy4 && !dividesBy100` | `false` | `false` |
| 6 | `(step 5) \|\| dividesBy400` | `false` | `true` |
| 7 | result | not a leap year | leap year |

Both years fail the "by 4 and not by 100" part. Only the "by 400" rescue separates them.

### Dry run 3: `dayType(6)` sliding down the stacked cases

| Step | What the computer does |
|---|---|
| 1 | The `switch` examines `dayNumber`, which holds 6. |
| 2 | It compares with `case 6:` using `===`. They match, so it jumps to that label. |
| 3 | `case 6:` has no lines under it, so execution slides down to the next line, which is `case 7:` (labels do no work). |
| 4 | The first real line is `return 'weekend';`. It runs and the function ends. |
| 5 | The cases for 1 to 5 and the `default` were never looked at. |

## G. Common mistakes

### Mistake 1: `=` instead of `===` in a condition

**What you will see.** No error, only a wrong answer:

```js
function checkGuess(guess) {
  if (guess = 7) {
    return 'correct';
  }
  return 'wrong';
}

console.log(checkGuess(3));
console.log(checkGuess(7));
```

```output
correct
correct
```

**Why.** `guess = 7` *stores* 7 in `guess`, and the whole expression is worth the stored value, 7, which is truthy. The condition is always yes. **Fix:** `if (guess === 7)`.

### Mistake 2: Chaining comparisons

**What you will see.** Every input is valid:

```js
function checkPercent(percent) {
  if (0 <= percent <= 100) {
    return 'valid';
  }
  return 'invalid';
}

console.log(checkPercent(50));
console.log(checkPercent(250));
console.log(checkPercent(-5));
```

```output
valid
valid
valid
```

**Why.** JavaScript works the line out in two steps: `0 <= percent` becomes `true` or `false`, and then that boolean (which counts as 1 or 0) is compared with 100. 1 and 0 are both at most 100, so the answer is always yes. **Fix:** two questions joined by `&&`: `percent >= 0 && percent <= 100`.

### Mistake 3: Questions in the wrong order

**What you will see.** A branch that never runs:

```js
function badGrade(score) {
  if (score >= 60) {
    return 'D';
  } else if (score >= 90) {
    return 'A';
  } else {
    return 'F';
  }
}

console.log(badGrade(95));
```

```output
D
```

**Why.** 95 is at least 60, so the first question already says yes and the chain stops. The `A` branch is unreachable. **Fix:** put the strictest question first (`>= 90`), then `>= 60`.

### Mistake 4: The boundary is off by one value

**What you will see.** Everything works except exactly one value:

```js
function canJoin(age) {
  if (age > 18) {
    return 'welcome';
  }
  return 'too young';
}

console.log(canJoin(17));
console.log(canJoin(18));
console.log(canJoin(19));
```

```output
too young
too young
welcome
```

**Why.** The rule says "18 or older", but `age > 18` means "more than 18", so 18 itself is turned away. **Fix:** `age >= 18`. Translate each English phrase with the table in D3, and test the boundary value itself.

### Mistake 5: A `switch` case without `break`

**What you will see.** The answer of the last case, whatever the input:

```js
function buggyDayMood(day) {
  let mood = '';
  switch (day) {
    case 'Monday':
      mood = 'sleepy';
    case 'Friday':
      mood = 'excited';
    default:
      mood = 'calm';
  }
  return mood;
}

console.log(buggyDayMood('Monday'));
console.log(buggyDayMood('Friday'));
console.log(buggyDayMood('Sunday'));
```

```output
calm
calm
calm
```

**Why.** After a case matches, execution keeps going down until a `break` or `return`. For `'Monday'` all three assignments run, one after another, and the last one wins. **Fix:** end each case with `break;`.

### Mistake 6: A semicolon after the condition

**What you will see.** The block runs every time:

```js
function discountNote(total) {
  let note = 'no discount';
  if (total > 100);
  {
    note = 'discount applied';
  }
  return note;
}

console.log(discountNote(20));
```

```output
discount applied
```

**Why.** The `;` right after `)` is an empty statement, and it becomes the whole body of the `if`. The braces below it are then an ordinary block that always runs. JavaScript does not complain. **Fix:** delete the semicolon so the `{` follows the `)`.

### Mistake 7: A path that never returns

**What you will see.** `undefined` for some inputs:

```js
function sizeName(count) {
  if (count < 10) {
    return 'small';
  } else if (count < 100) {
    return 'medium';
  }
}

console.log(sizeName(5));
console.log(sizeName(500));
```

```output
small
undefined
```

**Why.** For 500 neither question says yes, no `return` runs, and a function that reaches its end hands back `undefined`. **Fix:** make sure every path ends in a `return`, usually with a final `else { return 'large'; }`. When a check reports `undefined !== 'large'`, look for a missing branch.

## H. Guided exercises

Try each on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does each of the four calls print? Write down which blocks run.

```js
function mystery(n) {
  let result = 'none';
  if (n > 10) {
    result = 'big';
  } else if (n > 5) {
    result = 'medium';
  }
  if (n % 2 === 0) {
    result = result + ' even';
  }
  return result;
}

console.log(mystery(12));
console.log(mystery(7));
console.log(mystery(4));
console.log(mystery(3));
```

<details>
<summary>Check your answer</summary>

```text
big even
medium
none even
none
```

The first `if / else if` is one chain: at most one of `'big'` and `'medium'` runs. The second `if` is a separate statement and is always asked, so it may add `' even'` to whatever the chain left behind. For 4, neither chain question says yes (`result` stays `'none'`), but 4 is even. For 3, nothing changes.

</details>

### Guided exercise 2: Find and fix two bugs

Entry costs: under 5 free; 65 or older pays 4; students pay 6; everyone else pays 10. A 65-year-old non-student should pay 4 and a 30-year-old non-student should pay 10, but this code gives 6 for both.

```js
function entryFee(age, isStudent) {
  if (age < 5) {
    return 0;
  } else if (age > 65) {
    return 4;
  } else if (isStudent = true) {
    return 6;
  } else {
    return 10;
  }
}
```

<details>
<summary>Check your answer</summary>

1. `age > 65` leaves out exactly 65. "65 or older" is `age >= 65`.
2. `isStudent = true` *stores* `true` and is always yes (Mistake 1). Since `isStudent` is already a boolean, the condition can be just `isStudent`.

```js
function entryFee(age, isStudent) {
  if (age < 5) {
    return 0;
  } else if (age >= 65) {
    return 4;
  } else if (isStudent) {
    return 6;
  } else {
    return 10;
  }
}

console.log(entryFee(65, false), entryFee(30, false), entryFee(30, true), entryFee(4, true));
```

```output
4 10 6 0
```

</details>

### Guided exercise 3: Table first, then code

A car park: up to and including 30 minutes is free; 31 to 120 minutes costs 3; more than 120 costs 10. Fill in the table's boundary tests, then complete the function.

```js
function parkingFee(minutes) {
  // TODO: return the fee for this many minutes
}
```

<details>
<summary>Check your answer</summary>

```text
minutes      fee    question
0 to 30       0     minutes <= 30
31 to 120     3     minutes <= 120   (reached only when the answer above was no)
121 or more  10     otherwise
```

The boundaries are 30/31 and 120/121, so the tests use 0, 30, 31, 120 and 121.

```js
const assert = require('node:assert/strict');

function parkingFee(minutes) {
  if (minutes <= 30) {
    return 0;
  } else if (minutes <= 120) {
    return 3;
  } else {
    return 10;
  }
}

assert.equal(parkingFee(0), 0);
assert.equal(parkingFee(30), 0);
assert.equal(parkingFee(31), 3);
assert.equal(parkingFee(120), 3);
assert.equal(parkingFee(121), 10);
console.log('parkingFee works');
```

```output
parkingFee works
```

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with a single `if` and grow into classification, validation and small algorithm-style decisions. Each has three hints, a starter template, and a solution with a trace table.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. For **21 to 30**, write a decision table on paper before typing, and test both sides of every boundary. Plan **31 to 50** on paper first, and try each without hints before opening Hint 1. Test every problem with `assert.equal`, using the examples plus at least one value on each side of every boundary.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can draw the flowchart of an if / else if / else chain and say which single block runs for a given input.
- [ ] I can turn "at least", "more than", "at most", "fewer than" and "between ... inclusive" into the right comparison.
- [ ] I can write a condition with `&&`, `||`, `!` and parentheses, and check it with a truth table.
- [ ] I can order an else-if chain so that earlier "no" answers carry forward, and explain why the order matters.
- [ ] I can replace nested `if` pyramids with guard clauses and early `return`.
- [ ] I can write a `switch` with stacked cases and explain `break`, fall-through and `default`.
- [ ] I can choose between `if / else`, the ternary operator and `switch`, and say why.
- [ ] I can say which values are truthy or falsy as a condition (`0`, `''`, `' '`, `'0'`, `NaN`) and when that is a trap.
- [ ] I can pick test values just below, on, and just above every boundary and write them as `assert.equal` lines.
- [ ] I can spot `=` for `===`, a chained comparison, a stray semicolon, a missing `break` and a missing `return`.

## K. Revision

### Recap

A **condition** is a yes-or-no question (a boolean expression). `if` runs a block only on yes; `else` supplies the other path; an **else-if chain** asks questions in order and runs only the first yes, so the order of questions carries meaning. `&&`, `||` and `!` combine conditions. **Guard clauses** turn bad cases away early with `return` and keep the main path flat. `switch` compares one value with exact options and needs `break` (or `return`) to stop falling through. The **ternary** operator chooses between two values. Any value can be a condition (truthy or falsy). Bugs live on boundaries, so test just below, on and just above each one.

### Rules to remember

- Ask with `===`, never `=`. Write a range as two comparisons: `x >= 1 && x <= 10`.
- In an else-if chain the first yes wins. Put the strictest or most specific question first.
- Separate `if` statements are all asked; an `else if` chain runs one block at most.
- "At least" is `>=`, "more than" is `>`. Test the boundary value itself.
- A `return` ends the function, so after a returning `if` no `else` is needed. Make sure every path returns.
- `switch` compares with `===`, falls through without `break`, and only tests equality.
- `0`, `''`, `NaN`, `null`, `undefined` and `false` are falsy. `' '` and `'0'` are truthy.
- Write the decision table first; turn its boundary values into tests.

### Self-test

**1.** For `score = 85`, which blocks run in `if (score >= 80) { ... } else if (score >= 70) { ... } else { ... }`?

<details>
<summary>Answer</summary>

Only the first block. 85 satisfies `>= 80`, the chain stops there, and the `>= 70` question is never asked even though 85 would also pass it.

</details>

**2.** Write a condition for "n is between 1 and 10, inclusive". Why is `1 <= n <= 10` wrong?

<details>
<summary>Answer</summary>

`n >= 1 && n <= 10`. The chained form first turns `1 <= n` into `true` or `false` (counted as 1 or 0), and then compares that with 10, which is always yes.

</details>

**3.** What does this print?

```js
switch (2) {
  case 1:
    console.log('one');
  case 2:
    console.log('two');
  case 3:
    console.log('three');
    break;
  default:
    console.log('other');
}
```

<details>
<summary>Answer</summary>

It prints `two` and then `three`, on separate lines. The switch jumps to `case 2:`, there is no `break` after `'two'`, so it falls through into `case 3:`, prints `'three'` and meets the `break`.

</details>

**4.** Are `0`, `'0'` and `' '` truthy or falsy as the condition of an `if`?

<details>
<summary>Answer</summary>

`0` is falsy. `'0'` (text) and `' '` (a single space) are truthy, because they are non-empty text. Only the empty text `''` is falsy among strings.

</details>

**5.** A function has `if (x < 0) { return 'negative'; } else if (x > 0) { return 'positive'; }` and nothing after it. What does it return for `0`?

<details>
<summary>Answer</summary>

`undefined`. Neither question says yes, no `return` runs, and a function that reaches its end hands back `undefined`. Add a final `else { return 'zero'; }`.

</details>

**Previous:** [Strings and Template Literals](../05-strings-and-template-literals/lesson.md) · **Next:** [Loops: for, while, do...while, break and continue](../07-loops/lesson.md)
