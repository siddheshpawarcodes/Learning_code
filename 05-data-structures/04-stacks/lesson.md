# Stacks

> **Phase 5 · Topic 4 of 11 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Linked Lists](../03-linked-lists/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Picture the pile of clean plates in a canteen. You put a plate on top, and when someone needs one they take the top plate. Nobody pulls a plate from the middle, because the pile would topple. A **stack** is that pile for data: you may only add at the top and only take from the top, so the item added **last** is the one that comes out **first**.

That looks like an array with most of its powers removed, and the missing powers are the point. Whenever a program must deal with "the most recent unfinished thing first", a stack does it, and the restriction makes it impossible to touch the wrong item. You will meet stacks here:

- **Undo and redo.** An editor keeps earlier versions on a stack; Ctrl+Z pops the newest.
- **The Back button.** A browser keeps the pages you left on a stack.
- **The call stack.** Every running function leaves a note on a stack so the computer knows where to return. Recursion is this stack at work.
- **Brackets and tags.** Editors check that every `(` has its `)`, and every `<b>` its `</b>`, with a stack.
- **Calculators.** Postfix expressions such as `3 4 +` are evaluated with a stack.
- **Later topics.** Iterative tree traversal, depth-first search and backtracking.

Interviewers like stacks because the code is short and the skill is **recognising the pattern**: "most recent", "innermost", "nested", "undo" and "back" usually mean "use a stack".

## B. Prerequisites

- Array `push`, `pop` and `length`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md); array costs and the class primer (`class`, `constructor`, `this`, methods): [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).
- Nodes, `next` references and front-of-list operations: [Linked Lists](../03-linked-lists/lesson.md).
- Looping over a string's characters: [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md); object lookups: [Objects as Lookup Tables](../../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md).
- Throwing errors: [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md). Big O: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- The call stack from the recursion side: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).

## C. Explanation from zero

### The pile of plates

A stack allows exactly two moves: put something on **top**, and take the **top** thing off. The first item you ever added sits at the **bottom** and leaves last. This rule is called **LIFO**: **L**ast **I**n, **F**irst **O**ut.

Your browser's Back button is the same idea. Visit page A, then B, then C. Pressing Back takes you to B, then to A: the page you left most recently is the first one you return to.

### The five operations

| Operation | What it does | Plate analogy |
|---|---|---|
| `push(x)` | put `x` on top | set a plate on the pile |
| `pop()` | remove the top item and give it back | take the top plate |
| `peek()` | look at the top item without removing it | read the top plate's pattern |
| `isEmpty()` | answer `true` when nothing is stored | is the dispenser empty? |
| `size()` | how many items are stored | count the plates |

Two more words. **Underflow** is trying to `pop` or `peek` an empty stack. **Overflow** is pushing onto a stack that has a fixed capacity and is already full. Our stacks have no fixed capacity, so we meet only underflow (Problem 15 builds a stack that can overflow).

When the stack is empty, what should `pop` give back? Programmers choose between a special value and an error. Our stacks return `undefined`, exactly as an empty array's `pop()` does, and `isEmpty()` is the safe way to ask first. Problem 09 shows the throwing version.

```text
push A       push B       push C       pop -> C     pop -> B
                          C <- top
             B <- top     B            B <- top
A <- top     A            A            A            A <- top
-----        -----        -----        -----        -----
```

Read the picture left to right. After `push C` the stack holds A, B, C with C on top. The first `pop` returns C, the second returns B, and A is the only item left.

### Two ways to store a stack

A stack is an **idea** (the rules above). The items must be stored somewhere, and you know two stores already.

**Array-based.** Keep the items in an array and treat the **end** as the top. `push` appends and `pop` removes the last item. Nothing has to slide when only the end changes.

**Linked-list-based.** Keep a chain of nodes and treat the **head** as the top. `push` makes a node that points at the old head and becomes the head; `pop` moves the head to the second node. Both touch only the front, which the Linked Lists lesson showed to be O(1).

```text
Array-based                    Linked-list-based

index:  0    1    2            head (top)
      +----+----+----+           |
      | A  | B  | C  |           v
      +----+----+----+        +---+---+     +---+---+     +---+------+
       bottom     top         | C | *-+---> | B | *-+---> | A | null |
                              +---+---+     +---+---+     +---+------+
```

Why those ends? They are the cheap ends. An array whose top is index 0 slides every item on each push and pop. A singly linked list whose top is the **tail** needs a walk on each pop. The wrong end gives a legal but slow stack (Problem 40 counts the damage).

| Operation | Array-based (top at the end) | Linked (top at the head) |
|---|---|---|
| `push` | O(1) amortized | O(1) |
| `pop` | O(1) | O(1) |
| `peek` | O(1) | O(1) |
| `isEmpty`, `size` | O(1) | O(1) (we keep a counter) |
| Memory | one slot per item, plus spare slots | one node object (value and arrow) per item |

"Amortized" means "averaged over many calls": now and then the array must grow, but rarely enough that the average push is O(1). A stack offers no quick "read the middle item", by design. Real engines differ from these idealised counts: an array stack is usually faster in practice because its items sit side by side in memory.

### The call stack

When function `a` calls `b`, and `b` calls `c`, the computer must remember, for each unfinished call, its parameters, its local variables and where to continue afterwards. That bundle is a **frame**. Calling a function **pushes** a frame; returning **pops** it. Only the top frame is running.

```text
a calls b, b calls c        c returns                   b returns
c frame  <- running
b frame                     b frame  <- running
a frame                     a frame                     a frame  <- running
--------                    --------                    --------
```

Recursion is a function calling itself, so every level adds a frame. A recursion that never reaches its base case fills the stack's fixed size, and JavaScript stops with `RangeError: Maximum call stack size exceeded`: a stack overflow. Anything a recursive function does can also be written with **your own stack** in a loop (Problems 18 and 49).

### Five patterns that call for a stack

1. **Reverse.** Push everything, then pop everything: LIFO flips the order.
2. **Match the most recent opener.** A `)` must close the latest `(` that is still open, so keep the open ones on a stack.
3. **Undo and history.** Push the state you leave; pop to return to it.
4. **Postpone work until its partner arrives.** In `3 4 +`, the numbers wait on a stack until the `+` shows up.
5. **Save and restore context when nesting.** In `3[a2[c]]`, when `[` opens a deeper level you save what you have so far, and when `]` closes it you restore that and continue.

## D. Syntax and rules

An array already works as a stack if you use only three tools and respect the ends:

```js
const stack = [];
stack.push('A'); // push: add at the END
stack.push('B');
const top = stack[stack.length - 1]; // peek: the last item, 'B'; the array is unchanged
const taken = stack.pop(); // pop: remove the last item and return it, 'B'
const isEmpty = stack.length === 0; // false, 'A' is still there
```

Piece by piece: `push` appends and `pop` removes **and returns** the last item, so afterwards the stack is shorter. The top lives at index `length - 1`, so `stack[stack.length - 1]` looks without removing. An empty array has `length === 0`, and `[].pop()` is `undefined`, not an error.

We wrap these in a **class** for two reasons: the names `peek` and `isEmpty` read like the idea, and the rest of the program can no longer reach into the middle. In Example 1 you will see `class ArrayStack` with `constructor() { this.items = []; }` (the empty list of items) and one method per operation. The linked version keeps a `head` (the top) and a `count`. Its two key moves, in pseudocode:

```text
push(value):                           pop():
    node = new node(value, next: head)     if head is null: return undefined
    head = node                            removed = head
    count = count + 1                      head = removed.next
                                           count = count - 1
                                           return removed.value
```

The node is built **already pointing at the old top** ("couple the back first", as in the Linked Lists lesson), so the rest of the stack is never lost.

Rules, each with its reason:

1. **Touch only the top.** The promise is LIFO. Reading or changing the middle breaks it, and then another structure is the right tool.
2. **Ask before you pop or peek.** An empty stack gives `undefined`, and using that as a real item crashes later, far from the cause. Test `isEmpty()` first.
3. **On arrays use `push` and `pop` only.** `unshift` and `shift` work on the front, slide every item (O(n)) and invert your idea of "top".
4. **In the linked version, link before you move the head, and keep `count` in step.** Moving `head` first loses the old chain.
5. **Do not store `undefined`** in a stack whose `pop` answers `undefined` for "empty". You could not tell the two apart.
6. **Store what you will need later.** For brackets that is the opener or its index; for decoding it is the text and the repeat count.
7. **The ending tells the story.** When the input is finished, an empty stack means everything was matched. Leftovers are unfinished business.
8. **Postfix operands come off in reverse.** The first `pop` is the **right** operand, the second is the **left**. It matters for `-` and `/`.

## E. Code examples

### Example 1: An array-based stack class

**Problem.** Build `ArrayStack` with `push`, `pop`, `peek`, `isEmpty` and `size`, then use it on three plates.

**Plan.** Keep an array `items`. The top is the last item. `pop` and `peek` check for emptiness first so that the rule "empty gives `undefined`" is visible in the code.

**Code and verified output.**

```js
class ArrayStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    return this.items.pop();
  }

  peek() {
    if (this.items.length === 0) {
      return undefined;
    }
    return this.items[this.items.length - 1];
  }

  isEmpty() {
    return this.items.length === 0;
  }

  size() {
    return this.items.length;
  }
}

const plates = new ArrayStack();
plates.push('red');
plates.push('green');
plates.push('blue');

console.log(plates.peek(), plates.size());
console.log(plates.pop());
console.log(plates.pop());
console.log(plates.isEmpty());
console.log(plates.pop());
console.log(plates.isEmpty());
console.log(plates.pop());
```

```output
blue 3
blue
green
false
red
true
undefined
```

**Line-by-line explanation.**

1. The constructor creates the empty `items` array; every stack gets its own.
2. `push` appends at the end of the array. The end is the top.
3. `pop` and `peek` start with a guard. `items.pop()` would also return `undefined` for an empty array; the guard makes the rule visible.
4. `peek` reads `items[items.length - 1]` without removing, which is why the first line still shows size 3.
5. The two `pop` calls return `blue` and then `green`: last in, first out. `isEmpty()` is `false` while `red` remains.
6. The last `pop`, on an empty stack, returns `undefined` and does not crash.

### Example 2: A linked-list-based stack

**Problem.** Build `LinkedStack` with the same five operations plus `toArray` (top to bottom), using nodes instead of an array.

**Plan.** Keep `head` (the top) and a `count`. `push` creates a node that already points at the old head. `pop` saves the head, moves `head` to the next node, lowers `count` and returns the saved value.

**Code and verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class LinkedStack {
  constructor() {
    this.head = null;
    this.count = 0;
  }

  push(value) {
    this.head = new ListNode(value, this.head);
    this.count += 1;
  }

  pop() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head;
    this.head = removed.next;
    this.count -= 1;
    return removed.value;
  }

  peek() {
    if (this.head === null) {
      return undefined;
    }
    return this.head.value;
  }

  isEmpty() {
    return this.head === null;
  }

  size() {
    return this.count;
  }

  toArray() {
    const values = [];
    let current = this.head;
    while (current !== null) {
      values.push(current.value);
      current = current.next;
    }
    return values;
  }
}

const books = new LinkedStack();
books.push('atlas');
books.push('novel');
books.push('poems');

console.log(books.toArray().join(' > '));
console.log(books.peek(), books.size());
console.log(books.pop(), books.pop());
console.log(books.toArray().join(' > '), books.size());
console.log(books.pop(), books.pop(), books.isEmpty());
```

```output
poems > novel > atlas
poems 3
poems novel
atlas 1
atlas undefined true
```

**Line-by-line explanation.**

1. `new ListNode(value, this.head)` builds the node already pointing at the old top, and `this.head = ...` makes it the new top. Three pushes build `poems -> novel -> atlas`.
2. `toArray` is the ordinary list walk, so it prints the top first.
3. In `pop`, `removed` remembers the old head and `this.head = removed.next` exposes the second node. Nothing points at `removed` afterwards, so the garbage collector reclaims it.
4. `peek` changes nothing, so the second line still shows size 3. `size` returns the counter we keep in step with every push and pop.
5. The last line pops `atlas`, pops the empty stack (`undefined`), and `isEmpty()` is `true`.

Both classes give the same answers, so code that uses a stack does not care which one it receives.

### Example 3: Balanced brackets

**Problem.** Decide whether every bracket in a text is closed by the right kind, in the right order. `{[()]}` is balanced; `([)]`, `(()` and `())` are not.

**Plan.** Walk through the characters. An opener is pushed. A closer must match the opener on top, so pop it and compare; if the stack is empty or the openers differ, the text is broken. At the end, the text is balanced only if the stack is empty.

**Code and verified output.**

```js
class ArrayStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  pop() {
    return this.items.pop();
  }

  isEmpty() {
    return this.items.length === 0;
  }
}

function isBalanced(text) {
  const openerOf = { ')': '(', ']': '[', '}': '{' };
  const stack = new ArrayStack();

  for (const char of text) {
    if (char === '(' || char === '[' || char === '{') {
      stack.push(char);
    } else if (Object.hasOwn(openerOf, char)) {
      if (stack.isEmpty() || stack.pop() !== openerOf[char]) {
        return false;
      }
    }
  }
  return stack.isEmpty();
}

console.log(isBalanced('{[()]}'));
console.log(isBalanced('f(a[1], {b: 2})'));
console.log(isBalanced('([)]'));
console.log(isBalanced('(()'));
console.log(isBalanced('())'));
console.log(isBalanced(''));
```

```output
true
true
false
false
false
true
```

**Line-by-line explanation.**

1. `openerOf` maps each closer to the opener it needs. `Object.hasOwn(openerOf, char)` is `true` only for `)`, `]` and `}`, so letters, digits and spaces are ignored.
2. An opener is pushed: it now waits for its partner.
3. For a closer, `stack.isEmpty() || stack.pop() !== openerOf[char]` fails in two situations: nothing is waiting (`())`), or the waiting opener is the wrong kind (`([)]`). Because `||` stops at the first `true`, `pop` is never called on an empty stack.
4. After the loop, `stack.isEmpty()` is the verdict: `(()` ends with one opener still waiting.

### Example 4: Evaluating a postfix expression

**Problem.** In **postfix** notation the operator comes after its two numbers: `3 4 +` means 3 + 4, and `5 1 2 + 4 * + 3 -` means 5 + ((1 + 2) * 4) - 3. Evaluate such a text. Tokens are separated by single spaces.

**Plan.** Read tokens left to right. A number waits on the stack. An operator needs two numbers: pop the **right** operand, pop the **left** operand, compute, and push the result back so that later operators can use it. The last remaining item is the answer.

**Code and verified output.**

```js
class ArrayStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  pop() {
    return this.items.pop();
  }
}

function evaluatePostfix(expression) {
  const stack = new ArrayStack();

  for (const token of expression.split(' ')) {
    if (token === '+' || token === '-' || token === '*' || token === '/') {
      const right = stack.pop();
      const left = stack.pop();
      if (token === '+') {
        stack.push(left + right);
      } else if (token === '-') {
        stack.push(left - right);
      } else if (token === '*') {
        stack.push(left * right);
      } else {
        stack.push(left / right);
      }
    } else {
      stack.push(Number(token));
    }
  }
  return stack.pop();
}

console.log(evaluatePostfix('3 4 +'));
console.log(evaluatePostfix('5 1 2 + 4 * + 3 -'));
console.log(evaluatePostfix('10 4 -'));
console.log(evaluatePostfix('9'));
```

```output
7
14
6
9
```

**Line-by-line explanation.**

1. `expression.split(' ')` cuts the text into tokens. Anything that is not an operator is a number: `Number(token)` converts it and `push` stores it.
2. For an operator, the item popped first was pushed **last**, so it is the right-hand operand. That is why `10 4 -` is 10 - 4 = 6 and not 4 - 10.
3. The result goes back on the stack as if it had been in the input, so chains such as `1 2 + 4 *` work: the sum is waiting when `*` arrives.
4. A lone number, `9`, is pushed and then popped as the answer.

### Example 5: Undo and redo with two stacks

**Problem.** A tiny text editor with `type(addition)`, `undo()` and `redo()`. Undo returns to the previous text, redo reverses an undo, and typing something new makes the old redo history meaningless.

**Plan.** Two stacks. `undoStack` holds earlier texts. `redoStack` holds texts that were undone. `type` saves the current text on the undo stack, changes the text and empties the redo stack. `undo` moves the current text to the redo stack and restores the newest earlier text; `redo` does the mirror image.

**Code and verified output.**

```js
class ArrayStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  pop() {
    return this.items.pop();
  }

  isEmpty() {
    return this.items.length === 0;
  }
}

class TextEditor {
  constructor() {
    this.text = '';
    this.undoStack = new ArrayStack();
    this.redoStack = new ArrayStack();
  }

  type(addition) {
    this.undoStack.push(this.text);
    this.text = this.text + addition;
    this.redoStack = new ArrayStack();
  }

  undo() {
    if (this.undoStack.isEmpty()) {
      return;
    }
    this.redoStack.push(this.text);
    this.text = this.undoStack.pop();
  }

  redo() {
    if (this.redoStack.isEmpty()) {
      return;
    }
    this.undoStack.push(this.text);
    this.text = this.redoStack.pop();
  }
}

const editor = new TextEditor();
editor.type('Hello');
editor.type(', world');
console.log(editor.text);
editor.undo();
console.log(editor.text);
editor.undo();
console.log('[' + editor.text + ']');
editor.redo();
console.log(editor.text);
editor.type('!');
editor.redo();
console.log(editor.text);
```

```output
Hello, world
Hello
[]
Hello
Hello!
```

**Line-by-line explanation.**

1. `type` pushes the **old** text before changing it, so the undo stack always holds "where we were". After two `type` calls it holds `''` and `'Hello'`.
2. The first `undo` pushes `'Hello, world'` onto the redo stack and restores `'Hello'`. The second restores the empty text.
3. `redo` swaps the roles: the current text goes on the undo stack and the newest undone text comes back.
4. `type('!')` creates a new future, so `this.redoStack = new ArrayStack()` throws the old redo history away. The final `redo` finds nothing and returns at once, which leaves `Hello!`. The guards make `undo` and `redo` harmless when there is nothing to do.

## F. Manual dry runs

### Dry run 1: Operations on an array stack

Start with an empty `ArrayStack`. The column `items` shows the array from bottom (left) to top (right).

| Step | Operation | `items` after | Returned |
|---|---|---|---|
| 0 | start | `[]` | |
| 1 | `push(4)` | `[4]` | |
| 2 | `push(9)` | `[4, 9]` | |
| 3 | `peek()` | `[4, 9]` | `9` |
| 4 | `pop()` | `[4]` | `9` |
| 5 | `push(7)` | `[4, 7]` | |
| 6 | `pop()` | `[4]` | `7` |
| 7 | `pop()` | `[]` | `4` |
| 8 | `pop()` | `[]` | `undefined` |

`peek` (step 3) leaves the array alone, `pop` (step 4) shortens it, and step 8 changes nothing.

### Dry run 2: `isBalanced('([)]')`

| Step | `char` | Action | Stack (bottom to top) |
|---|---|---|---|
| 1 | `(` | opener: push | `(` |
| 2 | `[` | opener: push | `( [` |
| 3 | `)` | closer: pop gives `[`, but `)` needs `(`. Mismatch | |

The function returns `false` at step 3. The pairs cross each other: a closer must match the **newest** unmatched opener, not just any opener.

### Dry run 3: `evaluatePostfix('5 1 2 + 4 * + 3 -')`

| Step | `token` | Action | Stack (bottom to top) |
|---|---|---|---|
| 1 | `5` | push | `5` |
| 2 | `1` | push | `5 1` |
| 3 | `2` | push | `5 1 2` |
| 4 | `+` | right = 2, left = 1, push 3 | `5 3` |
| 5 | `4` | push | `5 3 4` |
| 6 | `*` | right = 4, left = 3, push 12 | `5 12` |
| 7 | `+` | right = 12, left = 5, push 17 | `17` |
| 8 | `3` | push | `17 3` |
| 9 | `-` | right = 3, left = 17, push 14 | `14` |

The input is finished, one item is left, and the final `pop` returns `14`.

## G. Common mistakes

### Mistake 1: Popping or peeking without checking

**What you will see.** `undefined` flowing into arithmetic (`NaN`), or `TypeError: Cannot read properties of undefined (reading 'value')`, far from the real cause.

**Why.** The stack was empty, so `pop()` gave back `undefined`, and the next line used it as a real item. Typical cause: a closer arrives with nothing open, or a postfix operator has fewer than two numbers.

**Fix.** Ask `isEmpty()` first, and decide what empty means for this task: "not balanced", "invalid expression" or "do nothing".

### Mistake 2: Treating the wrong end as the top

**What you will see.** Items come back in first-in, first-out order, or the stack becomes very slow for large inputs.

```js
// WRONG: pushes at the end but removes from the front
class SlowWrongStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  pop() {
    return this.items.shift();
  }
}
```

**Why.** `push` adds at the end while `shift` removes from the front. That is a queue (the next topic), and `shift` slides every remaining item.

**Fix.** Use the same end for both: `push` and `pop`. The end is the cheap choice.

### Mistake 3: Forgetting the final emptiness check

**What you will see.** `isBalanced('(((')` answers `true`.

**Why.** Nothing in the loop failed: openers are simply pushed. Only the end reveals that three openers never found a partner.

**Fix.** Finish with `return stack.isEmpty();`, not `return true;`.

### Mistake 4: Popping the operands in the wrong order

**What you will see.** `evaluatePostfix('10 4 -')` gives `-6` instead of `6`, and `'8 2 /'` gives `0.25` instead of `4`.

**Why.** The first `pop` returns the item pushed last, the **right** operand. Writing `const left = stack.pop();` first swaps the two.

**Fix.** Name the variables as you pop: `const right = stack.pop(); const left = stack.pop();`. Addition and multiplication hide the mistake; only tests with `-` and `/` reveal it.

### Mistake 5: Using `pop` when you meant `peek` (or the reverse)

**What you will see.** An item disappears after you only wanted to look at it, or a `while` loop that never ends.

```js
// WRONG: peek never removes anything, so this loop cannot finish
while (!stack.isEmpty()) {
  console.log(stack.peek());
}
```

**Why.** `pop` removes the top and `peek` does not. A loop that drains a stack must remove an item on every pass.

**Fix.** Use `peek` to decide and `pop` to take. To drain a stack, call `stack.pop()` inside the loop.

### Mistake 6: Moving `head` before linking, or forgetting `count`

**What you will see.** After a few pushes on a linked stack the older items are gone, or `size()` disagrees with `toArray().length`.

**Why.** `this.head = new ListNode(value);` makes a node with `next` equal to `null`, which cuts the old chain loose. And `count` changes only when you change it.

**Fix.** Create the node **already pointing at the old head**: `new ListNode(value, this.head)`. Change `count` beside every push and pop.

## H. Guided exercises

### Guided exercise 1: Predict the stack

Draw the array after every line, then say what the last line prints.

```js
const stack = [];
stack.push(1);
stack.push(2);
stack.push(3);
const first = stack.pop();
stack.push(first * 10);
stack.push(stack.pop() + stack.pop());
console.log(stack, first);
```

<details><summary>Check your answer</summary>

After the three pushes the array is `[1, 2, 3]`. `first` is `3` and the array is `[1, 2]`. Pushing `30` gives `[1, 2, 30]`. In the last push, the left `stack.pop()` runs first and returns `30`, then the right one returns `2`, so `32` is pushed onto `[1]`. The output is `[ 1, 32 ] 3`.

</details>

### Guided exercise 2: Look at the top two without changing the stack

Write `sumTopTwo(stack)`. It receives one of our stack classes and returns the sum of its two top items, leaving the stack exactly as it was. If there are fewer than two items it returns `null`. Which operations do you need, and in which order must you put things back?

<details><summary>Check your answer</summary>

```js
function sumTopTwo(stack) {
  if (stack.size() < 2) {
    return null;
  }
  const top = stack.pop();
  const second = stack.pop();
  stack.push(second); // push back in the opposite order of popping
  stack.push(top);
  return top + second;
}
```

Popping reverses the order, so putting the items back must reverse it again: the item popped last goes back first. Pushing `top` first would swap the two items. The guard handles an empty or one-item stack before any pop happens.

</details>

### Guided exercise 3: Stack or not?

For each situation say whether the most recent item must be handled first (a stack) and why: (1) the Back button; (2) people waiting in line at a ticket window; (3) checking that `<div><p></p></div>` is nested correctly; (4) a printer working through jobs in the order they were sent; (5) undoing the last three edits.

<details><summary>Check your answer</summary>

1. **Stack.** The page you left last is the first one you return to.
2. **Not a stack.** The person who arrived first is served first (first in, first out). That is a queue, the next topic.
3. **Stack.** A closing tag must match the newest open tag.
4. **Not a stack.** Jobs are handled in arrival order, which is again a queue.
5. **Stack.** Each undo reverses the newest remaining edit.

</details>

## I. Practice problems

Time to build and use stacks yourself: [open the 50 problems](./problems.md). They start with the array-based and linked-list-based classes, then cover reversing, brackets, undo and redo, postfix and infix calculators, min-stack, browser history, small parsers, decoding nested strings and the call stack.

Suggested pacing: **problems 1-10** after sections C to E (draw the stack on paper after every operation); **11-20**, then re-read section G; **21-30** after redoing dry runs 2 and 3 by hand; **31-40** slowly, testing the empty stack and one-item input; then one of **41-50** per sitting, opening a solution only when your version passes the examples.

## J. Mastery checklist

- [ ] I can state the LIFO rule and name the five stack operations and what each returns.
- [ ] I can draw a stack after a sequence of pushes, pops and peeks, including popping an empty stack.
- [ ] I can write an array-based stack class that uses only `push` and `pop` on the end of the array.
- [ ] I can write a linked-list-based stack whose top is the head, and keep its `count` correct.
- [ ] I can explain why the top is the end of an array stack and the head of a linked stack.
- [ ] I can check balanced brackets of three kinds, and say what each failing case looks like.
- [ ] I can evaluate a postfix expression by hand and in code, with the operands in the right order.
- [ ] I can build undo and redo with two stacks and say when the redo stack must be emptied.
- [ ] I can explain the call stack, what a frame is, and what a stack overflow means.
- [ ] I can recognise the five patterns (reverse, match, undo, wait for a partner, save and restore) in a new problem.

## K. Revision

### Recap

A stack stores items so that the last one added is the first one removed. Its operations (`push`, `pop`, `peek`, `isEmpty`, `size`) are all O(1). It lives in an array (top at the end) or in a linked list (top at the head): the top is always the cheap end. Stacks suit "most recent unfinished thing first" problems: reversing, matching brackets, undo, postfix expressions and saving context while nested. The call stack that runs your functions is one too.

### Rules to remember

- LIFO: only the top is visible. Push and pop at the same end.
- Check `isEmpty()` before you pop or peek, and decide what "empty" means for the task.
- Array stack: `push` and `pop` only. Linked stack: the new node first points at the old head, and `count` changes with it.
- Matching: push the opener (or its index), pop it when the closer arrives, and finish with an emptiness check.
- Postfix: pop the right operand first, then the left, and push the result back.
- Undo: push the state you leave. Redo needs a second stack, and a new action empties it.
- Recursion uses the call stack; an explicit stack in a loop can do the same job.

### Self-test

1. What does LIFO stand for, and what does it mean for `pop`?

<details><summary>Answer</summary>

**L**ast **I**n, **F**irst **O**ut. `pop` returns the item that was pushed most recently and is still in the stack.

</details>

2. Why is the top the end of the array in an array stack, but the head in a linked stack?

<details><summary>Answer</summary>

Those are the cheap ends. An array adds and removes at its end without sliding other items, and a singly linked list adds and removes at its head without walking. Using the other end would cost O(n) per operation.

</details>

3. What is the difference between `peek` and `pop`?

<details><summary>Answer</summary>

`peek` returns the top item and leaves the stack unchanged. `pop` returns the top item and removes it, so the size drops by one.

</details>

4. After the loop over `'(()'`, what does `isBalanced` do, and why?

<details><summary>Answer</summary>

It returns `false`. Two openers were pushed and only one was popped, so one opener is still on the stack, and `stack.isEmpty()` is `false`.

</details>

5. Why does the call stack matter when you write a recursive function?

<details><summary>Answer</summary>

Every call pushes a frame (its parameters, variables and return place) and every return pops it. A recursion without a base case keeps pushing until the stack is full, and JavaScript throws `RangeError: Maximum call stack size exceeded`.

</details>

**Previous:** [Linked Lists](../03-linked-lists/lesson.md) · **Next:** [Queues and Deques](../05-queues-and-deques/lesson.md)
