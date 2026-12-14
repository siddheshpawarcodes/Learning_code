# Operators

> **Phase 1 · Topic 4 of 14 · Level 0 · Estimated time: 8 hours**
> **Prerequisites:** [Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

An **operator** is a small symbol that takes values and produces a new value: `+` adds, `>=` asks "is this at least that?", `&&` asks "are both true?". Programs are built from thousands of these tiny steps, so knowing exactly what each one does, and in what order they run, separates code that works from code that merely looks right.

You will meet operators everywhere:

- **In real programs.** An online shop multiplies a price by a quantity and adds tax. A login screen checks `passwordLength >= 8 && hasDigit`. A game wraps a player from the right edge of the screen back to the left using `%`.
- **In data structures and algorithms (DSA).** Index arithmetic is operator arithmetic: the middle of a search range is `low + Math.floor((high - low) / 2)`; the slot after the last one in a circular buffer is `(index + 1) % capacity`; the children of position `i` in a heap are `2 * i + 1` and `2 * i + 2`; row and column in a flattened grid come from `Math.floor` and `%`. Guards such as `count !== 0 && total / count > 2` rely on short-circuit evaluation.
- **In dry runs.** Interviewers ask "what does this expression evaluate to?" You will answer step by step, as section F does.
- **In bug hunting.** `1 < x < 10`, `n % 2 === 1` and `a || b && c` are famous sources of wrong answers that raise no error at all.

## B. Prerequisites

- You know that an **expression** evaluates to a value, and you can store values in `let` and `const` boxes ([Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md)). That lesson also explains the practice template (a function with a `TODO` body); this lesson uses it without re-teaching it.
- You can tell numbers, strings, booleans, `undefined`, `null` and `NaN` apart ([Primitive Data Types](../02-primitive-data-types/lesson.md)).
- You know which values are **truthy** and **falsy**, and that `===` compares without converting ([Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md)).

## C. Explanation from zero

### C1. What an operator is

Picture a kitchen. The ingredients are **values** and the tools (whisk, oven, scale) are **operators**: you put values in, a new value comes out. In `7 + 2` the tool is `+` and the two things it works on, `7` and `2`, are its **operands**. An operator that needs two operands is **binary**; one that needs a single operand, like the `-` in `-5` or the `!` in `!isOpen`, is **unary**.

Every operator **produces a value**, so `7 + 2` is an expression that evaluates to `9`, and you can feed that value into the next operator. This lesson covers five families:

| Family | Operators | They answer |
|---|---|---|
| Arithmetic | `+  -  *  /  %  **` | "what number do I get?" |
| Assignment | `=  +=  -=  *=  /=  %=  **=  ++  --` | "store or update a box" |
| Comparison | `<  >  <=  >=  ===  !==` | "is this true or false?" |
| Logical | `!  &&  \|\|` | "combine true/false answers" |
| Nullish | `??  ??=` | "use a backup if nothing is there" |

### C2. Arithmetic, and the leftover operator

`+ - * /` you have used already. Two more matter a great deal:

- `**` is **power**: `7 ** 2` means 7 times itself, 49.
- `%` is **remainder**: the amount left over after taking away as many whole copies of the right number as fit.

Share 17 cookies among 5 children. Each child gets 3 whole cookies, and 2 cookies remain. The 3 is the **quotient** (how many times 5 fits into 17) and the 2 is the **remainder**. They fit together as `5 * 3 + 2 = 17`.

```js
console.log(7 + 2, 7 - 2, 7 * 2, 7 / 2, 7 % 2, 7 ** 2);
console.log(17 / 5);
console.log(Math.floor(17 / 5));
console.log(17 % 5);
```

```output
9 5 14 3.5 1 49
3.4
3
2
```

Notice that `17 / 5` printed `3.4`, not `3`. JavaScript has no operator for whole-number division: `/` always gives the exact answer, decimals included. To get "how many times does it fit", divide and then round **down** with `Math.floor`. `Math` is a toolbox that JavaScript supplies, and `Math.floor(...)` is a **call**, like the calls to your practice functions: put a value inside the parentheses and the call evaluates to a result. The toolbox has four rounding tools, and they differ only for numbers with decimals:

| Tool | What it does | `3.7` | `-3.7` | `2.5` | `-2.5` |
|---|---|---|---|---|---|
| `Math.floor(x)` | round **down** (toward negative infinity) | 3 | -4 | 2 | -3 |
| `Math.trunc(x)` | **chop off** the decimals (toward zero) | 3 | -3 | 2 | -2 |
| `Math.ceil(x)` | round **up** | 4 | -3 | 3 | -2 |
| `Math.round(x)` | nearest whole number; a tie rounds **up** | 4 | -4 | 3 | -2 |

For positive numbers, `floor` and `trunc` agree. For negative numbers they disagree, so choose on purpose: `trunc` when you want "drop the decimals", `floor` when you want "the whole number at or below". Three more tools appear in the problems: `Math.abs(x)` (the number without its minus sign), and `Math.min(a, b)` and `Math.max(a, b)` (the smaller and the larger of two numbers).

### C3. Remainder tricks

`%` is much more useful than it first looks. Each trick below follows from the cookie picture:

| Question | Expression | Why it works |
|---|---|---|
| Is `n` even? | `n % 2 === 0` | sharing between 2 leaves nothing over |
| Is `n` a multiple of `d`? | `n % d === 0` | `d` fits a whole number of times |
| What is the last digit of `n`? | `n % 10` | the leftover after whole tens is the units |
| What is `n` without its last digit? | `Math.floor(n / 10)` | dividing by 10 shifts a digit off the end |
| Which slot comes next on a clock of `size` slots? | `(slot + 1) % size` | after the last slot the count restarts at 0 |

The last row is **wrap-around**: `%` turns an ever-growing count into a position that cycles. On a 24-hour clock, 5 hours after hour 22 is `(22 + 5) % 24`, which is 3.

One trap: **in JavaScript the remainder takes the sign of the left operand**. So `-7 % 2` is `-1`, not `1`. Going backwards past zero therefore breaks the simple wrap-around trick. The fix adds the size back before the final `%`, using the formula `((value % size) + size) % size`. A trace of "3 hours minus 5 on a 24-hour clock" is in section F.

```js
console.log((22 + 5) % 24);
console.log((3 - 5) % 24);
console.log(((3 - 5) % 24 + 24) % 24);
console.log(-7 % 2, 7 % -2);
```

```output
3
-2
22
-1 1
```

### C4. Updating a box: assignment operators

You know `score = score + 10;`. Programmers write that so often that every arithmetic operator has a shorthand: `score += 10;`. It means exactly "work out `score + 10`, then store the answer back in `score`". The pattern is `+=  -=  *=  /=  %=  **=`.

```js
let points = 10;
points += 5;
points *= 2;
points -= 4;
points /= 2;
points %= 4;
console.log(points);
```

```output
1
```

(10, then 15, 30, 26, 13, and finally `13 % 4` is 1.)

Adding or subtracting exactly 1 has its own shorthand: `count++` means `count += 1` and `count--` means `count -= 1`. These come in two flavours when used **inside a bigger expression**, because the expression itself needs a value:

- **postfix** `ticket++`: the expression evaluates to the **old** value, and then the box grows. Think of a deli ticket machine: it hands you the number on display and then advances the counter.
- **prefix** `++ticket`: the box grows first, and the expression evaluates to the **new** value.

```js
let ticket = 7;
const mine = ticket++;
console.log(mine, ticket);
const yours = ++ticket;
console.log(yours, ticket);
```

```output
7 8
9 9
```

Written alone on a line (`ticket++;`) the two flavours do the same thing, and this course writes them that way. Using the value of `x++` inside another expression is legal, and you must be able to read it, but it hides a change inside a calculation, so avoid writing it.

### C5. Comparison: asking questions

A **comparison** operator takes two values and evaluates to a boolean: `true` or `false`. You know `===` and `!==`. The others are `<` (less than), `>` (greater than), `<=` (at most) and `>=` (at least). The one choice to make carefully is **strict or inclusive**: "adult means 18 or older" is `age >= 18`, and with `age > 18` an 18-year-old is wrongly refused. Always test the boundary value itself.

Three things to know:

1. **Compare numbers with numbers.** Two pieces of *text* are compared character by character (the [strings lesson](../05-strings-and-template-literals/lesson.md) covers that), so the text `'10'` is "less than" the text `'9'` because `1` comes before `9`. Convert first with `Number(...)`.
2. **Decimals have tiny errors** ([Primitive Data Types](../02-primitive-data-types/lesson.md)), so asking whether two computed decimals are `===` can fail. Ask instead whether they are *close*: `Math.abs(a - b) < 0.000001`.
3. **A comparison cannot be chained.** `1 < x < 10` looks like maths, but JavaScript works out `1 < x` first (a boolean) and then compares that boolean with 10. Section G shows the result. Write two comparisons and join them with `&&`.

```js
console.log(18 >= 18, 18 > 18, 5 !== 5);
console.log('10' < '9', Number('10') < Number('9'));
console.log(0.1 + 0.2 === 0.3, Math.abs(0.1 + 0.2 - 0.3) < 0.000001);
```

```output
true false false
true false
false true
```

### C6. Logical operators: combining answers

Three operators combine true/false answers. Picture a building:

- `&&` ("and") is a door with **two locks**: it opens only if **both** keys turn.
- `||` ("or") is **two doors**: either one gets you inside.
- `!` ("not") flips: `!true` is `false`.

| `a` | `b` | `a && b` | `a \|\| b` | `!a` |
|---|---|---|---|---|
| true | true | true | true | false |
| true | false | false | true | false |
| false | true | false | true | true |
| false | false | false | false | true |

Now two surprises that make these operators far more useful than a simple yes/no.

**Short-circuit.** JavaScript reads left to right and **stops as soon as the answer is known**. If the left side of `&&` is false, the result cannot be true, so the right side is never looked at. If the left side of `||` is true, the right side is skipped. This is how a guard works: `count !== 0 && total / count > 2` never divides when `count` is 0.

**They hand back a real operand, not always `true`/`false`.** The rule uses the truthy/falsy idea from the previous lesson (falsy values: `false`, `0`, `''`, `null`, `undefined`, `NaN`):

- `a || b` evaluates to `a` if `a` is truthy; otherwise to `b`.
- `a && b` evaluates to `a` if `a` is falsy; otherwise to `b`.

So `name || 'guest'` means "use `name`, or `'guest'` if `name` is empty".

```js
console.log(true && false, true || false, !true);
console.log('' || 'guest', 'Maya' || 'guest', 0 && 'x', 5 && 'x');

let checksRun = 0;
const skipped = false && ++checksRun > 0;
console.log(skipped, checksRun);
const performed = true && ++checksRun > 0;
console.log(performed, checksRun);
```

```output
false true false
guest Maya 0 x
false 0
true 1
```

In the second half of that example, the right side `++checksRun > 0` adds 1 to `checksRun` whenever it runs. The first time it never ran (`checksRun` stayed 0). The second time it did.

### C7. The nullish operator: backup only when empty

`||` has a flaw as a "use a default" tool: it replaces **every falsy** value, including `0` and `''`, which are often real answers. A saved volume of `0` means "muted", and `0 || 50` would replace it with 50. The **nullish coalescing** operator `??` replaces only the two "nothing here" values, `null` and `undefined`:

| `x` | `x \|\| 'backup'` | `x ?? 'backup'` |
|---|---|---|
| `undefined` | `'backup'` | `'backup'` |
| `null` | `'backup'` | `'backup'` |
| `0` | `'backup'` | `0` |
| `''` | `'backup'` | `''` |
| `false` | `'backup'` | `false` |
| `'Maya'` | `'Maya'` | `'Maya'` |

Use `||` when "empty" should count as missing, and `??` when only "never set" should. There are also **logical assignment** shorthands: `x ??= 50;` means "if `x` is `null` or `undefined`, store 50, otherwise leave it alone". `||=` and `&&=` work the same way for `||` and `&&`.

```js
const savedVolume = 0;
console.log(savedVolume || 50);
console.log(savedVolume ?? 50);
```

```output
50
0
```

### C8. Precedence and associativity: who goes first

`2 + 3 * 4` is 14 and not 20 because operators have a **precedence** (a rank): higher-ranked ones are worked out first. It is the school rule you know ("multiplication before addition"), extended to every operator. Section D has the full ranking. When two operators have the **same** rank, **associativity** decides: most go **left to right**, so `10 - 4 - 3` is `(10 - 4) - 3`, which is 3. A few go **right to left**: `**` and the assignments, so `2 ** 3 ** 2` is `2 ** (3 ** 2)`, which is 512.

Four layers cover nearly everything you write. From first to last: arithmetic, then comparison, then `&&`, then `||` and `??`. Assignment comes after all of them. So `age >= 18 && hasTicket || isStaff` is worked out as `((age >= 18) && hasTicket) || isStaff`.

You do not need to memorise the table. Instead, evaluate by hand with a **trace table** (one operator per row, highest rank first, as in section F), and **add parentheses** whenever you mix `&&` with `||` or a reader might hesitate. Parentheses cost nothing and remove doubt. Remember too that `!` grabs only the thing right after it.

```js
console.log(2 + 3 * 4 ** 2 % 5 - 1);
console.log(10 - 4 - 3, 2 ** 3 ** 2, (2 ** 3) ** 2);
```

```output
4
3 512 64
```

## D. Syntax and rules

### D1. Compound assignment, character by character

```js
let total = 50;
total += 8;
```

1. **`total`** is an existing box (declared earlier with `let`; a `const` cannot be updated).
2. **`+=`** is one operator made of two characters that must touch. `+ =` is a syntax error.
3. **`8`** is any expression, and it is worked out **first**: `total += 2 * 3` means `total = total + (2 * 3)`.

### D2. The full precedence table (highest first)

| Rank | Operators | Order | Example |
|---|---|---|---|
| 1 | `( )` grouping | n/a | `(2 + 3) * 4` |
| 2 | `x++  x--` (postfix) | n/a | `n++` |
| 3 | `!  -x  +x  ++x  --x` (unary) | right to left | `!isOpen`, `-5` |
| 4 | `**` | right to left | `2 ** 3 ** 2` is `2 ** (3 ** 2)` |
| 5 | `*  /  %` | left to right | `8 / 2 * 3` is `(8 / 2) * 3` |
| 6 | `+  -` | left to right | `10 - 4 - 3` is `(10 - 4) - 3` |
| 7 | `<  <=  >  >=` | left to right | `a + 1 > b` compares after adding |
| 8 | `===  !==` | left to right | `a > b === c < d` |
| 9 | `&&` | left to right | `a \|\| b && c` is `a \|\| (b && c)` |
| 10 | `\|\|  ??` | left to right | `a ?? b` |
| 11 | `=  +=  -=  *=  /=  %=  **=  \|\|=  &&=  ??=` | right to left | `a = b = 0` |

(Real JavaScript has more operators; the next lessons add some. This table is complete for the ones above.)

### D3. Rules and the reasons behind them

1. **`+` has two jobs.** With two numbers it adds. If either operand is a string, it joins text, and because `+` goes left to right, `'Total: ' + 2 + 3` is `('Total: ' + 2) + 3`, giving `'Total: 23'`. Parenthesise the arithmetic: `'Total: ' + (2 + 3)`. `-`, `*`, `/`, `%` and `**` always turn their operands into numbers, so they never join text. (The conversions are the ones from the [previous lesson](../03-type-conversion-and-coercion/lesson.md).)
2. **Division by zero does not crash.** `1 / 0` is `Infinity`, and `0 / 0` and `5 % 0` are `NaN`: a wrong answer that quietly spreads, which is why guards exist.
3. **`??` cannot be mixed with `&&` or `||` without parentheses**, and **`-2 ** 2` is not allowed**: in both cases the language refuses to guess what you meant, so you must choose with parentheses (section G, mistakes 5 and 6). `2 ** -2` (0.25) is fine.
4. **`x++` and `++x` need a box.** `5++` is a syntax error because there is nothing to update.

## E. Code examples

Each example gives the problem, the plan, the code, a line-by-line explanation and the verified output. [examples.js](./examples.js) collects the same ideas with checks.

### Example 1: Packing eggs

**Problem in words.** A farm has 47 eggs. Cartons hold 12. How many full cartons can be made, how many eggs are left over, and does the arithmetic check out?

**Plan.** Divide and round down for full cartons; use `%` for the leftover; check with `cartons * size + leftover`.

```js
const eggs = 47;
const cartonSize = 12;

const fullCartons = Math.floor(eggs / cartonSize);
const leftoverEggs = eggs % cartonSize;

console.log('Full cartons:', fullCartons);
console.log('Leftover eggs:', leftoverEggs);
console.log('Check:', fullCartons * cartonSize + leftoverEggs);
```

**Line by line.**

1. `const eggs = 47;` and `const cartonSize = 12;` store the two facts in sealed boxes.
2. `Math.floor(eggs / cartonSize)` works out `47 / 12` (about 3.92) and rounds down to 3.
3. `eggs % cartonSize` is what remains after three cartons of 12: `47 - 36 = 11`.
4. The first two `console.log` calls show those values.
5. The check works out `3 * 12 + 11` (multiplication first), which is 47, the eggs we started with.

**Verified output.**

```output
Full cartons: 3
Leftover eggs: 11
Check: 47
```

### Example 2: A carousel that wraps around

**Problem in words.** A carousel has `slotCount` slots numbered from 0. Starting at `startSlot`, it moves `moves` places (negative means backwards). Which slot does it stop at?

**Plan.** Add the moves, then wrap with `%`. Because the remainder can be negative, add `slotCount` and apply `%` again.

```js
function slotAfterMoves(startSlot, moves, slotCount) {
  const rawSlot = startSlot + moves;
  const wrappedSlot = ((rawSlot % slotCount) + slotCount) % slotCount;
  return wrappedSlot;
}

console.log('slot 3, forward 4:', slotAfterMoves(3, 4, 5));
console.log('slot 4, forward 1:', slotAfterMoves(4, 1, 5));
console.log('slot 0, back 1:', slotAfterMoves(0, -1, 5));
console.log('slot 2, forward 10:', slotAfterMoves(2, 10, 5));
```

**Line by line.**

1. `function slotAfterMoves(startSlot, moves, slotCount) {` opens the recipe with three input boxes.
2. `const rawSlot = startSlot + moves;` is the position if the carousel never wrapped (it may be negative or too big).
3. `rawSlot % slotCount` brings it into range `-(slotCount - 1)` to `slotCount - 1`.
4. `+ slotCount` makes any negative result positive; the final `% slotCount` brings values that became too big back into range.
5. `return wrappedSlot;` hands the answer back.
6. The four calls cover a normal move (7 % 5 is 2), exactly one lap boundary (5 % 5 is 0), a backwards move (-1 becomes 4) and two whole laps plus 2.

**Verified output.**

```output
slot 3, forward 4: 2
slot 4, forward 1: 0
slot 0, back 1: 4
slot 2, forward 10: 2
```

### Example 3: Who may enter the concert?

**Problem in words.** Staff may always enter. Everyone else needs a ticket and must be 16 or older.

**Plan.** Name each condition, then combine: `(hasTicket && isOldEnough) || isStaff`.

```js
function canEnter(age, hasTicket, isStaff) {
  const isOldEnough = age >= 16;
  const holdsValidTicket = hasTicket && isOldEnough;
  return holdsValidTicket || isStaff;
}

console.log(canEnter(20, true, false));
console.log(canEnter(15, true, false));
console.log(canEnter(15, false, true));
console.log(canEnter(30, false, false));
```

**Line by line.**

1. `const isOldEnough = age >= 16;` stores a boolean. `>=` is inclusive, so exactly 16 passes.
2. `const holdsValidTicket = hasTicket && isOldEnough;` is `true` only when both are `true`.
3. `return holdsValidTicket || isStaff;` lets staff in even without a ticket. Naming the middle step documents the rule.
4. Visitor one (20, ticket): old enough, ticket, `true || false`: yes. Visitor two (15, ticket): too young, so `false || false`: no. Visitor three is staff: `false || true`: yes. Visitor four has no ticket and no badge: no.

**Verified output.**

```output
true
false
true
false
```

### Example 4: Defaults and guards

**Problem in words.** Show a saved volume, but use 50 if none was ever saved (0 means muted and must be kept). Also compute an average that is 0 instead of `NaN` when there are no items.

**Plan.** Use `??` for the volume. For the average use a guard: only divide if the count is not zero.

```js
function shownVolume(savedVolume) {
  return savedVolume ?? 50;
}

function averageOrZero(total, count) {
  return (count !== 0 && total / count) || 0;
}

console.log(shownVolume(undefined), shownVolume(0), shownVolume(30));
console.log(averageOrZero(10, 4), averageOrZero(10, 0), averageOrZero(0, 5));
```

**Line by line.**

1. `savedVolume ?? 50` keeps `0` and `30`, and replaces `undefined` with 50.
2. In `averageOrZero`, `count !== 0` is worked out first. If `count` is 0 the result is `false`, `&&` short-circuits and the division never runs.
3. Then `false || 0` hands back the backup `0`.
4. If `count` is 4, the left side is `true`, so `&&` hands back its right side, `10 / 4`, which is 2.5. That is truthy, so `|| 0` is skipped. (A real average of 0 gives `0 || 0`, which is still 0.)

**Verified output.**

```output
50 0 30
2.5 0 0
```

## F. Manual dry runs

### Dry run 1: Evaluating `2 + 3 * 4 ** 2 % 5 - 1`

Rewrite the expression one operator at a time. At each step, circle the operator with the **highest rank** (section D2); among equals, take the **leftmost**.

| Step | Expression now | Next operator and why | Result of that step |
|---|---|---|---|
| 0 | `2 + 3 * 4 ** 2 % 5 - 1` | `**` ranks highest | `4 ** 2` is 16 |
| 1 | `2 + 3 * 16 % 5 - 1` | `*` and `%` tie; leftmost first | `3 * 16` is 48 |
| 2 | `2 + 48 % 5 - 1` | `%` | `48 % 5` is 3 |
| 3 | `2 + 3 - 1` | `+` and `-` tie; leftmost first | `2 + 3` is 5 |
| 4 | `5 - 1` | `-` | 4 |

JavaScript prints `4`, as in section C8.

### Dry run 2: `x++` versus `++x`

```js
let n = 5;
const a = n++;
const b = ++n;
console.log(n, a, b);
```

```output
7 5 7
```

| Step | Line | What the operator does | `n` | `a` | `b` |
|---|---|---|---|---|---|
| 1 | `let n = 5;` | stores 5 | 5 | (none) | (none) |
| 2 | `const a = n++;` | postfix: the expression is the **old** 5, then `n` becomes 6 | 6 | 5 | (none) |
| 3 | `const b = ++n;` | prefix: `n` becomes 7, the expression is the **new** 7 | 7 | 5 | 7 |

### Dry run 3: Short-circuit with `||` and `&&`

Take `isMember || hasTicket && age >= 18`. Because `&&` outranks `||`, it means `isMember || (hasTicket && (age >= 18))`. JavaScript reads left to right and stops when the answer is known.

| Case | `isMember` | `hasTicket` | `age` | What is worked out, in order | Result |
|---|---|---|---|---|---|
| A | `true` | `false` | 17 | `isMember` is `true`, so `\|\|` stops. The `&&` group is **never examined**. | `true` |
| B | `false` | `true` | 17 | `isMember` is `false`, so go on. `hasTicket` is `true`, so go on. `17 >= 18` is `false`. | `false` |
| C | `false` | `false` | 30 | `isMember` is `false`, so go on. `hasTicket` is `false`, so `&&` stops. `age >= 18` **never runs**. | `false` |

Case B shows the nesting: a visitor who is not a member needs a ticket **and** an adult age.

### Dry run 4: Going backwards on a 24-hour clock

Compute "3 o'clock minus 5 hours" with `((rawHour % 24) + 24) % 24`.

| Step | Calculation | Value |
|---|---|---|
| 1 | `rawHour = 3 - 5` | -2 |
| 2 | `rawHour % 24` (remainder keeps the left sign) | -2 |
| 3 | `-2 + 24` | 22 |
| 4 | `22 % 24` (already in range, so unchanged) | 22 |

A forward move (`rawHour = 27`) goes `3`, then `27`, then `3`: the extra `+ 24` and `% 24` do no harm.

## G. Common mistakes

### Mistake 1: Expecting `/` to give a whole number

**What you will see.** A decimal where you wanted a count:

```js
const pencils = 25;
const boxSize = 10;
console.log(pencils / boxSize);
console.log(Math.floor(pencils / boxSize));
```

```output
2.5
2
```

**Why.** `/` is exact division. Nothing rounds for you.

**Fix.** For "how many whole ones fit", wrap the division in `Math.floor`.

### Mistake 2: Testing oddness with `% 2 === 1`

**What you will see.** The check passes for `7` and silently fails for `-7`:

```js
console.log(7 % 2 === 1, -7 % 2 === 1);
console.log(7 % 2 !== 0, -7 % 2 !== 0);
```

```output
true false
true true
```

**Why.** `-7 % 2` is `-1` (the sign follows the left operand), so it is not equal to 1.

**Fix.** Compare with zero, which works for every integer: odd means `n % 2 !== 0`.

### Mistake 3: Chaining comparisons

**What you will see.** A range check that accepts everything:

```js
const score = 50;
console.log(1 <= score <= 10);
console.log(1 <= score && score <= 10);
```

```output
true
false
```

**Why.** `1 <= score` is worked out first and gives `true`. Then `true <= 10` compares a boolean with a number: `true` becomes 1, and `1 <= 10` is `true`.

**Fix.** Two comparisons joined by `&&`: `1 <= score && score <= 10`.

### Mistake 4: Using `||` for a default when `0` is valid

**What you will see.** A real `0` replaced by the backup:

```js
const itemsInBasket = 0;
console.log(itemsInBasket || 10);
console.log(itemsInBasket ?? 10);
```

```output
10
0
```

**Why.** `0` is falsy, and `||` replaces every falsy value. The same happens for `''` and `false`.

**Fix.** Use `??` when the backup is only for `null` and `undefined`.

### Mistake 5: Mixing `??` with `||` or `&&` without parentheses

**What you will see.** The file does not run at all:

```text
const label = nickname ?? name || 'anonymous';
                               ^^

SyntaxError: Unexpected token '||'
```

**Why.** JavaScript refuses to guess whether `??` or `||` goes first. (The exact wording can differ between Node versions.)

**Fix.** State your meaning: `(nickname ?? name) || 'anonymous'`.

### Mistake 6: `-2 ** 2`

**What you will see.**

```text
console.log(-2 ** 2);
            ^^^^^

SyntaxError: Unary operator used immediately before exponentiation expression. Parenthesis must be used to disambiguate operator precedence
```

**Why.** The text could mean 4 or -4, so the language demands parentheses.

**Fix.** Write `(-2) ** 2` for 4, or `-(2 ** 2)` for -4.

### Mistake 7: `+` with text in the middle

**What you will see.** Digits glued together instead of added:

```js
console.log('Total: ' + 2 + 3);
console.log('Total: ' + (2 + 3));
```

```output
Total: 23
Total: 5
```

**Why.** `+` goes left to right: `'Total: ' + 2` already makes the text `'Total: 2'`, and then `+ 3` joins another character.

**Fix.** Put the arithmetic in parentheses so it is worked out first.

### Mistake 8: Assigning the result of a postfix increment back

**What you will see.** A counter that refuses to move:

```js
let count = 5;
count = count++;
console.log(count);
```

```output
5
```

**Why.** `count++` evaluates to the **old** value 5 (the box becomes 6 for a moment). Then `count = ...` stores that old 5 over the top.

**Fix.** Write `count++;` alone, or `count += 1;`, and do not assign the result.

## H. Guided exercises

Work each one on paper first, then open the answer.

### Guided exercise 1: Evaluate by hand

What is `4 + 6 % 4 * 3 ** 2 - 1`? Write one row per operator, highest rank first.

<details>
<summary>Check your answer</summary>

It is `21`.

| Step | Expression now | Operator worked out | Result |
|---|---|---|---|
| 0 | `4 + 6 % 4 * 3 ** 2 - 1` | `3 ** 2` | 9 |
| 1 | `4 + 6 % 4 * 9 - 1` | `6 % 4` (leftmost of `%` and `*`) | 2 |
| 2 | `4 + 2 * 9 - 1` | `2 * 9` | 18 |
| 3 | `4 + 18 - 1` | `4 + 18` | 22 |
| 4 | `22 - 1` | `22 - 1` | 21 |

</details>

### Guided exercise 2: Fix three functions

Each function has a bug that raises no error. Find it and write the fix.

```js
// true for hours from 9 up to but not including 17
function isOpenHour(hour) {
  return 9 <= hour < 17;
}

// how many whole weeks are in a number of days
function wholeWeeks(days) {
  return days / 7;
}

// true when the whole number is odd (it may be negative)
function hasOddValue(number) {
  return number % 2 === 1;
}
```

<details>
<summary>Check your answer</summary>

1. `9 <= hour < 17` is a chained comparison: it is always `true`. Use `9 <= hour && hour < 17`.
2. `days / 7` gives decimals (`10 / 7` is about 1.43). Use `Math.floor(days / 7)`.
3. `-3 % 2` is `-1`, so negative odd numbers fail. Use `number % 2 !== 0`.

```js
const assert = require('node:assert/strict');

function isOpenHour(hour) {
  return 9 <= hour && hour < 17;
}

function wholeWeeks(days) {
  return Math.floor(days / 7);
}

function hasOddValue(number) {
  return number % 2 !== 0;
}

assert.equal(isOpenHour(17), false);
assert.equal(isOpenHour(9), true);
assert.equal(isOpenHour(20), false);
assert.equal(wholeWeeks(10), 1);
assert.equal(hasOddValue(-3), true);
assert.equal(hasOddValue(-4), false);
console.log('all three fixed');
```

```output
all three fixed
```

</details>

### Guided exercise 3: Fill in the template

Complete `minutesToClockText` so that it returns the text `'2 h 5 min'` for `125` minutes, and `'0 h 59 min'` for `59`. Use `Math.floor` and `%`, and build the text with `+`.

```js
function minutesToClockText(totalMinutes) {
  // TODO: return the whole hours, then the leftover minutes, as text
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function minutesToClockText(totalMinutes) {
  const hours = Math.floor(totalMinutes / 60);
  const minutes = totalMinutes % 60;
  return hours + ' h ' + minutes + ' min';
}

assert.equal(minutesToClockText(125), '2 h 5 min');
assert.equal(minutesToClockText(59), '0 h 59 min');
assert.equal(minutesToClockText(60), '1 h 0 min');
console.log('minutesToClockText works');
```

```output
minutesToClockText works
```

Hours come from the quotient and minutes from the remainder: `125 = 60 * 2 + 5`. The `+` joins a number to text, and since every `+` here has text on one side, nothing is added numerically.

</details>

## I. Practice problems

[Open the 50 practice problems](./problems.md). They begin with one operator at a time, move on to fixing bugs that raise no error, and finish with small DSA-style applications: wrap-around positions, grid and heap indices, counting without loops, and clock arithmetic. None needs `if` or loops, which come in the next lessons.

Suggested pacing: do **Problems 01 to 10** in one sitting, re-read section G, then do **11 to 20**. Keep the precedence table (D2) beside you for **21 to 30**. For **31 to 50**, work by hand with a trace table before typing, and test every boundary value. Write one `assert.equal` line per example, and open a solution only after a passing version or an honest attempt.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can use `%` and `Math.floor` to split a number into "how many whole groups" and "how many are left", and check that `groups * size + left` rebuilds the original.
- [ ] I can say how `Math.floor`, `Math.trunc`, `Math.ceil` and `Math.round` differ for `-3.7`.
- [ ] I can write wrap-around code that also works when the count goes below zero.
- [ ] I can rewrite `x += 3`, `x *= 2` and `x++` as plain assignments, and say what `n++` and `++n` evaluate to.
- [ ] I can write a range check with two comparisons and `&&`, and explain why `1 < x < 10` is wrong.
- [ ] I can fill in a truth table for `&&`, `||` and `!`, and explain short-circuit evaluation with an example.
- [ ] I can say when `||` and `??` give different answers, and why `??` is the right default for `0`.
- [ ] I can evaluate a mixed expression by hand with a trace table, using the precedence table.
- [ ] I can spot and fix: a missing `Math.floor`, `% 2 === 1` on negatives, `-2 ** 2`, and `??` mixed with `||`.

## K. Revision

### Recap

An **operator** takes operands and produces a value. Arithmetic gives numbers (`/` is exact division, so use `Math.floor` for "how many whole ones" and `%` for what is left). Assignment operators (`+=`, `++`) update a box. Comparisons give booleans, and `&&`, `||`, `!` combine them; `&&` and `||` stop early and hand back one of their operands. `??` supplies a backup only for `null` and `undefined`. **Precedence** decides what runs first (arithmetic, then comparison, then `&&`, then `||` and `??`, then assignment), associativity breaks ties, and parentheses override everything.

### Rules to remember

- `/` never rounds. `Math.floor(a / b)` is "how many whole times"; `a % b` is "what is left"; they rebuild `a` as `b * quotient + remainder`.
- The remainder takes the sign of the left operand. Test oddness with `n % 2 !== 0`, and wrap backwards with `((x % size) + size) % size`.
- Compare with two comparisons and `&&`: never `1 < x < 10`.
- `&&` outranks `||`. Add parentheses whenever you mix them.
- `||` replaces every falsy value; `??` replaces only `null` and `undefined`.
- `x++` evaluates to the old value, `++x` to the new one. Write them alone on a line.
- `'Total: ' + 2 + 3` joins text. Parenthesise the arithmetic.
- `-2 ** 2` and `a ?? b || c` are syntax errors; add parentheses.

### Self-test

**1.** What do `17 % 5` and `Math.floor(17 / 5)` evaluate to, and how do they rebuild 17?

<details>
<summary>Answer</summary>

`17 % 5` is `2` and `Math.floor(17 / 5)` is `3`. Together: `5 * 3 + 2 = 17`.

</details>

**2.** What is `-7 % 2`, and what does it do to the check `n % 2 === 1`?

<details>
<summary>Answer</summary>

It is `-1`, because the remainder takes the sign of the left operand. So `-7 % 2 === 1` is `false` even though -7 is odd. Use `n % 2 !== 0`.

</details>

**3.** Evaluate `0 ?? 'x'`, `null ?? 'x'` and `0 || 'x'`.

<details>
<summary>Answer</summary>

`0`, `'x'` and `'x'`. `??` replaces only `null` and `undefined`, so it keeps the `0`; `||` replaces every falsy value, so it discards the `0`.

</details>

**4.** What is `1 + 2 * 3 ** 2`, and what would put the addition first?

<details>
<summary>Answer</summary>

`3 ** 2` is 9, `2 * 9` is 18, and `1 + 18` is `19`. Parentheses, `(1 + 2) * 3 ** 2`, would make it 27.

</details>

**5.** After `let hits = 0; const answer = true || ++hits;`, what are `answer` and `hits`?

<details>
<summary>Answer</summary>

`answer` is `true` and `hits` is still `0`. The left side of `||` was already `true`, so JavaScript short-circuited and never worked out `++hits`.

</details>

**Previous:** [Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md) · **Next:** [Strings and Template Literals](../05-strings-and-template-literals/lesson.md)
