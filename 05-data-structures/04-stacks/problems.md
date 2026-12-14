# Stacks: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Linked Lists](../03-linked-lists/lesson.md) and everything before it. Read the [Stacks lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Build a stack from an array (top at the end) and from a linked list (top at the head), and say what each operation costs.
- Use `push`, `pop`, `peek`, `isEmpty` and `size` correctly, including on an empty stack.
- Move, copy, swap and sort items using only the stack operations and a spare stack.
- Reverse text, stacks and linked lists with a stack, and undo and redo actions with one or two stacks.
- Check brackets and tags, find the exact place where they go wrong, and repair them.
- Evaluate postfix and ordinary arithmetic expressions, and convert between the two notations.
- Decode nested strings such as `2[a3[b]]` by saving and restoring context.
- Design small stack-based classes: min-stack, history with back and forward, bounded and shared stacks.
- Connect stacks to the call stack, and replace a recursion with a loop and your own stack.

## The concept in brief

A **stack** holds items so that the one added **last** is the one removed **first** (LIFO). You can only work at the **top**.

```text
push(x)   put x on top               pop()     remove the top and return it
peek()    look at the top            isEmpty() is the stack empty?
size()    how many items             (pop and peek on an empty stack give undefined)
```

A stack answers one question well: "what is the **most recent** thing that is still unfinished?" That is why it appears wherever things nest or can be undone: brackets, undo, Back buttons, function calls, calculators. It is stored in an array (top = last slot) or a linked list (top = head), and every operation is O(1).

## Syntax and important rules

```text
class names in this file     Stack (the kit below), ArrayStack, LinkedStack, ...
stackOf([1, 2, 3])           a stack built by pushing 1, then 2, then 3: so 3 is on top
stack.toArray()              the items from the TOP down: [3, 2, 1]
pop() / peek() when empty    return undefined, unless a problem says to throw an error
```

1. **Only the top is available.** Do not index into the middle. If you need something deeper, pop items onto a spare stack and put them back.
2. **Check `isEmpty()` before you rely on a `pop()` or `peek()`.**
3. **Popping reverses order.** Moving items from one stack to another reverses them; moving them back restores them.
4. **Array stacks use `push` and `pop` only.** Never `shift` or `unshift` (Problem 19 shows why).
5. **Linked stacks:** the new node points at the old head first; keep `count` in step.
6. **Finish with an emptiness question** in matching problems: leftover items mean unmatched things.
7. **Postfix operands:** the first pop is the right operand, the second is the left.
8. **Forbidden shortcuts.** Where a problem is about reversing or sorting with a stack, do not call `reverse` or `sort`. The stack operations are the skill being trained.

## Worked examples

### Worked Example 1: The largest value in a stack, without losing the stack

**Restate the task.** Return the largest number in a stack. Afterwards the stack must hold the same items in the same order. An empty stack has no largest number, so return `undefined`.

**Solve it by hand first.** A stack shows only its top, so to see every item you must remove items. Take items one by one from the stack `7 2 9 4` (top first), remembering the biggest so far, and drop each onto a **spare** stack: after four pops the original is empty and the spare holds `4 9 2 7`, top first, which is the **reverse** order. Now pop the spare back onto the original. Reversing twice restores the original order. The largest seen was `9`.

**Pseudocode.**

```text
spare = new empty stack; largest = nothing yet
while stack is not empty:
    item = pop from stack
    update largest if item is bigger (or if there is no largest yet)
    push item onto spare
while spare is not empty:
    push (pop from spare) onto stack
return largest
```

**Code, with its verified output.**

```js
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() {
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) {
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function largestInStack(stack) {
  const spare = new Stack();
  let largest;
  while (!stack.isEmpty()) {
    const item = stack.pop();
    if (largest === undefined || item > largest) {
      largest = item;
    }
    spare.push(item);
  }
  while (!spare.isEmpty()) {
    stack.push(spare.pop());
  }
  return largest;
}

const prices = stackOf([4, 9, 2, 7]);
console.log(largestInStack(prices));
console.log(prices.toArray().join(' '));
console.log(largestInStack(new Stack()));
```

```output
9
7 2 9 4
undefined
```

**Test.** The first line is the largest value. The second proves the order is unchanged (`7` still on top). The third is the empty stack. **Cost.** Every item is moved twice: O(n) time, and the spare stack takes O(n) auxiliary space.

### Worked Example 2: Where does this bracket close?

**Restate the task.** Given a text and the index of a `(` in it, return the index of its matching `)`, or `-1` if it is never closed.

**Solve it by hand first.** In `a(b(c)d)e`, the `(` at index 1 has to be closed by the `)` at index 7, not the one at index 5, because the `(` at index 3 is open in between. So remember the **index** of every open `(` on a stack. A `)` closes the newest one. When the index popped equals the index we were asked about, the current position is the answer. A character alone would not be enough: we need positions.

**Pseudocode.**

```text
openIndexes = new empty stack
for each position i in text:
    if text[i] is "(": push i
    else if text[i] is ")":
        if the stack is empty: return -1
        matched = pop
        if matched equals openIndex: return i
return -1
```

**Code, with its verified output.**

```js
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  isEmpty() { return this.items.length === 0; }
}

function findPartner(text, openIndex) {
  const openIndexes = new Stack();
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === '(') {
      openIndexes.push(index);
    } else if (text[index] === ')') {
      if (openIndexes.isEmpty()) {
        return -1;
      }
      const matched = openIndexes.pop();
      if (matched === openIndex) {
        return index;
      }
    }
  }
  return -1;
}

console.log(findPartner('a(b(c)d)e', 1));
console.log(findPartner('a(b(c)d)e', 3));
console.log(findPartner('a(b(c', 1));
```

```output
7
5
-1
```

**Test.** The outer pair (`7`), the inner pair (`5`) and a bracket that is never closed (`-1`). **Cost.** One pass: O(n) time, and the stack can hold up to O(n) indexes.

## How to use this file

1. **Set up once.** Create a practice file and paste the **Stack kit** at the top. Problems that say "uses the Stack kit" call it; problems about writing a class tell you the class to write. The kit is an array-based stack with a `toArray()` for tests and the helper `stackOf`.

   ```js
   const assert = require('node:assert/strict');

   // Array-based stack: the top is the END of the array.
   class Stack {
     constructor() {
       this.items = [];
     }

     push(value) {
       this.items.push(value);
     }

     pop() {
       return this.items.pop(); // undefined when the stack is empty
     }

     peek() {
       return this.items[this.items.length - 1];
     }

     isEmpty() {
       return this.items.length === 0;
     }

     size() {
       return this.items.length;
     }

     // For tests: the items from the top down, the order in which pop would return them.
     toArray() {
       const topFirst = [];
       for (let index = this.items.length - 1; index >= 0; index -= 1) {
         topFirst.push(this.items[index]);
       }
       return topFirst;
     }
   }

   // Test helper: pushes the values left to right, so the LAST value ends up on top.
   function stackOf(values) {
     const stack = new Stack();
     for (const value of values) {
       stack.push(value);
     }
     return stack;
   }
   ```

2. **Reading the notation.** `stackOf([1, 2, 3])` has `3` on top, and `toArray()` gives `[3, 2, 1]`. In examples, "stack `[3, 2, 1]`" always means **top first**. When a problem asks for a stack as output, compare `result.toArray()` with the expected array.
3. **Draw it.** Draw the stack after every operation of the example. Most bugs show up on paper first.
4. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
5. **Test the edges yourself:** empty stack, one item, a pop on an empty stack, input that ends with items still waiting.
6. **Compare with the solution** only after your version passes. In the solutions the kit is pasted in a compact one-line-per-method layout so that each block runs on its own.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic. Problems 31-40 are Intermediate. Problems 41-50 are Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Start an Array Stack | Beginner | `class`, `constructor`, `push`, `size`, `isEmpty` |
| 2 | Peek at the Top | Beginner | reading the last item without removing it |
| 3 | Pop the Top Item | Beginner | removing and returning the top; the empty stack |
| 4 | Replay the Commands | Beginner | running push and pop commands, reading the result |
| 5 | Reverse Text Using a Stack | Beginner | push everything, pop everything |
| 6 | Start a Linked Stack | Beginner | the head as the top, node linking, `count` |
| 7 | Linked Stack Peek and Pop | Beginner | moving the head, emptying the stack |
| 8 | Show the Stack Top to Bottom | Beginner | walking a linked stack without changing it |
| 9 | Throw on an Empty Pop | Beginner | underflow as an error |
| 10 | Drain a Stack | Beginner | popping in a loop until empty |
| 11 | Move the Top Item | Beginner | transferring between two stacks |
| 12 | Swap the Top Two | Beginner | pop, pop, push, push |
| 13 | Duplicate the Top | Beginner | peek then push, and falsy values |
| 14 | Pop Until a Value | Beginner | a destructive search loop |
| 15 | A Stack That Can Fill Up | Beginner | capacity and overflow |
| 16 | Read a Linked List Backwards | Beginner | a stack reads a one-way chain in reverse |
| 17 | Apply One Operator | Beginner | operand order in postfix |
| 18 | Factorial With Your Own Stack | Beginner | doing the call stack's job by hand |
| 19 | Fix the Queue-Like Pop | Beginner | using the same end for push and pop |
| 20 | Look at the Top Three | Beginner | pop, then push back in the right order |
| 21 | Brackets Inside Quotes | Basic | a stack plus a flag |
| 22 | Safe Postfix Calculator | Basic | validating operands, integer division |
| 23 | Reverse a Stack With Two Spares | Basic | each full move reverses the order |
| 24 | Undo a Bank Transaction | Basic | a history of actions, not snapshots |
| 25 | Browser Back Button | Basic | a stack of visited pages |
| 26 | Baseball Game Scores | Basic | interpreting commands on a stack |
| 27 | Simplify a File Path | Basic | parsing with a stack of names |
| 28 | Clear the Digits | Basic | removing the nearest earlier item |
| 29 | Copy a Stack in Order | Basic | two transfers restore the order |
| 30 | Insert Into a Sorted Stack | Basic | a spare stack to make room |
| 31 | A Stack That Knows Its Minimum | Intermediate | an O(1) minimum with a second stack |
| 32 | Undo and Redo a Shopping Cart | Intermediate | two stacks of inverse actions |
| 33 | Browser History With Forward | Intermediate | back and forward stacks, clearing the future |
| 34 | Check Matching HTML Tags | Intermediate | a tiny parser with a stack of names |
| 35 | Decode Single-Digit Repeats | Intermediate | saving and restoring context |
| 36 | Remove the Unmatched Brackets | Intermediate | a stack of indexes |
| 37 | Which Bracket Breaks It | Intermediate | reporting the exact error position |
| 38 | Calculator Without Parentheses | Intermediate | precedence with one stack of numbers |
| 39 | Could This Pop Order Happen | Intermediate | simulating pushes and pops |
| 40 | Count the Slides of a Front-Top Stack | Intermediate | counting the cost of the wrong end |
| 41 | Longest Valid Parentheses | Medium | a stack of indexes with a base marker |
| 42 | Decode Nested Repeats | Medium | multi-digit counts and trailing text |
| 43 | Reverse Inside Each Parentheses Pair | Medium | reversing nested segments |
| 44 | Sort a Stack With One Extra Stack | Medium | sorting by moving between stacks |
| 45 | Calculator With Parentheses | Medium | saving the running total at `(` |
| 46 | Infix to Postfix | Medium | an operator stack with precedence |
| 47 | Stack With Increment | Medium | a design with lazy updates |
| 48 | Two Stacks in One Array | Medium | sharing one fixed array |
| 49 | Deep Flatten Without Recursion | Medium | replacing the call stack with your own |
| 50 | Design a Linked Min Stack | Medium | nodes that carry the minimum |

## Problems

### Problem 01: Start an Array Stack

- **Difficulty:** Beginner
- **Concepts:** `class`, `constructor`, `this.items`, `push`, `size`, `isEmpty`
- **Problem description:** Begin your own stack class. `ArrayStack` keeps its items in an array called `items`, and the **top** of the stack is the **end** of that array. Write the constructor (an empty array), `push(value)` (put a value on top), `size()` (how many items) and `isEmpty()` (is there nothing stored?).
- **Input:** `push` receives any value. The other methods take nothing.
- **Output:** `push` returns nothing, `size()` returns a whole number, `isEmpty()` returns `true` or `false`.
- **Constraints:** Use an array and only `push` on it. Every `new ArrayStack()` must have its own `items`.
- **Example:**

  ```text
  const stack = new ArrayStack();
  stack.isEmpty()  -> true       stack.size() -> 0
  stack.push('a');  stack.push('b');
  stack.size()     -> 2          stack.isEmpty() -> false
  ```

- **Explanation:** A new stack has nothing in it. After two pushes it holds two items, and `'b'` (the newest) is the last slot of `items`, which is the top.
- **Hints:**
  - **Hint 1:** The constructor must create the storage. What type of value will `this.items` be?
  - **Hint 2:** The array's own `push` adds at the end, and the array's `length` counts the items.
  - **Hint 3:** `push`: append the value to `items`. `size`: return the length of `items`. `isEmpty`: compare that length with `0`.
- **Starter code:**

  ```js
  class ArrayStack {
    constructor() {
      // TODO: create this.items as an empty array (the top is its last item)
    }

    push(value) {
      // TODO: put value on top of the stack
    }

    size() {
      // TODO: return how many items are stored
    }

    isEmpty() {
      // TODO: return true when nothing is stored
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Peek at the Top

- **Difficulty:** Beginner
- **Concepts:** the top is the last index, `length - 1`, reading without removing
- **Problem description:** `peek()` shows the top item **without removing it**, like reading the pattern on the top plate. Add it to the stack class. An empty stack has no top item, so `peek()` returns `undefined` there.
- **Input:** `peek()` takes nothing.
- **Output:** The top value, or `undefined` for an empty stack. The stack must be unchanged afterwards.
- **Constraints:** Stored values may be `0`, `''` or `false`. Those are real items and must be returned as they are.
- **Example:**

  ```text
  const stack = new ArrayStack();
  stack.push('a'); stack.push('b'); stack.push('c');
  stack.peek()                 -> 'c'      (stack.size() is still 3)
  new ArrayStack().peek()      -> undefined
  ```

- **Explanation:** `'c'` was pushed last, so it is on top. Looking at it removes nothing, so the size stays `3`. A brand-new stack has no top.
- **Hints:**
  - **Hint 1:** In which slot of the array is the newest item?
  - **Hint 2:** The last slot has index `length - 1`. For an empty array that index would be `-1`, which holds nothing useful.
  - **Hint 3:** If the stack is empty, return `undefined`. Otherwise return the item at index `length - 1` and change nothing.
- **Starter code:**

  ```js
  class ArrayStack {
    constructor() {
      this.items = [];
    }

    push(value) {
      this.items.push(value);
    }

    size() {
      return this.items.length;
    }

    peek() {
      // TODO: return the top item without removing it (undefined when empty)
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Pop the Top Item

- **Difficulty:** Beginner
- **Concepts:** removing and returning the top, the empty stack
- **Problem description:** `pop()` takes the top item off the stack **and gives it back**. Unlike `peek`, the stack gets one item shorter. Popping an empty stack must not crash: it returns `undefined` and changes nothing.
- **Input:** `pop()` takes nothing.
- **Output:** The removed value, or `undefined` for an empty stack.
- **Constraints:** Use the end of the array as the top. Never `shift`.
- **Example:**

  ```text
  const stack = new ArrayStack();
  stack.push(1); stack.push(2); stack.push(3);
  stack.pop() -> 3     stack.pop() -> 2     stack.size() -> 1
  stack.pop() -> 1     stack.pop() -> undefined
  ```

- **Explanation:** Items leave in the reverse order of arrival: 3, then 2, then 1. The fourth pop finds nothing and answers `undefined`.
- **Hints:**
  - **Hint 1:** Which array method removes from the end and hands the item back?
  - **Hint 2:** That method already answers `undefined` for an empty array, but write the empty check anyway so the rule is visible.
  - **Hint 3:** If empty, return `undefined`. Otherwise remove the last item of `items` and return it.
- **Starter code:**

  ```js
  class ArrayStack {
    constructor() {
      this.items = [];
    }

    push(value) {
      this.items.push(value);
    }

    peek() {
      return this.items[this.items.length - 1];
    }

    size() {
      return this.items.length;
    }

    pop() {
      // TODO: remove and return the top item (undefined when empty)
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Replay the Commands

- **Difficulty:** Beginner
- **Concepts:** using a stack through its operations, reading a command list
- **Problem description:** A log recorded what someone did to a stack. Each command is an array: `['push', value]` puts `value` on top, and `['pop']` removes the top. Replay the log on a new stack and return what is left, **from the top down**. A `pop` on an empty stack does nothing.
- **Input:** `commands`: an array of commands, each `['push', value]` or `['pop']`.
- **Output:** An array of the remaining items, top first.
- **Constraints:** `0 <= commands.length <= 1000`. Uses the Stack kit.
- **Example:**

  ```text
  Input:  replayCommands([['push', 1], ['push', 2], ['push', 3], ['pop'], ['push', 9]])
  Output: [9, 2, 1]
  Input:  replayCommands([['pop'], ['push', 5]])
  Output: [5]
  ```

- **Explanation:** After three pushes the stack is `[3, 2, 1]`. The pop removes `3`, leaving `[2, 1]`, and `9` goes on top. In the second example the first `pop` finds an empty stack and is ignored.
- **Hints:**
  - **Hint 1:** The first item of each command, `command[0]`, names the operation.
  - **Hint 2:** Create one `Stack`, loop over the commands, and call `push` or `pop` on it.
  - **Hint 3:** For each command: if it is `'push'`, push `command[1]`; if it is `'pop'`, pop. At the end return `stack.toArray()`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function replayCommands(commands) {
    // TODO: apply every command to a new Stack, then return its items from the top down
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Reverse Text Using a Stack

- **Difficulty:** Beginner
- **Concepts:** LIFO reverses order, `for...of` over a string, building a string
- **Problem description:** Put every character of a text onto a stack, then take them all off again. Last in, first out means they come out in the opposite order, so the result is the reversed text. Build the answer in a string as you pop.
- **Input:** `text`: any string.
- **Output:** The characters of `text` in reverse order.
- **Constraints:** `0 <= text.length <= 10000`. Do not use `reverse`, `split` or a loop that counts backwards: the stack must do the reversing.
- **Example:**

  ```text
  Input:  reverseWithStack('stack')
  Output: 'kcats'
  Input:  reverseWithStack('')
  Output: ''
  ```

- **Explanation:** Pushing `s, t, a, c, k` leaves `k` on top. Popping gives `k, c, a, t, s`. The empty text pushes nothing and pops nothing.
- **Hints:**
  - **Hint 1:** Think of dealing cards onto a pile, then picking the pile up from the top.
  - **Hint 2:** Two loops: one to push every character, one that pops while the stack is not empty.
  - **Hint 3:** `for each char of text: push char`; then `result = ''` and `while stack is not empty: result = result + pop()`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function reverseWithStack(text) {
    // TODO: push every character, then pop them all into a result string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Start a Linked Stack

- **Difficulty:** Beginner
- **Concepts:** nodes, the head as the top, linking forward first, a `count`
- **Problem description:** Build the same stack out of nodes instead of an array. `LinkedStack` keeps `head`, the **top** node (`null` when empty), and a `count`. `push(value)` creates a node that **already points at the old top**, makes it the new head, and adds one to `count`. Also write `size()` and `isEmpty()`.
- **Input:** `push` receives any value.
- **Output:** `push` returns nothing, `size()` a whole number, `isEmpty()` a boolean.
- **Constraints:** No arrays. `ListNode` is given. Update `count` on every push.
- **Example:**

  ```text
  const stack = new LinkedStack();
  stack.push('a'); stack.push('b'); stack.push('c');
  stack.head.value                -> 'c'     (the newest item is the head)
  stack.head.next.value           -> 'b'
  stack.head.next.next.next       -> null    (the first item pushed ends the chain)
  stack.size() -> 3     stack.isEmpty() -> false
  ```

- **Explanation:** Each push puts a new node in front of the chain, so the chain reads newest to oldest: `c -> b -> a -> null`. The head is the top.
- **Hints:**
  - **Hint 1:** Where in a linked list is it cheap to add a node?
  - **Hint 2:** `new ListNode(value, this.head)` builds the node with its `next` already set to the old top.
  - **Hint 3:** `push`: `head = new node(value, next: head)`, then `count = count + 1`. `size` returns `count`. `isEmpty` asks whether `head` is `null`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  class LinkedStack {
    constructor() {
      // TODO: head starts as null (the top of the stack) and count starts at 0
    }

    push(value) {
      // TODO: new node pointing at the old head becomes the head; count grows by 1
    }

    size() {
      // TODO: return how many items are stored
    }

    isEmpty() {
      // TODO: true when there is no head node
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Linked Stack Peek and Pop

- **Difficulty:** Beginner
- **Concepts:** moving the head, the one-item stack, `count`
- **Problem description:** Give the linked stack its two reading operations. `peek()` returns the head's value without changing anything. `pop()` removes the head node and returns its value: the second node becomes the head, and `count` drops by one. For an empty stack both return `undefined`.
- **Input:** Neither method takes arguments.
- **Output:** The top value, or `undefined` when the stack is empty.
- **Constraints:** After popping the last item, `head` must be `null` and `size()` must be `0`.
- **Example:**

  ```text
  const stack = new LinkedStack();
  stack.push(10); stack.push(20);
  stack.peek() -> 20     stack.pop() -> 20     stack.pop() -> 10
  stack.pop()  -> undefined     stack.head -> null     stack.size() -> 0
  ```

- **Explanation:** The chain `20 -> 10` loses its head twice. After the second pop the head is `10.next`, which is `null`, so the stack is empty without any special code for that case.
- **Hints:**
  - **Hint 1:** Both methods need to ask first: is there a head at all?
  - **Hint 2:** In `pop`, remember the old head in a variable before you move `head`; you still need its value.
  - **Hint 3:** `pop`: if head is null return undefined; `removed = head`; `head = removed.next`; `count = count - 1`; return `removed.value`. `peek`: the same check, then return `head.value`.
- **Starter code:**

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

    size() {
      return this.count;
    }

    peek() {
      // TODO: return the top value without removing it (undefined when empty)
    }

    pop() {
      // TODO: remove the head node, return its value (undefined when empty)
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Show the Stack Top to Bottom

- **Difficulty:** Beginner
- **Concepts:** walking a linked stack with `current`, building an array, not changing the stack
- **Problem description:** To check your linked stack you need to see everything in it. Write `toArray()`, which returns the values from the top down by **walking** the nodes from the head. Do not pop: the stack must be unchanged afterwards.
- **Input:** `toArray()` takes no arguments.
- **Output:** An array of the stored values, top first. `[]` for an empty stack.
- **Constraints:** `0 <= items <= 10000`. Walk with `current`; do not use `pop`.
- **Example:**

  ```text
  const stack = new LinkedStack();
  stack.push(1); stack.push(2); stack.push(3);
  stack.toArray() -> [3, 2, 1]
  new LinkedStack().toArray() -> []
  ```

- **Explanation:** The head holds `3`, then `2`, then `1`, so a walk from the head meets them in that order.
- **Hints:**
  - **Hint 1:** You saw this walk in the Linked Lists lesson.
  - **Hint 2:** Keep a finger `current` that starts at the head and moves along `next` until it is `null`.
  - **Hint 3:** `values = []`; `current = head`; `while current is not null: push current.value into values; current = current.next`; return `values`.
- **Starter code:**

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

    toArray() {
      // TODO: walk from the head and return the values, top first
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Throw on an Empty Pop

- **Difficulty:** Beginner
- **Concepts:** underflow, `throw`, `RangeError`, `assert.throws`
- **Problem description:** Returning `undefined` for an empty pop can hide a bug: the program carries on with a missing value. A **strict** stack fails loudly instead. In `StrictStack`, `pop()` and `peek()` must throw `new RangeError('stack is empty')` when there is nothing to return. Everything else works as before.
- **Input:** Neither method takes arguments.
- **Output:** The top value, or a thrown `RangeError` with the message `stack is empty`.
- **Constraints:** `isEmpty()` must stay available so callers can check first. A failed `pop` must not change the stack.
- **Example:**

  ```text
  const stack = new StrictStack();
  stack.push(5);
  stack.peek() -> 5     stack.pop() -> 5
  stack.pop()  -> throws RangeError: stack is empty
  stack.peek() -> throws RangeError: stack is empty
  ```

- **Explanation:** The first `pop` succeeds. The stack is now empty, so the next `pop` and `peek` have nothing to return and throw.
- **Hints:**
  - **Hint 1:** The Error Handling lesson showed how to raise an error yourself.
  - **Hint 2:** Test `this.isEmpty()` at the top of each method, and throw before touching the array.
  - **Hint 3:** `pop`: if empty, throw a RangeError with the message; otherwise remove and return the last item. `peek`: the same check, then read the last item.
- **Starter code:**

  ```js
  class StrictStack {
    constructor() {
      this.items = [];
    }

    push(value) {
      this.items.push(value);
    }

    isEmpty() {
      return this.items.length === 0;
    }

    pop() {
      // TODO: throw new RangeError('stack is empty') when empty, else remove and return the top
    }

    peek() {
      // TODO: throw new RangeError('stack is empty') when empty, else return the top
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Drain a Stack

- **Difficulty:** Beginner
- **Concepts:** `while (!stack.isEmpty())`, popping in a loop, using a stack from outside
- **Problem description:** Write a function that empties a stack and returns the removed items in the order they came off. It is the loop you need whenever you must process everything in a stack, so make sure it ends: each pass must remove an item.
- **Input:** `stack`: a stack from the kit (possibly empty).
- **Output:** An array of the popped values, in popping order (top first). The stack is empty afterwards.
- **Constraints:** Uses the Stack kit. Use only `isEmpty` and `pop`.
- **Example:**

  ```text
  Input:  drainStack(stackOf([1, 2, 3]))
  Output: [3, 2, 1]        (and the stack is now empty)
  Input:  drainStack(stackOf([]))
  Output: []
  ```

- **Explanation:** `3` is on top, so it comes off first. The loop stops when `isEmpty()` becomes `true`.
- **Hints:**
  - **Hint 1:** You do not know in advance how many items there are. Which loop fits?
  - **Hint 2:** `while (!stack.isEmpty())` keeps going until nothing is left; `peek` alone would never end it.
  - **Hint 3:** `removed = []`; `while the stack is not empty: push pop() into removed`; return `removed`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function drainStack(stack) {
    // TODO: pop everything, returning the values in the order they were popped
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Move the Top Item

- **Difficulty:** Beginner
- **Concepts:** `pop` from one stack, `push` onto another, guarding the empty source
- **Problem description:** Moving a plate from one pile to another is the basic move of every "temporary stack" trick. Write `moveTopItem(fromStack, toStack)`. It removes the top item of `fromStack` and puts it on top of `toStack`, and answers whether it moved something. If `fromStack` is empty, nothing happens and the answer is `false`.
- **Input:** `fromStack` and `toStack`: stacks from the kit.
- **Output:** `true` if an item was moved, otherwise `false`.
- **Constraints:** Use only `isEmpty`, `pop` and `push`. Never push `undefined` onto `toStack`.
- **Example:**

  ```text
  from = stackOf([1, 2, 3])   (top first: [3, 2, 1])      to = stackOf([9])
  Input:  moveTopItem(from, to)
  Output: true       from is now [2, 1]       to is now [3, 9]
  Input:  moveTopItem(stackOf([]), to)
  Output: false      to is unchanged
  ```

- **Explanation:** `3` leaves the first stack and lands on top of the second. An empty source has nothing to move, and popping it would hand `undefined` to `push`, so the guard comes first.
- **Hints:**
  - **Hint 1:** What would `toStack.push(fromStack.pop())` do when `fromStack` is empty?
  - **Hint 2:** Ask `fromStack.isEmpty()` before you pop.
  - **Hint 3:** If the source is empty return `false`. Otherwise push the popped item onto the target and return `true`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function moveTopItem(fromStack, toStack) {
    // TODO: move one item from the top of fromStack onto toStack; return whether it moved
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Swap the Top Two

- **Difficulty:** Beginner
- **Concepts:** two pops, two pushes, popping reverses order
- **Problem description:** Exchange the top two items of a stack. This is the `SWAP` instruction of small calculators. If the stack has fewer than two items, change nothing and return `false`; otherwise swap and return `true`.
- **Input:** `stack`: a stack from the kit.
- **Output:** `true` if the top two were swapped, otherwise `false`.
- **Constraints:** Use only stack operations (no `items`). Items below the top two must not move.
- **Example:**

  ```text
  Input:  swapTopTwo(stackOf([1, 2, 3]))      (top first: [3, 2, 1])
  Output: true      the stack is now [2, 3, 1]
  Input:  swapTopTwo(stackOf([7]))
  Output: false     the stack is still [7]
  ```

- **Explanation:** `3` and `2` trade places and `1` stays at the bottom. With one item there is nothing to swap with.
- **Hints:**
  - **Hint 1:** Take both items off, then think about which one should go back on first.
  - **Hint 2:** The item that was on top must end up **second**, so it has to be pushed back **before** the other one.
  - **Hint 3:** If `size() < 2` return `false`; `first = pop`, `second = pop`; push `first`, then push `second`; return `true`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function swapTopTwo(stack) {
    // TODO: swap the two top items; return false (and change nothing) if there are fewer than two
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Duplicate the Top

- **Difficulty:** Beginner
- **Concepts:** `peek` then `push`, falsy values are real values
- **Problem description:** Put a copy of the top item on top of the stack (the `DUP` instruction). Return `true` if you duplicated something and `false` if the stack was empty. Be careful with items such as `0`, `''` and `false`: they are perfectly good items and must be duplicated too.
- **Input:** `stack`: a stack from the kit.
- **Output:** `true` or `false`. The stack gets one item longer when the answer is `true`.
- **Constraints:** Decide "empty or not" with `isEmpty()`, not by looking at the value you peeked.
- **Example:**

  ```text
  Input:  duplicateTop(stackOf([1, 2]))      (top first: [2, 1])
  Output: true      the stack is now [2, 2, 1]
  Input:  duplicateTop(stackOf([0]))
  Output: true      the stack is now [0, 0]
  Input:  duplicateTop(stackOf([]))
  Output: false
  ```

- **Explanation:** `peek` reads the top without removing it, and pushing that value adds the copy. The `0` case shows why truthiness is the wrong test: `0` is falsy but is still an item.
- **Hints:**
  - **Hint 1:** Which operation reads the top without removing it?
  - **Hint 2:** Do not write `if (stack.peek())`; ask the stack whether it is empty.
  - **Hint 3:** If `isEmpty()` return `false`; otherwise `push(peek())` and return `true`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function duplicateTop(stack) {
    // TODO: push a copy of the top item; return false if the stack is empty
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Pop Until a Value

- **Difficulty:** Beginner
- **Concepts:** a loop that stops at a condition, `peek` to decide, `pop` to act
- **Problem description:** Remove items from the top until the top item equals `target`, and leave `target` where it is. Return how many items you removed. If `target` is not in the stack at all, you will have removed everything: then return `-1` (popping cannot be undone, which is why real code often searches a copy).
- **Input:** `stack`: a stack from the kit; `target`: the value to stop at.
- **Output:** The number of removed items, or `-1` if `target` was not found (the stack is then empty).
- **Constraints:** Compare with `===`. Use only stack operations.
- **Example:**

  ```text
  Input:  popUntil(stackOf([5, 8, 3, 1]), 8)     (top first: [1, 3, 8, 5])
  Output: 2      the stack is now [8, 5]
  Input:  popUntil(stackOf([4]), 4)
  Output: 0      nothing was removed
  Input:  popUntil(stackOf([1, 2]), 9)
  Output: -1     the stack is now empty
  ```

- **Explanation:** `1` and `3` are above `8`, so two items are removed and `8` becomes the top. In the last example `9` never appears, so the loop runs the stack empty.
- **Hints:**
  - **Hint 1:** There are two reasons to stop looping. Name them.
  - **Hint 2:** Keep going while the stack is not empty **and** the top is not `target`; count each pop.
  - **Hint 3:** `removed = 0`; `while not empty and peek is not target: pop; removed = removed + 1`. Afterwards, if the stack is empty return `-1`, else return `removed`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function popUntil(stack, target) {
    // TODO: pop until the top equals target; return how many were removed, or -1 if never found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: A Stack That Can Fill Up

- **Difficulty:** Beginner
- **Concepts:** capacity, overflow, a method that reports success
- **Problem description:** Real stacks often have a fixed size: a call stack runs out of room, and a parking pile holds only so many plates. Write `BoundedStack` with a `capacity`. `push(value)` adds the value and returns `true` if there is room; when the stack is **full** it changes nothing and returns `false` (an **overflow**). Also write `isFull()`.
- **Input:** The constructor receives `capacity`, a whole number `>= 0`. `push` receives any value.
- **Output:** `push` returns `true` or `false`; `isFull()` returns a boolean; `size()` and `pop()` are provided.
- **Constraints:** A stack with capacity `0` is always full.
- **Example:**

  ```text
  const stack = new BoundedStack(2);
  stack.push('a') -> true      stack.push('b') -> true
  stack.push('c') -> false     stack.isFull() -> true     stack.size() -> 2
  stack.pop() -> 'b'           stack.push('c') -> true
  ```

- **Explanation:** The third push is refused because two items already fill the stack. After a pop there is room again.
- **Hints:**
  - **Hint 1:** The class must remember the limit it was created with.
  - **Hint 2:** "Full" means the number of items has reached the capacity.
  - **Hint 3:** `push`: if full, return `false`; otherwise add the value and return `true`. `isFull`: compare the length of `items` with `capacity`.
- **Starter code:**

  ```js
  class BoundedStack {
    constructor(capacity) {
      // TODO: remember the capacity and create the empty items array
    }

    push(value) {
      // TODO: return false if the stack is full, otherwise add the value and return true
    }

    isFull() {
      // TODO: true when size() has reached the capacity
    }

    pop() {
      return this.items.pop();
    }

    size() {
      return this.items.length;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Read a Linked List Backwards

- **Difficulty:** Beginner
- **Concepts:** a stack reading a one-way chain in reverse, walking a linked list
- **Problem description:** A singly linked list only has `next` arrows, so you can walk it from the first node to the last but never back. A stack can read it backwards: walk forward and push every value, then pop them all. The value pushed last comes off first. Write `valuesBackwards(head)`, which returns the values from the **last node to the first**. The list itself must not change (do not turn any arrows around).
- **Input:** `head`: the first node of a chain of `ListNode`s, or `null` for an empty list. A list such as `1 -> 2 -> 3 -> null` has three nodes holding `1`, `2` and `3`.
- **Output:** An array of the values, last node first.
- **Constraints:** `0 <= nodes <= 10000`. Uses the Stack kit.
- **Example:**

  ```text
  Input:  valuesBackwards(1 -> 2 -> 3 -> null)
  Output: [3, 2, 1]
  Input:  valuesBackwards(null)
  Output: []
  ```

- **Explanation:** Walking forward pushes `1`, then `2`, then `3`, so `3` is on top. Popping gives `3, 2, 1`. For the empty list the walk never starts and nothing is popped.
- **Hints:**
  - **Hint 1:** Which end of the list can you reach first, and which value do you want first in the answer?
  - **Hint 2:** Two loops: a walk with `current` that pushes each value, then a loop that pops while the stack is not empty.
  - **Hint 3:** `current = head`; `while current is not null: push current.value; current = current.next`. Then `backwards = []` and `while the stack is not empty: add pop() to backwards`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function valuesBackwards(head) {
    // TODO: walk the list pushing every value, then pop them all into an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Apply One Operator

- **Difficulty:** Beginner
- **Concepts:** two pops, the right operand comes off first, pushing the result back
- **Problem description:** A postfix calculator keeps its numbers on a stack. When it meets an operator it takes the **two top numbers**, combines them and puts the result back. Write `applyOperator(stack, operator)` for `'+'`, `'-'`, `'*'` and `'/'`. The number popped **first** is the **right** operand and the one popped second is the **left** one, so `-` and `/` come out right. If the stack has fewer than two numbers, change nothing and return `false`.
- **Input:** `stack`: a stack of numbers from the kit; `operator`: one of the four strings.
- **Output:** `true` if the operator was applied, otherwise `false`.
- **Constraints:** Division is ordinary JavaScript division. Check the size before popping.
- **Example:**

  ```text
  Input:  applyOperator(stackOf([8, 2]), '-')      (top first: [2, 8])
  Output: true     the stack is now [6]        (8 - 2)
  Input:  applyOperator(stackOf([2, 8]), '-')
  Output: true     the stack is now [-6]       (2 - 8)
  Input:  applyOperator(stackOf([7]), '+')
  Output: false    the stack is still [7]
  ```

- **Explanation:** In the first stack `2` is on top, so it is the right operand: `8 - 2 = 6`. In the second, `8` is on top and the answer is `2 - 8 = -6`.
- **Hints:**
  - **Hint 1:** Which number was pushed later, the left operand or the right one?
  - **Hint 2:** Name the variables as you pop: `right` first, then `left`.
  - **Hint 3:** If `size() < 2` return `false`. `right = pop`, `left = pop`; compute `left operator right` with a chain of `if` tests on the operator; push the result; return `true`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function applyOperator(stack, operator) {
    // TODO: pop right, pop left, push (left operator right); false if fewer than two numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Factorial With Your Own Stack

- **Difficulty:** Beginner
- **Concepts:** the call stack done by hand, pending work, unwinding
- **Problem description:** The recursive `factorial(n)` returns `1` for `n = 0`, and otherwise `n * factorial(n - 1)`. While `factorial(3)` runs down to its base case, three multiplications are **waiting** (by 3, by 2 and by 1): one per frame on the call stack, newest on top. Do the call stack's job yourself, in a loop. Push the waiting numbers `n, n - 1, ..., 1` so that `1` ends on top. Then start from the base answer `1` and pop them one at a time, multiplying the result by each. No recursion.
- **Input:** `n`: a whole number, `0 <= n <= 15`.
- **Output:** `n` factorial, the product `1 * 2 * ... * n` (and `1` for `0`).
- **Constraints:** Uses the Stack kit. The stack should hold `n` waiting numbers at its fullest.
- **Example:**

  ```text
  Input:  factorialWithStack(4)
  Output: 24
  Input:  factorialWithStack(1)
  Output: 1
  Input:  factorialWithStack(0)
  Output: 1
  ```

- **Explanation:** For `4` the stack holds `1, 2, 3, 4` from the top down. The result starts at `1` (the base case) and becomes `1`, `2`, `6`, `24` as the waiting multiplications are popped, in the order real calls would return. For `0` nothing is waiting.
- **Hints:**
  - **Hint 1:** When the base case returns, which waiting call finishes first: the one for `1` or the one for `n`?
  - **Hint 2:** The call that started last finishes first, so it must be pushed last. Push `n` first and `1` last.
  - **Hint 3:** `for k from n down to 1: push k`; `result = 1`; `while the stack is not empty: result = result * pop()`; return `result`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function factorialWithStack(n) {
    // TODO: push the waiting numbers n .. 1, then pop them and multiply, starting from 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Queue-Like Pop

- **Difficulty:** Beginner
- **Concepts:** push and pop must use the **same end**, why the front is the wrong end
- **Problem description:** A classmate wrote a stack class, but it returns items in the wrong order: after pushing `1, 2, 3`, the pops give `1, 2, 3` instead of `3, 2, 1`, and `peek` disagrees with `pop`. The bug is in `pop`, which removes from the **front** of the array while `push` adds at the **end**. That makes a first-in, first-out queue, and `shift` also slides every remaining item. Fix `FixedStack` so that `push`, `pop` and `peek` all use the end of the array.
- **Input:** `push(value)`, `pop()`, `peek()`, `size()` as in any stack.
- **Output:** `pop` and `peek` return the **newest** item, or `undefined` when empty.
- **Constraints:** Do not use `shift` or `unshift`. Change only what is wrong.
- **Example:**

  ```text
  const stack = new FixedStack();
  stack.push(1); stack.push(2); stack.push(3);
  stack.peek() -> 3       stack.pop() -> 3       stack.pop() -> 2
  stack.size() -> 1       stack.pop() -> 1       stack.pop() -> undefined
  ```

- **Explanation:** With the bug, the first `pop` would return `1`, the oldest item, while `peek` shows `3`. After the fix both talk about the same end.
- **Hints:**
  - **Hint 1:** Compare the line in `push` with the line in `pop`. Which end does each use?
  - **Hint 2:** `peek` already looks at the end. `pop` should remove the item `peek` shows.
  - **Hint 3:** Replace the front-removing call in `pop` with the call that removes the last item of the array and returns it.
- **Starter code:**

  ```js
  class FixedStack {
    constructor() {
      this.items = [];
    }

    push(value) {
      this.items.push(value);
    }

    pop() {
      // TODO: this removes from the FRONT (wrong end); make it remove the newest item
      return this.items.shift();
    }

    peek() {
      return this.items[this.items.length - 1];
    }

    size() {
      return this.items.length;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Look at the Top Three

- **Difficulty:** Beginner
- **Concepts:** a stack hides everything but the top, restoring order after popping
- **Problem description:** A stack shows only its top, so to see the top **three** items you must take them off, and then you must put them back **in the original order**. Write `topThree(stack)`, which returns the top (up to) three values, newest first, and leaves the stack exactly as it was.
- **Input:** `stack`: a stack from the kit.
- **Output:** An array with the top three values, top first. Fewer if the stack has fewer items.
- **Constraints:** Use only stack operations plus one array to hold the removed items. The stack must be identical afterwards.
- **Example:**

  ```text
  Input:  topThree(stackOf([1, 2, 3, 4, 5]))      (top first: [5, 4, 3, 2, 1])
  Output: [5, 4, 3]       the stack is still [5, 4, 3, 2, 1]
  Input:  topThree(stackOf([7, 8]))
  Output: [8, 7]
  Input:  topThree(stackOf([]))
  Output: []
  ```

- **Explanation:** Popping three items gives `5, 4, 3`. To restore the stack, push `3` back first, then `4`, then `5`, so that `5` is on top again.
- **Hints:**
  - **Hint 1:** Popping reverses order. What must you do to undo that reversal when putting items back?
  - **Hint 2:** Remove items while you have fewer than three **and** the stack is not empty.
  - **Hint 3:** Pop up to three items into an array `taken`. Then push them back starting from the **last** one removed and ending with the first one removed. Return `taken`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function topThree(stack) {
    // TODO: pop up to three items, push them back in the original order, return them top first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Brackets Inside Quotes

- **Difficulty:** Basic
- **Concepts:** a stack plus a flag, matching three bracket kinds, ignoring quoted text
- **Problem description:** A bracket inside a quoted string is just text: in `print("(")` the `(` after `print` is closed by the final `)`, and the `(` between the quotes does not count. Write `isBalancedOutsideQuotes(text)` for brackets `()`, `[]` and `{}`. Every `"` starts or ends a quoted part, and everything between two quotes is ignored. The text is balanced when every bracket outside quotes is closed by the right kind, in the right order.
- **Input:** `text`: a string. Its double quotes come in pairs and there are no escaped quotes.
- **Output:** `true` if balanced, otherwise `false`.
- **Constraints:** `0 <= text.length <= 10000`. One stack for the openers and one boolean flag for "inside quotes".
- **Example:**

  ```text
  Input:  isBalancedOutsideQuotes('print("(")')
  Output: true
  Input:  isBalancedOutsideQuotes('f("a" + [1, (2)])')
  Output: true
  Input:  isBalancedOutsideQuotes('")"(')
  Output: false
  ```

- **Explanation:** In the first text the quoted `(` is skipped, so only the outer pair counts. In the third text the quoted `)` is skipped, and the `(` at the end is never closed.
- **Hints:**
  - **Hint 1:** A quote does not belong to any bracket; it switches a mode on and off.
  - **Hint 2:** Keep `insideQuotes`, flip it on every `"`, and skip every other character while it is `true`.
  - **Hint 3:** For each character: if it is `"`, flip the flag; else if the flag is on, skip it; else do the usual bracket matching (push openers, pop and compare for closers). Return whether the stack is empty.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function isBalancedOutsideQuotes(text) {
    // TODO: match (), [] and {} but ignore everything between double quotes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Safe Postfix Calculator

- **Difficulty:** Basic
- **Concepts:** evaluating postfix, invalid input handling, integer division
- **Problem description:** Evaluate a postfix expression given as an array of tokens, without ever crashing. Tokens are integers written as strings (possibly negative, like `'-3'`) or one of `'+'`, `'-'`, `'*'`, `'/'`. Division **truncates toward zero** (`7 / -2` is `-3`). Return `null` for an invalid expression: an operator without two numbers, a division by zero, or a finished expression that does not leave exactly one number (including an empty list).
- **Input:** `tokens`: an array of strings.
- **Output:** The result as a number, or `null` if the expression is invalid. Never return `-0`.
- **Constraints:** `0 <= tokens.length <= 1000`. Use `Math.trunc` for the division.
- **Example:**

  ```text
  Input:  evaluatePostfixSafely(['4', '13', '5', '/', '+'])
  Output: 6          (13 / 5 is 2, and 4 + 2 is 6)
  Input:  evaluatePostfixSafely(['7', '-2', '/'])
  Output: -3
  Input:  evaluatePostfixSafely(['1', '+'])
  Output: null       (the + has only one number)
  Input:  evaluatePostfixSafely(['1', '2'])
  Output: null       (two numbers are left over)
  ```

- **Explanation:** The first expression is `4 + (13 / 5)` with the quotient truncated. The last two are invalid: one runs out of numbers, the other leaves a number nobody used.
- **Hints:**
  - **Hint 1:** There are three ways an expression can be invalid. Which one is detected while reading, and which one only at the end?
  - **Hint 2:** Check the stack size before each operator, test the divisor before dividing, and test the size again after the loop.
  - **Hint 3:** For an operator: if `size < 2` return `null`; pop `right` then `left`; for `/` return `null` if `right` is `0`, else use `Math.trunc(left / right)`. After the loop return the one remaining number, or `null` if the size is not exactly `1`. Replace a result of `-0` by `0`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function evaluatePostfixSafely(tokens) {
    // TODO: evaluate the tokens with a stack; return null for any invalid expression
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Reverse a Stack With Two Spares

- **Difficulty:** Basic
- **Concepts:** every transfer reverses the order, an odd number of transfers, no peeking inside
- **Problem description:** Reverse the items of a stack **in place**: the old bottom item must end up on top. You may not look inside the stack or copy it to an array, only use stack operations on it and on **two spare stacks**. Every time you move all the items from one stack to another, their order is reversed. So think about how many full moves are needed to finish with the original stack holding the items in reverse order.
- **Input:** `stack`: a stack from the kit (possibly empty).
- **Output:** Nothing. The same stack now has its items in the opposite order.
- **Constraints:** Use only `isEmpty`, `pop` and `push`, plus two extra `Stack` objects.
- **Example:**

  ```text
  Input:  reverseStack(stackOf([1, 2, 3]))        (top first: [3, 2, 1])
  Output: the stack is now [1, 2, 3]       (1 on top)
  Input:  reverseStack(stackOf([]))
  Output: the stack stays empty
  ```

- **Explanation:** Moving everything from the stack to the first spare reverses it (`[1, 2, 3]` on the spare). Moving that to the second spare reverses it back (`[3, 2, 1]`). Moving it onto the original stack reverses it a third time, giving `[1, 2, 3]`. Two moves would only restore the original order, which is why three are needed.
- **Hints:**
  - **Hint 1:** What happens to the order after one move of all items? After two?
  - **Hint 2:** You need an **odd** number of moves, and the last move must end on the original stack.
  - **Hint 3:** Move everything from `stack` to `first`; then everything from `first` to `second`; then everything from `second` back to `stack`. Each move is `while the source is not empty: push pop(source) onto the target`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function reverseStack(stack) {
    // TODO: reverse the stack in place using two spare Stacks and no arrays
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Undo a Bank Transaction

- **Difficulty:** Basic
- **Concepts:** a history of **actions** (not snapshots), undoing by applying the opposite
- **Problem description:** A bank account supports `deposit(amount)` and `withdraw(amount)`. A withdrawal larger than the balance is refused: it returns `false` and changes nothing, including the history. Every successful transaction is recorded on a stack. `undo()` takes the newest recorded transaction off the stack and **applies its opposite**: it subtracts a deposit, and adds back a withdrawal. It returns `true`, or `false` if there is nothing to undo.
- **Input:** `deposit` and `withdraw` receive a positive number; `undo()` takes nothing.
- **Output:** `withdraw` and `undo` return booleans. The current amount is in the property `balance`, starting at `0`.
- **Constraints:** Store small objects such as `{ kind: 'deposit', amount: 50 }` on the stack, not copies of the balance. Uses the Stack kit.
- **Example:**

  ```text
  const account = new Account();
  account.deposit(50);   account.withdraw(20) -> true      balance 30
  account.withdraw(100)  -> false                          balance 30
  account.undo() -> true                                   balance 50
  account.undo() -> true                                   balance 0
  account.undo() -> false
  ```

- **Explanation:** The refused withdrawal never entered the history, so the first `undo` reverses the successful `withdraw(20)`, and the second reverses the deposit.
- **Hints:**
  - **Hint 1:** What must the history remember so that an action can be reversed later?
  - **Hint 2:** Remember the kind of action and its amount. Record only actions that succeeded.
  - **Hint 3:** `undo`: if the history is empty return `false`; pop the last record; if its kind is `'deposit'` subtract the amount, otherwise add it; return `true`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  class Account {
    constructor() {
      // TODO: balance starts at 0; history is a new Stack of { kind, amount } records
    }

    deposit(amount) {
      // TODO: add to the balance and record the action
    }

    withdraw(amount) {
      // TODO: refuse (return false) if amount > balance; otherwise subtract, record, return true
    }

    undo() {
      // TODO: reverse the newest recorded action; return false if there is none
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Browser Back Button

- **Difficulty:** Basic
- **Concepts:** a stack of visited pages, the current page is not on the stack
- **Problem description:** Model a browser's Back button. `new BackHistory(homePage)` starts on `homePage`. `visit(page)` moves to a new page and remembers the page you left. `back()` returns to the page you left most recently and answers which page you are on now; if there is no earlier page it stays where it is. `currentPage()` says where you are.
- **Input:** `homePage` and `page` are strings.
- **Output:** `back()` and `currentPage()` return the current page as a string.
- **Constraints:** Keep the pages you left on a Stack; the current page is a separate variable. Uses the Stack kit.
- **Example:**

  ```text
  const browser = new BackHistory('home');
  browser.visit('news');  browser.visit('sport');
  browser.currentPage() -> 'sport'
  browser.back() -> 'news'     browser.back() -> 'home'     browser.back() -> 'home'
  ```

- **Explanation:** Each `visit` pushes the page you were on. `back` pops the newest one and makes it current. With nothing left to pop, `back` changes nothing.
- **Hints:**
  - **Hint 1:** Which pages must Back be able to return to, and in what order?
  - **Hint 2:** On `visit`, push the **current** page before replacing it.
  - **Hint 3:** `visit(page)`: push `current`, then `current = page`. `back()`: if the stack is not empty, `current = pop()`; return `current`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  class BackHistory {
    constructor(homePage) {
      // TODO: remember the current page and create a Stack for the pages you left
    }

    visit(page) {
      // TODO: remember the page you leave, then move to page
    }

    back() {
      // TODO: go to the most recently left page if there is one; return the current page
    }

    currentPage() {
      // TODO: return the current page
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Baseball Game Scores

- **Difficulty:** Basic
- **Concepts:** interpreting commands on a stack, looking at the last two scores
- **Problem description:** You keep the score of a game on a stack of **recorded scores**. You receive a list of operations, each a string: an integer such as `'5'` or `'-2'` records that score; `'C'` cancels the previous score (removes it); `'D'` records **double** the previous score; `'+'` records the **sum of the previous two** scores. Return the sum of all scores still recorded at the end.
- **Input:** `operations`: an array of strings. Every operation is valid (for example `'D'` always has a previous score).
- **Output:** The total of the remaining scores.
- **Constraints:** `1 <= operations.length <= 1000`. Uses the Stack kit.
- **Example:**

  ```text
  Input:  totalBaseballScore(['5', '2', 'C', 'D', '+'])
  Output: 30
  Input:  totalBaseballScore(['5', '-2', '4', 'C', 'D', '9', '+', '+'])
  Output: 27
  ```

- **Explanation:** First example: record 5, record 2, cancel the 2 (stack `[5]`), `D` records 10 (`[5, 10]`), `+` records `5 + 10 = 15`. The total is `5 + 10 + 15 = 30`.
- **Hints:**
  - **Hint 1:** Which score does every operation look at: the newest one, or the oldest?
  - **Hint 2:** `'+'` needs the top two scores, but must not lose them. Pop the top, peek at the next, then push the top back.
  - **Hint 3:** For `'+'`: `last = pop`; `beforeLast = peek`; push `last`; push `last + beforeLast`. `'D'`: push twice the `peek`. `'C'`: pop. Otherwise push `Number(operation)`. At the end add up everything by popping.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function totalBaseballScore(operations) {
    // TODO: keep the recorded scores on a Stack and return their sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Simplify a File Path

- **Difficulty:** Basic
- **Concepts:** a simple parser, a stack of folder names, `'.'` and `'..'`
- **Problem description:** Turn a messy absolute file path into its **canonical** form. In a path, `.` means "this folder" (ignore it), `..` means "go up one folder" (remove the last folder, but at the root stay at the root), and several slashes in a row count as one. The result starts with one `/`, has no trailing `/` (except the root path `/` itself) and contains no `.` or `..`. Treat the folder names as a stack: a name is pushed, `..` pops.
- **Input:** `path`: a string that starts with `/`. Names are letters, digits, dots and underscores (so `...` is an ordinary name).
- **Output:** The canonical path.
- **Constraints:** `1 <= path.length <= 3000`. A plain array used with `push`, `pop` and `length` is a fine stack here.
- **Example:**

  ```text
  Input:  simplifyPath('/a/./b/../../c/')
  Output: '/c'
  Input:  simplifyPath('/home//foo/')
  Output: '/home/foo'
  Input:  simplifyPath('/../')
  Output: '/'
  ```

- **Explanation:** In the first path, `a` and `b` are entered, the first `..` leaves `b`, the second leaves `a`, and `c` is entered. In the last path there is nothing to go up from, so the stack stays empty and the answer is the root.
- **Hints:**
  - **Hint 1:** Cut the path at every `/`. Which pieces carry no information?
  - **Hint 2:** Skip empty pieces and `'.'`; for `'..'` pop if the stack is not empty; push any other name.
  - **Hint 3:** After the loop, join the names (bottom to top) with `/` and put one `/` in front. An empty stack gives just `/`.
- **Starter code:**

  ```js
  function simplifyPath(path) {
    // TODO: split on '/', keep folder names on a stack (an array), and rebuild the path
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Clear the Digits

- **Difficulty:** Basic
- **Concepts:** removing the nearest earlier item, a stack that is also the answer
- **Problem description:** Every digit in a text acts like a backspace for letters: it deletes itself **and** the closest non-digit character to its left. Repeat for every digit and return what is left. A stack of surviving characters solves it in one pass: a digit pops the last survivor, and any other character is pushed.
- **Input:** `text`: lowercase letters and digits. It is built so that every digit has a non-digit character to its left at the moment it is processed.
- **Output:** The text without any digits and without the characters they deleted.
- **Constraints:** `0 <= text.length <= 100000`. One pass.
- **Example:**

  ```text
  Input:  clearDigits('abc')
  Output: 'abc'
  Input:  clearDigits('cb34')
  Output: ''
  Input:  clearDigits('a1b2c')
  Output: 'c'
  ```

- **Explanation:** In `cb34` the `3` deletes `b` and the `4` deletes `c`. In `a1b2c` the `1` deletes `a`, the `2` deletes `b`, and `c` survives.
- **Hints:**
  - **Hint 1:** "The closest one to the left that is still there" is exactly "the top of the stack".
  - **Hint 2:** Test each character with a comparison against `'0'` and `'9'` to see whether it is a digit.
  - **Hint 3:** For each character: if it is a digit, pop one survivor; otherwise push it. Join the survivors from bottom to top.
- **Starter code:**

  ```js
  function clearDigits(text) {
    // TODO: use an array as a stack of surviving characters; a digit pops, anything else pushes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Copy a Stack in Order

- **Difficulty:** Basic
- **Concepts:** moving between stacks reverses order, two transfers restore it
- **Problem description:** Write `copyStack(source)` that returns a **new** stack holding the same items in the same order, while `source` ends up exactly as it was. You cannot look inside a stack, so you must take the items off. Moving them onto a spare stack reverses them; moving them back reverses them again. Use that to put each item back on `source` **and** onto the copy at the same time.
- **Input:** `source`: a stack from the kit.
- **Output:** A new `Stack` with the same contents. The original is unchanged.
- **Constraints:** Use only stack operations (no peeking at `items`, no `toArray`). One spare stack is allowed.
- **Example:**

  ```text
  Input:  copyStack(stackOf([1, 2, 3]))        (top first: [3, 2, 1])
  Output: a new stack whose toArray() is [3, 2, 1]; the original is still [3, 2, 1]
  Input:  copyStack(stackOf([]))
  Output: a new empty stack
  ```

- **Explanation:** Popping `3, 2, 1` onto the spare gives it `1` on top. Popping the spare yields `1`, `2`, `3`: the original push order. Pushing each onto both stacks rebuilds both with `3` on top.
- **Hints:**
  - **Hint 1:** What happens to the order each time you move all items from one stack to another?
  - **Hint 2:** Two phases: source to spare, then spare to source and copy.
  - **Hint 3:** `while source is not empty: push pop(source) onto spare`; then `while spare is not empty: item = pop(spare); push item onto source; push item onto copy`. Return `copy`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function copyStack(source) {
    // TODO: return a new Stack with the same items in the same order; leave source unchanged
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Insert Into a Sorted Stack

- **Difficulty:** Basic
- **Concepts:** a spare stack to make room, keeping a sorted order
- **Problem description:** A stack is **sorted** when its items grow larger as you go down: the **smallest** is on top. Write `insertIntoSortedStack(stack, value)` that adds `value` so that the stack stays sorted. You cannot insert in the middle, so take the smaller items off the top onto a spare stack, push the new value, and put the spare items back.
- **Input:** `stack`: a stack from the kit, sorted with the smallest on top; `value`: a number.
- **Output:** Nothing. The stack is changed in place.
- **Constraints:** Use only stack operations and one spare stack. If an equal value is already in the stack, the new one may go either side of it.
- **Example:**

  ```text
  stack top first: [1, 3, 5, 8]
  insertIntoSortedStack(stack, 4)   -> stack is now [1, 3, 4, 5, 8]
  insertIntoSortedStack(stack, 0)   -> stack is now [0, 1, 3, 4, 5, 8]
  insertIntoSortedStack(stack, 9)   -> stack is now [0, 1, 3, 4, 5, 8, 9]
  ```

- **Explanation:** For `4`, the items `1` and `3` are smaller, so they move to the spare. `5` is not smaller, so `4` is pushed there, and `3` and `1` are pushed back on top of it.
- **Hints:**
  - **Hint 1:** Where in the stack should the new value end up, relative to smaller and larger items?
  - **Hint 2:** Move items to the spare for as long as the top is smaller than `value`.
  - **Hint 3:** `while the stack is not empty and its top < value: push pop() onto spare`; push `value`; `while spare is not empty: push pop(spare)` back.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function insertIntoSortedStack(stack, value) {
    // TODO: insert value so the smallest item stays on top
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: A Stack That Knows Its Minimum

- **Difficulty:** Intermediate
- **Concepts:** design, a second stack that mirrors the first, O(1) minimum
- **Problem description:** Design `MinStack`, a stack that can also answer "what is the smallest value inside right now?" in **constant time**. Scanning all items on every `getMin()` would be O(n). The trick: keep a second stack that records, at every level, the smallest value at or below that level. Both stacks grow and shrink together. `pop`, `peek` and `getMin` return `undefined` when the stack is empty.
- **Input:** `push(value)` receives a number. The other methods take nothing.
- **Output:** `pop()` and `peek()` return the top value, `getMin()` returns the smallest value currently stored.
- **Constraints:** Every operation must take O(1) time. Duplicates are allowed. Uses the Stack kit.
- **Example:**

  ```text
  const stack = new MinStack();
  stack.push(5); stack.push(3); stack.push(7);
  stack.getMin() -> 3     stack.pop() -> 7     stack.getMin() -> 3
  stack.pop()    -> 3     stack.getMin() -> 5
  new MinStack().getMin() -> undefined
  ```

- **Explanation:** While `3` is stored the minimum is `3`, even after `7` leaves. Once `3` is popped, the smaller of the remaining values is `5`. The second stack already knows this, because when `5` was alone it recorded `5`.
- **Hints:**
  - **Hint 1:** When you pop an item, how could you find the *previous* minimum without scanning?
  - **Hint 2:** Store the minimum **at every level** on a parallel stack, and pop both stacks together.
  - **Hint 3:** `push(v)`: push `v` on `values`; push on `minimums` either `v` (if `minimums` is empty or `v` is smaller than its top) or the existing top again. `pop`: pop both. `getMin`: peek at `minimums`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  class MinStack {
    constructor() {
      // TODO: create two Stacks: values, and minimums (the smallest value at each level)
    }

    push(value) {
      // TODO: push the value, and push the new minimum on the second stack
    }

    pop() {
      // TODO: pop both stacks; return the value (undefined when empty)
    }

    peek() {
      // TODO: return the top value without removing it
    }

    getMin() {
      // TODO: return the smallest value stored, or undefined when empty
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Undo and Redo a Shopping Cart

- **Difficulty:** Intermediate
- **Concepts:** two stacks of actions, the inverse of each action, clearing the redo stack
- **Problem description:** A cart supports `add(item)` (put an item at the end), `removeLastItem()` and `emptyCart()`. Every action that changes the cart is recorded on an **undo stack**. `undo()` reverses the newest action and moves it to a **redo stack**; `redo()` performs it again and moves it back. A **new** action empties the redo stack. `undo` and `redo` return `false` when there is nothing to do.
- **Input:** `add` receives any value. The other methods take nothing.
- **Output:** `items()` returns a **copy** of the contents; `undo`, `redo`, `removeLastItem` and `emptyCart` return booleans (`false` on an empty cart, recording nothing).
- **Constraints:** Store small objects on the stacks, for example `{ kind: 'add', item: 'milk' }`, and save the removed items in the record of an `emptyCart`. Uses the Stack kit.
- **Example:**

  ```text
  const cart = new ShoppingCart();
  cart.add('milk'); cart.add('eggs'); cart.emptyCart();     items() -> []
  cart.undo() -> true                                       items() -> ['milk', 'eggs']
  cart.undo() -> true                                       items() -> ['milk']
  cart.redo() -> true                                       items() -> ['milk', 'eggs']
  cart.add('tea');   cart.redo() -> false                   items() -> ['milk', 'eggs', 'tea']
  ```

- **Explanation:** Undoing `emptyCart` puts back the items it removed (so those must be saved), and undoing `add` removes the last item. The new `add('tea')` made the earlier "empty" action impossible to redo, so the redo stack was cleared.
- **Hints:**
  - **Hint 1:** For each kind of action, what is its opposite? What must the record remember so that the opposite is possible?
  - **Hint 2:** A helper that performs an action (and another that reverses one) lets `add`, `undo` and `redo` share code.
  - **Hint 3:** A new action: perform it, push its record on the undo stack, empty the redo stack. `undo`: pop a record, reverse it, push it on the redo stack. `redo`: pop a record, perform it again, push it on the undo stack.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  class ShoppingCart {
    constructor() {
      // TODO: an array of cart contents, an undo Stack and a redo Stack
    }

    add(item) {
      // TODO: add an item and record it
    }

    removeLastItem() {
      // TODO: remove and record the last item; return false if the cart is empty
    }

    emptyCart() {
      // TODO: remove and record everything (save the removed items); false if already empty
    }

    undo() {
      // TODO: reverse the newest action, move it to the redo stack; false if none
    }

    redo() {
      // TODO: perform the newest undone action again, move it to the undo stack; false if none
    }

    items() {
      // TODO: return a copy of the cart contents
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Browser History With Forward

- **Difficulty:** Intermediate
- **Concepts:** a back stack and a forward stack, clearing the future on a new visit
- **Problem description:** Extend the Back button (Problem 25) with a Forward button. `new BrowserHistory(homePage)` starts on `homePage`. `visit(url)` goes to a new page and **erases the forward history**. `back(steps)` moves back up to `steps` pages (fewer if the history is shorter) and returns the current page. `forward(steps)` moves forward up to `steps` pages in the same way. `current()` returns the current page.
- **Input:** `homePage`, `url`: strings. `steps`: a whole number `>= 1`.
- **Output:** `back` and `forward` return the page you are on afterwards.
- **Constraints:** Use one Stack for pages behind you and one for pages ahead of you. Uses the Stack kit.
- **Example:**

  ```text
  const history = new BrowserHistory('home');
  history.visit('a'); history.visit('b'); history.visit('c');
  history.back(1)    -> 'b'        history.back(1)    -> 'a'
  history.forward(1) -> 'b'
  history.visit('d')                (the forward history 'c' is erased)
  history.forward(2) -> 'd'        history.back(2)    -> 'a'
  history.back(7)    -> 'home'
  ```

- **Explanation:** Going back moves the current page onto the forward stack, and going forward does the opposite. Visiting `d` after going back to `b` discards `c`, so `forward(2)` has nowhere to go and stays on `d`.
- **Hints:**
  - **Hint 1:** What happens to the page you are leaving, in each of the three actions?
  - **Hint 2:** `back` moves the current page onto the forward stack, then takes a page from the back stack. Repeat `steps` times, but stop when a stack is empty.
  - **Hint 3:** `visit`: push `current` on `backStack`, set `current`, empty `forwardStack` (a new stack). `back`: `while steps > 0 and backStack is not empty: push current on forwardStack; current = pop(backStack)`. `forward` mirrors it.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  class BrowserHistory {
    constructor(homePage) {
      // TODO: the current page, plus a back Stack and a forward Stack
    }

    visit(url) {
      // TODO: go to url; remember the page you leave; erase the forward history
    }

    back(steps) {
      // TODO: move back up to `steps` pages; return the current page
    }

    forward(steps) {
      // TODO: move forward up to `steps` pages; return the current page
    }

    current() {
      // TODO: return the current page
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Check Matching HTML Tags

- **Difficulty:** Intermediate
- **Concepts:** a tiny parser, a stack of tag names, reading between `<` and `>`
- **Problem description:** A web page is well formed when every opening tag such as `<div>` is closed by a closing tag of the **same name** (`</div>`), and tags nest properly, like brackets. Write `hasMatchingTags(html)`. Everything that is not inside `<` and `>` is plain text and is ignored.
- **Input:** `html`: a string made of text and tags. Tag names are lowercase letters. There are no attributes and no self-closing tags, and every `<` starts a tag that has a `>`.
- **Output:** `true` if all tags match and nest correctly, otherwise `false`.
- **Constraints:** `0 <= html.length <= 10000`. Uses the Stack kit.
- **Example:**

  ```text
  Input:  hasMatchingTags('<div><p>Hi</p></div>')
  Output: true
  Input:  hasMatchingTags('<b><i>text</b></i>')
  Output: false
  Input:  hasMatchingTags('<p>unclosed')
  Output: false
  ```

- **Explanation:** In the second text `</b>` arrives while `<i>` is the newest open tag, so the tags cross. In the third, `p` is never closed and is still on the stack at the end.
- **Hints:**
  - **Hint 1:** This is bracket matching, except the "bracket" is a whole name.
  - **Hint 2:** When you meet `<`, find the next `>` with `indexOf` and cut the text between them. A name starting with `/` is a closing tag.
  - **Hint 3:** Opening tag: push its name. Closing tag: if the stack is empty or the popped name differs from the closing name, return `false`. Continue after the `>`. At the end return whether the stack is empty.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function hasMatchingTags(html) {
    // TODO: push opening tag names, pop and compare for closing tags
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Decode Single-Digit Repeats

- **Difficulty:** Intermediate
- **Concepts:** saving and restoring context at `[` and `]`, nesting
- **Problem description:** A compressed text writes a repeat as a digit followed by a bracketed part: `3[a]` means `aaa`, and `2[bc]` means `bcbc`. Repeats can be **nested**: `2[a3[b]]` means `a` followed by `bbb`, twice. Write `decodeSingleDigit(code)`. The idea: when you meet `[`, the text built so far and the repeat count must wait on a stack while you decode the inside; when you meet `]`, you take them back and repeat the inside.
- **Input:** `code`: lowercase letters, single digits `1`-`9` that are always followed by `[`, and matching brackets.
- **Output:** The decoded text.
- **Constraints:** `0 <= code.length <= 200`. The decoded text is at most 10000 characters. Uses the Stack kit.
- **Example:**

  ```text
  Input:  decodeSingleDigit('3[a]2[bc]')
  Output: 'aaabcbc'
  Input:  decodeSingleDigit('2[a3[b]]')
  Output: 'abbbabbb'
  Input:  decodeSingleDigit('x2[y]z')
  Output: 'xyyz'
  ```

- **Explanation:** In `2[a3[b]]`, the outer `[` saves the empty text and count `2`. Inside, `a` is built, then the inner `[` saves `a` and count `3`. The inner `]` repeats `b` three times and glues it after the saved `a`, giving `abbb`. The outer `]` repeats that twice.
- **Hints:**
  - **Hint 1:** What do you need to remember about the outside while you are decoding the inside?
  - **Hint 2:** Keep `current` (the text of the level you are in) and `count` (the last digit seen). On `[`, push a record with both and start `current` fresh.
  - **Hint 3:** Letter: `current = current + letter`. Digit: `count = that digit`. `[`: push `{ before: current, count }`, then `current = ''`. `]`: `record = pop()`; `current = record.before + (current repeated record.count times)`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function decodeSingleDigit(code) {
    // TODO: decode nested single-digit repeats with a stack of saved contexts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Remove the Unmatched Brackets

- **Difficulty:** Intermediate
- **Concepts:** a stack of **indexes**, deleting by position, a `Set` of positions
- **Problem description:** A text contains round brackets and other characters. Make the brackets valid by deleting as few as possible, using this rule: delete every `)` that has no unmatched `(` before it, and delete every `(` that is never closed. All other characters stay. A `(` is matched with a `)` exactly as in ordinary bracket matching, so a stack of the **positions** of open brackets tells you which are left over.
- **Input:** `text`: any string of letters and round brackets.
- **Output:** The text with the unmatched brackets removed.
- **Constraints:** `0 <= text.length <= 100000`. Two passes at most: one to find the bad positions, one to rebuild.
- **Example:**

  ```text
  Input:  removeUnmatchedParentheses('lee(t(c)o)de)')
  Output: 'lee(t(c)o)de'
  Input:  removeUnmatchedParentheses('a)b(c)d')
  Output: 'ab(c)d'
  Input:  removeUnmatchedParentheses('))((')
  Output: ''
  ```

- **Explanation:** In the first text the last `)` has no open `(` left, so it goes. In the last text every bracket is unmatched. A position is needed, not just a character, because we must say **which** bracket to delete.
- **Hints:**
  - **Hint 1:** Two kinds of bracket can be unmatched. Which one do you notice immediately, and which one only at the end?
  - **Hint 2:** Push the index of every `(`. A `)` with an empty stack is unmatched at once; otherwise it pops a partner.
  - **Hint 3:** Collect the unmatched `)` positions in a `Set` while scanning; after the scan, add every position still on the stack. Build the result from the characters whose position is not in the set.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function removeUnmatchedParentheses(text) {
    // TODO: find the unmatched bracket positions with a stack, then rebuild the text without them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Which Bracket Breaks It

- **Difficulty:** Intermediate
- **Concepts:** reporting an error position, three bracket kinds, the bottom of the stack
- **Problem description:** An editor underlines the place where the brackets go wrong. Write `firstBracketError(text)` for brackets `()`, `[]` and `{}` (other characters are ignored). Scan from left to right. If a closing bracket arrives when nothing is open, or when the newest open bracket is of a different kind, return **that closing bracket's index**. If the scan finishes with openers still waiting, return the index of the **earliest** one that never got closed. If everything is fine, return `-1`.
- **Input:** `text`: a string.
- **Output:** The index of the first error, or `-1`.
- **Constraints:** `0 <= text.length <= 10000`. Store the **indexes** of openers on the stack. Uses the Stack kit.
- **Example:**

  ```text
  Input:  firstBracketError('{[()]}')
  Output: -1
  Input:  firstBracketError('a(b[c)')
  Output: 5
  Input:  firstBracketError('(()')
  Output: 0
  Input:  firstBracketError('())')
  Output: 2
  ```

- **Explanation:** In `a(b[c)` the `)` at index 5 meets `[` on top of the stack, so the error is at index 5. In `(()` one opener is left over, and the earliest unmatched one is at index 0. In `())` the last `)` finds the stack empty.
- **Hints:**
  - **Hint 1:** Why is a stack of characters not enough here?
  - **Hint 2:** Push indexes, and look up the opener character with `text[index]`.
  - **Hint 3:** On a closer: empty stack or `text[pop()]` not matching means return the closer's index. After the loop, the earliest leftover opener is the **bottom** of the stack: pop until the stack is empty, and keep the last index you saw.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function firstBracketError(text) {
    // TODO: return the index where the brackets first go wrong, or -1 if they are balanced
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Calculator Without Parentheses

- **Difficulty:** Intermediate
- **Concepts:** operator precedence with one stack of numbers, parsing multi-digit numbers
- **Problem description:** Evaluate an ordinary (infix) expression such as `3+2*2`, where `*` and `/` bind tighter than `+` and `-`. You do not need to convert it to postfix. Instead keep a stack of **terms to be added up**: a `+` term is pushed as it is, a `-` term is pushed negated, and `*` or `/` immediately combine the number with the term on top of the stack. At the end the answer is the sum of the stack. Division truncates toward zero.
- **Input:** `expression`: a string with non-negative whole numbers (of any length), the operators `+`, `-`, `*`, `/`, and spaces. It is valid and never divides by zero.
- **Output:** The value of the expression, a whole number.
- **Constraints:** `1 <= expression.length <= 10000`. Uses the Stack kit. Never return `-0`.
- **Example:**

  ```text
  Input:  calculateSimple('3+2*2')
  Output: 7
  Input:  calculateSimple(' 3/2 ')
  Output: 1
  Input:  calculateSimple(' 3+5 / 2 ')
  Output: 5
  Input:  calculateSimple('14-3/2')
  Output: 13
  ```

- **Explanation:** In `3+2*2` the stack first gets `3`, then `2`, then the `*` replaces the `2` with `2 * 2 = 4`. The sum `3 + 4` is `7`. In `14-3/2` the term `-3` is divided by 2, giving `-1`, so the answer is `14 - 1 = 13`.
- **Hints:**
  - **Hint 1:** A number is finished only when the **next** operator (or the end) arrives. Which operator decides what to do with it?
  - **Hint 2:** Remember the operator that came **before** the number (`lastOperator`, starting as `+`). Build the number digit by digit: `number = number * 10 + digit`.
  - **Hint 3:** When a number is finished, look at `lastOperator`: `+` push `number`; `-` push `-number`; `*` push `pop() * number`; `/` push `Math.trunc(pop() / number)`. Then store the new operator and reset `number`. Add up the stack at the end. A sentinel `+` after the last character finishes the last number.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function calculateSimple(expression) {
    // TODO: one pass with a stack of terms; * and / combine with the top, then sum the stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Could This Pop Order Happen

- **Difficulty:** Intermediate
- **Concepts:** simulating pushes and pops, greedy popping
- **Problem description:** Items are pushed onto an empty stack in the order given by `pushOrder`. A pop may happen at **any moment** between pushes. Could the values have come off in exactly the order `popOrder`? For example, pushing `1, 2, 3, 4, 5` can produce the pops `4, 5, 3, 2, 1` but never `4, 3, 5, 1, 2`. Write `isPossiblePopOrder(pushOrder, popOrder)`.
- **Input:** `pushOrder` and `popOrder`: arrays of distinct numbers of the same length (the same values in a different order).
- **Output:** `true` if the pop order is possible, otherwise `false`.
- **Constraints:** `0 <= pushOrder.length <= 1000`. Uses the Stack kit. Simulate; do not try all orders.
- **Example:**

  ```text
  Input:  isPossiblePopOrder([1, 2, 3, 4, 5], [4, 5, 3, 2, 1])
  Output: true
  Input:  isPossiblePopOrder([1, 2, 3, 4, 5], [4, 3, 5, 1, 2])
  Output: false
  ```

- **Explanation:** For `4, 3, 5, 1, 2`: after `4` and `3` have left, the stack holds `1` and `2` with `2` on top, so `1` can never come out before `2`. The simulation discovers this because `1, 2` are stuck at the end.
- **Hints:**
  - **Hint 1:** At any moment only the top can leave, so the next wanted value is either on top or not available yet.
  - **Hint 2:** Push values in order; after each push, pop for as long as the top equals the next wanted value.
  - **Hint 3:** `popIndex = 0`; for each value in `pushOrder`: push it; `while the stack is not empty and its top equals popOrder[popIndex]: pop; popIndex = popIndex + 1`. The order is possible exactly when the stack is empty at the end.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function isPossiblePopOrder(pushOrder, popOrder) {
    // TODO: simulate the pushes, popping greedily whenever the top is the next wanted value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Count the Slides of a Front-Top Stack

- **Difficulty:** Intermediate
- **Concepts:** counting operations, why the end of the array is the right top
- **Problem description:** Suppose a stack is stored in an array with the **top at index 0**. A `push` puts the new item at index 0, so every stored item must **slide** one slot right: one slide per stored item. A `pop` removes index 0, so every remaining item slides one slot left: one slide per remaining item. A `pop` on an empty stack costs 0. Return the total number of slides for a list of operations. (A stack with its top at the **end** of the array slides nothing.)
- **Input:** `operations`: an array of the strings `'push'` and `'pop'`.
- **Output:** The total number of slides.
- **Constraints:** `0 <= operations.length <= 100000`. You only need to know how many items are stored, not the items themselves.
- **Example:**

  ```text
  Input:  countFrontStackSlides(['push', 'push', 'push', 'pop'])
  Output: 5
  Input:  countFrontStackSlides(['pop', 'push', 'pop'])
  Output: 0
  ```

- **Explanation:** The pushes slide 0, 1 and 2 items. The pop leaves 2 items to slide: `0 + 1 + 2 + 2 = 5`. In the second example the pop on an empty stack costs 0, and the push and pop after it slide nothing because the stack is empty each time.
- **Hints:**
  - **Hint 1:** The cost of an operation depends only on how many items are stored. What single number must you keep?
  - **Hint 2:** For `'push'`, add the current size to the total, then grow the size. For `'pop'`, shrink the size first, then add it.
  - **Hint 3:** `size = 0; slides = 0`; `push`: `slides = slides + size; size = size + 1`. `pop`: if `size > 0`: `size = size - 1; slides = slides + size`.
- **Starter code:**

  ```js
  function countFrontStackSlides(operations) {
    // TODO: return how many item slides a stack with its top at index 0 would need
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Longest Valid Parentheses

- **Difficulty:** Medium
- **Concepts:** a stack of indexes with a base marker, lengths from positions
- **Problem description:** A text consists only of `(` and `)`. Find the length of the **longest contiguous piece** that is a correctly matched bracket string. In `)()())` the longest valid piece is `()()` (length 4). A stack of **positions** solves it in one pass: keep at the bottom the position just **before** the current valid stretch, so that `i - top` is the length of the stretch that ends at position `i`.
- **Input:** `text`: a string of `(` and `)` only.
- **Output:** The length of the longest valid piece, `0` if there is none.
- **Constraints:** `0 <= text.length <= 100000`. One pass. Uses the Stack kit.
- **Example:**

  ```text
  Input:  longestValidParentheses('(()')
  Output: 2
  Input:  longestValidParentheses(')()())')
  Output: 4
  Input:  longestValidParentheses('()(())')
  Output: 6
  ```

- **Explanation:** In `(()` the first `(` is never closed, so only `()` at positions 1-2 counts. In `)()())` the `)` at position 0 and the one at position 5 cannot be part of any pair, which splits the text into the valid piece `()()` (positions 1-4).
- **Hints:**
  - **Hint 1:** After a `)` matches an opener, the length of the valid piece ending here is the distance back to the last position that is **not** part of it.
  - **Hint 2:** Start the stack with `-1` (a marker before the text). Push the index of every `(`. When a `)` arrives, pop; if the stack is now empty, push the current index as the new marker.
  - **Hint 3:** For `)`: pop. If the stack is empty, push `i` (a new base). Otherwise the length is `i - peek()`, and the best answer is the maximum of those lengths.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function longestValidParentheses(text) {
    // TODO: stack of positions with a base marker; return the longest valid length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Decode Nested Repeats

- **Difficulty:** Medium
- **Concepts:** multi-digit counts, resetting the count, letters before and after a group
- **Problem description:** Decode a text in which `k[part]` means "repeat `part` exactly `k` times", where `k` can have **several digits** (`12[x]` is twelve `x`s) and repeats can be nested. Letters outside any group are kept as they are. This is Problem 35 with two new difficulties: numbers have several digits (build them with `count = count * 10 + digit`), and the count must be reset after use.
- **Input:** `code`: letters, digits and square brackets. Every number is followed by `[`, and the brackets match. Numbers are at most `300`.
- **Output:** The decoded text.
- **Constraints:** `0 <= code.length <= 200`. The decoded text has at most 100000 characters. Uses the Stack kit.
- **Example:**

  ```text
  Input:  decodeNested('3[a2[c]]')
  Output: 'accaccacc'
  Input:  decodeNested('10[a]')
  Output: 'aaaaaaaaaa'
  Input:  decodeNested('2[ab]cd')
  Output: 'ababcd'
  Input:  decodeNested('0[a]b')
  Output: 'b'
  ```

- **Explanation:** In the first example `2[c]` becomes `cc`, so the group is `acc`, and `3[acc]` is `accaccacc`. In the last, a repeat of `0` removes its group completely.
- **Hints:**
  - **Hint 1:** What must wait on the stack when a `[` opens a deeper level?
  - **Hint 2:** On `[`, save the text so far and the count, then reset both for the inside. On `]`, restore.
  - **Hint 3:** Digit: `count = count * 10 + digit`. Letter: append to `current`. `[`: push `{ before: current, count }`, `current = ''`, `count = 0`. `]`: `outside = pop()`; `current = outside.before + (current repeated outside.count times)`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function decodeNested(code) {
    // TODO: decode the nested repeats, with counts of any length, using a stack of saved contexts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Reverse Inside Each Parentheses Pair

- **Difficulty:** Medium
- **Concepts:** reversing nested segments, saving the text outside a bracket
- **Problem description:** The text has lowercase letters and **matching** round brackets. Reverse the letters inside every pair of brackets, from the **innermost** pair outwards, and remove the brackets. For example `(u(love)i)` becomes `iloveu`: first `love` becomes `evol`, giving `(uevoli)`, then the whole is reversed. Keep the text built outside each bracket on a stack.
- **Input:** `text`: letters and balanced round brackets.
- **Output:** The text with all reversals applied and the brackets removed.
- **Constraints:** `0 <= text.length <= 2000`. Uses the Stack kit. Reverse a piece with a loop that counts backwards (not the `reverse` method).
- **Example:**

  ```text
  Input:  reverseInsideParentheses('(abcd)')
  Output: 'dcba'
  Input:  reverseInsideParentheses('(u(love)i)')
  Output: 'iloveu'
  Input:  reverseInsideParentheses('a(bc)d')
  Output: 'acbd'
  ```

- **Explanation:** In `a(bc)d` only `bc` is reversed, giving `cb`, and the letters around it stay: `a` + `cb` + `d`.
- **Hints:**
  - **Hint 1:** When a `)` arrives, which piece of text must be reversed, and what must it be glued to afterwards?
  - **Hint 2:** On `(`, push the text built so far and start `current` fresh. On `)`, reverse `current` and attach it to the saved text.
  - **Hint 3:** Letter: `current = current + letter`. `(`: `push(current)`, `current = ''`. `)`: `current = pop() + reversed(current)`. Return `current` at the end.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function reverseInsideParentheses(text) {
    // TODO: save the outside text at '(' and combine it with the reversed inside text at ')'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Sort a Stack With One Extra Stack

- **Difficulty:** Medium
- **Concepts:** sorting by moving items between two stacks, an insertion sort on stacks
- **Problem description:** Sort a stack of numbers **in place** so that the smallest number ends on top. You may use one extra stack and a few plain variables, but no array and no `sort`. Idea: keep the extra stack sorted with its **largest** on top. Take items one at a time from the original, and move the larger items from the extra stack back to the original to make room (compare Problem 30), then push the item. At the end, move everything back.
- **Input:** `stack`: a stack of numbers from the kit (possibly empty, possibly with duplicates).
- **Output:** Nothing. The same stack is rearranged so that `toArray()` is in increasing order.
- **Constraints:** `0 <= items <= 1000`. Allowed operations: `push`, `pop`, `peek`, `isEmpty`, one extra `Stack`, and simple variables.
- **Example:**

  ```text
  Input:  sortStack(stackOf([3, 1, 4, 2]))        (top first: [2, 4, 1, 3])
  Output: the stack is now [1, 2, 3, 4]   (smallest on top)
  Input:  sortStack(stackOf([5, 5, 1]))
  Output: the stack is now [1, 5, 5]
  ```

- **Explanation:** The extra stack grows sorted. When the next item `current` is smaller than the extra stack's top, those larger items are moved back to the original stack until `current` fits; they will be taken again later. At the end the extra stack has its smallest item at the bottom, so moving it back item by item leaves the smallest on top.
- **Hints:**
  - **Hint 1:** Think of inserting one card at a time into a sorted pile on the table.
  - **Hint 2:** Take `current` off the original. While the extra stack's top is **larger** than `current`, move it back to the original. Then push `current` on the extra stack.
  - **Hint 3:** `while stack is not empty: current = pop(stack); while extra is not empty and peek(extra) > current: push pop(extra) onto stack; push current onto extra`. Finally `while extra is not empty: push pop(extra) onto stack`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function sortStack(stack) {
    // TODO: sort in place with one extra Stack so that the smallest item ends on top
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Calculator With Parentheses

- **Difficulty:** Medium
- **Concepts:** saving the running total and sign at `(`, restoring at `)`
- **Problem description:** Evaluate expressions made of whole numbers, `+`, `-`, parentheses and spaces, such as `10 - (2 + 3)`. Keep a running `result` and the `sign` (`+1` or `-1`) that applies to the next number. When a `(` opens a group, the result so far and the sign in front of the group must wait on a stack while the inside is computed from zero. When the `)` closes the group, restore them: `result = savedResult + savedSign * insideResult`. A minus can also stand in front of a group, or at the very start.
- **Input:** `expression`: a valid string of digits (numbers of any length), `+`, `-`, `(`, `)` and spaces.
- **Output:** The value of the expression, a whole number.
- **Constraints:** `1 <= expression.length <= 10000`. Uses the Stack kit.
- **Example:**

  ```text
  Input:  calculateWithParentheses('10 - (2 + 3)')
  Output: 5
  Input:  calculateWithParentheses('(1+(4+5+2)-3)+(6+8)')
  Output: 23
  Input:  calculateWithParentheses('-(2+3)')
  Output: -5
  Input:  calculateWithParentheses('1-(5)')
  Output: -4
  ```

- **Explanation:** In `10 - (2 + 3)` the `10` is added; then `-` sets the sign to `-1`; `(` saves `(10, -1)` and restarts from 0; the inside gives `5`; `)` restores: `10 + (-1) * 5 = 5`.
- **Hints:**
  - **Hint 1:** Each sign applies to the number that **follows** it, so a number is added when the next sign (or bracket, or the end) shows up.
  - **Hint 2:** On `+` or `-`: add `sign * number` to `result`, reset `number`, set the new sign. Also finish the pending number before `)` and at the end.
  - **Hint 3:** `(`: push `{ result, sign }`, then `result = 0`, `sign = 1`. `)`: `result = result + sign * number`, `number = 0`, `saved = pop()`, then `result = saved.result + saved.sign * result`.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function calculateWithParentheses(expression) {
    // TODO: keep result, sign and number; save {result, sign} on a Stack at '(' and restore at ')'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Infix to Postfix

- **Difficulty:** Medium
- **Concepts:** an operator stack, precedence, left-to-right grouping, parentheses
- **Problem description:** People write `3 + 4 * 2` (infix), calculators prefer `3 4 2 * +` (postfix, Example 4 of the lesson). Convert infix to postfix with this procedure. Numbers go straight to the output. An operator waits on a stack, but first every operator **already on top** with precedence **at least as high** as the new one is moved to the output (this makes `8 - 3 - 2` group from the left). A `(` is pushed. A `)` moves operators to the output until its `(`, which is discarded. At the end move the rest of the stack to the output. `*` and `/` rank above `+` and `-`.
- **Input:** `expression`: tokens separated by **single spaces**: non-negative whole numbers, `+`, `-`, `*`, `/`, `(` and `)`. It is valid.
- **Output:** The postfix expression as tokens separated by single spaces.
- **Constraints:** `1 <= tokens <= 1000`. Uses the Stack kit.
- **Example:**

  ```text
  Input:  infixToPostfix('3 + 4 * 2')
  Output: '3 4 2 * +'
  Input:  infixToPostfix('( 1 + 2 ) * 3')
  Output: '1 2 + 3 *'
  Input:  infixToPostfix('8 - 3 - 2')
  Output: '8 3 - 2 -'
  Input:  infixToPostfix('2 * ( 3 + 4 ) - 5')
  Output: '2 3 4 + * 5 -'
  ```

- **Explanation:** In `3 + 4 * 2` the `*` ranks above the waiting `+`, so it stays on top and leaves first: `*` comes before `+` in the output. In `8 - 3 - 2` the second `-` has the same rank as the waiting `-`, so the waiting one leaves first.
- **Hints:**
  - **Hint 1:** Operators are held back until we know nothing stronger is still to come.
  - **Hint 2:** Write a small helper that returns the rank of an operator (`*` and `/` higher). Never move a `(` to the output.
  - **Hint 3:** For an operator: `while the stack is not empty and its top is not "(" and rank(top) >= rank(token): move top to output`; then push the token. For `)`: `while top is not "(": move top to output`; then pop the `(`. Finish by moving everything left to the output.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function infixToPostfix(expression) {
    // TODO: convert with an operator Stack and an output array; return the tokens joined by ' '
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Stack With Increment

- **Difficulty:** Medium
- **Concepts:** design, lazy updates stored on the stack itself, amortising a bulk change
- **Problem description:** Design `IncrementStack` for numbers with a maximum size. `push(x)` returns `true` if it stored `x` and `false` if the stack is full. `pop()` returns the top number, or `undefined` when empty. `increment(k, value)` adds `value` to the **bottom** `k` numbers (all of them if there are fewer than `k`). A loop over `k` items would cost O(k). Be **lazy** instead: record an amount owed to an item **and every item below it**, and settle it only when the item is popped.
- **Input:** `maxSize`: a whole number `>= 0` given to the constructor. `push(x)`, `increment(k, value)` receive numbers.
- **Output:** `push` returns a boolean, `pop` returns a number or `undefined`.
- **Constraints:** Every operation must take O(1) time. `k >= 1`. Use arrays with `push` and `pop` only.
- **Example:**

  ```text
  const stack = new IncrementStack(3);
  stack.push(1) -> true   stack.push(2) -> true   stack.push(3) -> true   stack.push(4) -> false
  stack.increment(2, 100)        (the bottom two become 101 and 102)
  stack.pop() -> 3       stack.pop() -> 102
  stack.increment(5, 10)         (only one number is left: it becomes 111)
  stack.pop() -> 111     stack.pop() -> undefined
  ```

- **Explanation:** The fourth push is refused because the stack holds `maxSize` items. `increment(2, 100)` touches only the bottom two, so `3` is unchanged. After two pops one number is left, and asking to increment the bottom 5 simply increments it.
- **Hints:**
  - **Hint 1:** "Add to the bottom `k`" means "add to item number `k` and everything under it".
  - **Hint 2:** Keep a second array `pending` of the same length: `pending[i]` is owed to item `i` and everything below it. An increment changes one entry.
  - **Hint 3:** `increment(k, value)`: `last = min(k, size) - 1`; if `last >= 0`, `pending[last] += value`. `pop`: `i = size - 1`; answer is `items[i] + pending[i]`; if `i > 0`, pass the debt down with `pending[i - 1] += pending[i]`; remove both tops.
- **Starter code:**

  ```js
  class IncrementStack {
    constructor(maxSize) {
      // TODO: remember maxSize; create the items array and the pending array
    }

    push(x) {
      // TODO: refuse (return false) when full; otherwise store x with 0 pending; return true
    }

    pop() {
      // TODO: return the top number with its pending amount applied (undefined when empty)
    }

    increment(k, value) {
      // TODO: add value to the bottom k numbers in O(1) using the pending array
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Two Stacks in One Array

- **Difficulty:** Medium
- **Concepts:** sharing a fixed array, two tops that move towards each other, full versus empty
- **Problem description:** Two stacks, `A` and `B`, share **one** array of fixed size. `A` grows from the left end, `B` from the right end, and they use the free space in the middle, so together they hold at most `capacity` items however they are split. Write `TwoStacks` with `pushA`, `pushB`, `popA`, `popB`, `sizeA` and `sizeB`. A push on a full array returns `false` and changes nothing; a pop on an empty stack returns `undefined`.
- **Input:** `capacity`: a whole number `>= 0`. `pushA(x)` and `pushB(x)` receive any value.
- **Output:** `pushA` and `pushB` return booleans; `popA` and `popB` return the removed value or `undefined`; `sizeA` and `sizeB` return counts.
- **Constraints:** Use one array of length `capacity` created once, and two index variables for the tops. All operations O(1).
- **Example:**

  ```text
  const stacks = new TwoStacks(4);
  stacks.pushA(1); stacks.pushA(2); stacks.pushB(9); stacks.pushA(3)  -> all true
  stacks.pushB(8) -> false      (3 + 1 items fill the 4 slots)
  stacks.popB() -> 9            stacks.pushB(8) -> true
  stacks.popA() -> 3            stacks.sizeA() -> 2     stacks.sizeB() -> 1
  ```

- **Explanation:** The slots are `[1, 2, 3, 9]` when full: `A` occupies the left three, `B` the right one. Popping `B` frees the last slot, so the next `pushB` fits.
- **Hints:**
  - **Hint 1:** Where does `A`'s top start, and where does `B`'s? Which index ranges are used?
  - **Hint 2:** Let `topA` start at `-1` and move up, and `topB` start at `capacity` and move down. The array is full when `topA + 1` equals `topB`.
  - **Hint 3:** `pushA`: if `topA + 1 === topB` return false; `topA = topA + 1`; store at `topA`. `pushB` mirrors it with `topB = topB - 1`. `sizeA` is `topA + 1`; `sizeB` is `capacity - topB`.
- **Starter code:**

  ```js
  class TwoStacks {
    constructor(capacity) {
      // TODO: one array of `capacity` slots; topA starts at -1, topB starts at capacity
    }

    pushA(value) {
      // TODO: false when the array is full, otherwise store at the left end's next slot
    }

    pushB(value) {
      // TODO: false when the array is full, otherwise store at the right end's next slot
    }

    popA() {
      // TODO: remove and return stack A's top (undefined when A is empty)
    }

    popB() {
      // TODO: remove and return stack B's top (undefined when B is empty)
    }

    sizeA() {
      // TODO: number of items in A
    }

    sizeB() {
      // TODO: number of items in B
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Deep Flatten Without Recursion

- **Difficulty:** Medium
- **Concepts:** replacing the call stack with your own stack, processing order, arrays inside arrays
- **Problem description:** Flatten an array whose elements may themselves be arrays, to **any depth**: `[1, [2, [3, [4]], 5]]` becomes `[1, 2, 3, 4, 5]`. A recursive version lets the call stack remember "where was I in the outer array?". Do that job yourself with a stack of **items still to be processed**. Do not use recursion or the `flat` method.
- **Input:** `nested`: an array of numbers, strings and further arrays.
- **Output:** A new flat array with the non-array items in their original left-to-right order.
- **Constraints:** `0 <= total items <= 100000`; nesting can be very deep (tens of thousands of levels), which a recursive version might not survive. Check for arrays with `Array.isArray`. Uses the Stack kit.
- **Example:**

  ```text
  Input:  flattenDeep([1, [2, [3, [4]], 5]])
  Output: [1, 2, 3, 4, 5]
  Input:  flattenDeep([[], [[]], 'a'])
  Output: ['a']
  Input:  flattenDeep([])
  Output: []
  ```

- **Explanation:** Put the whole array's items on the stack so that the **first** item is on top. Pop an item: if it is an array, push **its** items (again first item on top) so that they are processed before the rest; otherwise it goes to the result. Empty arrays vanish because they push nothing.
- **Hints:**
  - **Hint 1:** The stack must always hold "everything that still has to be looked at", with the next item on top.
  - **Hint 2:** Because the top is processed first, push the items of an array in **reverse** order (last item first).
  - **Hint 3:** Push the items of `nested`, last to first. `while the stack is not empty: item = pop`; if it is an array, push its items last to first; else append it to the result.
- **Starter code:**

  ```js
  // Uses the Stack kit from "How to use this file".
  function flattenDeep(nested) {
    // TODO: use a Stack of items still to be processed instead of recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Linked Min Stack

- **Difficulty:** Medium
- **Concepts:** a linked stack, nodes that carry extra information, O(1) minimum without a second stack
- **Problem description:** Problem 31 used two stacks. Build the same idea from **one chain of nodes**. Every node stores its `value`, the `min` of everything from that node **down to the bottom**, and `next`; the minimum of the whole stack is then the `min` stored in the head. Write `LinkedMinStack` with `push`, `pop`, `peek`, `getMin`, `size` and `isEmpty`. All O(1), no arrays. `pop`, `peek` and `getMin` return `undefined` when empty.
- **Input:** `push(value)` receives a number.
- **Output:** As in a stack; `getMin()` returns the smallest value currently stored.
- **Constraints:** Duplicates allowed. Each node's `min` is fixed when the node is created and never changed afterwards.
- **Example:**

  ```text
  const stack = new LinkedMinStack();
  stack.push(4); stack.push(2); stack.push(6); stack.push(2);
  stack.getMin() -> 2     stack.pop() -> 2     stack.getMin() -> 2
  stack.pop()    -> 6     stack.pop() -> 2     stack.getMin() -> 4
  stack.size()   -> 1
  ```

- **Explanation:** The nodes, top to bottom, hold values `2, 6, 2, 4` and mins `2, 2, 2, 4`. Popping the first `2` leaves a head whose min is still `2`, because another `2` is below it. After the second `2` leaves, the head is `4` with min `4`.
- **Hints:**
  - **Hint 1:** What is the minimum of a stack made of one new item on top of an older stack?
  - **Hint 2:** It is the smaller of the new value and the older stack's minimum, which the old head already stores.
  - **Hint 3:** `push(value)`: `min = value` if the stack is empty, otherwise the smaller of `value` and `head.min`; `head = new MinNode(value, min, head)`; `count = count + 1`. `getMin`: read `head.min`.
- **Starter code:**

  ```js
  class MinNode {
    constructor(value, min, next) {
      this.value = value;
      this.min = min;
      this.next = next;
    }
  }

  class LinkedMinStack {
    constructor() {
      // TODO: head starts as null and count as 0
    }

    push(value) {
      // TODO: create a MinNode that stores the minimum of its own value and the old minimum
    }

    pop() {
      // TODO: remove the head and return its value (undefined when empty)
    }

    peek() {
      // TODO: return the head's value without removing it
    }

    getMin() {
      // TODO: return the smallest stored value in O(1)
    }

    size() {
      // TODO: how many items are stored
    }

    isEmpty() {
      // TODO: true when nothing is stored
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I solved Problems 1-10 and can write both an array-based and a linked stack from memory.
- [ ] I can say, for any operation, what happens on an empty stack.
- [ ] I solved the bracket problems (21, 36, 37, 41) and can explain what the stack holds at each step.
- [ ] I can evaluate and convert postfix expressions (17, 22, 46) with the operands in the right order.
- [ ] I can build undo, redo and history features (24, 25, 32, 33) and explain why a new action clears the redo stack.
- [ ] I can decode nested strings (35, 42) by saving and restoring context.
- [ ] I can design a min-stack (31, 50) and say why it answers in O(1).
- [ ] I can replace a recursion with my own stack (18, 49).
- [ ] For each problem I solved, I can state its time and space cost and what `n` is.

## Solutions and Explanations

### Solution 01: Start an Array Stack

```js
const assert = require('node:assert/strict');

class ArrayStack {
  constructor() {
    this.items = []; // the top of the stack is the END of this array
  }

  push(value) {
    this.items.push(value);
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }
}

const stack = new ArrayStack();
assert.equal(stack.isEmpty(), true);
assert.equal(stack.size(), 0);
stack.push('a');
stack.push('b');
assert.equal(stack.size(), 2);
assert.equal(stack.isEmpty(), false);
assert.deepEqual(stack.items, ['a', 'b']); // the newest value is at the end: the top

const other = new ArrayStack(); // additional test: two stacks do not share storage
other.push(1);
assert.equal(stack.size(), 2);
assert.equal(other.size(), 1);
console.log('Solution 01: all tests passed');
```

**Approach:** The constructor runs once per `new ArrayStack()`, so writing `this.items = []` there gives every stack its own array. `push` appends at the end, `size` is the array's length, and `isEmpty` asks whether that length is `0`. Choosing the end as the top is what keeps `push` cheap: no other item has to move.

**Dry run:**

| Step | Call | `items` | Result |
|---|---|---|---|
| 1 | `new ArrayStack()` | `[]` | |
| 2 | `isEmpty()` | `[]` | `true` |
| 3 | `push('a')` | `['a']` | |
| 4 | `push('b')` | `['a', 'b']` | |
| 5 | `size()` | `['a', 'b']` | `2` |

**Time complexity:** O(1) per call (`push` is O(1) amortized: the array occasionally grows).

**Space complexity:** O(n) for the n stored items; each call uses O(1) auxiliary space.

**Edge cases:** A new stack is empty (`size()` is `0`); two stacks never share items because each constructor call creates a new array.

**Additional test:** A second stack has its own size (asserted above).

### Solution 02: Peek at the Top

```js
const assert = require('node:assert/strict');

class ArrayStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  size() {
    return this.items.length;
  }

  peek() {
    if (this.items.length === 0) {
      return undefined; // nothing is on top of an empty stack
    }
    return this.items[this.items.length - 1];
  }
}

const stack = new ArrayStack();
assert.equal(new ArrayStack().peek(), undefined);
stack.push('a');
stack.push('b');
stack.push('c');
assert.equal(stack.peek(), 'c');
assert.equal(stack.size(), 3); // peeking removed nothing
assert.equal(stack.peek(), 'c'); // and can be repeated

const falsy = new ArrayStack(); // additional test: falsy values are real items
falsy.push(0);
assert.equal(falsy.peek(), 0);
falsy.push('');
assert.equal(falsy.peek(), '');
console.log('Solution 02: all tests passed');
```

**Approach:** The newest item is in the last slot, index `length - 1`. We read it without touching the array, so the stack is unchanged. The empty check comes first because `items[-1]` would give `undefined` by accident rather than by design, and we want the rule to be written in the code. We test the length, not the value, so `0` and `''` are returned correctly.

**Dry run (stack with `a`, `b`, `c`):**

| Step | `items` | `length - 1` | Returned |
|---|---|---|---|
| `peek()` | `['a', 'b', 'c']` | 2 | `items[2]`, which is `'c'` |
| `peek()` again | `['a', 'b', 'c']` | 2 | `'c'` (nothing changed) |
| empty stack | `[]` | | `undefined` (guard) |

**Time complexity:** O(1). One index read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty stack gives `undefined`; falsy items such as `0` and `''` are returned correctly.

**Additional test:** Pushing `0` then `''` and peeking each time (asserted above).

### Solution 03: Pop the Top Item

```js
const assert = require('node:assert/strict');

class ArrayStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  peek() {
    return this.items[this.items.length - 1];
  }

  size() {
    return this.items.length;
  }

  pop() {
    if (this.items.length === 0) {
      return undefined; // underflow: nothing to remove, nothing changes
    }
    return this.items.pop();
  }
}

const stack = new ArrayStack();
stack.push(1);
stack.push(2);
stack.push(3);
assert.equal(stack.pop(), 3);
assert.equal(stack.pop(), 2);
assert.equal(stack.size(), 1);
assert.equal(stack.pop(), 1);
assert.equal(stack.pop(), undefined);
assert.equal(stack.size(), 0);

stack.push('again'); // additional test: the stack is usable after being emptied
assert.equal(stack.peek(), 'again');
assert.equal(stack.pop(), 'again');
console.log('Solution 03: all tests passed');
```

**Approach:** The array's `pop` removes the last item and returns it, which is exactly what a stack's `pop` must do. The guard for the empty stack makes the "returns `undefined`, changes nothing" rule explicit. Notice what makes `pop` different from `peek`: the size drops by one.

**Dry run:**

| Call | `items` before | Returned | `items` after |
|---|---|---|---|
| `pop()` | `[1, 2, 3]` | `3` | `[1, 2]` |
| `pop()` | `[1, 2]` | `2` | `[1]` |
| `pop()` | `[1]` | `1` | `[]` |
| `pop()` | `[]` | `undefined` | `[]` |

**Time complexity:** O(1). Removing the last array slot moves nothing.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Popping an empty stack returns `undefined` and leaves it empty; a stack can be reused after it was emptied.

**Additional test:** Push `'again'` after emptying, then peek and pop it (asserted above).

### Solution 04: Replay the Commands

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function replayCommands(commands) {
  const stack = new Stack();
  for (const command of commands) {
    if (command[0] === 'push') {
      stack.push(command[1]);
    } else if (command[0] === 'pop') {
      stack.pop(); // popping an empty stack just returns undefined and changes nothing
    }
  }
  return stack.toArray();
}

assert.deepEqual(replayCommands([['push', 1], ['push', 2], ['push', 3], ['pop'], ['push', 9]]), [9, 2, 1]);
assert.deepEqual(replayCommands([['pop'], ['push', 5]]), [5]);
assert.deepEqual(replayCommands([]), []);
assert.deepEqual(replayCommands([['push', 'x'], ['pop'], ['pop']]), []); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The stack does the remembering; we only translate each command into one call. Looking at `command[0]` decides between `push` and `pop`. Because our stack answers `undefined` when popping an empty stack, the "do nothing" rule needs no extra code. Returning `toArray()` lists the survivors from the top down.

**Dry run (first example):**

| Command | Stack after, top first |
|---|---|
| `['push', 1]` | `[1]` |
| `['push', 2]` | `[2, 1]` |
| `['push', 3]` | `[3, 2, 1]` |
| `['pop']` | `[2, 1]` |
| `['push', 9]` | `[9, 2, 1]` |

**Time complexity:** O(c) for c commands, O(1) per command, plus O(n) for the final `toArray` over the n items left.

**Space complexity:** O(n) for the stack and the returned array; O(1) auxiliary besides them.

**Edge cases:** No commands gives `[]`; pops on an empty stack are ignored.

**Additional test:** `[['push', 'x'], ['pop'], ['pop']]` returns `[]` (asserted above).

### Solution 05: Reverse Text Using a Stack

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function reverseWithStack(text) {
  const stack = new Stack();
  for (const char of text) {
    stack.push(char);
  }
  let reversed = '';
  while (!stack.isEmpty()) {
    reversed += stack.pop();
  }
  return reversed;
}

assert.equal(reverseWithStack('stack'), 'kcats');
assert.equal(reverseWithStack(''), '');
assert.equal(reverseWithStack('a b'), 'b a');
assert.equal(reverseWithStack('level'), 'level'); // additional test: a palindrome reads the same
console.log('Solution 05: all tests passed');
```

**Approach:** The stack hands things back in the opposite order from which they went in, so pushing every character and then popping every character reverses the text. The first loop only pushes; the second loop pops until the stack is empty, appending each character to `reversed`. No index arithmetic is needed.

**Dry run (`reverseWithStack('abc')`):**

| Step | Action | Stack, top first | `reversed` |
|---|---|---|---|
| 1-3 | push `a`, `b`, `c` | `[c, b, a]` | `''` |
| 4 | pop `c` | `[b, a]` | `'c'` |
| 5 | pop `b` | `[a]` | `'cb'` |
| 6 | pop `a` | `[]` | `'cba'` |

**Time complexity:** O(n) for n characters: each is pushed once and popped once. (Repeated string concatenation is fine at this size.)

**Space complexity:** O(n) auxiliary for the stack, plus the O(n) result.

**Edge cases:** The empty text pushes nothing and returns `''`; spaces are characters like any other.

**Additional test:** `'level'` (a palindrome) returns `'level'` (asserted above).

### Solution 06: Start a Linked Stack

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class LinkedStack {
  constructor() {
    this.head = null; // the top of the stack
    this.count = 0;
  }

  push(value) {
    this.head = new ListNode(value, this.head); // the new node already points at the old top
    this.count += 1;
  }

  size() {
    return this.count;
  }

  isEmpty() {
    return this.head === null;
  }
}

const stack = new LinkedStack();
assert.equal(stack.isEmpty(), true);
stack.push('a');
stack.push('b');
stack.push('c');
assert.equal(stack.head.value, 'c');
assert.equal(stack.head.next.value, 'b');
assert.equal(stack.head.next.next.value, 'a');
assert.equal(stack.head.next.next.next, null);
assert.equal(stack.size(), 3);
assert.equal(stack.isEmpty(), false);

let walked = 0; // additional test: count matches the real number of nodes
for (let node = stack.head; node !== null; node = node.next) {
  walked += 1;
}
assert.equal(walked, stack.size());
console.log('Solution 06: all tests passed');
```

**Approach:** The top of a linked stack is the head, because adding at the head is the cheap end of a singly linked list. `new ListNode(value, this.head)` builds the node already pointing at the old top, so nothing is lost when `this.head` is reassigned on the same line. `count` is a separate variable, so it must be changed beside every arrow change.

**Dry run (push `'a'`, then `'b'`):**

| Step | `head` | Chain | `count` |
|---|---|---|---|
| new stack | `null` | empty | 0 |
| `push('a')` | node a | `a -> null` | 1 |
| `push('b')` | node b | `b -> a -> null` | 2 |

**Time complexity:** O(1) for every method: a push creates one node and changes one reference.

**Space complexity:** O(n) total for n nodes; O(1) auxiliary per call.

**Edge cases:** The first push gives a one-node chain whose `next` is `null`; an empty stack has `head === null`.

**Additional test:** Walking the chain finds exactly `size()` nodes (asserted above).

### Solution 07: Linked Stack Peek and Pop

```js
const assert = require('node:assert/strict');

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

  size() {
    return this.count;
  }

  peek() {
    if (this.head === null) {
      return undefined;
    }
    return this.head.value;
  }

  pop() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head; // remember it: we still need its value
    this.head = removed.next; // the second node (or null) becomes the top
    this.count -= 1;
    return removed.value;
  }
}

const stack = new LinkedStack();
stack.push(10);
stack.push(20);
assert.equal(stack.peek(), 20);
assert.equal(stack.size(), 2); // peek removed nothing
assert.equal(stack.pop(), 20);
assert.equal(stack.pop(), 10);
assert.equal(stack.pop(), undefined);
assert.equal(stack.head, null);
assert.equal(stack.size(), 0);

stack.push(0); // additional test: a falsy value, and reuse after emptying
assert.equal(stack.peek(), 0);
assert.equal(stack.pop(), 0);
assert.equal(new LinkedStack().peek(), undefined);
console.log('Solution 07: all tests passed');
```

**Approach:** `peek` only reads `head.value`. `pop` has to do three things in the right order: remember the old head, move `head` to the second node, and give back the remembered value. When the popped node was the only one, `removed.next` is already `null`, so `head` becomes `null` with no special case. We test `head === null`, not the value, so `0` works.

**Dry run (`pop` on `20 -> 10`):**

| Step | `removed` | `head` | `count` | Returned |
|---|---|---|---|---|
| before | | node 20 | 2 | |
| `removed = this.head` | node 20 | node 20 | 2 | |
| `this.head = removed.next` | node 20 | node 10 | 2 | |
| `count -= 1`, `return` | node 20 | node 10 | 1 | `20` |

**Time complexity:** O(1). No loops.

**Space complexity:** O(1) auxiliary. The popped node becomes unreachable and is reclaimed by the garbage collector.

**Edge cases:** Empty stack gives `undefined`; popping the last item leaves `head` as `null` and `count` as `0`.

**Additional test:** A pushed `0` is peeked and popped correctly (asserted above).

### Solution 08: Show the Stack Top to Bottom

```js
const assert = require('node:assert/strict');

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

  toArray() {
    const values = [];
    let current = this.head;
    while (current !== null) {
      values.push(current.value);
      current = current.next; // follow the arrow; the stack itself is never changed
    }
    return values;
  }
}

const stack = new LinkedStack();
assert.deepEqual(stack.toArray(), []);
stack.push(1);
stack.push(2);
stack.push(3);
assert.deepEqual(stack.toArray(), [3, 2, 1]);
assert.deepEqual(stack.toArray(), [3, 2, 1]); // additional test: reading twice changes nothing
assert.equal(stack.count, 3);
assert.equal(stack.head.value, 3);
console.log('Solution 08: all tests passed');
```

**Approach:** The top is the head, so a walk from the head visits the items in pop order. `current` is the finger that moves along `next`; the loop ends when it falls off the end (`null`). Walking never changes an arrow, so unlike popping everything it leaves the stack intact.

**Dry run (stack `3 -> 2 -> 1`):**

| Step | `current` | `values` |
|---|---|---|
| start | node 3 | `[]` |
| 1 | node 2 | `[3]` |
| 2 | node 1 | `[3, 2]` |
| 3 | `null` | `[3, 2, 1]` |

**Time complexity:** O(n) for n items.

**Space complexity:** O(n) for the returned array; O(1) auxiliary besides it.

**Edge cases:** The empty stack skips the loop and returns `[]`.

**Additional test:** Calling `toArray()` twice returns the same answer, and `count` and `head` are unchanged (asserted above).

### Solution 09: Throw on an Empty Pop

```js
const assert = require('node:assert/strict');

class StrictStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  isEmpty() {
    return this.items.length === 0;
  }

  pop() {
    if (this.isEmpty()) {
      throw new RangeError('stack is empty'); // fail loudly instead of returning undefined
    }
    return this.items.pop();
  }

  peek() {
    if (this.isEmpty()) {
      throw new RangeError('stack is empty');
    }
    return this.items[this.items.length - 1];
  }
}

const stack = new StrictStack();
stack.push(5);
assert.equal(stack.peek(), 5);
assert.equal(stack.pop(), 5);
assert.throws(() => stack.pop(), { name: 'RangeError', message: 'stack is empty' });
assert.throws(() => stack.peek(), { name: 'RangeError', message: 'stack is empty' });

assert.throws(() => new StrictStack().pop(), RangeError); // additional test: a brand-new stack
stack.push('ok'); // the stack still works after a failed pop
assert.equal(stack.pop(), 'ok');
console.log('Solution 09: all tests passed');
```

**Approach:** Both methods begin with the same guard. When the stack is empty, `throw` stops the method at once, so the array is never touched and nothing changes. `RangeError` is the standard error for "a value outside the allowed range", which fits asking for an item that does not exist. Callers who prefer not to catch errors can test `isEmpty()` first.

**Dry run:**

| Call | `items` | `isEmpty()` | Outcome |
|---|---|---|---|
| `push(5)` | `[5]` | false | |
| `pop()` | `[5]` | false | returns `5`, `items` is `[]` |
| `pop()` | `[]` | true | throws `RangeError('stack is empty')` |
| `peek()` | `[]` | true | throws the same error |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary (the thrown error object is a constant amount).

**Edge cases:** A brand-new stack throws on the first `pop`; after a failed `pop` the stack is still usable.

**Additional test:** `new StrictStack().pop()` throws a `RangeError` (asserted above).

### Solution 10: Drain a Stack

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function drainStack(stack) {
  const removed = [];
  while (!stack.isEmpty()) {
    removed.push(stack.pop()); // every pass removes one item, so the loop must end
  }
  return removed;
}

const full = stackOf([1, 2, 3]);
assert.deepEqual(drainStack(full), [3, 2, 1]);
assert.equal(full.isEmpty(), true);
assert.deepEqual(drainStack(stackOf([])), []);
assert.deepEqual(drainStack(stackOf(['only'])), ['only']); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** We do not know how many items there are, so a `while` loop that asks `isEmpty()` fits. Each pass pops exactly one item, so the stack shrinks and the loop must end. The answer is the pop order, which is the reverse of the push order. Using `peek` in the condition would never end, because `peek` removes nothing.

**Dry run (`stackOf([1, 2, 3])`, top is 3):**

| Pass | `isEmpty()` | Popped | `removed` |
|---|---|---|---|
| 1 | false | 3 | `[3]` |
| 2 | false | 2 | `[3, 2]` |
| 3 | false | 1 | `[3, 2, 1]` |
| check | true | | loop ends |

**Time complexity:** O(n) for n items.

**Space complexity:** O(n) for the returned array; O(1) auxiliary besides it.

**Edge cases:** An empty stack never enters the loop and returns `[]`; a one-item stack returns that item in an array.

**Additional test:** `stackOf(['only'])` drains to `['only']` (asserted above).

### Solution 11: Move the Top Item

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function moveTopItem(fromStack, toStack) {
  if (fromStack.isEmpty()) {
    return false; // popping an empty stack would hand undefined to push
  }
  toStack.push(fromStack.pop());
  return true;
}

const from = stackOf([1, 2, 3]);
const to = stackOf([9]);
assert.equal(moveTopItem(from, to), true);
assert.deepEqual(from.toArray(), [2, 1]);
assert.deepEqual(to.toArray(), [3, 9]);

assert.equal(moveTopItem(stackOf([]), to), false);
assert.deepEqual(to.toArray(), [3, 9]); // unchanged: no undefined was pushed

const single = stackOf(['x']); // additional test: moving the only item empties the source
assert.equal(moveTopItem(single, to), true);
assert.equal(single.isEmpty(), true);
assert.equal(to.peek(), 'x');
console.log('Solution 11: all tests passed');
```

**Approach:** One move is a `pop` from the source followed by a `push` onto the target, written as one line. The only trap is an empty source: `pop()` would answer `undefined` and the target would silently receive it. Checking `isEmpty()` first avoids that and lets the function report whether a move happened.

**Dry run (the first call):**

| Step | `from`, top first | `to`, top first | Returned |
|---|---|---|---|
| start | `[3, 2, 1]` | `[9]` | |
| `from.pop()` gives 3 | `[2, 1]` | `[9]` | |
| `to.push(3)` | `[2, 1]` | `[3, 9]` | `true` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty source returns `false` and changes neither stack; a one-item source becomes empty.

**Additional test:** Moving the single item `'x'` leaves the source empty (asserted above).

### Solution 12: Swap the Top Two

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function swapTopTwo(stack) {
  if (stack.size() < 2) {
    return false; // check BEFORE popping, so a failed swap changes nothing
  }
  const first = stack.pop(); // the old top
  const second = stack.pop(); // the old second item
  stack.push(first); // goes back first, so it ends up underneath...
  stack.push(second); // ...and the old second item becomes the new top
  return true;
}

const stack = stackOf([1, 2, 3]);
assert.equal(swapTopTwo(stack), true);
assert.deepEqual(stack.toArray(), [2, 3, 1]);
const one = stackOf([7]);
assert.equal(swapTopTwo(one), false);
assert.deepEqual(one.toArray(), [7]);
assert.equal(swapTopTwo(stackOf([])), false);

assert.equal(swapTopTwo(stack), true); // additional test: swapping twice restores the order
assert.deepEqual(stack.toArray(), [3, 2, 1]);
console.log('Solution 12: all tests passed');
```

**Approach:** Popping reverses order, and pushing back in the same order they were popped keeps that reversed order. Pop `3`, then `2`; push `3`, then `2`: now `2` is on top and `3` is under it. The size guard runs first, because a pop from a one-item stack would already have changed it before we noticed there was no second item.

**Dry run (`[3, 2, 1]`, top first):**

| Step | `first` | `second` | Stack, top first |
|---|---|---|---|
| start | | | `[3, 2, 1]` |
| `first = pop()` | 3 | | `[2, 1]` |
| `second = pop()` | 3 | 2 | `[1]` |
| `push(first)` | 3 | 2 | `[3, 1]` |
| `push(second)` | 3 | 2 | `[2, 3, 1]` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary: two variables.

**Edge cases:** Empty and one-item stacks return `false` and stay unchanged; items below the top two are never touched.

**Additional test:** Swapping twice gives the original order (asserted above).

### Solution 13: Duplicate the Top

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function duplicateTop(stack) {
  if (stack.isEmpty()) {
    return false;
  }
  stack.push(stack.peek()); // peek reads the top; push adds the copy
  return true;
}

const stack = stackOf([1, 2]);
assert.equal(duplicateTop(stack), true);
assert.deepEqual(stack.toArray(), [2, 2, 1]);
const zero = stackOf([0]);
assert.equal(duplicateTop(zero), true);
assert.deepEqual(zero.toArray(), [0, 0]);
assert.equal(duplicateTop(stackOf([])), false);

const blank = stackOf(['']); // additional test: the empty string is also an item
assert.equal(duplicateTop(blank), true);
assert.equal(blank.size(), 2);
console.log('Solution 13: all tests passed');
```

**Approach:** `peek` reads the top without removing it, and `push` of that value puts the copy on top. The emptiness test uses `isEmpty()`, because testing the peeked value for truthiness would wrongly treat `0`, `''` and `false` as "nothing to copy".

**Dry run (`stackOf([0])`):**

| Step | `isEmpty()` | `peek()` | Stack, top first |
|---|---|---|---|
| start | false | 0 | `[0]` |
| `push(peek())` | false | 0 | `[0, 0]` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary (the stack grows by one item, which is the intended result).

**Edge cases:** Empty stack returns `false`; falsy tops (`0`, `''`) are duplicated.

**Additional test:** A stack holding `''` becomes size 2 (asserted above).

### Solution 14: Pop Until a Value

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function popUntil(stack, target) {
  let removed = 0;
  while (!stack.isEmpty() && stack.peek() !== target) {
    stack.pop();
    removed += 1;
  }
  if (stack.isEmpty()) {
    return -1; // we ran out of items without meeting the target
  }
  return removed;
}

const stack = stackOf([5, 8, 3, 1]);
assert.equal(popUntil(stack, 8), 2);
assert.deepEqual(stack.toArray(), [8, 5]);
assert.equal(popUntil(stackOf([4]), 4), 0);
const missing = stackOf([1, 2]);
assert.equal(popUntil(missing, 9), -1);
assert.equal(missing.isEmpty(), true);

assert.equal(popUntil(stackOf([]), 1), -1); // additional test: an empty stack never contains it
console.log('Solution 14: all tests passed');
```

**Approach:** The loop has two ways to end: the stack runs out, or the top equals `target`. `peek` decides whether to continue and `pop` acts, so the target itself is never removed. After the loop, an empty stack means the target never appeared. The test for emptiness comes first in the condition so that `peek` is never asked about an empty stack.

**Dry run (`[1, 3, 8, 5]`, target 8):**

| Step | Top | Top is 8? | `removed` | Stack, top first |
|---|---|---|---|---|
| 1 | 1 | no, pop | 1 | `[3, 8, 5]` |
| 2 | 3 | no, pop | 2 | `[8, 5]` |
| 3 | 8 | yes, stop | 2 | `[8, 5]` |

**Time complexity:** O(n) for n items in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Target already on top returns `0` and removes nothing; a missing target empties the stack and returns `-1`; an empty stack returns `-1`.

**Additional test:** `popUntil(stackOf([]), 1)` is `-1` (asserted above).

### Solution 15: A Stack That Can Fill Up

```js
const assert = require('node:assert/strict');

class BoundedStack {
  constructor(capacity) {
    this.capacity = capacity;
    this.items = [];
  }

  push(value) {
    if (this.isFull()) {
      return false; // overflow: refuse, and change nothing
    }
    this.items.push(value);
    return true;
  }

  isFull() {
    return this.items.length === this.capacity;
  }

  pop() {
    return this.items.pop();
  }

  size() {
    return this.items.length;
  }
}

const stack = new BoundedStack(2);
assert.equal(stack.push('a'), true);
assert.equal(stack.push('b'), true);
assert.equal(stack.push('c'), false);
assert.equal(stack.isFull(), true);
assert.equal(stack.size(), 2);
assert.equal(stack.pop(), 'b');
assert.equal(stack.isFull(), false);
assert.equal(stack.push('c'), true);

const none = new BoundedStack(0); // additional test: capacity 0 is always full
assert.equal(none.isFull(), true);
assert.equal(none.push(1), false);
assert.equal(none.size(), 0);
console.log('Solution 15: all tests passed');
```

**Approach:** The constructor stores the limit next to the items. "Full" means the item count has reached the limit, so `push` checks that first and reports `false` instead of adding. Returning a boolean lets the caller see whether the push worked; a strict version could throw instead, as in Problem 09.

**Dry run (capacity 2):**

| Call | `items` after | Returned |
|---|---|---|
| `push('a')` | `['a']` | `true` |
| `push('b')` | `['a', 'b']` | `true` |
| `push('c')` | `['a', 'b']` | `false` (full) |
| `pop()` | `['a']` | `'b'` |
| `push('c')` | `['a', 'c']` | `true` |

**Time complexity:** O(1) per call.

**Space complexity:** O(capacity) at most for the stored items; O(1) auxiliary per call.

**Edge cases:** Capacity `0` refuses every push; after a pop there is room again.

**Additional test:** `new BoundedStack(0)` is full and rejects `push(1)` (asserted above).

### Solution 16: Read a Linked List Backwards

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function valuesBackwards(head) {
  const stack = new Stack();
  let current = head;
  while (current !== null) {
    stack.push(current.value); // the walk goes forward...
    current = current.next;
  }
  const backwards = [];
  while (!stack.isEmpty()) {
    backwards.push(stack.pop()); // ...and the pops come out last value first
  }
  return backwards;
}

// Test helper: builds a list from an array of values.
function listFromValues(values) {
  let head = null;
  for (let index = values.length - 1; index >= 0; index -= 1) {
    head = new ListNode(values[index], head);
  }
  return head;
}

assert.deepEqual(valuesBackwards(listFromValues([1, 2, 3])), [3, 2, 1]);
assert.deepEqual(valuesBackwards(null), []);
assert.deepEqual(valuesBackwards(listFromValues(['only'])), ['only']);

const list = listFromValues([4, 5, 6]); // additional test: the list is left exactly as it was
assert.deepEqual(valuesBackwards(list), [6, 5, 4]);
assert.equal(list.value, 4);
assert.equal(list.next.next.next, null);
assert.deepEqual(valuesBackwards(list), [6, 5, 4]);
console.log('Solution 16: all tests passed');
```

**Approach:** A node knows only its successor, so the first value you meet is the one you want last. The stack fixes that: walking forward pushes the values in list order, and popping returns them in the opposite order. Reading the list this way changes no arrow, unlike reversing the list in place (which is a Linked Lists problem). The cost is the extra memory for the stack.

**Dry run (`1 -> 2 -> 3 -> null`):**

| Step | `current` | Stack, top first | `backwards` |
|---|---|---|---|
| walk | node 1 | `[1]` | |
| walk | node 2 | `[2, 1]` | |
| walk | node 3 | `[3, 2, 1]` | |
| walk ends | `null` | `[3, 2, 1]` | `[]` |
| pop | | `[2, 1]` | `[3]` |
| pop, pop | | `[]` | `[3, 2, 1]` |

**Time complexity:** O(n) for n nodes: one walk and one pass of pops.

**Space complexity:** O(n) auxiliary for the stack, plus the O(n) result array.

**Edge cases:** The empty list returns `[]`; a one-node list returns its single value.

**Additional test:** Calling the function twice gives the same answer, so the list was not changed (asserted above).

### Solution 17: Apply One Operator

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function applyOperator(stack, operator) {
  if (stack.size() < 2) {
    return false; // check before popping so that a failure changes nothing
  }
  const right = stack.pop(); // pushed last, so popped first
  const left = stack.pop();
  let result;
  if (operator === '+') {
    result = left + right;
  } else if (operator === '-') {
    result = left - right;
  } else if (operator === '*') {
    result = left * right;
  } else {
    result = left / right;
  }
  stack.push(result);
  return true;
}

const minus = stackOf([8, 2]);
assert.equal(applyOperator(minus, '-'), true);
assert.deepEqual(minus.toArray(), [6]);
const reversed = stackOf([2, 8]);
assert.equal(applyOperator(reversed, '-'), true);
assert.deepEqual(reversed.toArray(), [-6]);
const lonely = stackOf([7]);
assert.equal(applyOperator(lonely, '+'), false);
assert.deepEqual(lonely.toArray(), [7]);

const divide = stackOf([1, 8, 2]); // additional test: items below the top two are untouched
assert.equal(applyOperator(divide, '/'), true);
assert.deepEqual(divide.toArray(), [4, 1]);
console.log('Solution 17: all tests passed');
```

**Approach:** The number pushed last is on top, so it comes off first and is the right operand. Naming the variables `right` and `left` as we pop keeps the subtraction and division the right way round. The result goes back on the stack so the next operator can use it, which is how a postfix calculator chains operations. The size check happens before any pop so that a failed call leaves the stack untouched.

**Dry run (the first example):**

| Step | `right` | `left` | Stack, top first |
|---|---|---|---|
| start | | | `[2, 8]` |
| `right = pop()` | 2 | | `[8]` |
| `left = pop()` | 2 | 8 | `[]` |
| `push(8 - 2)` | 2 | 8 | `[6]` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two numbers returns `false` and changes nothing; `-` and `/` are the operators that expose a wrong operand order.

**Additional test:** `[4, 1]` after dividing `8 / 2` with `1` below (asserted above).

### Solution 18: Factorial With Your Own Stack

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function factorialWithStack(n) {
  const waiting = new Stack(); // one entry per call that is still waiting to multiply
  for (let k = n; k >= 1; k -= 1) {
    waiting.push(k); // calling factorial(k) leaves "multiply by k" waiting
  }
  let result = 1; // factorial(0): the base case returns first
  while (!waiting.isEmpty()) {
    result = result * waiting.pop(); // the newest waiting call finishes first
  }
  return result;
}

function factorialByRecursion(n) { // for comparison only
  if (n === 0) {
    return 1;
  }
  return n * factorialByRecursion(n - 1);
}

assert.equal(factorialWithStack(4), 24);
assert.equal(factorialWithStack(1), 1);
assert.equal(factorialWithStack(0), 1);
assert.equal(factorialWithStack(10), 3628800); // additional test, and agreement with real recursion
for (let n = 0; n <= 15; n += 1) {
  assert.equal(factorialWithStack(n), factorialByRecursion(n));
}
console.log('Solution 18: all tests passed');
```

**Approach:** In the recursion, every call except the base case leaves a multiplication waiting until the call below it returns. The call stack stores those waiting calls, newest on top. Our stack stores the same waiting numbers: pushing `n` first and `1` last means the call that started last (for `1`) is on top, because it is the one that finishes first. After the base answer `1` is in hand, each pop finishes one waiting multiplication, which is exactly what each return does.

**Dry run (`factorialWithStack(3)`):**

| Step | Action | Stack, top first | `result` |
|---|---|---|---|
| 1-3 | push 3, 2, 1 | `[1, 2, 3]` | 1 |
| 4 | pop 1 | `[2, 3]` | `1 * 1 = 1` |
| 5 | pop 2 | `[3]` | `1 * 2 = 2` |
| 6 | pop 3 | `[]` | `2 * 3 = 6` |

**Time complexity:** O(n) for n pushes and n pops.

**Space complexity:** O(n) auxiliary for the stack: the same growth as the real call stack, but a stack you control and can make as large as memory allows.

**Edge cases:** `n = 0` and `n = 1` return `1` (nothing is waiting for `0`).

**Additional test:** For every `n` from 0 to 15 the answer equals the recursive version (asserted above).

### Solution 19: Fix the Queue-Like Pop

```js
const assert = require('node:assert/strict');

class FixedStack {
  constructor() {
    this.items = [];
  }

  push(value) {
    this.items.push(value);
  }

  pop() {
    return this.items.pop(); // remove from the SAME end that push uses: the end
  }

  peek() {
    return this.items[this.items.length - 1];
  }

  size() {
    return this.items.length;
  }
}

const stack = new FixedStack();
stack.push(1);
stack.push(2);
stack.push(3);
assert.equal(stack.peek(), 3);
assert.equal(stack.pop(), 3);
assert.equal(stack.pop(), 2);
assert.equal(stack.size(), 1);
assert.equal(stack.pop(), 1);
assert.equal(stack.pop(), undefined);

stack.push('a'); // additional test: peek and pop always agree
stack.push('b');
assert.equal(stack.peek(), stack.pop());
assert.equal(stack.peek(), 'a');
console.log('Solution 19: all tests passed');
```

**Approach:** `push` adds at the end, so `pop` must remove from the end too. `shift` removed the oldest item, which turned the class into a first-in, first-out queue, and it also slid every remaining item one slot left (O(n) in idea). `items.pop()` removes the newest item, moves nothing, and answers `undefined` for an empty array. The one-word change makes `peek` and `pop` talk about the same item.

**Dry run (push 1, 2, 3, then pop):**

| Version | `items` | `pop()` returns | `items` after |
|---|---|---|---|
| buggy (`shift`) | `[1, 2, 3]` | `1` (oldest) | `[2, 3]` |
| fixed (`pop`) | `[1, 2, 3]` | `3` (newest) | `[1, 2]` |

**Time complexity:** O(1) per operation after the fix (the buggy `shift` is O(n) in idea).

**Space complexity:** O(n) for the stored items; O(1) auxiliary.

**Edge cases:** Popping an empty stack returns `undefined`; one item pops and leaves the stack empty.

**Additional test:** `peek()` equals the value `pop()` then returns (asserted above).

### Solution 20: Look at the Top Three

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function topThree(stack) {
  const taken = [];
  while (taken.length < 3 && !stack.isEmpty()) {
    taken.push(stack.pop());
  }
  for (let index = taken.length - 1; index >= 0; index -= 1) {
    stack.push(taken[index]); // the item removed last goes back first
  }
  return taken;
}

const stack = stackOf([1, 2, 3, 4, 5]);
assert.deepEqual(topThree(stack), [5, 4, 3]);
assert.deepEqual(stack.toArray(), [5, 4, 3, 2, 1]); // restored exactly
assert.deepEqual(topThree(stackOf([7, 8])), [8, 7]);
assert.deepEqual(topThree(stackOf([])), []);

const exact = stackOf([1, 2, 3]); // additional test: exactly three items
assert.deepEqual(topThree(exact), [3, 2, 1]);
assert.deepEqual(exact.toArray(), [3, 2, 1]);
console.log('Solution 20: all tests passed');
```

**Approach:** Looking at deeper items means removing the ones above them. Popping reverses the order, so putting the items back in the **reverse of the popping order** restores the original: the item removed last goes back first. The loop stops when three items are taken or the stack runs out, so short stacks work too.

**Dry run (`[5, 4, 3, 2, 1]`, top first):**

| Step | `taken` | Stack, top first |
|---|---|---|
| start | `[]` | `[5, 4, 3, 2, 1]` |
| 3 pops | `[5, 4, 3]` | `[2, 1]` |
| push `taken[2]` = 3 | `[5, 4, 3]` | `[3, 2, 1]` |
| push `taken[1]` = 4 | `[5, 4, 3]` | `[4, 3, 2, 1]` |
| push `taken[0]` = 5 | `[5, 4, 3]` | `[5, 4, 3, 2, 1]` |

**Time complexity:** O(1): at most three pops and three pushes, whatever the stack size.

**Space complexity:** O(1) auxiliary: the `taken` array never exceeds three items.

**Edge cases:** A stack with fewer than three items returns all of them; an empty stack returns `[]` and nothing is pushed back.

**Additional test:** A stack of exactly three items is returned and restored (asserted above).

### Solution 21: Brackets Inside Quotes

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function isBalancedOutsideQuotes(text) {
  const openerOf = { ')': '(', ']': '[', '}': '{' };
  const stack = new Stack();
  let insideQuotes = false;

  for (const char of text) {
    if (char === '"') {
      insideQuotes = !insideQuotes; // a quote switches the mode on or off
    } else if (insideQuotes) {
      continue; // quoted text is data, not structure
    } else if (char === '(' || char === '[' || char === '{') {
      stack.push(char);
    } else if (Object.hasOwn(openerOf, char)) {
      if (stack.isEmpty() || stack.pop() !== openerOf[char]) {
        return false;
      }
    }
  }
  return stack.isEmpty();
}

assert.equal(isBalancedOutsideQuotes('print("(")'), true);
assert.equal(isBalancedOutsideQuotes('f("a" + [1, (2)])'), true);
assert.equal(isBalancedOutsideQuotes('")"('), false);
assert.equal(isBalancedOutsideQuotes(''), true);
assert.equal(isBalancedOutsideQuotes('"(" + ("x")'), true); // additional test
assert.equal(isBalancedOutsideQuotes('"]"]'), false); // the quoted ] is ignored, the last one is not
console.log('Solution 21: all tests passed');
```

**Approach:** This is the bracket check from the lesson with one extra piece of state. The stack remembers the unmatched openers, and the boolean `insideQuotes` remembers whether we are currently inside a quoted string. A `"` flips the flag; while it is `true`, every other character is skipped, so brackets in strings never touch the stack. Two pieces of state (a stack and a flag) are typical for small parsers.

**Dry run (a text with one quoted bracket):**

The text is `f("(")`: a name, then a bracketed part that contains a quoted opening bracket.

| Step | `char` | `insideQuotes` after | Action | Stack |
|---|---|---|---|---|
| 1 | `f` | false | not a bracket | empty |
| 2 | `(` | false | push | `(` |
| 3 | `"` | true | flip the flag | `(` |
| 4 | `(` | true | skipped | `(` |
| 5 | `"` | false | flip the flag | `(` |
| 6 | `)` | false | pop `(`, matches | empty |

The stack is empty at the end, so the text is balanced.

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) auxiliary: the stack can hold up to n openers.

**Edge cases:** The empty text is balanced; a text with brackets only inside quotes is balanced; a closer with nothing open returns `false` at once.

**Additional test:** `'"]"]'` is `false` because only the second `]` counts (asserted above).

### Solution 22: Safe Postfix Calculator

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function evaluatePostfixSafely(tokens) {
  const stack = new Stack();
  for (const token of tokens) {
    if (token === '+' || token === '-' || token === '*' || token === '/') {
      if (stack.size() < 2) {
        return null; // the operator has fewer than two numbers to work on
      }
      const right = stack.pop();
      const left = stack.pop();
      let result;
      if (token === '+') {
        result = left + right;
      } else if (token === '-') {
        result = left - right;
      } else if (token === '*') {
        result = left * right;
      } else {
        if (right === 0) {
          return null; // division by zero
        }
        result = Math.trunc(left / right);
      }
      if (result === 0) {
        result = 0; // turns a possible -0 into 0 (they are === to each other)
      }
      stack.push(result);
    } else {
      stack.push(Number(token));
    }
  }
  if (stack.size() !== 1) {
    return null; // nothing at all, or numbers left over
  }
  return stack.pop();
}

assert.equal(evaluatePostfixSafely(['4', '13', '5', '/', '+']), 6);
assert.equal(evaluatePostfixSafely(['7', '-2', '/']), -3);
assert.equal(evaluatePostfixSafely(['1', '+']), null);
assert.equal(evaluatePostfixSafely(['1', '2']), null);
assert.equal(evaluatePostfixSafely(['4', '0', '/']), null);
assert.equal(evaluatePostfixSafely([]), null);
assert.equal(evaluatePostfixSafely(['9']), 9);
assert.equal(evaluatePostfixSafely(['-1', '2', '/']), 0); // additional test: truncation gives 0, not -0
console.log('Solution 22: all tests passed');
```

**Approach:** Numbers are pushed. For an operator we first make sure two numbers exist; then `right` comes off first, `left` second, and the result is pushed back. Division checks for a zero divisor and truncates with `Math.trunc`. After the last token a valid expression leaves exactly one number. Two of the three failure checks happen while reading (too few operands, zero divisor) and one at the end (leftovers).

**Dry run (`['4', '13', '5', '/', '+']`):**

| Token | Action | Stack, bottom to top |
|---|---|---|
| `'4'` | push 4 | `4` |
| `'13'` | push 13 | `4 13` |
| `'5'` | push 5 | `4 13 5` |
| `'/'` | right 5, left 13, `trunc(2.6)` is 2, push | `4 2` |
| `'+'` | right 2, left 4, push 6 | `6` |

One number is left, so the answer is `6`.

**Time complexity:** O(n) for n tokens.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** The empty list leaves 0 numbers, so `null`; a lone number is valid; `-1 / 2` truncates to `-0`, which the code turns into `0`.

**Additional test:** `['-1', '2', '/']` returns `0` (asserted above).

### Solution 23: Reverse a Stack With Two Spares

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function moveAll(source, target) { // one full move reverses the order of the items
  while (!source.isEmpty()) {
    target.push(source.pop());
  }
}

function reverseStack(stack) {
  const first = new Stack();
  const second = new Stack();
  moveAll(stack, first); // reversed
  moveAll(first, second); // reversed twice: the original order again
  moveAll(second, stack); // reversed three times: the opposite order, in the original stack
}

const stack = stackOf([1, 2, 3]);
reverseStack(stack);
assert.deepEqual(stack.toArray(), [1, 2, 3]); // 1 is on top now: it was the bottom item
const empty = stackOf([]);
reverseStack(empty);
assert.equal(empty.isEmpty(), true);

const longer = stackOf(['a', 'b', 'c', 'd']); // additional test: reversing twice restores the stack
assert.deepEqual(longer.toArray(), ['d', 'c', 'b', 'a']);
reverseStack(longer);
assert.deepEqual(longer.toArray(), ['a', 'b', 'c', 'd']);
reverseStack(longer);
assert.deepEqual(longer.toArray(), ['d', 'c', 'b', 'a']);
console.log('Solution 23: all tests passed');
```

**Approach:** Each full move from one stack to another reverses the order, so an **odd** number of moves reverses and an even number restores. One move would end in a spare stack, not the original; so the least odd number that ends in the original is three: `stack` to `first`, `first` to `second`, `second` back to `stack`. The helper `moveAll` removes the repetition of the loop.

**Dry run (`stack` top first `[3, 2, 1]`):**

| Step | `stack` | `first` | `second` |
|---|---|---|---|
| start | `[3, 2, 1]` | `[]` | `[]` |
| `moveAll(stack, first)` | `[]` | `[1, 2, 3]` | `[]` |
| `moveAll(first, second)` | `[]` | `[]` | `[3, 2, 1]` |
| `moveAll(second, stack)` | `[1, 2, 3]` | `[]` | `[]` |

**Time complexity:** O(n) for n items: each is moved three times.

**Space complexity:** O(n) auxiliary for the two spare stacks (each holds all n items at its fullest, one at a time).

**Edge cases:** An empty stack stays empty; a one-item stack is unchanged by reversal.

**Additional test:** Reversing a four-item stack gives the opposite order, and reversing it again gives the original (asserted above).

### Solution 24: Undo a Bank Transaction

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

class Account {
  constructor() {
    this.balance = 0;
    this.history = new Stack(); // records of successful actions: { kind, amount }
  }

  deposit(amount) {
    this.balance += amount;
    this.history.push({ kind: 'deposit', amount });
  }

  withdraw(amount) {
    if (amount > this.balance) {
      return false; // refused: nothing changes and nothing is recorded
    }
    this.balance -= amount;
    this.history.push({ kind: 'withdraw', amount });
    return true;
  }

  undo() {
    if (this.history.isEmpty()) {
      return false;
    }
    const last = this.history.pop();
    if (last.kind === 'deposit') {
      this.balance -= last.amount; // the opposite of depositing
    } else {
      this.balance += last.amount; // the opposite of withdrawing
    }
    return true;
  }
}

const account = new Account();
account.deposit(50);
assert.equal(account.withdraw(20), true);
assert.equal(account.balance, 30);
assert.equal(account.withdraw(100), false);
assert.equal(account.balance, 30);
assert.equal(account.undo(), true);
assert.equal(account.balance, 50);
assert.equal(account.undo(), true);
assert.equal(account.balance, 0);
assert.equal(account.undo(), false);

const second = new Account(); // additional test: undo only the newest action each time
second.deposit(100);
second.withdraw(30);
second.deposit(5);
second.undo();
assert.equal(second.balance, 70);
console.log('Solution 24: all tests passed');
```

**Approach:** A snapshot of the balance would also work, but storing the **action** is the more general idea: any action that knows its opposite can be undone, even when the old state is large. Each record holds the kind and the amount, and `undo` applies the opposite. Only successful actions are recorded, so a refused withdrawal can never be "undone" by mistake.

**Dry run:**

| Call | `balance` | History, top first |
|---|---|---|
| `deposit(50)` | 50 | `deposit 50` |
| `withdraw(20)` | 30 | `withdraw 20`, `deposit 50` |
| `withdraw(100)` | 30 (refused) | unchanged |
| `undo()` | 50 (add 20 back) | `deposit 50` |
| `undo()` | 0 (subtract 50) | empty |
| `undo()` | 0 | `false` returned |

**Time complexity:** O(1) per method.

**Space complexity:** O(k) for k recorded actions; O(1) auxiliary per call.

**Edge cases:** Undo with an empty history returns `false`; a refused withdrawal is not recorded; a withdrawal equal to the balance is allowed (`amount > balance` is the refusal test).

**Additional test:** Deposit 100, withdraw 30, deposit 5, one undo leaves 70 (asserted above).

### Solution 25: Browser Back Button

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

class BackHistory {
  constructor(homePage) {
    this.current = homePage; // the page you are on is NOT on the stack
    this.left = new Stack(); // the pages you left, newest on top
  }

  visit(page) {
    this.left.push(this.current); // remember the page we are leaving
    this.current = page;
  }

  back() {
    if (!this.left.isEmpty()) {
      this.current = this.left.pop();
    }
    return this.current;
  }

  currentPage() {
    return this.current;
  }
}

const browser = new BackHistory('home');
browser.visit('news');
browser.visit('sport');
assert.equal(browser.currentPage(), 'sport');
assert.equal(browser.back(), 'news');
assert.equal(browser.back(), 'home');
assert.equal(browser.back(), 'home'); // nothing earlier: stays put
assert.equal(browser.currentPage(), 'home');

browser.visit('a'); // additional test: visiting again after going back
browser.visit('b');
assert.equal(browser.back(), 'a');
assert.equal(browser.back(), 'home');
console.log('Solution 25: all tests passed');
```

**Approach:** The page you are viewing is kept in its own variable, and the stack holds only the pages you **left**. Visiting pushes the page you leave and replaces `current`. Going back pops the newest left page into `current`. Keeping the current page off the stack makes the empty-stack case mean exactly "no earlier page", which is when Back does nothing.

**Dry run:**

| Call | `current` | `left`, top first |
|---|---|---|
| `new BackHistory('home')` | home | empty |
| `visit('news')` | news | `[home]` |
| `visit('sport')` | sport | `[news, home]` |
| `back()` | news | `[home]` |
| `back()` | home | empty |
| `back()` | home (no change) | empty |

**Time complexity:** O(1) per call.

**Space complexity:** O(v) for v visited pages.

**Edge cases:** Back with no earlier page stays on the current page; the home page is never lost because it is pushed on the first visit.

**Additional test:** Visiting new pages after going back, then going back again (asserted above).

### Solution 26: Baseball Game Scores

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function totalBaseballScore(operations) {
  const scores = new Stack();
  for (const operation of operations) {
    if (operation === 'C') {
      scores.pop(); // cancel the previous score
    } else if (operation === 'D') {
      scores.push(2 * scores.peek()); // double the previous score
    } else if (operation === '+') {
      const last = scores.pop(); // take the top off to reach the one below it...
      const beforeLast = scores.peek();
      scores.push(last); // ...and put it back, so both scores stay recorded
      scores.push(last + beforeLast);
    } else {
      scores.push(Number(operation));
    }
  }
  let total = 0;
  while (!scores.isEmpty()) {
    total += scores.pop();
  }
  return total;
}

assert.equal(totalBaseballScore(['5', '2', 'C', 'D', '+']), 30);
assert.equal(totalBaseballScore(['5', '-2', '4', 'C', 'D', '9', '+', '+']), 27);
assert.equal(totalBaseballScore(['1']), 1);
assert.equal(totalBaseballScore(['3', 'C']), 0); // additional test: everything cancelled
console.log('Solution 26: all tests passed');
```

**Approach:** Every operation talks about the **most recent** scores, so the recorded scores live on a stack. `'C'` pops. `'D'` peeks at the top and pushes twice that. `'+'` needs the top two without destroying them: pop the top, peek at the one below, push the top back, then push the sum. The final total is found by draining the stack.

**Dry run (`['5', '2', 'C', 'D', '+']`):**

| Operation | Action | Stack, bottom to top |
|---|---|---|
| `'5'` | push 5 | `5` |
| `'2'` | push 2 | `5 2` |
| `'C'` | pop | `5` |
| `'D'` | push 2 * 5 | `5 10` |
| `'+'` | pop 10, peek 5, push 10, push 15 | `5 10 15` |

The total is `5 + 10 + 15 = 30`.

**Time complexity:** O(n) for n operations; every operation is O(1).

**Space complexity:** O(n) for the stack.

**Edge cases:** A single score returns itself; cancelling every score gives `0`; negative scores (`'-2'`) are converted by `Number`.

**Additional test:** `['3', 'C']` returns `0` (asserted above).

### Solution 27: Simplify a File Path

```js
const assert = require('node:assert/strict');

function simplifyPath(path) {
  const folders = []; // a plain array used as a stack: push, pop and length only
  for (const part of path.split('/')) {
    if (part === '' || part === '.') {
      continue; // empty pieces (from //) and "this folder" change nothing
    }
    if (part === '..') {
      if (folders.length > 0) {
        folders.pop(); // go up one folder; at the root there is nowhere to go
      }
    } else {
      folders.push(part);
    }
  }
  return '/' + folders.join('/');
}

assert.equal(simplifyPath('/a/./b/../../c/'), '/c');
assert.equal(simplifyPath('/home//foo/'), '/home/foo');
assert.equal(simplifyPath('/../'), '/');
assert.equal(simplifyPath('/'), '/');
assert.equal(simplifyPath('/a/b/c'), '/a/b/c');
assert.equal(simplifyPath('/...'), '/...'); // additional test: three dots is an ordinary name
assert.equal(simplifyPath('/a/../..'), '/');
console.log('Solution 27: all tests passed');
```

**Approach:** Walking a path is "enter a folder, enter another, go up": exactly push and pop. `split('/')` cuts the path into pieces; empty pieces and `'.'` do nothing, `'..'` pops (if possible) and every other piece is a folder name that gets pushed. The array is a stack because we only touch its end. Joining the names from bottom to top in front of one `/` rebuilds the path, and an empty stack yields the root `/`.

**Dry run (`'/a/./b/../../c/'`):**

| `part` | Action | `folders` |
|---|---|---|
| `''` (before the first `/`) | skip | `[]` |
| `a` | push | `[a]` |
| `.` | skip | `[a]` |
| `b` | push | `[a, b]` |
| `..` | pop | `[a]` |
| `..` | pop | `[]` |
| `c` | push | `[c]` |
| `''` (after the last `/`) | skip | `[c]` |

The result is `'/' + 'c'`, which is `'/c'`.

**Time complexity:** O(n) for a path of n characters.

**Space complexity:** O(n) auxiliary for the pieces and the stack.

**Edge cases:** `..` at the root is ignored; `/` alone gives `/`; trailing and repeated slashes produce empty pieces that are skipped.

**Additional test:** `'/...'` stays `'/...'` and `'/a/../..'` is `'/'` (asserted above).

### Solution 28: Clear the Digits

```js
const assert = require('node:assert/strict');

function clearDigits(text) {
  const survivors = []; // a plain array used as a stack of the characters that remain
  for (const char of text) {
    if (char >= '0' && char <= '9') {
      survivors.pop(); // a digit deletes the closest surviving character to its left
    } else {
      survivors.push(char);
    }
  }
  return survivors.join('');
}

assert.equal(clearDigits('abc'), 'abc');
assert.equal(clearDigits('cb34'), '');
assert.equal(clearDigits('a1b2c'), 'c');
assert.equal(clearDigits(''), '');
assert.equal(clearDigits('ab1c'), 'ac'); // additional test: the digit removes only the letter before it
console.log('Solution 28: all tests passed');
```

**Approach:** "The closest non-digit to the left that has not been deleted" is the newest survivor, which is the top of a stack of survivors. So a digit pops one survivor and any other character is pushed. The digit itself is never pushed, so it disappears too. A single pass finishes the job, and joining the array gives the result in the right order.

**Dry run (`'a1b2c'`):**

| `char` | Action | `survivors` |
|---|---|---|
| `a` | push | `[a]` |
| `1` | digit: pop | `[]` |
| `b` | push | `[b]` |
| `2` | digit: pop | `[]` |
| `c` | push | `[c]` |

The answer is `'c'`.

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) auxiliary for the survivors.

**Edge cases:** The empty text gives `''`; a text with no digits is returned unchanged; a text whose letters are all deleted gives `''`.

**Additional test:** `'ab1c'` returns `'ac'` (asserted above).

### Solution 29: Copy a Stack in Order

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function copyStack(source) {
  const spare = new Stack();
  while (!source.isEmpty()) {
    spare.push(source.pop()); // phase 1: this reverses the order
  }
  const copy = new Stack();
  while (!spare.isEmpty()) {
    const item = spare.pop(); // phase 2: reversing again gives the original order
    source.push(item); // restore the original...
    copy.push(item); // ...and build the copy at the same time
  }
  return copy;
}

const original = stackOf([1, 2, 3]);
const copy = copyStack(original);
assert.deepEqual(copy.toArray(), [3, 2, 1]);
assert.deepEqual(original.toArray(), [3, 2, 1]);
assert.equal(copyStack(stackOf([])).isEmpty(), true);

copy.push(99); // additional test: the copy is independent of the original
assert.deepEqual(original.toArray(), [3, 2, 1]);
assert.deepEqual(copy.toArray(), [99, 3, 2, 1]);
console.log('Solution 29: all tests passed');
```

**Approach:** Moving every item from one stack to another reverses the order. Doing it twice restores it. In phase 1 the items go from `source` to `spare` (reversed). In phase 2 they come off `spare` in the original push order, and each one is pushed onto `source` (rebuilding it) and onto `copy` (building the copy) at the same moment.

**Dry run (`source` top first `[3, 2, 1]`):**

| Step | `source` | `spare` | `copy` |
|---|---|---|---|
| start | `[3, 2, 1]` | `[]` | `[]` |
| phase 1 done | `[]` | `[1, 2, 3]` | `[]` |
| pop 1 from spare | `[1]` | `[2, 3]` | `[1]` |
| pop 2 from spare | `[2, 1]` | `[3]` | `[2, 1]` |
| pop 3 from spare | `[3, 2, 1]` | `[]` | `[3, 2, 1]` |

**Time complexity:** O(n) for n items: each is moved twice.

**Space complexity:** O(n) auxiliary for the spare stack, plus the O(n) copy that is the output.

**Edge cases:** An empty stack gives an empty copy and the loops never run.

**Additional test:** Changing the copy leaves the original alone (asserted above).

### Solution 30: Insert Into a Sorted Stack

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function insertIntoSortedStack(stack, value) {
  const spare = new Stack();
  while (!stack.isEmpty() && stack.peek() < value) {
    spare.push(stack.pop()); // these items belong above the new value
  }
  stack.push(value);
  while (!spare.isEmpty()) {
    stack.push(spare.pop()); // popping the spare reverses them back into the right order
  }
}

const stack = stackOf([8, 5, 3, 1]); // top first: [1, 3, 5, 8]
insertIntoSortedStack(stack, 4);
assert.deepEqual(stack.toArray(), [1, 3, 4, 5, 8]);
insertIntoSortedStack(stack, 0);
assert.deepEqual(stack.toArray(), [0, 1, 3, 4, 5, 8]);
insertIntoSortedStack(stack, 9);
assert.deepEqual(stack.toArray(), [0, 1, 3, 4, 5, 8, 9]);

const empty = stackOf([]); // additional test: an empty stack and a duplicate value
insertIntoSortedStack(empty, 7);
insertIntoSortedStack(empty, 7);
assert.deepEqual(empty.toArray(), [7, 7]);
console.log('Solution 30: all tests passed');
```

**Approach:** The new value belongs below every smaller item and above every larger-or-equal one, but a stack can only be changed at the top. So lift the smaller items off onto a spare stack, push the value, and drop the lifted items back. The spare reverses them, and putting them back reverses them again, so their original order is restored. The loop checks `isEmpty()` first so `peek` is never asked about an empty stack.

**Dry run (`[1, 3, 5, 8]`, insert 4):**

| Step | `stack`, top first | `spare`, top first |
|---|---|---|
| start | `[1, 3, 5, 8]` | `[]` |
| 1 < 4: move | `[3, 5, 8]` | `[1]` |
| 3 < 4: move | `[5, 8]` | `[3, 1]` |
| 5 < 4 is false: push 4 | `[4, 5, 8]` | `[3, 1]` |
| move spare back | `[3, 4, 5, 8]`, then `[1, 3, 4, 5, 8]` | `[]` |

**Time complexity:** O(n) for n items in the worst case (a value larger than everything moves all of them twice).

**Space complexity:** O(n) auxiliary for the spare stack in the worst case.

**Edge cases:** An empty stack just receives the value; a value smaller than everything is pushed immediately; a duplicate lands next to its equal.

**Additional test:** Two `7`s into an empty stack give `[7, 7]` (asserted above).

### Solution 31: A Stack That Knows Its Minimum

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

class MinStack {
  constructor() {
    this.values = new Stack();
    // minimums holds, level by level, the smallest value at or below that level of `values`
    this.minimums = new Stack();
  }

  push(value) {
    this.values.push(value);
    if (this.minimums.isEmpty() || value < this.minimums.peek()) {
      this.minimums.push(value); // a new smallest value
    } else {
      this.minimums.push(this.minimums.peek()); // the old minimum still holds at this level
    }
  }

  pop() {
    if (this.values.isEmpty()) {
      return undefined;
    }
    this.minimums.pop(); // both stacks always have the same height
    return this.values.pop();
  }

  peek() {
    return this.values.peek();
  }

  getMin() {
    return this.minimums.peek();
  }
}

const stack = new MinStack();
stack.push(5);
stack.push(3);
stack.push(7);
assert.equal(stack.getMin(), 3);
assert.equal(stack.pop(), 7);
assert.equal(stack.getMin(), 3);
assert.equal(stack.pop(), 3);
assert.equal(stack.getMin(), 5);
assert.equal(new MinStack().getMin(), undefined);

const dupes = new MinStack(); // additional test: duplicates of the minimum
dupes.push(2);
dupes.push(2);
dupes.pop();
assert.equal(dupes.getMin(), 2);
dupes.pop();
assert.equal(dupes.getMin(), undefined);
console.log('Solution 31: all tests passed');
```

**Approach:** Finding the minimum by scanning would cost O(n). Instead, the second stack remembers the answer **for every height** of the first one: the minimum of everything from the bottom up to that level. When an item is popped, its level's minimum is popped with it, and the previous level's answer is exposed. Pushing needs only one comparison with the current minimum, so every operation is O(1).

**Dry run:**

| Call | `values`, bottom to top | `minimums`, bottom to top | Returned |
|---|---|---|---|
| `push(5)` | `5` | `5` | |
| `push(3)` | `5 3` | `5 3` | |
| `push(7)` | `5 3 7` | `5 3 3` | |
| `getMin()` | | | `3` |
| `pop()` | `5 3` | `5 3` | `7` |
| `pop()` | `5` | `5` | `3` |
| `getMin()` | | | `5` |

**Time complexity:** O(1) for every operation.

**Space complexity:** O(n) for n items: the second stack doubles the storage.

**Edge cases:** Empty stack gives `undefined` for `pop`, `peek` and `getMin`; duplicated minimums stay correct because each level records its own answer.

**Additional test:** Two equal values, one popped: the minimum is still `2` (asserted above).

### Solution 32: Undo and Redo a Shopping Cart

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

class ShoppingCart {
  constructor() {
    this.contents = [];
    this.undoStack = new Stack(); // actions that can be undone, newest on top
    this.redoStack = new Stack(); // actions that were undone, newest on top
  }

  perform(action) {
    if (action.kind === 'add') {
      this.contents.push(action.item);
    } else if (action.kind === 'remove') {
      this.contents.pop();
    } else {
      this.contents = []; // kind 'empty'
    }
  }

  unperform(action) { // the opposite of perform
    if (action.kind === 'add') {
      this.contents.pop();
    } else if (action.kind === 'remove') {
      this.contents.push(action.item);
    } else {
      this.contents = action.items.slice(); // copy, so later changes do not alter the record
    }
  }

  record(action) { // every NEW action goes through here
    this.perform(action);
    this.undoStack.push(action);
    this.redoStack = new Stack(); // a new action makes the old redo history meaningless
  }

  add(item) {
    this.record({ kind: 'add', item });
  }

  removeLastItem() {
    if (this.contents.length === 0) {
      return false;
    }
    this.record({ kind: 'remove', item: this.contents[this.contents.length - 1] });
    return true;
  }

  emptyCart() {
    if (this.contents.length === 0) {
      return false;
    }
    this.record({ kind: 'empty', items: this.contents.slice() });
    return true;
  }

  undo() {
    if (this.undoStack.isEmpty()) {
      return false;
    }
    const action = this.undoStack.pop();
    this.unperform(action);
    this.redoStack.push(action);
    return true;
  }

  redo() {
    if (this.redoStack.isEmpty()) {
      return false;
    }
    const action = this.redoStack.pop();
    this.perform(action);
    this.undoStack.push(action);
    return true;
  }

  items() {
    return this.contents.slice();
  }
}

const cart = new ShoppingCart();
cart.add('milk');
cart.add('eggs');
assert.equal(cart.emptyCart(), true);
assert.deepEqual(cart.items(), []);
assert.equal(cart.undo(), true);
assert.deepEqual(cart.items(), ['milk', 'eggs']);
assert.equal(cart.undo(), true);
assert.deepEqual(cart.items(), ['milk']);
assert.equal(cart.redo(), true);
assert.deepEqual(cart.items(), ['milk', 'eggs']);
cart.add('tea');
assert.equal(cart.redo(), false);
assert.deepEqual(cart.items(), ['milk', 'eggs', 'tea']);

const fresh = new ShoppingCart(); // additional test: nothing to undo, redo or remove
assert.equal(fresh.undo(), false);
assert.equal(fresh.redo(), false);
assert.equal(fresh.removeLastItem(), false);
assert.equal(fresh.emptyCart(), false);
fresh.add('a');
fresh.removeLastItem();
fresh.undo();
assert.deepEqual(fresh.items(), ['a']);
console.log('Solution 32: all tests passed');
```

**Approach:** Each action knows how to be performed and how to be reversed, so the stacks hold small action records. `record` is the single door for new actions: it performs the action, pushes it on the undo stack, and empties the redo stack. `undo` moves a record from the undo stack to the redo stack after reversing it; `redo` moves it back after performing it again. The `empty` record saves a **copy** of the removed items, because that information is lost otherwise.

**Dry run (the example):**

| Call | Cart | Undo stack, top first | Redo stack, top first |
|---|---|---|---|
| `add('milk')`, `add('eggs')` | `[milk, eggs]` | `add eggs, add milk` | empty |
| `emptyCart()` | `[]` | `empty, add eggs, add milk` | empty |
| `undo()` | `[milk, eggs]` | `add eggs, add milk` | `empty` |
| `undo()` | `[milk]` | `add milk` | `add eggs, empty` |
| `redo()` | `[milk, eggs]` | `add eggs, add milk` | `empty` |
| `add('tea')` | `[milk, eggs, tea]` | `add tea, add eggs, add milk` | empty (cleared) |

**Time complexity:** O(1) for `add`, `removeLastItem` and for undoing or redoing them. `emptyCart`, undoing it and `items()` copy the n items in the cart, so they are O(n).

**Space complexity:** O(h + n) for the h recorded actions and the cart contents.

**Edge cases:** Undo and redo on a fresh cart return `false`; removing from an empty cart records nothing; a new action empties the redo stack.

**Additional test:** Add, remove the last item, then undo brings the item back (asserted above).

### Solution 33: Browser History With Forward

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

class BrowserHistory {
  constructor(homePage) {
    this.currentPage = homePage;
    this.backStack = new Stack(); // pages behind you, newest on top
    this.forwardStack = new Stack(); // pages ahead of you, nearest on top
  }

  visit(url) {
    this.backStack.push(this.currentPage);
    this.currentPage = url;
    this.forwardStack = new Stack(); // visiting a new page erases the forward history
  }

  back(steps) {
    let remaining = steps;
    while (remaining > 0 && !this.backStack.isEmpty()) {
      this.forwardStack.push(this.currentPage);
      this.currentPage = this.backStack.pop();
      remaining -= 1;
    }
    return this.currentPage;
  }

  forward(steps) {
    let remaining = steps;
    while (remaining > 0 && !this.forwardStack.isEmpty()) {
      this.backStack.push(this.currentPage);
      this.currentPage = this.forwardStack.pop();
      remaining -= 1;
    }
    return this.currentPage;
  }

  current() {
    return this.currentPage;
  }
}

const history = new BrowserHistory('home');
history.visit('a');
history.visit('b');
history.visit('c');
assert.equal(history.back(1), 'b');
assert.equal(history.back(1), 'a');
assert.equal(history.forward(1), 'b');
history.visit('d');
assert.equal(history.forward(2), 'd'); // 'c' was erased
assert.equal(history.back(2), 'a');
assert.equal(history.back(7), 'home');
assert.equal(history.forward(1), 'a'); // additional test: forward works after a long back
assert.equal(history.current(), 'a');
console.log('Solution 33: all tests passed');
```

**Approach:** Two stacks and one variable describe the whole situation: pages behind you, the page you are on, and pages ahead of you. Moving back pushes the current page onto the forward stack and takes a page from the back stack; moving forward is the mirror image. Each `while` loop also stops when its stack runs out, which is how "up to `steps` pages" is honoured. A new `visit` empties the forward stack, because the old future no longer exists.

**Dry run (after `visit` a, b, c):**

| Call | `backStack`, top first | `current` | `forwardStack`, top first |
|---|---|---|---|
| after visits | `[b, a, home]` | c | empty |
| `back(1)` | `[a, home]` | b | `[c]` |
| `back(1)` | `[home]` | a | `[b, c]` |
| `forward(1)` | `[a, home]` | b | `[c]` |
| `visit('d')` | `[b, a, home]` | d | empty (erased) |
| `back(2)` | `[home]` | a | `[b, d]` |

**Time complexity:** O(1) for `visit` and `current`; O(min(steps, h)) for `back` and `forward`, where h is the number of pages in that direction.

**Space complexity:** O(v) for v pages in the history.

**Edge cases:** Steps larger than the history stop at the first or last page; `visit` after going back removes the forward pages.

**Additional test:** After `back(7)` to `home`, `forward(1)` returns `'a'` (asserted above).

### Solution 34: Check Matching HTML Tags

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function hasMatchingTags(html) {
  const openTags = new Stack();
  let index = 0;
  while (index < html.length) {
    if (html[index] === '<') {
      const end = html.indexOf('>', index);
      const tag = html.slice(index + 1, end); // the text between < and >
      if (tag[0] === '/') {
        const name = tag.slice(1);
        if (openTags.isEmpty() || openTags.pop() !== name) {
          return false; // nothing open, or the newest open tag has another name
        }
      } else {
        openTags.push(tag);
      }
      index = end + 1; // continue after the >
    } else {
      index += 1; // plain text
    }
  }
  return openTags.isEmpty();
}

assert.equal(hasMatchingTags('<div><p>Hi</p></div>'), true);
assert.equal(hasMatchingTags('<b><i>text</b></i>'), false);
assert.equal(hasMatchingTags('<p>unclosed'), false);
assert.equal(hasMatchingTags('plain text'), true);
assert.equal(hasMatchingTags('</p>'), false);
assert.equal(hasMatchingTags('<a></a><b></b>'), true); // additional test: two siblings
assert.equal(hasMatchingTags('<p><p></p>'), false);
console.log('Solution 34: all tests passed');
```

**Approach:** It is the bracket algorithm with names instead of characters. At each `<` we find the closing `>` with `indexOf`, cut out the name between them, and decide: a name starting with `/` closes the newest open tag (pop and compare); anything else opens a tag (push the name). Text outside tags is skipped one character at a time. A well-formed page ends with nothing open.

**Dry run (`'<b><i>text</b></i>'`):**

| Step | Tag read | Action | Stack, bottom to top |
|---|---|---|---|
| 1 | `b` | opening: push | `b` |
| 2 | `i` | opening: push | `b i` |
| 3 | (text) | skipped | `b i` |
| 4 | `/b` | closing: pop gives `i`, not `b`. Mismatch | |

The function returns `false`.

**Time complexity:** O(n) for n characters: each character is examined once, and each `indexOf` scan starts where we are.

**Space complexity:** O(d) for d, the deepest nesting (at most the number of open tags).

**Edge cases:** Plain text with no tags is fine; a closing tag with nothing open returns `false`; an unclosed tag is caught by the final emptiness check.

**Additional test:** `'<p><p></p>'` is `false` because one `p` stays open (asserted above).

### Solution 35: Decode Single-Digit Repeats

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function decodeSingleDigit(code) {
  const saved = new Stack(); // contexts waiting while we decode the inside of a bracket
  let current = ''; // the text of the level we are working on
  let count = 0; // the digit we saw most recently
  for (const char of code) {
    if (char >= '0' && char <= '9') {
      count = Number(char);
    } else if (char === '[') {
      saved.push({ before: current, count }); // save the outside...
      current = ''; // ...and start the inside from scratch
    } else if (char === ']') {
      const outside = saved.pop();
      current = outside.before + current.repeat(outside.count); // restore the outside
    } else {
      current += char;
    }
  }
  return current;
}

assert.equal(decodeSingleDigit('3[a]2[bc]'), 'aaabcbc');
assert.equal(decodeSingleDigit('2[a3[b]]'), 'abbbabbb');
assert.equal(decodeSingleDigit('x2[y]z'), 'xyyz');
assert.equal(decodeSingleDigit(''), '');
assert.equal(decodeSingleDigit('2[2[2[a]]]'), 'aaaaaaaa'); // additional test: three levels deep
console.log('Solution 35: all tests passed');
```

**Approach:** Each `[` opens a deeper level. Before diving in we must remember two things about the level we leave: the text built so far (`before`) and the repeat count that applies to the inside. They go on a stack as one record. The inside starts with an empty `current`. When `]` closes the level, we pop the record, repeat the inside text and glue it after `before`. The stack depth equals the current nesting depth, and the most recently opened level is always closed first.

**Dry run (`'2[a3[b]]'`):**

| `char` | Action | `current` | `count` | Stack, bottom to top |
|---|---|---|---|---|
| `2` | remember the digit | `''` | 2 | |
| `[` | push `{before: '', count: 2}`; reset `current` | `''` | 2 | `{'',2}` |
| `a` | append | `'a'` | 2 | `{'',2}` |
| `3` | remember the digit | `'a'` | 3 | `{'',2}` |
| `[` | push `{before: 'a', count: 3}`; reset | `''` | 3 | `{'',2} {a,3}` |
| `b` | append | `'b'` | 3 | `{'',2} {a,3}` |
| `]` | pop `{a,3}`: `'a' + 'bbb'` | `'abbb'` | 3 | `{'',2}` |
| `]` | pop `{'',2}`: `'' + 'abbbabbb'` | `'abbbabbb'` | 3 | empty |

**Time complexity:** O(n + m) for a code of n characters and decoded length m, since each repeat builds its text once.

**Space complexity:** O(n + m) auxiliary: the saved contexts plus the strings being built.

**Edge cases:** The empty code gives `''`; letters outside any bracket are kept; a repeat of `1` keeps the text once.

**Additional test:** `'2[2[2[a]]]'` returns eight `a`s (asserted above).

### Solution 36: Remove the Unmatched Brackets

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function removeUnmatchedParentheses(text) {
  const openIndexes = new Stack(); // positions of ( that are still waiting for a )
  const doomed = new Set(); // positions of brackets to delete
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === '(') {
      openIndexes.push(index);
    } else if (text[index] === ')') {
      if (openIndexes.isEmpty()) {
        doomed.add(index); // a ) with nothing to close
      } else {
        openIndexes.pop(); // matched with the newest open (
      }
    }
  }
  while (!openIndexes.isEmpty()) {
    doomed.add(openIndexes.pop()); // every ( still waiting was never closed
  }
  let result = '';
  for (let index = 0; index < text.length; index += 1) {
    if (!doomed.has(index)) {
      result += text[index];
    }
  }
  return result;
}

assert.equal(removeUnmatchedParentheses('lee(t(c)o)de)'), 'lee(t(c)o)de');
assert.equal(removeUnmatchedParentheses('a)b(c)d'), 'ab(c)d');
assert.equal(removeUnmatchedParentheses('))(('), '');
assert.equal(removeUnmatchedParentheses('(a(b(c)d)'), 'a(b(c)d)');
assert.equal(removeUnmatchedParentheses('abc'), 'abc'); // additional tests
assert.equal(removeUnmatchedParentheses('()'), '()');
assert.equal(removeUnmatchedParentheses(')('), '');
console.log('Solution 36: all tests passed');
```

**Approach:** The positions matter because we must delete particular brackets, not just count them. While scanning, the stack holds the positions of `(` that are still open. A `)` with an empty stack can never be matched, so its position is marked at once. A `)` with a waiting `(` pops it (a matched pair is kept). After the scan, whatever remains on the stack is a `(` that never found its `)`, so those positions are marked as well. A second pass rebuilds the text without the marked positions.

**Dry run (a text with one leftover opener):**

The text is `(a(b(c)d)`. The table lists only the brackets; the letters at indexes 1, 3, 5 and 7 are skipped.

| Index | `char` | Action | Stack (positions) | Marked |
|---|---|---|---|---|
| 0 | `(` | push 0 | `0` | |
| 2 | `(` | push 2 | `0 2` | |
| 4 | `(` | push 4 | `0 2 4` | |
| 6 | `)` | pop 4 | `0 2` | |
| 8 | `)` | pop 2 | `0` | |
| end | | position 0 is left over | | 0 |

Dropping position 0 gives `'a(b(c)d)'`.

**Time complexity:** O(n) for n characters (two passes).

**Space complexity:** O(n) auxiliary for the stack, the set and the result.

**Edge cases:** A text with no brackets is unchanged; `)(` loses both brackets; balanced brackets are all kept.

**Additional test:** `'()'` stays `'()'` and `')('` becomes `''` (asserted above).

### Solution 37: Which Bracket Breaks It

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function firstBracketError(text) {
  const openerOf = { ')': '(', ']': '[', '}': '{' };
  const openIndexes = new Stack(); // positions of openers that are still waiting
  for (let index = 0; index < text.length; index += 1) {
    const char = text[index];
    if (char === '(' || char === '[' || char === '{') {
      openIndexes.push(index);
    } else if (Object.hasOwn(openerOf, char)) {
      if (openIndexes.isEmpty() || text[openIndexes.pop()] !== openerOf[char]) {
        return index; // nothing open, or the newest opener is a different kind
      }
    }
  }
  let earliestUnclosed = -1;
  while (!openIndexes.isEmpty()) {
    earliestUnclosed = openIndexes.pop(); // the last item popped is the bottom: the earliest
  }
  return earliestUnclosed;
}

assert.equal(firstBracketError('{[()]}'), -1);
assert.equal(firstBracketError('a(b[c)'), 5);
assert.equal(firstBracketError('(()'), 0);
assert.equal(firstBracketError('())'), 2);
assert.equal(firstBracketError('([)]'), 2);
assert.equal(firstBracketError(''), -1);
assert.equal(firstBracketError('x[y{z'), 1); // additional test: the earliest of two leftovers
console.log('Solution 37: all tests passed');
```

**Approach:** Pushing characters would tell us whether the brackets match, but not **where** the trouble is. Pushing indexes gives both: the opener's character is `text[index]`, and the index itself is the answer when we need it. A closing bracket is an error if nothing is open or if the popped opener is the wrong kind; we report that closer's index. If the loop ends with openers waiting, the earliest unmatched one is at the **bottom** of the stack, which we reach by popping everything and keeping the last index popped.

**Dry run (`'a(b[c)'`):**

| Index | `char` | Action | Stack (positions) |
|---|---|---|---|
| 0 | `a` | ignored | empty |
| 1 | `(` | push 1 | `1` |
| 2 | `b` | ignored | `1` |
| 3 | `[` | push 3 | `1 3` |
| 4 | `c` | ignored | `1 3` |
| 5 | `)` | pop 3, `text[3]` is `[`, but `)` needs `(`. Error | |

The function returns `5`.

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) auxiliary for the stack of positions.

**Edge cases:** Balanced text and the empty text return `-1`; a closer on an empty stack returns its own index; leftover openers report the earliest one.

**Additional test:** `'x[y{z'` returns `1`, the earlier of the two unclosed openers (asserted above).

### Solution 38: Calculator Without Parentheses

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function calculateSimple(expression) {
  const terms = new Stack(); // numbers that will be added together at the end
  let number = 0; // the number being read
  let lastOperator = '+'; // the operator that came before `number`
  for (let index = 0; index <= expression.length; index += 1) {
    const char = index < expression.length ? expression[index] : '+'; // '+' after the end finishes the last number
    if (char === ' ') {
      continue;
    }
    if (char >= '0' && char <= '9') {
      number = number * 10 + Number(char);
      continue;
    }
    // char is an operator: the pending number is complete, so apply the operator before it
    if (lastOperator === '+') {
      terms.push(number);
    } else if (lastOperator === '-') {
      terms.push(-number);
    } else if (lastOperator === '*') {
      terms.push(terms.pop() * number);
    } else {
      terms.push(Math.trunc(terms.pop() / number));
    }
    lastOperator = char;
    number = 0;
  }
  let total = 0;
  while (!terms.isEmpty()) {
    total += terms.pop();
  }
  return total;
}

assert.equal(calculateSimple('3+2*2'), 7);
assert.equal(calculateSimple(' 3/2 '), 1);
assert.equal(calculateSimple(' 3+5 / 2 '), 5);
assert.equal(calculateSimple('14-3/2'), 13);
assert.equal(calculateSimple('0'), 0);
assert.equal(calculateSimple('100/10/5'), 2); // additional tests
assert.equal(calculateSimple('5-8'), -3);
assert.equal(calculateSimple('2*3*4'), 24);
console.log('Solution 38: all tests passed');
```

**Approach:** Multiplication and division must be done before addition and subtraction. Instead of postponing everything, we turn the expression into a list of **terms** to add: `3+2*2` becomes `3` and `2*2`. A `+` term is pushed as it is, a `-` term is pushed negated, and `*` or `/` finish the term on top of the stack right away. The operator that came **before** a number decides what happens to it, which is why we store `lastOperator` and only act when the number ends. Summing the stack at the end gives the answer.

**Dry run (`'3+2*2'`):**

| `char` | `number` | `lastOperator` before | Action | Terms, bottom to top |
|---|---|---|---|---|
| `3` | 3 | `+` | build the number | |
| `+` | 3 | `+` | push 3; `lastOperator = '+'` | `3` |
| `2` | 2 | `+` | build the number | `3` |
| `*` | 2 | `+` | push 2; `lastOperator = '*'` | `3 2` |
| `2` | 2 | `*` | build the number | `3 2` |
| end | 2 | `*` | pop 2, push `2 * 2` | `3 4` |

The sum of the stack is `7`.

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) auxiliary for the stack of terms.

**Edge cases:** Spaces anywhere are skipped; multi-digit numbers are built digit by digit; `-` terms that are divided truncate toward zero, and a total of `0` is a normal zero.

**Additional test:** `'5-8'` gives `-3`, `'100/10/5'` gives `2` (asserted above).

### Solution 39: Could This Pop Order Happen

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function isPossiblePopOrder(pushOrder, popOrder) {
  const stack = new Stack();
  let popIndex = 0; // which value of popOrder we want next
  for (const value of pushOrder) {
    stack.push(value);
    while (!stack.isEmpty() && stack.peek() === popOrder[popIndex]) {
      stack.pop(); // the wanted value is on top, so it can leave right now
      popIndex += 1;
    }
  }
  return stack.isEmpty(); // anything left is stuck underneath something that must leave later
}

assert.equal(isPossiblePopOrder([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]), true);
assert.equal(isPossiblePopOrder([1, 2, 3, 4, 5], [4, 3, 5, 1, 2]), false);
assert.equal(isPossiblePopOrder([], []), true);
assert.equal(isPossiblePopOrder([1, 2, 3], [1, 2, 3]), true); // additional tests: push-pop pairs
assert.equal(isPossiblePopOrder([1, 2, 3], [3, 2, 1]), true); // push all, pop all
assert.equal(isPossiblePopOrder([1, 2, 3], [3, 1, 2]), false);
console.log('Solution 39: all tests passed');
```

**Approach:** Only the top can leave, so the next wanted value is either on top right now (pop it at once; waiting never helps, because pushing more would only bury it) or it has not been pushed yet (push more). So the simulation is greedy: push the next value, then pop as long as the top is the wanted one. If the stack is empty at the end, every value left in the right order. Leftover values are trapped under a value that had to leave first.

**Dry run (`pushOrder [1,2,3,4,5]`, `popOrder [4,3,5,1,2]`):**

| Push | Stack, bottom to top | Pops that follow | `popIndex` after |
|---|---|---|---|
| 1 | `1` | none (wanted 4) | 0 |
| 2, 3 | `1 2 3` | none | 0 |
| 4 | `1 2 3 4` | pop 4, then pop 3 (wanted 3) | 2 |
| 5 | `1 2 5` | pop 5 (wanted 5); top 2 is not 1 | 3 |

The stack still holds `1 2`, so the answer is `false`.

**Time complexity:** O(n) for n values: each is pushed once and popped at most once.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Two empty lists are possible; pushing and popping one at a time gives the same order; reversing everything is always possible.

**Additional test:** `[3, 1, 2]` is impossible after pushing `1, 2, 3` (asserted above).

### Solution 40: Count the Slides of a Front-Top Stack

```js
const assert = require('node:assert/strict');

function countFrontStackSlides(operations) {
  let size = 0; // how many items are stored: the cost depends only on this
  let slides = 0;
  for (const operation of operations) {
    if (operation === 'push') {
      slides += size; // every stored item slides one slot to the right
      size += 1;
    } else if (size > 0) {
      size -= 1;
      slides += size; // every remaining item slides one slot to the left
    }
  }
  return slides;
}

// Check the formula against a real array in which every slide is performed by hand.
function simulateSlides(operations) {
  const slots = [];
  let slides = 0;
  for (const operation of operations) {
    if (operation === 'push') {
      for (let index = slots.length; index > 0; index -= 1) {
        slots[index] = slots[index - 1];
        slides += 1;
      }
      slots[0] = 'x';
    } else if (slots.length > 0) {
      for (let index = 1; index < slots.length; index += 1) {
        slots[index - 1] = slots[index];
        slides += 1;
      }
      slots.length -= 1;
    }
  }
  return slides;
}

assert.equal(countFrontStackSlides(['push', 'push', 'push', 'pop']), 5);
assert.equal(countFrontStackSlides(['pop', 'push', 'pop']), 0);
assert.equal(countFrontStackSlides([]), 0);
const tenPushes = new Array(10).fill('push'); // additional test: 0 + 1 + ... + 9
assert.equal(countFrontStackSlides(tenPushes), 45);
const mixed = ['push', 'push', 'pop', 'push', 'push', 'push', 'pop', 'pop', 'pop', 'pop', 'pop'];
assert.equal(countFrontStackSlides(mixed), simulateSlides(mixed));
console.log('Solution 40: all tests passed');
```

**Approach:** The cost of each operation depends only on how many items are stored, so a single counter `size` is enough: no array is needed. A push slides `size` items before the size grows. A pop shrinks the size first, because the removed item does not slide, and then charges for the remaining items. The extra function performs every slide on a real array and confirms the counts. The lesson is that `n` pushes cost `0 + 1 + ... + (n - 1)`, which is about n squared over 2 slides, while a stack with its top at the **end** of the array slides nothing.

**Dry run (`['push', 'push', 'push', 'pop']`):**

| Operation | `size` before | Slides added | `size` after | `slides` total |
|---|---|---|---|---|
| `push` | 0 | 0 | 1 | 0 |
| `push` | 1 | 1 | 2 | 1 |
| `push` | 2 | 2 | 3 | 3 |
| `pop` | 3 | 2 (the 2 remaining) | 2 | 5 |

**Time complexity:** O(n) to count n operations (the counted slides themselves would grow like n squared).

**Space complexity:** O(1) auxiliary: two numbers.

**Edge cases:** A pop on an empty stack costs 0 and the size never goes below 0; an empty list of operations gives 0.

**Additional test:** Ten pushes cost 45 slides, and a mixed sequence matches the hand simulation (asserted above).

### Solution 41: Longest Valid Parentheses

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function longestValidParentheses(text) {
  const positions = new Stack();
  positions.push(-1); // the base: the position just before the current valid stretch
  let longest = 0;
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === '(') {
      positions.push(index);
    } else {
      positions.pop(); // this ) tries to match the newest open ( (or the base)
      if (positions.isEmpty()) {
        positions.push(index); // nothing matched: this ) is the new base
      } else {
        longest = Math.max(longest, index - positions.peek());
      }
    }
  }
  return longest;
}

assert.equal(longestValidParentheses('(()'), 2);
assert.equal(longestValidParentheses(')()())'), 4);
assert.equal(longestValidParentheses('()(())'), 6);
assert.equal(longestValidParentheses(''), 0);
assert.equal(longestValidParentheses('(((('), 0); // additional tests
assert.equal(longestValidParentheses('))))'), 0);
assert.equal(longestValidParentheses('()(()'), 2);
console.log('Solution 41: all tests passed');
```

**Approach:** The stack holds positions. Every `(` pushes its own position. A `)` pops: if the popped item was a `(`, we have a matched pair, and the new top is the position just before the valid stretch that now ends at `index`, so its length is `index - positions.peek()`. If the pop empties the stack, this `)` could not be matched and nothing before it can join a valid piece across it, so it becomes the new base marker. The initial `-1` is the base for a text that starts with a valid stretch.

**Dry run (a text with a bad bracket at each end):**

The text is `)()())`.

| `index` | `char` | Action | Stack (bottom to top) | `longest` |
|---|---|---|---|---|
| start | | | `-1` | 0 |
| 0 | `)` | pop -1; empty, so push 0 | `0` | 0 |
| 1 | `(` | push 1 | `0 1` | 0 |
| 2 | `)` | pop 1; length `2 - 0` | `0` | 2 |
| 3 | `(` | push 3 | `0 3` | 2 |
| 4 | `)` | pop 3; length `4 - 0` | `0` | 4 |
| 5 | `)` | pop 0; empty, so push 5 | `5` | 4 |

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) auxiliary for the stack of positions.

**Edge cases:** The empty text and a text without a valid pair give `0`; a text like `()(()` has two separate stretches and the longer one wins.

**Additional test:** `'()(()'` returns `2` (asserted above).

### Solution 42: Decode Nested Repeats

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function decodeNested(code) {
  const saved = new Stack(); // contexts waiting while we decode the inside of a bracket
  let current = ''; // the text of the level we are working on
  let count = 0; // the number being read
  for (const char of code) {
    if (char >= '0' && char <= '9') {
      count = count * 10 + Number(char); // numbers can have several digits
    } else if (char === '[') {
      saved.push({ before: current, count });
      current = '';
      count = 0; // reset, so the next number starts from zero
    } else if (char === ']') {
      const outside = saved.pop();
      current = outside.before + current.repeat(outside.count);
    } else {
      current += char;
    }
  }
  return current;
}

assert.equal(decodeNested('3[a2[c]]'), 'accaccacc');
assert.equal(decodeNested('10[a]'), 'aaaaaaaaaa');
assert.equal(decodeNested('2[ab]cd'), 'ababcd');
assert.equal(decodeNested('0[a]b'), 'b');
assert.equal(decodeNested('abc'), 'abc');
assert.equal(decodeNested('2[a]2[b]'), 'aabb'); // additional tests: two groups in a row
assert.equal(decodeNested('12[x]'), 'xxxxxxxxxxxx');
console.log('Solution 42: all tests passed');
```

**Approach:** This is the save-and-restore idea of Problem 35 with two fixes. First, a number may span several characters, so each digit extends the count: `1` then `0` gives `1 * 10 + 0 = 10`. Second, `count` must be reset to `0` when a `[` consumes it; otherwise the digits of the next number would be glued onto the old one. At `[` we save the outside text and the count and start the inside from scratch. At `]` we repeat the inside and attach it to the outside. The stack's depth equals the nesting depth.

**Dry run (`'3[a2[c]]'`):**

| `char` | `current` | `count` | Stack, bottom to top |
|---|---|---|---|
| `3` | `''` | 3 | |
| `[` | `''` | 0 | `{'', 3}` |
| `a` | `'a'` | 0 | `{'', 3}` |
| `2` | `'a'` | 2 | `{'', 3}` |
| `[` | `''` | 0 | `{'', 3} {a, 2}` |
| `c` | `'c'` | 0 | `{'', 3} {a, 2}` |
| `]` | `'a' + 'cc'` is `'acc'` | 0 | `{'', 3}` |
| `]` | `'' + 'acc' x 3` is `'accaccacc'` | 0 | empty |

**Time complexity:** O(n + m) for a code of n characters and a decoded text of m characters.

**Space complexity:** O(n + m) auxiliary: the saved texts and the string being built.

**Edge cases:** A repeat of `0` removes its group; text outside groups is kept; the empty code gives `''`.

**Additional test:** `'2[a]2[b]'` gives `'aabb'`; the reset of `count` is what makes the second number correct (asserted above).

#### Improved approach: count the length without building the text

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function decodedLength(code) {
  const saved = new Stack();
  let currentLength = 0; // how long the current level's text is, not the text itself
  let count = 0;
  for (const char of code) {
    if (char >= '0' && char <= '9') {
      count = count * 10 + Number(char);
    } else if (char === '[') {
      saved.push({ lengthBefore: currentLength, count });
      currentLength = 0;
      count = 0;
    } else if (char === ']') {
      const outside = saved.pop();
      currentLength = outside.lengthBefore + currentLength * outside.count;
    } else {
      currentLength += 1;
    }
  }
  return currentLength;
}

assert.equal(decodedLength('3[a2[c]]'), 9);
assert.equal(decodedLength('2[ab]cd'), 6);
assert.equal(decodedLength(''), 0);
assert.equal(decodedLength('100[100[100[a]]]'), 1000000); // too big to build, easy to count
console.log('Solution 42 (improved): all tests passed');
```

**Trade-offs:** If you only need the **size** of the decoded text, you can keep a number instead of a string at every level. The stack then holds numbers, the work no longer depends on the decoded size, and a code such as `100[100[100[a]]]` (a million characters) is measured in a handful of steps. The price is that you do not get the text itself. Use the first version when you need the characters, and this one when you only need to know how many there will be.

### Solution 43: Reverse Inside Each Parentheses Pair

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function reversedText(text) { // a backward loop: the point of this problem is the stack, not this helper
  let result = '';
  for (let index = text.length - 1; index >= 0; index -= 1) {
    result += text[index];
  }
  return result;
}

function reverseInsideParentheses(text) {
  const outsideTexts = new Stack(); // the text built before each open bracket
  let current = ''; // the text of the level we are inside
  for (const char of text) {
    if (char === '(') {
      outsideTexts.push(current); // save the outside while we work on the inside
      current = '';
    } else if (char === ')') {
      current = outsideTexts.pop() + reversedText(current);
    } else {
      current += char;
    }
  }
  return current;
}

assert.equal(reverseInsideParentheses('(abcd)'), 'dcba');
assert.equal(reverseInsideParentheses('(u(love)i)'), 'iloveu');
assert.equal(reverseInsideParentheses('a(bc)d'), 'acbd');
assert.equal(reverseInsideParentheses('(ed(et(oc))el)'), 'leetcode');
assert.equal(reverseInsideParentheses('abc'), 'abc'); // additional tests
assert.equal(reverseInsideParentheses(''), '');
assert.equal(reverseInsideParentheses('()'), '');
console.log('Solution 43: all tests passed');
```

**Approach:** When `(` opens a level, the text built so far belongs to the **outside** and must wait: it goes on the stack and the inside starts empty. When `)` closes the level, the inside is reversed and glued after the saved outside text. Innermost pairs close first, so they are reversed first, and each outer pair then reverses the already-processed text, which gives exactly the "from the inside out" order of the problem.

**Dry run (a text with two levels):**

The text is `(u(love)i)`.

| `char` | Action | `current` | Stack, bottom to top |
|---|---|---|---|
| `(` | push `''`, reset | `''` | `''` |
| `u` | append | `'u'` | `''` |
| `(` | push `'u'`, reset | `''` | `'' 'u'` |
| `l`, `o`, `v`, `e` | append | `'love'` | `'' 'u'` |
| `)` | pop `'u'`: `'u' + 'evol'` | `'uevol'` | `''` |
| `i` | append | `'uevoli'` | `''` |
| `)` | pop `''`: `'' + 'iloveu'` | `'iloveu'` | empty |

**Time complexity:** O(n squared) in the worst case for n characters, because deeply nested brackets reverse the growing text again and again (each reversal is O(length of the piece)).

**Space complexity:** O(n) auxiliary for the saved texts and the current text.

**Edge cases:** No brackets leaves the text unchanged; empty brackets `()` vanish; brackets next to each other (`(ab)(cd)`) are handled one after the other.

**Additional test:** `'()'` gives `''` (asserted above).

### Solution 44: Sort a Stack With One Extra Stack

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { // items from the top down: the order pop would return them
    const topFirst = [];
    for (let index = this.items.length - 1; index >= 0; index -= 1) {
      topFirst.push(this.items[index]);
    }
    return topFirst;
  }
}

function stackOf(values) { // pushes left to right, so the LAST value ends up on top
  const stack = new Stack();
  for (const value of values) {
    stack.push(value);
  }
  return stack;
}

function sortStack(stack) {
  const sortedLargestOnTop = new Stack();
  while (!stack.isEmpty()) {
    const current = stack.pop();
    while (!sortedLargestOnTop.isEmpty() && sortedLargestOnTop.peek() > current) {
      stack.push(sortedLargestOnTop.pop()); // too large: make room, it will be taken again later
    }
    sortedLargestOnTop.push(current);
  }
  while (!sortedLargestOnTop.isEmpty()) {
    stack.push(sortedLargestOnTop.pop()); // the smallest is at the bottom, so it is pushed last: on top
  }
}

const stack = stackOf([3, 1, 4, 2]);
sortStack(stack);
assert.deepEqual(stack.toArray(), [1, 2, 3, 4]);
const dupes = stackOf([5, 5, 1]);
sortStack(dupes);
assert.deepEqual(dupes.toArray(), [1, 5, 5]);
const empty = stackOf([]);
sortStack(empty);
assert.equal(empty.isEmpty(), true);

const reversedInput = stackOf([4, 3, 2, 1]); // additional test: items arrive largest-on-top
sortStack(reversedInput);
assert.deepEqual(reversedInput.toArray(), [1, 2, 3, 4]);
console.log('Solution 44: all tests passed');
```

**Approach:** It is insertion sort with stacks. The extra stack is always sorted with its largest item on top. For each item taken from the original, any larger items on the extra stack are sent back to the original (they will be handled again later) until the item fits on top. When the original is empty, the extra stack holds everything sorted, largest on top and smallest at the bottom. Moving it back reverses it once more, which puts the **smallest** on top.

**Dry run (`stackOf([3, 1, 4, 2])`, top first `[2, 4, 1, 3]`):**

| Step | `current` | `stack`, top first | `sorted`, top first |
|---|---|---|---|
| 1 | 2 | `[4, 1, 3]` | `[2]` |
| 2 | 4 | `[1, 3]` | `[4, 2]` |
| 3 | 1 | `[4, 2, 3]` after moving 4 and 2 back | `[1]` |
| 4 | 2 | `[4, 3]` | `[2, 1]` |
| 5 | 4 | `[3]` | `[4, 2, 1]` |
| 6 | 3 | `[4]` after moving 4 back | `[3, 2, 1]` |
| 7 | 4 | `[]` | `[4, 3, 2, 1]` |
| finish | | `[1, 2, 3, 4]` (moved back one by one) | `[]` |

**Time complexity:** O(n squared) in the worst case: an item may make many others move back and forth.

**Space complexity:** O(n) auxiliary: the extra stack holds up to n items (no other storage is used).

**Edge cases:** The empty stack does nothing; duplicates stay (`peek() > current` is strict, so equal items are not moved); an already sorted stack still works.

**Additional test:** A stack that starts in reverse order is sorted (asserted above).

### Solution 45: Calculator With Parentheses

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function calculateWithParentheses(expression) {
  const saved = new Stack(); // { result, sign } of the levels outside the current group
  let result = 0; // the total of the current group so far
  let sign = 1; // +1 or -1: applies to the next number or group
  let number = 0; // the number being read
  for (const char of expression) {
    if (char >= '0' && char <= '9') {
      number = number * 10 + Number(char);
    } else if (char === '+' || char === '-') {
      result += sign * number; // the pending number is complete
      number = 0;
      sign = char === '+' ? 1 : -1;
    } else if (char === '(') {
      saved.push({ result, sign }); // save the outside...
      result = 0; // ...and compute the inside from zero
      sign = 1;
    } else if (char === ')') {
      result += sign * number;
      number = 0;
      const outside = saved.pop();
      result = outside.result + outside.sign * result; // restore the outside
    }
  }
  return result + sign * number; // the last number
}

assert.equal(calculateWithParentheses('10 - (2 + 3)'), 5);
assert.equal(calculateWithParentheses('(1+(4+5+2)-3)+(6+8)'), 23);
assert.equal(calculateWithParentheses('-(2+3)'), -5);
assert.equal(calculateWithParentheses('1-(5)'), -4);
assert.equal(calculateWithParentheses('0'), 0);
assert.equal(calculateWithParentheses('2-(5-6)'), 3); // additional tests: a negative group
assert.equal(calculateWithParentheses('(12 + 30) - 2'), 40);
console.log('Solution 45: all tests passed');
```

**Approach:** Without parentheses the expression is a running total with a sign for each number. A group in brackets behaves like one big number, but its value is only known at the `)`. So at `(` we put the total so far and the sign in front of the group on a stack, and calculate the inside from zero. At `)` the inside total is multiplied by the saved sign and added to the saved total. Each sign is applied to the number **after** it, so a number is added only when the next sign, bracket or the end arrives.

**Dry run (`'10 - (2 + 3)'`):**

| `char` | `number` | `result` | `sign` | Stack |
|---|---|---|---|---|
| `1`, `0` | 10 | 0 | 1 | |
| `-` | 0 | 10 | -1 | |
| `(` | 0 | 0 | 1 | `{result 10, sign -1}` |
| `2` | 2 | 0 | 1 | same |
| `+` | 0 | 2 | 1 | same |
| `3` | 3 | 2 | 1 | same |
| `)` | 0 | `2 + 3 = 5`, then `10 + (-1) * 5 = 5` | 1 | empty |
| end | 0 | `5 + 1 * 0 = 5` | | |

**Time complexity:** O(n) for n characters.

**Space complexity:** O(d) auxiliary, where d is the deepest nesting of brackets.

**Edge cases:** A leading minus and a minus before a bracket work; spaces are ignored (no branch handles them); a bracket group holding a single number works.

**Additional test:** `'2-(5-6)'` gives `3` because the group is `-1` and `2 - (-1) = 3` (asserted above).

### Solution 46: Infix to Postfix

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function rankOf(operator) {
  return operator === '*' || operator === '/' ? 2 : 1;
}

function infixToPostfix(expression) {
  const output = [];
  const waiting = new Stack(); // operators and ( that are waiting for their right operand
  for (const token of expression.split(' ')) {
    if (token === '+' || token === '-' || token === '*' || token === '/') {
      while (!waiting.isEmpty() && waiting.peek() !== '(' && rankOf(waiting.peek()) >= rankOf(token)) {
        output.push(waiting.pop()); // the waiting operator binds at least as tightly: it goes first
      }
      waiting.push(token);
    } else if (token === '(') {
      waiting.push(token);
    } else if (token === ')') {
      while (waiting.peek() !== '(') {
        output.push(waiting.pop());
      }
      waiting.pop(); // discard the (
    } else {
      output.push(token); // a number goes straight to the output
    }
  }
  while (!waiting.isEmpty()) {
    output.push(waiting.pop());
  }
  return output.join(' ');
}

assert.equal(infixToPostfix('3 + 4 * 2'), '3 4 2 * +');
assert.equal(infixToPostfix('( 1 + 2 ) * 3'), '1 2 + 3 *');
assert.equal(infixToPostfix('8 - 3 - 2'), '8 3 - 2 -');
assert.equal(infixToPostfix('2 * ( 3 + 4 ) - 5'), '2 3 4 + * 5 -');
assert.equal(infixToPostfix('10'), '10');
assert.equal(infixToPostfix('1 + 2 * 3 - 4 / 2'), '1 2 3 * + 4 2 / -'); // additional tests
assert.equal(infixToPostfix('( ( 1 + 2 ) )'), '1 2 +');
assert.equal(infixToPostfix('12 / ( 3 - 1 ) * 2'), '12 3 1 - / 2 *');
console.log('Solution 46: all tests passed');
```

**Approach:** In postfix, an operator must come **after** both of its operands, so an operator has to wait until its right operand is complete. The waiting stack keeps operators in the order they must leave. When a new operator arrives, any waiting operator that binds at least as tightly must be finished first, so it is moved to the output. Using "at least as tightly" (`>=`) makes equal operators group from the left. Parentheses are walls: `(` stops the moving, and `)` empties the stack down to its `(`.

**Dry run (`'3 + 4 * 2'`):**

| Token | Action | `output` | Waiting stack, bottom to top |
|---|---|---|---|
| `3` | number: output | `3` | |
| `+` | stack empty: push | `3` | `+` |
| `4` | number: output | `3 4` | `+` |
| `*` | rank 2 beats waiting `+` (rank 1): push | `3 4` | `+ *` |
| `2` | number: output | `3 4 2` | `+ *` |
| end | move `*`, then `+` | `3 4 2 * +` | empty |

**Time complexity:** O(n) for n tokens: each is pushed and popped at most once.

**Space complexity:** O(n) auxiliary for the output and the stack.

**Edge cases:** A single number is returned unchanged; doubled brackets `( ( 1 + 2 ) )` produce no extra tokens; equal operators group left to right.

**Additional test:** `'12 / ( 3 - 1 ) * 2'` gives `'12 3 1 - / 2 *'` (asserted above).

### Solution 47: Stack With Increment

```js
const assert = require('node:assert/strict');

class IncrementStack {
  constructor(maxSize) {
    this.maxSize = maxSize;
    this.items = [];
    this.pending = []; // pending[i] is owed to item i AND every item below it
  }

  push(x) {
    if (this.items.length === this.maxSize) {
      return false;
    }
    this.items.push(x);
    this.pending.push(0);
    return true;
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const index = this.items.length - 1;
    const total = this.items[index] + this.pending[index]; // settle the debt now
    if (index > 0) {
      this.pending[index - 1] += this.pending[index]; // the items below are owed it too
    }
    this.items.pop();
    this.pending.pop();
    return total;
  }

  increment(k, value) {
    const last = Math.min(k, this.items.length) - 1; // the highest item that must grow
    if (last >= 0) {
      this.pending[last] += value; // one write instead of a loop
    }
  }
}

const stack = new IncrementStack(3);
assert.equal(stack.push(1), true);
assert.equal(stack.push(2), true);
assert.equal(stack.push(3), true);
assert.equal(stack.push(4), false);
stack.increment(2, 100);
assert.equal(stack.pop(), 3);
assert.equal(stack.pop(), 102);
stack.increment(5, 10);
assert.equal(stack.pop(), 111);
assert.equal(stack.pop(), undefined);

const second = new IncrementStack(5); // additional test: increments mixed with pushes
second.push(10);
second.increment(1, 5);
second.push(20);
second.increment(2, 1);
assert.equal(second.pop(), 21);
assert.equal(second.pop(), 16);
assert.equal(new IncrementStack(0).push(1), false);
console.log('Solution 47: all tests passed');
```

**Approach:** The naive `increment` loops over `k` items, so it costs O(k). Laziness avoids the loop. Because an increment always covers the bottom `k` items, it is the same as "item `k` and everything below it". We record it in one cell, `pending[k - 1]`. Nothing is applied yet. When an item is popped, we add its cell to its value (settling the debt), and pass the debt down to the cell below, because that item and the ones under it were also owed it. Every operation is then O(1).

**Dry run (items `[1, 2, 3]`, then `increment(2, 100)`, then pops):**

| Step | `items` | `pending` | Returned |
|---|---|---|---|
| after 3 pushes | `[1, 2, 3]` | `[0, 0, 0]` | |
| `increment(2, 100)` | `[1, 2, 3]` | `[0, 100, 0]` | |
| `pop()` | `[1, 2]` | `[0, 100]` | `3 + 0 = 3` |
| `pop()` | `[1]` | `[100]` | `2 + 100 = 102` |
| `increment(5, 10)` | `[1]` | `[110]` | |
| `pop()` | `[]` | `[]` | `1 + 110 = 111` |

**Time complexity:** O(1) for every operation.

**Space complexity:** O(maxSize) for the two arrays.

**Edge cases:** A full stack refuses `push`; `k` larger than the size increments everything; a stack with `maxSize` 0 refuses every push; popping an empty stack gives `undefined`.

**Additional test:** Increments between pushes (`10` becomes `16`, `20` becomes `21`) are applied to the right items (asserted above).

### Solution 48: Two Stacks in One Array

```js
const assert = require('node:assert/strict');

class TwoStacks {
  constructor(capacity) {
    this.capacity = capacity;
    this.slots = new Array(capacity).fill(null); // one array, created once
    this.topA = -1; // index of A's top; A grows to the right
    this.topB = capacity; // index of B's top; B grows to the left
  }

  pushA(value) {
    if (this.topA + 1 === this.topB) {
      return false; // the two tops would collide: the array is full
    }
    this.topA += 1;
    this.slots[this.topA] = value;
    return true;
  }

  pushB(value) {
    if (this.topB - 1 === this.topA) {
      return false;
    }
    this.topB -= 1;
    this.slots[this.topB] = value;
    return true;
  }

  popA() {
    if (this.topA === -1) {
      return undefined;
    }
    const value = this.slots[this.topA];
    this.slots[this.topA] = null;
    this.topA -= 1;
    return value;
  }

  popB() {
    if (this.topB === this.capacity) {
      return undefined;
    }
    const value = this.slots[this.topB];
    this.slots[this.topB] = null;
    this.topB += 1;
    return value;
  }

  sizeA() {
    return this.topA + 1;
  }

  sizeB() {
    return this.capacity - this.topB;
  }
}

const stacks = new TwoStacks(4);
assert.equal(stacks.pushA(1), true);
assert.equal(stacks.pushA(2), true);
assert.equal(stacks.pushB(9), true);
assert.equal(stacks.pushA(3), true);
assert.equal(stacks.pushB(8), false);
assert.equal(stacks.popB(), 9);
assert.equal(stacks.pushB(8), true);
assert.equal(stacks.popA(), 3);
assert.equal(stacks.sizeA(), 2);
assert.equal(stacks.sizeB(), 1);

const tiny = new TwoStacks(0); // additional test: no room at all, and empty pops
assert.equal(tiny.pushA(1), false);
assert.equal(tiny.pushB(1), false);
assert.equal(tiny.popA(), undefined);
assert.equal(tiny.popB(), undefined);
const lopsided = new TwoStacks(3); // one stack may use every slot
assert.equal(lopsided.pushB('x') && lopsided.pushB('y') && lopsided.pushB('z'), true);
assert.equal(lopsided.pushA('no'), false);
console.log('Solution 48: all tests passed');
```

**Approach:** If each stack had its own half, one could overflow while the other half stayed empty. Starting the stacks at opposite ends lets them share the free middle: `A` fills from the left and `B` from the right. The array is full exactly when the next slot for either stack would be the other's top, that is, when `topA + 1 === topB`. Popping sets the slot back to `null` and moves the top, which frees the space for either stack.

**Dry run (capacity 4):**

| Call | `slots` | `topA` | `topB` | Returned |
|---|---|---|---|---|
| start | `[null, null, null, null]` | -1 | 4 | |
| `pushA(1)`, `pushA(2)` | `[1, 2, null, null]` | 1 | 4 | `true`, `true` |
| `pushB(9)` | `[1, 2, null, 9]` | 1 | 3 | `true` |
| `pushA(3)` | `[1, 2, 3, 9]` | 2 | 3 | `true` |
| `pushB(8)` | unchanged | 2 | 3 | `false` (2 + 1 === 3) |
| `popB()` | `[1, 2, 3, null]` | 2 | 4 | `9` |

**Time complexity:** O(1) for every operation.

**Space complexity:** O(capacity) for the one array; O(1) auxiliary per call.

**Edge cases:** Capacity `0` refuses everything; an empty stack pops `undefined`; one stack can fill the whole array when the other is empty.

**Additional test:** `B` alone fills all three slots of a size-3 array and then `A` is refused (asserted above).

### Solution 49: Deep Flatten Without Recursion

```js
const assert = require('node:assert/strict');

// The Stack kit from "How to use this file" (array-based; the top is the end of the array).
class Stack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

function flattenDeep(nested) {
  const toProcess = new Stack(); // everything still to be looked at; the next item is on top
  for (let index = nested.length - 1; index >= 0; index -= 1) {
    toProcess.push(nested[index]); // last first, so the FIRST item ends on top
  }
  const flat = [];
  while (!toProcess.isEmpty()) {
    const item = toProcess.pop();
    if (Array.isArray(item)) {
      for (let index = item.length - 1; index >= 0; index -= 1) {
        toProcess.push(item[index]); // its items are processed before the rest of the outer array
      }
    } else {
      flat.push(item);
    }
  }
  return flat;
}

assert.deepEqual(flattenDeep([1, [2, [3, [4]], 5]]), [1, 2, 3, 4, 5]);
assert.deepEqual(flattenDeep([[], [[]], 'a']), ['a']);
assert.deepEqual(flattenDeep([]), []);
assert.deepEqual(flattenDeep([1, 2, 3]), [1, 2, 3]);

let deep = [7]; // additional test: 50000 levels of nesting, too deep for a recursive version
for (let level = 0; level < 50000; level += 1) {
  deep = [deep];
}
assert.deepEqual(flattenDeep(deep), [7]);
console.log('Solution 49: all tests passed');
```

**Approach:** A recursive flatten works because the call stack remembers, for every level, the point where the outer array continues. Here the **explicit stack** remembers the same thing: everything still to be looked at, with the next item on top. Popping an item that is an array replaces it by its own items, pushed last to first so that its first item is processed next. A plain item goes to the result. Because the stack only ever holds items, depth costs nothing special: 50000 nested levels are fine, while a recursive version can overflow the call stack (the exact limit depends on the engine).

**Dry run (`[1, [2, 3], 4]`):**

| Step | Popped | Action | Stack, top first | `flat` |
|---|---|---|---|---|
| start | | push 4, `[2, 3]`, 1 | `[1, [2,3], 4]` | `[]` |
| 1 | 1 | plain item | `[[2,3], 4]` | `[1]` |
| 2 | `[2, 3]` | array: push 3, then 2 | `[2, 3, 4]` | `[1]` |
| 3 | 2 | plain item | `[3, 4]` | `[1, 2]` |
| 4 | 3 | plain item | `[4]` | `[1, 2, 3]` |
| 5 | 4 | plain item | `[]` | `[1, 2, 3, 4]` |

**Time complexity:** O(n) for n total items and arrays: each is pushed and popped once.

**Space complexity:** O(n) auxiliary in the worst case for the stack and the result.

**Edge cases:** Empty arrays at any depth push nothing and vanish; the empty input gives `[]`; an already flat array comes out unchanged.

**Additional test:** An array nested 50000 levels deep flattens to `[7]` (asserted above).

### Solution 50: Design a Linked Min Stack

```js
const assert = require('node:assert/strict');

class MinNode {
  constructor(value, min, next) {
    this.value = value;
    this.min = min; // the smallest value from this node down to the bottom
    this.next = next;
  }
}

class LinkedMinStack {
  constructor() {
    this.head = null; // the top
    this.count = 0;
  }

  push(value) {
    let min = value;
    if (this.head !== null && this.head.min < value) {
      min = this.head.min; // the older stack already has something smaller
    }
    this.head = new MinNode(value, min, this.head);
    this.count += 1;
  }

  pop() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head;
    this.head = removed.next; // the node below still knows its own minimum
    this.count -= 1;
    return removed.value;
  }

  peek() {
    return this.head === null ? undefined : this.head.value;
  }

  getMin() {
    return this.head === null ? undefined : this.head.min;
  }

  size() {
    return this.count;
  }

  isEmpty() {
    return this.head === null;
  }
}

const stack = new LinkedMinStack();
stack.push(4);
stack.push(2);
stack.push(6);
stack.push(2);
assert.equal(stack.getMin(), 2);
assert.equal(stack.pop(), 2);
assert.equal(stack.getMin(), 2);
assert.equal(stack.pop(), 6);
assert.equal(stack.pop(), 2);
assert.equal(stack.getMin(), 4);
assert.equal(stack.size(), 1);

const empty = new LinkedMinStack(); // additional test: empty stack, then a descending run
assert.equal(empty.getMin(), undefined);
assert.equal(empty.pop(), undefined);
assert.equal(empty.isEmpty(), true);
empty.push(3);
empty.push(2);
empty.push(1);
assert.equal(empty.peek(), 1);
assert.equal(empty.getMin(), 1);
empty.pop();
assert.equal(empty.getMin(), 2);
console.log('Solution 50: all tests passed');
```

**Approach:** Every node carries the minimum of "itself and everything below it". When a new node is pushed, that minimum is the smaller of its value and the minimum already stored in the old head, which is a single comparison. Popping needs no extra work: the node underneath was built with its own correct minimum and is exposed unchanged. The one chain does the job of the two stacks in Problem 31, and the minimum is read from the head in O(1).

**Dry run:**

| Call | Chain from the head, as `value (min)` | `count` |
|---|---|---|
| `push(4)` | `4 (4)` | 1 |
| `push(2)` | `2 (2) -> 4 (4)` | 2 |
| `push(6)` | `6 (2) -> 2 (2) -> 4 (4)` | 3 |
| `push(2)` | `2 (2) -> 6 (2) -> 2 (2) -> 4 (4)` | 4 |
| `pop()` | `6 (2) -> 2 (2) -> 4 (4)` | 3 |
| `pop()`, `pop()` | `4 (4)` | 1 |

**Time complexity:** O(1) for every operation.

**Space complexity:** O(n) for n nodes; each node stores one extra number (the minimum).

**Edge cases:** Empty stack gives `undefined` for `pop`, `peek` and `getMin`; duplicates of the minimum work because each node stores its own copy; a descending run keeps updating the minimum.

**Additional test:** Pushing `3, 2, 1` then popping once leaves minimum `2` (asserted above).
