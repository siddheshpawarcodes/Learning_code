'use strict';

// Stacks: runnable examples for lesson.md. Run with:  node examples.js
// Every claim is checked with an assertion; a false claim stops the program with an AssertionError.

const assert = require('node:assert/strict');

// 1. An array-based stack: the top is the END of the array. (One-line methods keep this file short.)
class ArrayStack {
  constructor() { this.items = []; }
  push(value) { this.items.push(value); }
  pop() { return this.items.pop(); } // undefined for an empty array: our "empty" answer
  peek() { return this.items[this.items.length - 1]; } // look at the top, remove nothing
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

console.log('1. Array-based stack');
const plates = new ArrayStack();
plates.push('red');
plates.push('green');
plates.push('blue');
console.log('top:', plates.peek(), '| size:', plates.size());
assert.equal(plates.peek(), 'blue');
assert.equal(plates.size(), 3); // peek removed nothing
assert.equal(plates.pop(), 'blue'); // last in, first out
assert.equal(plates.pop(), 'green');
assert.equal(plates.pop(), 'red');
assert.equal(plates.isEmpty(), true);
assert.equal(plates.pop(), undefined); // underflow gives undefined, not a crash

// 2. A linked-list-based stack: the top is the HEAD of the chain.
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
    this.head = new ListNode(value, this.head); // the new node points at the old top first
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

  peek() { return this.head === null ? undefined : this.head.value; }
  isEmpty() { return this.head === null; }
  size() { return this.count; }
}

// The same script on both stacks must give the same answers: the contract is the idea.
function runScript(stack) {
  stack.push(1);
  stack.push(2);
  stack.push(3);
  const first = stack.pop();
  stack.push(4);
  return [first, stack.peek(), stack.size(), stack.pop(), stack.pop(), stack.pop(), stack.pop()];
}

console.log('2. Linked-list-based stack');
const arrayAnswer = runScript(new ArrayStack());
console.log('both stacks answer:', arrayAnswer);
assert.deepEqual(arrayAnswer, [3, 4, 3, 4, 2, 1, undefined]);
assert.deepEqual(runScript(new LinkedStack()), arrayAnswer);

// 3. Balanced brackets: a closer must match the newest unmatched opener.
function isBalanced(text) {
  const openerOf = { ')': '(', ']': '[', '}': '{' };
  const stack = new ArrayStack();
  for (const char of text) {
    if (char === '(' || char === '[' || char === '{') {
      stack.push(char);
    } else if (Object.hasOwn(openerOf, char) && (stack.isEmpty() || stack.pop() !== openerOf[char])) {
      return false; // nothing open, or the newest opener is of another kind
    }
  }
  return stack.isEmpty(); // leftover openers mean unfinished business
}

console.log('3. Balanced brackets');
console.log('f(a[1], {b: 2}) ->', isBalanced('f(a[1], {b: 2})'));
assert.equal(isBalanced('{[()]}'), true);
assert.equal(isBalanced('([)]'), false); // crossing pairs
assert.equal(isBalanced('(()'), false); // opener left over
assert.equal(isBalanced('())'), false); // closer with nothing open
assert.equal(isBalanced(''), true);

// 4. Postfix evaluation: the first pop is the RIGHT operand.
function evaluatePostfix(expression) {
  const stack = new ArrayStack();
  for (const token of expression.split(' ')) {
    if (token === '+' || token === '-' || token === '*' || token === '/') {
      const right = stack.pop();
      const left = stack.pop();
      if (token === '+') stack.push(left + right);
      else if (token === '-') stack.push(left - right);
      else if (token === '*') stack.push(left * right);
      else stack.push(left / right);
    } else {
      stack.push(Number(token));
    }
  }
  return stack.pop();
}

console.log('4. Postfix evaluation');
console.log('5 1 2 + 4 * + 3 - =', evaluatePostfix('5 1 2 + 4 * + 3 -'));
assert.equal(evaluatePostfix('3 4 +'), 7);
assert.equal(evaluatePostfix('5 1 2 + 4 * + 3 -'), 14);
assert.equal(evaluatePostfix('10 4 -'), 6); // right operand first: 10 - 4, not 4 - 10
assert.equal(evaluatePostfix('8 2 /'), 4);

// 5. Undo and redo with two stacks.
class TextEditor {
  constructor() {
    this.text = '';
    this.undoStack = new ArrayStack(); // texts we can go back to
    this.redoStack = new ArrayStack(); // texts we undid
  }

  type(addition) {
    this.undoStack.push(this.text);
    this.text = this.text + addition;
    this.redoStack = new ArrayStack(); // a new action ends the old redo history
  }

  undo() {
    if (this.undoStack.isEmpty()) return;
    this.redoStack.push(this.text);
    this.text = this.undoStack.pop();
  }

  redo() {
    if (this.redoStack.isEmpty()) return;
    this.undoStack.push(this.text);
    this.text = this.redoStack.pop();
  }
}

console.log('5. Undo and redo');
const editor = new TextEditor();
editor.type('Hello');
editor.type(', world');
editor.undo();
assert.equal(editor.text, 'Hello');
editor.redo();
assert.equal(editor.text, 'Hello, world');
editor.undo();
editor.type('!'); // a new action
editor.redo(); // nothing to redo any more
console.log('final text:', editor.text);
assert.equal(editor.text, 'Hello!');

console.log('\nAll stack examples passed.');
