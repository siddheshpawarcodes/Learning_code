# Basic Recursion Intuition

> **Phase 2 · Topic 8 of 9 · Level 2 · Estimated time: 10 hours**
> **Prerequisites:** [Divisibility, Factors, Primes, GCD and LCM](../07-primes-factors-gcd-lcm/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine you are standing in a long queue and cannot see the front. A stranger asks, "How many people are in this queue?" You could walk to the front and count, person by person. That is a **loop**.

There is a second way. You tap the person in front of you and ask, "How many people are ahead of you?" That person cannot see the front either, so they tap the person in front of them and ask **the same question**. The question travels forward until it reaches the first person, who answers at once: "Nobody. Zero." Now the answers travel back. The second person says "one", because their neighbour said zero and they add one. The third says "two". When the answer reaches you, you add one for yourself, and you know the size of the queue.

Nobody counted the whole queue. Each person solved a **slightly smaller version of the same problem** and added one step. This is **recursion**. In code, a recursive function is a function that **calls itself**.

Where this shows up:

- **Real programs.** The size of a folder is the size of its files plus the sizes of the folders inside it, and each inner folder is the same question again. Menus inside menus, comments with replies and nested JSON data have the same "shape inside itself" form.
- **Mathematics.** "n factorial is n times (n - 1) factorial" and Euclid's rule for the greatest common divisor, which you wrote as a loop in the previous topic, are already recursive definitions.
- **In DSA.** Merge sort, quicksort, binary search, trees, graph search, backtracking and dynamic programming are all built on recursion. The topics on the call stack and on backtracking come later and rely on the habits you build here.
- **In interviews and complexity.** "Write it recursively" and "what is the base case?" are standard questions, and every waiting call uses a little memory, which we count honestly.

A fair warning: for the problems in this topic a plain loop is just as good, and often uses less memory. The problems are small on purpose: you are training a way of thinking for data shaped like folders inside folders.

Here every function makes **at most one** recursive call each time it runs (**linear recursion**). Functions that call themselves twice or more, the call stack in detail, caching and backtracking come in later topics.

## B. Prerequisites

- Functions with parameters and `return`, and calling one function from another ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)); each call has its own private variables ([Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md)).
- `if`, `===` and `%` ([Conditional Statements](../../01-javascript-fundamentals/06-conditionals/lesson.md), [Operators](../../01-javascript-fundamentals/04-operators/lesson.md)).
- `for` and `while` loops and trace tables ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md), [Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md)). We compare every recursive function with its loop.
- Peeling digits with `% 10` and `Math.floor(n / 10)` ([Number and Digit Manipulation](../03-digit-manipulation/lesson.md)).
- `slice`, indexing and `length` on text ([Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md)); `slice` and `concat` on arrays ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)).
- Euclid's GCD loop ([Divisibility, Factors, Primes, GCD and LCM](../07-primes-factors-gcd-lcm/lesson.md)).

## C. Explanation from zero

### C1. The queue, translated into code words

| In the queue | In a recursive function |
|---|---|
| "How many people are ahead of you?" | calling the function |
| the answer a person gives back | the **return value** |
| passing the same question to the person in front | the **recursive call** |
| the first person, who answers "zero" without asking anyone | the **base case** |
| "my answer is my neighbour's answer plus one" | the **combine step** |

A **recursive call** is a call a function makes to itself, with a smaller or closer problem. The **base case** is the smallest version of the problem, small enough to answer directly without calling the function again. The **recursive case** is everything else: the situation where the function must ask its own smaller copy.

### C2. Three questions that write the function for you

Every recursive function answers three questions:

1. **Base case.** What is the smallest version of this problem, and what is its answer?
2. **Smaller problem.** How do I turn my problem into a slightly smaller one of the same kind?
3. **Combine.** If someone hands me the correct answer to the smaller problem, what do I do to turn it into my answer?

The key habit is a **leap of faith**: when you write question 3, *assume that the recursive call already works*. In the queue, the third person does not need to know how the second person found their number. They trust it and add one. Your job is only the single step between two neighbouring sizes.

### C3. The first function, in words and then in code

Let `sumTo(n)` be the sum of the whole numbers from 1 to `n`. Take `n = 4`.

- Smaller problem: `1 + 2 + 3 + 4` is `4` plus `1 + 2 + 3`, and `1 + 2 + 3` is the same question with `n = 3`.
- Combine: add `n` to the smaller answer.
- Base case: when `n` is `0` there is nothing to add, so the sum is `0`.

Written as a chain, each line leans on the next one:

```text
sumTo(4) = 4 + sumTo(3)
sumTo(3) = 3 + sumTo(2)
sumTo(2) = 2 + sumTo(1)
sumTo(1) = 1 + sumTo(0)
sumTo(0) = 0                  (answered directly)
```

As JavaScript, followed by the loop you already know:

```js
function sumTo(n) {
  if (n === 0) {
    return 0;
  }
  return n + sumTo(n - 1);
}
```

```js
function sumToLoop(n) {
  let total = 0;
  for (let number = 1; number <= n; number++) {
    total = total + number;
  }
  return total;
}
```

The loop keeps a running total in one box. The recursive version keeps no box: the total is built by the chain of answers coming back.

### C4. Tracing: what happens when the function runs

Run `sumTo(3)`. The call reaches `return n + sumTo(n - 1)` and must work out `sumTo(2)` before it can add, so `sumTo(3)` **waits**. `sumTo(2)` waits for `sumTo(1)`, which waits for `sumTo(0)`. Only `sumTo(0)` can finish at once, because it hits the base case. When it returns `0`, the call waiting for it can finish, and so on back up the chain.

Every call has its **own** `n`: four different variables named `n` (3, 2, 1 and 0) are alive at the same time, and changing one does not touch the others. (How the computer remembers the waiting calls is the **call stack**, which a later topic studies properly. The paper trace below is all you need for now.)

We record a run on paper like this:

- Write each call on its own line when it starts, for example `sumTo(3)`.
- Indent a call **two spaces deeper** than the call that made it.
- When a call finishes, write a line starting with `returns`, lined up with that call, **after** all the calls it made.

```text
sumTo(3)
  sumTo(2)
    sumTo(1)
      sumTo(0)
      returns 0
    returns 1 + 0 = 1
  returns 2 + 1 = 3
returns 3 + 3 = 6
```

Read it in two phases. **Going down**: the calls are made, each deeper than the last, and nothing has been added yet. **Coming back up**: from the base case outwards, each call receives the answer from the call below it, does its own small step, and returns. All the arithmetic happens on the way back. Example 1 prints exactly this trace from real code.

### C5. Why the base case is not optional

A recursive function without a base case is a queue that never ends. JavaScript stops it after roughly ten thousand waiting calls (the limit varies) with a **`RangeError`**: `Maximum call stack size exceeded`. Mistake 1 shows it.

Two things must be true for the function to finish:

1. **A base case exists** and returns without calling the function again.
2. **Every recursive call moves closer to the base case.** Write the sequence of arguments: for `sumTo(3)` it is 3, 2, 1, 0, and the last one is the base case. If the sequence can skip over the base case (an odd number stepping down by 2 never lands on 0) or never changes (passing `n` instead of `n - 1`), the function runs for ever.

"Closer" does not always mean "smaller number". A function that doubles an amount until it reaches a target gets closer to the target while its argument grows.

### C6. Work before the call, or after the call

Lines **before** the recursive call run on the way **down**. Lines **after** it run on the way **back up**. That is why `sumTo` adds only after the call returns: the answer it needs does not exist earlier.

Printing shows the difference. A function that prints `n` and then calls itself with `n - 1` prints 3, 2, 1. A function that calls itself first and prints afterwards prints 1, 2, 3, because the print for `3` has to wait until the calls below it are finished (Example 3).

### C7. Recursion next to a loop

| Loop version | Recursive version |
|---|---|
| the starting value, `total = 0` | the answer in the **base case**, `return 0` |
| the loop condition, `number <= n` | the **base case test**, `n === 0`, which says when to stop |
| the update, `number++` | **shrinking** the argument, `n - 1` |
| the accumulator, `total = total + number` | the **combine step**, `n + (answer for n - 1)` |

Both do the same work, so recursion is **not faster**, and it usually costs more memory. The reason to learn it is that some problems (folders in folders, trees, mazes) have no natural loop but a very natural recursive description.

### C8. Many ways to make a problem smaller

| The problem is about | A smaller version | Example |
|---|---|---|
| a count `n` | `n - 1` | `sumTo`, factorial |
| the digits of a number | drop the last digit: `Math.floor(n / 10)` | digit sum |
| a size that can be halved | `Math.floor(n / 2)` | binary text, fast power |
| a text | everything after the first letter: `text.slice(1)` | reverse a text |
| a text with two ends | the middle: `text.slice(1, -1)` | palindrome check |
| a list | everything after the first item: `list.slice(1)` | sum of a list |
| two numbers | the pair `(b, a % b)` | GCD |

For a new problem: say what the function promises, answer the three questions of C2, check that the arguments reach the base case, and test the base case first, then the next size up.

## D. Syntax and rules

### D1. The shape, piece by piece

```text
function solve(problem):
    if the problem is the smallest case:        1. base case
        return its answer directly
    smaller = solve(a smaller version)          2. the recursive call
    return combine(problem, smaller)            3. the combine step
```

In JavaScript, with `sumTo`:

```js
function sumTo(n) {
  if (n === 0) {
    return 0;
  }
  const smaller = sumTo(n - 1);
  return n + smaller;
}
```

1. `function sumTo(n) {` is a normal function. Its name is available inside its own body, which is what lets `sumTo` call `sumTo`.
2. `if (n === 0) {` is the base case test. It comes **first**, so the function stops before it can call itself again.
3. `return 0;` is the base case answer. `return` leaves the function at once.
4. `const smaller = sumTo(n - 1);` is the recursive call. The argument `n - 1` is the smaller problem. This call pauses until the inner call returns, and `smaller` receives its answer.
5. `return n + smaller;` is the combine step. It **returns** the result to whoever called this call.

### D2. Rules, with reasons

1. **Test the base case first.** Otherwise the function calls itself before it ever checks whether to stop.
2. **Every recursive call must move the input towards the base case** (Mistake 2).
3. **Return the result of the recursive part.** Without `return`, the function gives back `undefined` (Mistake 3).
4. **The base case answer must fit the combine step.** It is the value that leaves the combine step unchanged: `0` for adding, `1` for multiplying, `''` for joining text (Mistake 4).
5. **Each call has its own parameters.** Changing `n` in one call does not change the `n` of its caller (Mistake 6).
6. **State the valid inputs.** `sumTo(-1)` would never reach `0`. Say in a comment "n is a whole number, at least 0", or reject bad input with a clear error ([Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md)).
7. **Cost.** If the input shrinks by one each time, a call for `n` makes `n + 1` calls in total: time O(n), where `n` is the argument. Up to `n + 1` calls wait at once, so the auxiliary space is O(n). The loop needs O(1). Recursion on text or lists with `slice` also copies data in every call, so counting copied characters the work is larger than the number of calls. A later topic shows how to avoid that.

## E. Code examples

### Example 1: Watch `sumTo` run

**Problem in words.** Show every call of `sumTo(3)` and every answer it returns, in the indented format from C4.

**Plan.** Keep the three parts of `sumTo`, and add a print line when a call starts and one when it returns. An extra parameter `depth` only controls the indentation. It is not part of the idea.

```js
function sumTo(n, depth = 0) {
  const indent = '  '.repeat(depth);
  console.log(indent + 'sumTo(' + n + ')');
  if (n === 0) {
    console.log(indent + 'returns 0');
    return 0;
  }
  const smallerSum = sumTo(n - 1, depth + 1);
  const answer = n + smallerSum;
  console.log(indent + 'returns ' + n + ' + ' + smallerSum + ' = ' + answer);
  return answer;
}

console.log('result:', sumTo(3));
```

```output
sumTo(3)
  sumTo(2)
    sumTo(1)
      sumTo(0)
      returns 0
    returns 1 + 0 = 1
  returns 2 + 1 = 3
returns 3 + 3 = 6
result: 6
```

**Line by line.**

1. `function sumTo(n, depth = 0) {` adds a second parameter with default `0`, so `sumTo(3)` starts at depth 0.
2. `const indent = '  '.repeat(depth);` makes two spaces per level of depth.
3. The first `console.log` runs when a call **starts**: the "going down" line.
4. `if (n === 0) {` is the base case. It prints its `returns 0` line and returns `0`.
5. `const smallerSum = sumTo(n - 1, depth + 1);` is the recursive call. The depth grows by 1, so inner calls are indented more. Nothing below this line runs until the inner call returns.
6. `const answer = n + smallerSum;` is the combine step, on the way **back up**.
7. The last `console.log` prints the `returns` line, and `return answer;` hands the result to the caller.
8. The output matches the paper trace in C4 line for line.

### Example 2: Factorial, with its loop version beside it

**Problem in words.** The factorial of `n`, written `n!`, is `1 * 2 * 3 * ... * n`. So `5!` is `120`. By definition `0!` is `1`. Write it recursively and check it against a loop for `n` from 0 to 5.

**Plan.** `n! = n * (n - 1)!`, so the smaller problem is `n - 1` and the combine step is a multiplication. The base case is `0! = 1`: the answer for "nothing to multiply", and multiplying by `1` changes nothing, just as `0` changes nothing in a sum.

```js
function factorialLoop(n) {
  let result = 1;
  for (let factor = 2; factor <= n; factor++) {
    result = result * factor;
  }
  return result;
}

function factorialRecursive(n) {
  if (n === 0) {
    return 1;
  }
  return n * factorialRecursive(n - 1);
}

for (let n = 0; n <= 5; n++) {
  console.log(n + '! = ' + factorialRecursive(n) + ' (loop: ' + factorialLoop(n) + ')');
}
```

```output
0! = 1 (loop: 1)
1! = 1 (loop: 1)
2! = 2 (loop: 2)
3! = 6 (loop: 6)
4! = 24 (loop: 24)
5! = 120 (loop: 120)
```

**Line by line.**

1. `factorialLoop` starts `result` at `1` (a product must not start at 0) and multiplies in the factors 2, 3, ... up to `n`. For `n` of 0 or 1 the body never runs and the answer is `1`.
2. `if (n === 0) { return 1; }` is the base case: the loop's starting value, moved into the function's first line.
3. `return n * factorialRecursive(n - 1);` is the recursive case, the same three parts as `sumTo` with `*` instead of `+`.
4. The `for` loop at the bottom only drives the test: it prints both versions for each `n`, and every pair matches.

### Example 3: Before the call or after the call

**Problem in words.** Print the numbers 3, 2, 1 in that order, and then print 1, 2, 3, using recursion and no loop.

**Plan.** Only the position of the `console.log` line changes. Before the recursive call, it runs on the way down. After the recursive call, it runs on the way up.

```js
function printDown(n) {
  if (n === 0) {
    return;
  }
  console.log(n);
  printDown(n - 1);
}

function printUp(n) {
  if (n === 0) {
    return;
  }
  printUp(n - 1);
  console.log(n);
}

console.log('printDown(3):');
printDown(3);
console.log('printUp(3):');
printUp(3);
```

```output
printDown(3):
3
2
1
printUp(3):
1
2
3
```

**Line by line.**

1. `return;` with no value ends the function immediately. A function that only prints has no answer to give back, so the base case simply stops.
2. In `printDown`, `console.log(n);` comes first, so the call for `3` prints `3` and only then asks for the rest: 3, 2, 1.
3. In `printUp`, the recursive call comes first. The call for `3` goes straight down to `0` without printing. The first print happens in the call for `1`, then the prints continue on the way up: 1, 2, 3.
4. One line moved, and the order flipped. In the queue story: each person announces their number as the question reaches them, or as the answer comes back.

### Example 4: Reversing a text

**Problem in words.** Return a text with its letters in the opposite order: `'stressed'` becomes `'desserts'`.

**Plan.** Smaller problem: the text without its first letter. If that smaller text is already reversed, the first letter belongs at the very **end**. Base case: the empty text `''` is its own reverse.

```js
function reverseText(text) {
  if (text === '') {
    return '';
  }
  const firstLetter = text[0];
  const rest = text.slice(1);
  return reverseText(rest) + firstLetter;
}

console.log(reverseText('stressed'));
console.log(reverseText('abc'));
console.log(reverseText('') === '');
```

```output
desserts
cba
true
```

**Line by line.**

1. `if (text === '') { return ''; }` is the base case: nothing is left to reverse.
2. `const firstLetter = text[0];` saves the first letter in this call's own variable, because it is needed after the recursive call returns.
3. `const rest = text.slice(1);` is the smaller problem: from index 1 to the end, one letter shorter.
4. `return reverseText(rest) + firstLetter;` is the combine step: the reversed rest first, then the first letter at the back. Dry run 2 traces it.

### Example 5: Euclid's GCD, recursively

**Problem in words.** Find the greatest common divisor of two whole numbers, as you did with a loop in the previous topic, but recursively.

**Plan.** Euclid's rule says that the GCD of `a` and `b` equals the GCD of `b` and `a % b`, and it stops when `b` is `0`, with the answer `a`. The loop moves to the next pair by assigning. The recursive function moves by **calling itself with the next pair**.

```js
function gcdLoop(a, b) {
  while (b !== 0) {
    const remainder = a % b;
    a = b;
    b = remainder;
  }
  return a;
}

function gcdRecursive(a, b) {
  if (b === 0) {
    return a;
  }
  return gcdRecursive(b, a % b);
}

console.log('gcd(48, 18):', gcdRecursive(48, 18), '(loop:', gcdLoop(48, 18) + ')');
console.log('gcd(7, 0):', gcdRecursive(7, 0));
```

```output
gcd(48, 18): 6 (loop: 6)
gcd(7, 0): 7
```

**Line by line.**

1. `while (b !== 0)` keeps going while `b` is not zero. The recursive version turns it around: `if (b === 0)` is the **stopping** test, so it becomes the base case, and `return a;` is the loop's final `return a`.
2. `return gcdRecursive(b, a % b);` is the loop body in one line. The loop sets `a = b` and `b = remainder`. The call passes `b` and `a % b` as the next `a` and `b`.
3. There is **no combine step**: the smaller call's answer is already the answer, so it is returned unchanged. Dry run 3 shows it.
4. `gcdRecursive(7, 0)` stops at once with `7`, without any recursive call.

## F. Manual dry runs

### Dry run 1: `factorialRecursive(4)`

The paper trace first (indent two spaces per level, a `returns` line after the calls it needs):

```text
factorialRecursive(4)
  factorialRecursive(3)
    factorialRecursive(2)
      factorialRecursive(1)
        factorialRecursive(0)
        returns 1
      returns 1 * 1 = 1
    returns 2 * 1 = 2
  returns 3 * 2 = 6
returns 4 * 6 = 24
```

The same run as a table, one row per event:

| Step | Phase | Call | What happens | Result |
|---|---|---|---|---|
| 1 | down | `factorialRecursive(4)` | 4 is not 0, so ask for `(3)` | waits |
| 2 | down | `factorialRecursive(3)` | ask for `(2)` | waits |
| 3 | down | `factorialRecursive(2)` | ask for `(1)` | waits |
| 4 | down | `factorialRecursive(1)` | ask for `(0)` | waits |
| 5 | base | `factorialRecursive(0)` | `n === 0`, answer directly | returns 1 |
| 6 | up | `factorialRecursive(1)` | `1 * 1` | returns 1 |
| 7 | up | `factorialRecursive(2)` | `2 * 1` | returns 2 |
| 8 | up | `factorialRecursive(3)` | `3 * 2` | returns 6 |
| 9 | up | `factorialRecursive(4)` | `4 * 6` | returns 24 |

Five calls were made (for 4, 3, 2, 1 and 0). No multiplication happened until step 6.

### Dry run 2: `reverseText('car')`

| Step | Call | `firstLetter` | `rest` | Is the text empty? | What the call does |
|---|---|---|---|---|---|
| 1 | `reverseText('car')` | `'c'` | `'ar'` | no | asks for `reverseText('ar')`, keeps `'c'` |
| 2 | `reverseText('ar')` | `'a'` | `'r'` | no | asks for `reverseText('r')`, keeps `'a'` |
| 3 | `reverseText('r')` | `'r'` | `''` | no | asks for `reverseText('')`, keeps `'r'` |
| 4 | `reverseText('')` | (not set) | (not set) | yes | returns `''` |
| 5 | back in `reverseText('r')` | `'r'` | `''` | | returns `'' + 'r'` = `'r'` |
| 6 | back in `reverseText('ar')` | `'a'` | `'r'` | | returns `'r' + 'a'` = `'ra'` |
| 7 | back in `reverseText('car')` | `'c'` | `'ar'` | | returns `'ra' + 'c'` = `'rac'` |

The final answer is `'rac'`, which is `'car'` read backwards (c-a-r becomes r-a-c). Each call kept its own `firstLetter`, so the `'c'` was still available when the call for `'car'` got its answer back in step 7.

### Dry run 3: `gcdRecursive(48, 18)`

| Step | Call | `a` | `b` | `b === 0`? | What the call does |
|---|---|---|---|---|---|
| 1 | `gcdRecursive(48, 18)` | 48 | 18 | no | `48 % 18` is 12, so it calls `gcdRecursive(18, 12)` |
| 2 | `gcdRecursive(18, 12)` | 18 | 12 | no | `18 % 12` is 6, so it calls `gcdRecursive(12, 6)` |
| 3 | `gcdRecursive(12, 6)` | 12 | 6 | no | `12 % 6` is 0, so it calls `gcdRecursive(6, 0)` |
| 4 | `gcdRecursive(6, 0)` | 6 | 0 | yes | returns `6` |

Steps 3, 2 and 1 each return the number they received, so `gcdRecursive(48, 18)` returns `6`. Nothing happens on the way back up.

## G. Common mistakes

### Mistake 1: No base case

**What you will see.** The program stops with an error after a short pause:

```js
function countForever(n) {
  return 1 + countForever(n + 1);
}

try {
  countForever(1);
} catch (error) {
  console.log(error.name + ': ' + error.message);
}
```

```output
RangeError: Maximum call stack size exceeded
```

**Why.** `countForever` never returns without calling itself, so the calls pile up until JavaScript gives up. (`try` and `catch` only print the error instead of stopping the program.)

**Fix.** Ask "what is the smallest input, and what is its answer?" and write that as the first lines of the function.

### Mistake 2: A step that skips over the base case

**What you will see.** The same `RangeError`, even though a base case exists.

```js
function sumDownByTwo(n) {
  if (n === 0) {
    return 0;
  }
  return n + sumDownByTwo(n - 2);
}

console.log(sumDownByTwo(6));
try {
  sumDownByTwo(5);
} catch (error) {
  console.log(error.name);
}
```

```output
12
RangeError
```

**Why.** For 6 the arguments are 6, 4, 2, 0, and the base case is reached. For 5 they are 5, 3, 1, -1, -3, ...: the sequence jumps **over** 0. The same happens for `factorialRecursive(2.5)`: 2.5, 1.5, 0.5, -0.5, ...

**Fix.** Write out the arguments for a few inputs. Use `n <= 0` when the step can skip the exact value, or reject bad input at the start with a clear error.

### Mistake 3: Forgetting `return`

**What you will see.** `undefined` instead of a number:

```js
function sumToNoReturn(n) {
  if (n === 0) {
    return 0;
  }
  n + sumToNoReturn(n - 1);
}

console.log(sumToNoReturn(3));
```

```output
undefined
```

**Why.** The last line works out `n + ...` and throws the result away. A function that reaches its closing brace without a `return` gives back `undefined`.

**Fix.** Write `return n + sumToNoReturn(n - 1);`. Every path through a recursive function should end in a `return`.

### Mistake 4: A base case answer that does not fit

**What you will see.** An answer that is off by a fixed amount:

```js
function sumToWrongBase(n) {
  if (n === 0) {
    return 1;
  }
  return n + sumToWrongBase(n - 1);
}

console.log(sumToWrongBase(3));
```

```output
7
```

**Why.** The base answer is added once, so every result is off by that amount: `3 + 2 + 1 + 1` is 7. A product whose base case returned `0` would always give `0`.

**Fix.** Use the "empty" answer of the combine step: `0` for `+`, `1` for `*`, `''` for joining text.

### Mistake 5: Combining in the wrong order

**What you will see.** A function that runs without errors but gives back the text unchanged.

```js
function reverseWrongOrder(text) {
  if (text === '') {
    return '';
  }
  return text[0] + reverseWrongOrder(text.slice(1));
}

console.log(reverseWrongOrder('abc'));
```

```output
abc
```

**Why.** The first letter goes at the **front** of the reversed rest, which rebuilds the original order.

**Fix.** Trace a two-letter input: `'ab'` must become `'ba'`, so the first letter goes **after** the recursive result.

### Mistake 6: Changing the parameter before you use it

**What you will see.** A total that is too small, with no error:

```js
function sumToChanged(n) {
  if (n === 0) {
    return 0;
  }
  n = n - 1;
  return n + sumToChanged(n);
}

console.log(sumToChanged(3));
```

```output
3
```

**Why.** `n = n - 1;` changes this call's own `n` before the combine step, so `return n + ...` adds the **smaller** number. The calls add 2, 1 and 0 and the 3 is lost.

**Fix.** Leave the parameter alone and pass the smaller value directly: `sumToChanged(n - 1)`.

### Mistake 7: Trying to follow every call in your head

**What you will see.** Confusion on any input larger than 3.

**Why.** A recursive function is not meant to be read as a long chain of calls. That is why C2 asks for a leap of faith.

**Fix.** Check three things separately: the base case is right, the smaller problem is really smaller, and the combine step is right **if** the recursive call is right. Then trace one tiny input.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Draw the indented trace first.

```js
function sandwich(n) {
  if (n === 0) {
    console.log('bottom');
    return;
  }
  console.log('before ' + n);
  sandwich(n - 1);
  console.log('after ' + n);
}

sandwich(2);
```

<details>
<summary>Check your answer</summary>

```output
before 2
before 1
bottom
after 1
after 2
```

The line before the recursive call runs on the way down (`before 2`, `before 1`). The call for `0` prints `bottom` and returns. The line after the recursive call runs on the way up, in the opposite order: `after 1`, then `after 2`.

```text
sandwich(2)           prints "before 2"
  sandwich(1)         prints "before 1"
    sandwich(0)       prints "bottom"
  back in sandwich(1) prints "after 1"
back in sandwich(2)   prints "after 2"
```

</details>

### Guided exercise 2: Find and fix the bug

`powerOf(2, 3)` should return `8`, but the program stops with a `RangeError`. Why, and what is the fix?

```text
function powerOf(base, exponent) {
  if (exponent === 0) {
    return 1;
  }
  return base * powerOf(base, exponent);
}
```

<details>
<summary>Check your answer</summary>

The recursive call passes `exponent` unchanged, so it never gets closer to the base case `exponent === 0` (Mistake 2). The smaller problem must have a smaller exponent:

```js
const assert = require('node:assert/strict');

function powerOf(base, exponent) {
  if (exponent === 0) {
    return 1;
  }
  return base * powerOf(base, exponent - 1);
}

assert.equal(powerOf(2, 3), 8);
assert.equal(powerOf(5, 0), 1);
assert.equal(powerOf(3, 4), 81);
console.log('powerOf works');
```

```output
powerOf works
```

The base answer `1` is right because multiplying by `1` changes nothing.

</details>

### Guided exercise 3: Fill in the template

Complete the function so that `timesHalvable(8)` returns `3`: the number of times a whole number can be halved (rounding down) before it reaches `1`. For `8` the path is 8, 4, 2, 1.

```js
function timesHalvable(n) {
  // TODO: n is a whole number, at least 1
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function timesHalvable(n) {
  if (n === 1) {
    return 0;
  }
  return 1 + timesHalvable(Math.floor(n / 2));
}

assert.equal(timesHalvable(8), 3);
assert.equal(timesHalvable(1), 0);
assert.equal(timesHalvable(20), 4);
console.log('timesHalvable works');
```

```output
timesHalvable works
```

The base case `n === 1` needs zero halvings. Otherwise one halving is done by this call (`1 +`), and the rest is the answer for the halved number. For 20 the path is 20, 10, 5, 2, 1: four halvings. The input shrinks much faster than by 1, which is why so few calls are needed.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with the first recursive functions on numbers and text, then trace and fix recursive code, move on to Euclid's GCD, binary text, lists, text and chains of objects, and finish with fast power, merging sorted lists, the Josephus puzzle and a function that writes its own trace. Every solution is recursive. A loop version is shown only where it helps comparison.

Suggested pacing: do **Problems 01 to 10** in one sitting and draw the indented trace for three of them. Re-read section G, then do **11 to 20**. For **21 to 30**, write the three answers of C2 in plain words before you code. For **31 to 50**, write out the sequence of arguments before you run the function.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can explain in plain words what a base case and a recursive case are.
- [ ] I can answer the three questions (base case, smaller problem, combine) for a new problem before I write code.
- [ ] I can draw an indented call trace with `returns` lines for a small input.
- [ ] I can say which lines of a recursive function run on the way down and which on the way up.
- [ ] I can check that a recursive call moves towards the base case, and spot a step that skips over it.
- [ ] I can write the loop version and the recursive version of the same task and say how the parts match.
- [ ] I can choose a base case answer that fits the combine step (`0` for adding, `1` for multiplying, `''` for joining text).
- [ ] I can fix a missing `return`, a missing base case and a call that does not shrink.
- [ ] I can state the time and the auxiliary space of a linear recursion, and say what `n` means.

## K. Revision

### Recap

Recursion solves a problem by solving a smaller copy of the same problem and then taking one more step. A recursive function has a **base case**, which answers the smallest input directly, and a **recursive case**, which calls the function on a smaller input and **combines** the result. Calls go down to the base case, then the answers come back up, and every call keeps its own parameters. Code before the recursive call runs on the way down, code after it on the way up. A loop and a recursion can do the same work, but recursion keeps one waiting call per level, so it costs O(n) extra space for n levels.

### Rules to remember

- Write the base case first, with the answer that fits the combine step.
- Every recursive call must move the input closer to the base case.
- Always `return` the result of the recursive part.
- Trust the smaller call (the leap of faith) and check one step at a time.
- Lines before the recursive call run on the way down, lines after it on the way up.
- Each call has its own parameters. Do not change them before you use them.
- Linear recursion with `n` levels makes `n + 1` calls: O(n) time and O(n) auxiliary space.
- Too many waiting calls end in a `RangeError`.

### Self-test

**1.** What are the two parts every recursive function needs, and what happens if one is missing?

<details>
<summary>Answer</summary>

A **base case** that answers the smallest input without calling the function again, and a **recursive case** that calls it on a smaller input. Without the base case the calls never stop and JavaScript throws a `RangeError`. Without the recursive case the function only works for the smallest input.

</details>

**2.** For `sumTo(4)`, how many calls are made in total, and what is the answer?

<details>
<summary>Answer</summary>

Five calls, for the arguments 4, 3, 2, 1 and 0. The answer is `10`: the call for 0 returns 0, then the answers coming back are 1, 3, 6 and 10.

</details>

**3.** In what order does `printUp(3)` print, and why does that differ from `printDown(3)`?

<details>
<summary>Answer</summary>

`printUp(3)` prints 1, 2, 3. Its `console.log` is **after** the recursive call, so it runs on the way back up and the deepest call finishes first. `printDown(3)` prints before the call, on the way down: 3, 2, 1.

</details>

**4.** In `reverseText`, why is `firstLetter` added **after** the recursive call?

<details>
<summary>Answer</summary>

The first letter of the original text must end up at the very back of the reversed text. Adding it before the recursive result puts it at the front again, and the function returns the original text unchanged (Mistake 5).

</details>

**5.** What is the main extra cost of a recursive function compared with its loop, and how big is it for `sumTo(n)`?

<details>
<summary>Answer</summary>

Memory for the waiting calls. Up to `n + 1` calls wait at once, so the auxiliary space is O(n), while the loop needs O(1). The time is O(n) for both.

</details>

**Previous:** [Divisibility, Factors, Primes, GCD and LCM](../07-primes-factors-gcd-lcm/lesson.md) · **Next:** [Test Cases, Edge Cases and Boundary Conditions](../09-test-cases-and-edge-cases/lesson.md)
