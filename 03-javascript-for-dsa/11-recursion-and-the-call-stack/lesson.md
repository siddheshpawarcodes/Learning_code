# Recursion, the Call Stack and Base Cases

> **Phase 3 · Topic 11 of 12 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Reusable Helpers and Function Composition](../10-helpers-and-function-composition/lesson.md), which builds on [Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine you are writing a report when the phone rings. You write "stopped at paragraph 3" on a sticky note, stick it on the report, and put both on a pile. The caller needs a figure from a colleague, so you make a second call, and its notes go on the pile too. When the colleague answers, you take the **top** note, finish that job, take the next note, and carry on until the report is on top again.

The computer does exactly this each time a function calls another function. The pile is called the **call stack**.

In [Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md) you wrote functions that call themselves once per run and traced them on paper. This topic opens the hood:

- **What the computer keeps for every waiting call, and why there is a limit.** A pile that gets too tall ends in `RangeError: Maximum call stack size exceeded`.
- **Functions that call themselves twice or more.** Their calls form a **tree**, and the number of calls can explode. Merge sort, backtracking and dynamic programming all have this shape.
- **Passing information along:** an **index** (so data is not copied in every call) and an **accumulator** (so the answer is built on the way down).
- **Turning recursion into a loop, and a loop into recursion**, and choosing between them.

Caching answers, backtracking and recursion on trees come in later phases. Here we learn the machinery and count calls.

## B. Prerequisites

- Base case, recursive case and the indented call trace ([Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md)).
- Each call has its own variables ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md), [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md)).
- Arrays with `length`, indexing, `push` and `pop` ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)); objects ([Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- `try`/`catch`, `RangeError` and stack traces ([Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md)).
- Default parameters and spread ([Reusable Helpers and Function Composition](../10-helpers-and-function-composition/lesson.md)).
- Counters and accumulators ([Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md)).

## C. Explanation from zero

### C1. The pile of notes: what a call really does

Each time you call a function, JavaScript creates a **frame**: a small record holding the function's parameter values, its local variables, and the place to continue when the call finishes. The frame goes on top of the **call stack**, the pile of frames of every call that has started and not yet finished. When a call returns, its frame is removed (**popped**) and the returned value goes to the frame now on top, which carries on where it stopped.

| On the desk | In the computer |
|---|---|
| the pile of notes | the **call stack** |
| one note | one **frame** |
| putting a note on top | a call: the frame is **pushed** |
| taking the top note off | a return: the frame is **popped** |
| the note on top | the call that is **running**; all others **wait** |

Only the top note can be touched, so the call that started last finishes first: **last in, first out** (LIFO). Each call has its own `n` because each has its own frame. The stack trace from the error-handling lesson is this pile, printed at the moment of an error.

### C2. Drawing the stack of a recursive call

Take `factorial(3)`. At its deepest moment four calls of the same function are alive:

```text
          +-----------------------------+
  top     | factorial(0)   n = 0        |  running: base case, returns 1
          | factorial(1)   n = 1        |  waiting; will compute 1 * (answer)
          | factorial(2)   n = 2        |  waiting; will compute 2 * (answer)
  bottom  | factorial(3)   n = 3        |  waiting; will compute 3 * (answer)
          +-----------------------------+
```

Three rules draw any stack. **A call adds a row on top.** **A return removes the top row** and hands its value to the row below. **Rows left on the pile are unfinished work**, like the `3 * (answer)`. The stack **grows** while calls are made and **unwinds** while they return. The number of rows is the **depth**; the largest depth of a run is the **maximum depth**. Example 1 prints the whole movie.

### C3. Depth, memory and the limit

Each frame uses memory, and the stack is an area of fixed size. In Node a simple function fits roughly ten thousand frames (the exact number depends on the engine and the frame size). A call made when the area is full throws `RangeError: Maximum call stack size exceeded`: a **stack overflow**. A recursion waiting on `d` frames at once needs O(d) **auxiliary space** (extra memory beyond the input), and the maximum depth, not the total number of calls, decides whether the stack overflows.

### C4. Two calls in one function: the recursion tree

The Fibonacci numbers run 0, 1, 1, 2, 3, 5, 8, 13, each the sum of the two before. As rules: `fib(0)` is 0, `fib(1)` is 1, `fib(n)` is `fib(n - 1) + fib(n - 2)`. The function needs **two** smaller answers, so it calls itself **twice**. Drawing every call as a box, with the calls it makes below it, gives a **recursion tree**:

```text
fib(4)
├─ fib(3)
│  ├─ fib(2)
│  │  ├─ fib(1)  returns 1
│  │  └─ fib(0)  returns 0
│  └─ fib(1)     returns 1
└─ fib(2)
   ├─ fib(1)     returns 1
   └─ fib(0)     returns 0
```

- **Each box is one call**, so the number of boxes is the number of calls (here 9): the **time**.
- **The computer visits the tree depth first.** It finishes `fib(3)` and everything below it before the right-hand `fib(2)` starts. The stack holds only the path from the top box to the running call.
- **The longest path from top to bottom is the maximum depth** (here 4). It is the height of the pile: the **auxiliary space**.

So the calls can be huge while the stack stays short: `fib(n)` makes 9 calls for `n = 4`, 177 for `n = 10`, 21,891 for `n = 20` and 2,692,537 for `n = 30`. Each step of `n` multiplies the calls by about 1.6, which is **exponential** growth (Big O comes in a later phase), while the depth is only `n`. The tree also repeats work: `fib(2)` appears twice and `fib(1)` three times. Remembering answers fixes that in a later topic; here we count and draw.

### C5. Base cases: how many do you need?

One call per run usually needs one base case. A call that reaches back further needs more. The checklist:

1. List every recursive call and the argument it passes.
2. Take the smallest input that is **not** a base case and work out the arguments of its calls. Each must be a base case, or an input that goes on down to one.
3. Test the smallest legal inputs: `0`, an empty text or list, one item.

For `fib` the smallest non-base input is `2`, which calls `fib(1)` and `fib(0)`, so **both** are base cases. With only `n === 0`, `fib(1)` would call `fib(-1)`, which would call `fib(-2)`, for ever (Mistake 1). When you walk through data by index, the base case is "the index is past the last item", which also covers the empty list (Mistake 5).

### C6. Stack overflow: causes and remedies

There are two causes. A **bug**: the base case is missing or never reached, so every input overflows; fix the logic. Or a **correct but too deep** function: fine for 1,000 items, overflowing at 100,000. The remedies for the second cause:

- **Make the stack shorter** by splitting the work in halves, one call for each half. A million items need about 20 levels (Example 3).
- **Use a loop**: one frame, however many steps.
- **Use your own stack**: an array with `push` and `pop` lives in a much larger area of memory (Example 5).
- **Refuse inputs that are too large**, with a clear error.

Some languages turn a call that is the very last thing a function does (a **tail call**) into a loop. Node's engine does not, so in Node an accumulator does **not** save stack (Mistake 2). Catching the `RangeError` can report the problem, but the repair is always one of the remedies above.

### C7. Index parameters: walking through data without copying

The previous topic shrank text and lists with `slice(1)`. Each `slice` **copies** data: about `n * n / 2` items in all for `n` items. An **index parameter** avoids this: the data stays put and a number says how far we have got.

- `sumFrom(numbers, index)` means "the sum of the items from `index` to the end". The smaller problem is `index + 1`. The base case is `index === numbers.length`: nothing is left.
- Two indexes, `low` and `high`, describe a **range**. Moving both inwards checks a palindrome. Splitting the range at the middle gives the two halves of a binary recursion.

Callers should not need to know about the index, so put a **wrapper** around the helper: `sumList(numbers)` calls `sumFrom(numbers, 0)`. A wrapper can also check the input once instead of in every call.

### C8. Accumulator parameters: carrying the answer down

An **accumulator** is a parameter that carries the answer-so-far down through the calls (you met `built` in the previous topic).

| | Combine on the way up | Carry down in an accumulator |
|---|---|---|
| Example | `return n + sumTo(n - 1)` | `return sumCarry(n - 1, total + n)` |
| The answer is built | after the inner call returns | before the call, and passed in |
| The base case returns | the empty answer (`0`) | the accumulator `total` |

The accumulator is the loop's `total` moved into a parameter, which is why it turns into a loop so directly (C9). It is also how a recursion remembers what came **before**: the longest streak so far, or how many brackets are open. A wrapper or a default supplies the starting value.

### C9. Turning recursion into a loop, and back

**Accumulator recursion becomes a loop by a recipe.**

| Recursive version | Loop version |
|---|---|
| the parameters (`index`, `total`) | variables with the same names, set to the starting values |
| the base-case test `index === numbers.length` | the loop runs `while (index !== numbers.length)` |
| the arguments of the recursive call | assignments, in an order that keeps old values until they are used |
| the base case `return total` | `return total` after the loop |

Example 4 shows a pair. Going the other way, each variable that changes in a loop becomes a parameter, the opposite of the loop condition becomes the base case, and the loop body gives the arguments of the next call.

**Recursion with work after the call, or with two calls, has no single accumulator.** The waiting frames are the unfinished work, so a loop needs its own pile: an array used as a **stack** (`push` adds at the end, `pop` removes from the end). Each turn plays one call: `pop` takes the next call to start, and `push` stores the calls it would have made. Example 5 does this for `fib`.

### C10. Choosing recursion or a loop

Lean to **recursion** when the answer is built from two or more smaller copies (a tree shape) and the depth stays small, or shrinks by half each time. Lean to a **loop** for one pass over a list or a count, when the depth could reach thousands, or when O(1) extra space is needed. A rule of thumb: **one recursive call over a long sequence is a loop in disguise; two or more calls is where recursion earns its place.** Either way, state the cost: time is the number of calls times the work per call, and space is the maximum depth.

## D. Syntax and rules

### D1. The shapes, piece by piece

```text
One call:         f(n):   if base case: return answer
                          return combine(n, f(smaller))
Two calls:        f(n):   if base case: return answer
                          return combine(f(smaller1), f(smaller2))
Index parameter:  f(data, index):  if index is past the end: return answer
                                   return combine(data[index], f(data, index + 1))
Accumulator:      f(data, index, total):  if index is past the end: return total
                                          return f(data, index + 1, newTotal)
Wrapper:          solve(data): check the input once; return f(data, 0, startValue)
```

The index shape in JavaScript, with a wrapper:

```js
function sumFrom(numbers, index) {
  if (index === numbers.length) {
    return 0;
  }
  return numbers[index] + sumFrom(numbers, index + 1);
}

function sumList(numbers) {
  return sumFrom(numbers, 0);
}
```

1. `sumFrom(numbers, index)` takes the data **and** the position. The data is passed on unchanged.
2. `if (index === numbers.length) {` is the base case. Valid indexes run from `0` to `length - 1`, so `index === length` means "past the last item", and it is already true for an empty list.
3. `return 0;` is the answer for "nothing left", and `0` fits adding.
4. `return numbers[index] + sumFrom(numbers, index + 1);` adds the current item to the sum of the rest. Only `index + 1` changes, so no data is copied.
5. `sumList` is the wrapper: callers never see the index.

### D2. Rules, with reasons

1. **Give every reach a base case, check that the arguments reach one**, and test the empty and one-item inputs first (C5).
2. **Count calls with a counter that lives outside the function, and reset it before every measurement.** Otherwise the second run adds to the first (Mistake 3).
3. **Do not change the data a recursion walks over** unless the function's name says so.
4. **Store a result you need twice.** `const rest = f(n - 1);` asks once. Writing `f(n - 1)` twice doubles the calls at every level (Mistake 6).
5. **An accumulator's base case returns the accumulator** (Mistake 4).
6. **Cost.** Time is the number of calls times the work per call. Auxiliary space is the maximum depth. One call per level over `n` levels: `n + 1` calls, depth `n + 1`. Halving a range of `n` items: `2n - 1` calls, depth about `log2(n) + 1`. `fib(n)`: exponential calls, depth `n`. Real engine speed can differ; these counts do not.

## E. Code examples

### Example 1: Watch the call stack grow and unwind

**Problem in words.** Print the stack of `factorial(3)` each time a call starts and each time one returns.

**Plan.** Code cannot read the engine's real stack, so keep an array `stack` that mirrors it: `push` a label at each call, `pop` it at each return, and print the array.

```js
const stack = [];

function showStack(event) {
  const picture = stack.length === 0 ? '(empty)' : stack.join(' > ');
  console.log(event + ' | stack: ' + picture);
}

function factorial(n) {
  const label = 'factorial(' + n + ')';
  stack.push(label);
  showStack('call ' + label);
  let answer = 1; // the base case answer
  if (n > 0) {
    answer = n * factorial(n - 1);
  }
  stack.pop();
  showStack('return ' + answer + ' from ' + label);
  return answer;
}

factorial(3);
```

```output
call factorial(3) | stack: factorial(3)
call factorial(2) | stack: factorial(3) > factorial(2)
call factorial(1) | stack: factorial(3) > factorial(2) > factorial(1)
call factorial(0) | stack: factorial(3) > factorial(2) > factorial(1) > factorial(0)
return 1 from factorial(0) | stack: factorial(3) > factorial(2) > factorial(1)
return 1 from factorial(1) | stack: factorial(3) > factorial(2)
return 2 from factorial(2) | stack: factorial(3)
return 6 from factorial(3) | stack: (empty)
```

**Line by line.**

1. `stack.push(label);` is the call: the frame goes on top, and the next line prints the pile (left end is the bottom, right end is the top).
2. `let answer = 1;` is the base case answer. Only when `n > 0` does the function call itself.
3. `stack.pop();` is the return. It runs **before** the "return" line is printed, so that line shows the pile without this call.
4. The first four lines show the stack **growing** to depth 4, the last four **unwinding** to empty. The multiplications happen only in the unwinding half.

### Example 2: Two calls per run: counting calls and depth

**Problem in words.** Compute `fib(n)` with two recursive calls, and report the number of calls and the deepest the stack got.

**Plan.** A `tally` object outside the function counts calls. A parameter `depth` says how many frames are alive, and the tally keeps the largest. The measuring function resets the tally first.

```js
const tally = { calls: 0, deepest: 0 };

function fib(n, depth) {
  tally.calls = tally.calls + 1;
  if (depth > tally.deepest) {
    tally.deepest = depth;
  }
  if (n < 2) {
    return n; // two base cases: fib(0) = 0 and fib(1) = 1
  }
  return fib(n - 1, depth + 1) + fib(n - 2, depth + 1);
}

function measureFib(n) {
  tally.calls = 0;
  tally.deepest = 0;
  const value = fib(n, 1);
  return { value: value, calls: tally.calls, deepest: tally.deepest };
}

for (const n of [4, 10, 20, 30]) {
  const result = measureFib(n);
  console.log('fib(' + n + ') = ' + result.value + ', calls: ' + result.calls + ', deepest stack: ' + result.deepest);
}
```

```output
fib(4) = 3, calls: 9, deepest stack: 4
fib(10) = 55, calls: 177, deepest stack: 10
fib(20) = 6765, calls: 21891, deepest stack: 20
fib(30) = 832040, calls: 2692537, deepest stack: 30
```

**Line by line.**

1. `tally` is declared outside the function, so every call shares it. The first lines of `fib` count the call and record the largest depth so far, without touching the answer.
2. `if (n < 2) { return n; }` covers both base cases: returning `n` is right for `0` and for `1`.
3. The last line makes two calls. The callee's frame sits on top of this one, so the depth passed down is `depth + 1`.
4. `measureFib` resets the tally so each measurement starts at zero.
5. For `n = 4` the output matches the tree in C4: 9 calls, depth 4. For `n = 30` there are 2.7 million calls and still only 30 frames at a time.

### Example 3: Stack overflow, and two ways out

**Problem in words.** Add the numbers from 1 to 100,000 recursively with one call per number, then show two ways that work.

**Plan.** One call per number needs 100,000 frames, far more than the stack holds. The halving version splits the range `low..high` at the middle and adds the two halves, so about 18 frames wait at once.

```js
function sumToLinear(n) {
  if (n === 0) {
    return 0;
  }
  return n + sumToLinear(n - 1);
}

function sumToHalves(low, high) {
  if (low === high) {
    return low;
  }
  const middle = Math.floor((low + high) / 2);
  return sumToHalves(low, middle) + sumToHalves(middle + 1, high);
}

function sumToLoop(n) {
  let total = 0;
  for (let number = 1; number <= n; number++) {
    total = total + number;
  }
  return total;
}

try {
  sumToLinear(100000);
  console.log('linear: finished');
} catch (error) {
  console.log('linear: ' + error.name + ': ' + error.message);
}
console.log('halves: ' + sumToHalves(1, 100000));
console.log('loop: ' + sumToLoop(100000));
```

```output
linear: RangeError: Maximum call stack size exceeded
halves: 5000050000
loop: 5000050000
```

**Line by line.**

1. `sumToLinear` is correct but keeps `n + 1` frames alive. At 100,000 the stack is full and the call throws; `try`/`catch` lets us print the error instead of stopping the program.
2. `sumToHalves` has one base case, a range holding one number. Otherwise `middle` splits `low..high` into `low..middle` and `middle + 1..high`, which together hold every number once.
3. Each level halves the range, so the depth is about `log2(100000) + 1`, which rounds up to 18. The calls total `2n - 1`: still O(n) time.
4. `sumToLoop` is the plain loop: O(1) extra space.

### Example 4: An index, an accumulator and the loop twin

**Problem in words.** Add the items of a list three ways: recursion that combines on the way up, recursion with an accumulator, and the loop made from the accumulator version by the recipe in C9.

**Plan.** All three read the list by index. `sumFrom` adds on the way up, `sumCarry` adds to `total` before the call, and `sumLoop` turns each parameter into a variable and the call into two assignments.

```js
function sumFrom(numbers, index) {
  if (index === numbers.length) {
    return 0;
  }
  return numbers[index] + sumFrom(numbers, index + 1);
}

function sumCarry(numbers, index, total) {
  if (index === numbers.length) {
    return total; // the base case hands back the accumulator
  }
  return sumCarry(numbers, index + 1, total + numbers[index]);
}

function sumLoop(numbers) {
  let index = 0;
  let total = 0;
  while (index !== numbers.length) {
    total = total + numbers[index];
    index = index + 1;
  }
  return total;
}

const scores = [4, 8, 15, 16, 23, 42];
console.log('sumFrom:  ' + sumFrom(scores, 0));
console.log('sumCarry: ' + sumCarry(scores, 0, 0));
console.log('sumLoop:  ' + sumLoop(scores));
```

```output
sumFrom:  108
sumCarry: 108
sumLoop:  108
```

**Line by line.**

1. `sumFrom` returns `0` for the empty sum and adds on the way up (C7).
2. `sumCarry` has the extra parameter `total`. Its base case returns `total`, **not** `0`, because the answer was built on the way down. There is no combine step: each call returns the inner answer unchanged.
3. In `sumLoop`, `index !== numbers.length` is the base-case test turned around: keep going **until** the base case.
4. The two assignments are the arguments of the recursive call. The order matters: `total` is updated first because it reads the old `index`. Dry run 2 traces both.

### Example 5: Your own stack instead of the call stack

**Problem in words.** Compute `fib(n)` with a loop and an array, with no recursive calls, and report the tallest the array gets.

**Plan.** The array `pending` holds calls that have not started. Each turn `pop`s one. A value below 2 is a base case: add it to `total`. Otherwise push the two calls it would have made, `next - 2` first, so `next - 1` is popped first, as in the recursion.

```js
function fibWithStack(n) {
  const pending = [n]; // the calls that have not started yet
  let total = 0;
  let tallest = 1;
  while (pending.length > 0) {
    const next = pending.pop();
    if (next < 2) {
      total = total + next;
    } else {
      pending.push(next - 2);
      pending.push(next - 1);
      if (pending.length > tallest) {
        tallest = pending.length;
      }
    }
  }
  return { value: total, tallest: tallest };
}

console.log('fibWithStack(10): ' + JSON.stringify(fibWithStack(10)));
```

```output
fibWithStack(10): {"value":55,"tallest":10}
```

**Line by line.**

1. `pending = [n]` is the first call, waiting to start. `while (pending.length > 0)` runs until no call is left; one turn handles one call of the recursive version.
2. `pending.pop()` takes the newest waiting call: last in, first out, like the call stack.
3. `if (next < 2)` is the base case. There is no combine step on the way up, because adding the leaves in any order gives the same sum.
4. The `else` branch replaces the two recursive calls with two `push` calls.
5. `tallest` is 10 for `fib(10)`, the same as the recursion's depth: the pile moved from the call stack into an array.

## F. Manual dry runs

### Dry run 1: the stack of `fib(3)`

Five calls are made. The table shows the stack, bottom to top, when each call starts.

| # | Call that starts | Stack when it starts | It returns |
|---|---|---|---|
| 1 | `fib(3)` | `fib(3)` | `2`, after `#2` and `#5` return |
| 2 | `fib(2)` | `fib(3) > fib(2)` | `1`, after `#3` and `#4` return |
| 3 | `fib(1)` | `fib(3) > fib(2) > fib(1)` | `1` (base case) |
| 4 | `fib(0)` | `fib(3) > fib(2) > fib(0)` | `0` (base case) |
| 5 | `fib(1)` | `fib(3) > fib(1)` | `1` (base case) |

Row 4 is the key: when `fib(0)` starts, the `fib(1)` of row 3 is already gone, because it returned. The stack never holds more than 3 frames.

### Dry run 2: `sumCarry` and `sumLoop` side by side

Take `numbers = [4, 8, 15]`.

| Step | Recursive call | `index` | `total` | `index === length`? | Loop after the matching pass |
|---|---|---|---|---|---|
| 1 | `sumCarry(numbers, 0, 0)` | 0 | 0 | no: call with `(1, 4)` | `index` 1, `total` 4 |
| 2 | `sumCarry(numbers, 1, 4)` | 1 | 4 | no: call with `(2, 12)` | 2, 12 |
| 3 | `sumCarry(numbers, 2, 12)` | 2 | 12 | no: call with `(3, 27)` | 3, 27 |
| 4 | `sumCarry(numbers, 3, 27)` | 3 | 27 | yes: returns `27` | test fails: `return total` gives 27 |

The arguments of each call equal the loop variables at the start of the next pass.

### Dry run 3: `fibWithStack(3)`

| Step | Popped | What happens | `pending` after | `total` |
|---|---|---|---|---|
| start | | `pending = [3]` | `[3]` | 0 |
| 1 | `3` | not below 2: push `1`, then `2` | `[1, 2]` | 0 |
| 2 | `2` | push `0`, then `1` | `[1, 0, 1]` | 0 |
| 3 | `1` | base case: add 1 | `[1, 0]` | 1 |
| 4 | `0` | base case: add 0 | `[1]` | 1 |
| 5 | `1` | base case: add 1 | `[]` | 2 |

The popped values 3, 2, 1, 0, 1 are the calls of Dry run 1 in the same order. The loop ends when `pending` is empty, and the answer is `2`.

## G. Common mistakes

### Mistake 1: Too few base cases for two calls

**What you will see.** `RangeError` for some inputs only:

```js
function fibOneBase(n) {
  if (n === 0) {
    return 0;
  }
  return fibOneBase(n - 1) + fibOneBase(n - 2);
}

console.log(fibOneBase(0));
try {
  fibOneBase(2);
} catch (error) {
  console.log(error.name);
}
```

```output
0
RangeError
```

**Why.** `fibOneBase(1)` calls `fibOneBase(0)` (fine) and `fibOneBase(-1)`, which jumps over the one base case and keeps falling.

**Fix.** Use the checklist in C5. The call reaches back two steps, so write `if (n < 2) { return n; }`.

### Mistake 2: Expecting an accumulator to save the stack

**What you will see.** The accumulator version still overflows:

```js
function sumToCarry(n, total) {
  if (n === 0) {
    return total;
  }
  return sumToCarry(n - 1, total + n);
}

console.log(sumToCarry(100, 0));
try {
  sumToCarry(100000, 0);
} catch (error) {
  console.log(error.name);
}
```

```output
5050
RangeError
```

**Why.** Every call still waits for the call it makes, and Node does not turn that last call into a loop, so 100,000 frames pile up.

**Fix.** Use a loop (C9), halve the range, or use your own stack.

### Mistake 3: A counter that is never reset

**What you will see.** The second measurement is twice as large:

```js
let calls = 0;

function fibCounted(n) {
  calls = calls + 1;
  if (n < 2) {
    return n;
  }
  return fibCounted(n - 1) + fibCounted(n - 2);
}

fibCounted(5);
console.log('first run: ' + calls);
fibCounted(5);
console.log('second run: ' + calls);
```

```output
first run: 15
second run: 30
```

**Why.** `calls` lives outside the function, so it keeps its value between runs.

**Fix.** Write `calls = 0;` immediately before each run you want to measure, as `measureFib` does.

### Mistake 4: The base case throws the accumulator away

**What you will see.** `0` for every input, with no error:

```js
function sumToWrongBase(n, total) {
  if (n === 0) {
    return 0; // BUG: the running total is lost here
  }
  return sumToWrongBase(n - 1, total + n);
}

console.log(sumToWrongBase(4, 0));
```

```output
0
```

**Why.** The answer was built in `total` on the way down, and this base case replaces it.

**Fix.** `return total;`.

### Mistake 5: A base case that misses the empty input

**What you will see.** The empty list overflows:

```js
function sumFromLast(numbers, index) {
  if (index === numbers.length - 1) {
    return numbers[index];
  }
  return numbers[index] + sumFromLast(numbers, index + 1);
}

console.log(sumFromLast([4, 6], 0));
try {
  sumFromLast([], 0);
} catch (error) {
  console.log(error.name);
}
```

```output
10
RangeError
```

**Why.** For `[]` the length minus one is `-1`, and `index` starts at `0` and only grows.

**Fix.** Use `index === numbers.length`, which is also true at the start of an empty list.

### Mistake 6: Asking for the same answer twice

**What you will see.** A right answer that takes far too long on long lists. Counting calls shows why:

```js
let calls = 0;

function biggestTwice(numbers, index) {
  calls = calls + 1;
  if (index === numbers.length - 1) {
    return numbers[index];
  }
  if (biggestTwice(numbers, index + 1) > numbers[index]) {
    return biggestTwice(numbers, index + 1);
  }
  return numbers[index];
}

function biggestOnce(numbers, index) {
  calls = calls + 1;
  if (index === numbers.length - 1) {
    return numbers[index];
  }
  const biggestOfRest = biggestOnce(numbers, index + 1);
  return biggestOfRest > numbers[index] ? biggestOfRest : numbers[index];
}

const ascending = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
calls = 0;
biggestTwice(ascending, 0);
console.log('twice: ' + calls + ' calls');
calls = 0;
biggestOnce(ascending, 0);
console.log('once: ' + calls + ' calls');
```

```output
twice: 1023 calls
once: 10 calls
```

**Why.** In an ascending list the test is true at every level, so each level makes two calls: about `2^n` calls.

**Fix.** Store the answer in a variable (`biggestOfRest`) and use the variable.

## H. Guided exercises

Try each on paper first, then open the answer.

### Guided exercise 1: Predict and count

What does `walk(2)` print? How many calls are made, and how tall does the stack get?

```js
function walk(n) {
  if (n === 0) {
    console.log('leaf');
    return;
  }
  console.log('down ' + n);
  walk(n - 1);
  walk(n - 1);
  console.log('up ' + n);
}

walk(2);
```

<details>
<summary>Check your answer</summary>

```output
down 2
down 1
leaf
leaf
up 1
down 1
leaf
leaf
up 1
up 2
```

`walk(2)` makes two calls for `1`, and each of those makes two calls for `0`: 1 + 2 + 4 = **7 calls**. The tallest stack is **3**: `walk(2)`, `walk(1)`, `walk(0)`. The left `walk(1)` finishes completely, including its `up 1`, before the right one starts.

</details>

### Guided exercise 2: Turn the recursion into a loop

Use the recipe in C9 to write `powerLoop(base, exponent)`, which returns what `powerCarry(base, exponent, 1)` returns.

```js
function powerCarry(base, exponent, result) {
  if (exponent === 0) {
    return result;
  }
  return powerCarry(base, exponent - 1, result * base);
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function powerLoop(base, exponent) {
  let result = 1; // the starting value a caller passes to powerCarry
  while (exponent !== 0) {
    result = result * base;
    exponent = exponent - 1;
  }
  return result;
}

assert.equal(powerLoop(2, 10), 1024);
assert.equal(powerLoop(5, 0), 1);
assert.equal(powerLoop(3, 4), 81);
console.log('powerLoop works');
```

```output
powerLoop works
```

The parameters became variables, the test `exponent === 0` became `exponent !== 0`, the two arguments of the recursive call became two assignments, and `return result` moved below the loop.

</details>

### Guided exercise 3: Choose the base cases

A function `a(n)` follows `a(n) = a(n - 1) + a(n - 3)`, and `a(0)`, `a(1)` and `a(2)` are all `1`. Write it, and say what goes wrong if the only base case is `n === 0`.

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function a(n) {
  if (n < 3) {
    return 1; // reaches back three steps, so 0, 1 and 2 are all base cases
  }
  return a(n - 1) + a(n - 3);
}

assert.equal(a(3), 2);
assert.equal(a(5), 4);
assert.equal(a(6), 6);
console.log('a works');
```

```output
a works
```

The smallest input that needs the rule is `3`, which calls `a(2)` and `a(0)`. With only `n === 0` as a base case, `a(1)` would call `a(-2)`, which falls for ever: a `RangeError`.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They cover drawing stacks, counting calls, index parameters, accumulators, stack overflow and translating between recursion and loops, and finish with Hanoi, wildcard matching and a stack movie. Every solution is recursive; a loop version appears only for comparison.

Suggested pacing: do **Problems 01 to 10** and draw the stack for three of them. Re-read section G, then do **11 to 20**. For **21 to 30**, draw the recursion tree before you code. For **31 to 50**, write out the first few calls and the base cases you need before you run anything.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can draw the call stack at its deepest moment and say what each waiting call still has to do.
- [ ] I can draw the recursion tree of a two-call function and read off its calls and maximum depth.
- [ ] I can say how many base cases a recursion needs, and test the empty input.
- [ ] I can write a recursion with an index parameter and a wrapper, without `slice`.
- [ ] I can write an accumulator recursion and its loop twin and show they agree.
- [ ] I can turn a two-call recursion into a loop with an array used as a stack.
- [ ] I can explain a stack overflow and name two fixes.
- [ ] I can count calls with a counter that I reset before every run.
- [ ] I can state the time (calls) and auxiliary space (maximum depth) of a recursion.

## K. Revision

### Recap

Every call pushes a **frame** on the call stack and every return pops one. The **maximum depth** decides the auxiliary space and whether JavaScript throws `RangeError`. A function that calls itself twice has a **recursion tree**: the boxes are the calls (the time), the longest path is the depth (the space), and every step it reaches back needs a base case. An **index** avoids copying, and an **accumulator** carries the answer down and becomes a loop by a recipe.

### Rules to remember

- Calls = boxes in the tree = time. Maximum depth = longest path = auxiliary space.
- Give every step the recursion reaches back a base case, and test the empty input.
- An accumulator's base case returns the accumulator. In Node it does not save stack.
- Store a result you need twice, and reset a call counter before each run.
- Fix a deep, correct recursion by halving, a loop or your own stack, never by catching the error.
- One call over a long sequence is a loop in disguise.

### Self-test

**1.** What does a frame hold, and when is it pushed and popped?

<details>
<summary>Answer</summary>

One call's parameter values, local variables and the place to continue. It is pushed when the call starts and popped when it returns; the return value goes to the frame now on top.

</details>

**2.** For `fib(4)`, how many calls are made and what is the maximum depth?

<details>
<summary>Answer</summary>

Nine calls (the nine boxes of the tree in C4) and a maximum depth of 4: `fib(4)`, `fib(3)`, `fib(2)`, `fib(1)`.

</details>

**3.** Why does a `fib` with only the base case `n === 0` overflow for `fib(2)`?

<details>
<summary>Answer</summary>

`fib(1)` calls `fib(0)` and `fib(-1)`, and `-1` jumps over the only base case and keeps falling. A recursion that reaches back two steps needs two base cases.

</details>

**4.** Does an accumulator parameter prevent a stack overflow in Node? Why or why not?

<details>
<summary>Answer</summary>

No. The calls still wait for each other, and Node does not turn a final call into a loop, so `n` levels still use `n` frames. A loop, a halving split or an explicit stack helps.

</details>

**5.** Name two ways to add the numbers from 1 to 1,000,000 without a stack overflow.

<details>
<summary>Answer</summary>

Split the range in halves (depth about 21, not a million), or use a loop (one frame). An array used as an explicit stack also works.

</details>

**Previous:** [Reusable Helpers and Function Composition](../10-helpers-and-function-composition/lesson.md) · **Next:** [JavaScript Pitfalls That Affect Coding Challenges](../12-javascript-pitfalls/lesson.md)
