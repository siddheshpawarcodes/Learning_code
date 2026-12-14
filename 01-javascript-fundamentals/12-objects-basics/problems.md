# Objects and Object Properties: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Arrays and Array Operations](../11-arrays-basics/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write an **object literal**, and read its properties with a **dot** and with **brackets**.
- **Change, add and delete** properties, and explain why `const` still allows it.
- Predict what a **missing property** gives (`undefined`) and test for it with `in`, `===` and `??`.
- Work with **nested objects** and **arrays of objects**, and guard a long chain with `?.`.
- Loop over an object with `Object.keys`, `Object.values`, `Object.entries`, `for...in` and `for...of`.
- Write **methods** that use `this`, and say why an arrow function is the wrong tool for them.
- Explain **two names, one object**, tell `===` identity from equal contents, and make a **shallow copy** with spread.
- Use **shorthand properties** and basic **destructuring**, including defaults and renaming.
- Turn objects into **JSON text** and back, and say what JSON drops.
- Build small applications: leaderboards, summaries, diffs, safe path reads and a library desk.

## The concept in brief

An **object** is a card of labelled lines. Each line is a **property**: a **key** (the label) and a **value**. A variable holds an **arrow** (a reference) to the card, so two variables can share one card, and `const` seals the arrow, not the card. You read with `card.label` or `card[labelInAVariable]`, change and add with `=`, and remove with `delete`. An array of objects is a box of cards. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
const card = { name: 'Maya', age: 30 };    an object literal
card.name        card[label]               read: written label / label in a variable
card.age = 31;                             change a line, or add it if the label is new
delete card.age;                           remove a line
'age' in card                              does the label exist? (true or false)
card.address?.city                         safe read: undefined instead of a crash
Object.keys(card)  Object.values(card)  Object.entries(card)
for (const label in card)                  the labels, one at a time
for (const [label, value] of Object.entries(card))
{ ...card }        { ...card, age: 31 }    a shallow copy / a copy with a change
const { name, age = 0 } = card;            destructuring with a default
function greet({ name }) { ... }           destructuring in a parameter list
{ name, age }                              shorthand for { name: name, age: age }
method() { return this.value; }            a method; this is the object left of the dot
JSON.stringify(card)   JSON.parse(text)    object to text / text to object
```

Remember: a missing label reads as `undefined`, `b = a` shares one object, and `===` on two objects asks "the very same card?".

**The practice template.** Every problem gives you a function with a `TODO`. Keep the first line exactly as given, and write your code between the curly braces. Add this line at the top of your file, then one check per example:

```js
const assert = require('node:assert/strict');
```

Use `assert.equal(actual, expected)` for numbers, strings and booleans. For objects and arrays use **`assert.deepEqual(actual, expected)`**, which compares the contents. `assert.equal` on two different objects would fail even when they look alike, because it checks identity. For problems that change a card **in place**, call the function and then check the card itself.

## Worked examples

### Worked Example 1: Stock Status

**Restate the task.** A shop card has a `name` and, usually, a `stock` count. Write `stockStatus` so that it returns `'Pen: 12 left'` when the item is in stock and `'Pen: sold out'` when the stock is 0 **or the card has no `stock` line at all**.

**Inputs and output.** Input: `product`, an object with a `name` and maybe a `stock`. Output: one string.

**Solve it by hand first.** For `{ name: 'Pen', stock: 12 }` the answer is `Pen: 12 left`. For `{ name: 'Ink' }` there is no `stock` line, so reading it gives `undefined`, and `undefined > 0` is `false`. The card should be treated as having stock 0, which gives `Ink: sold out`. The risky case is the missing line, so we plan for it first.

**Plan in pseudocode.**

```text
stock = product.stock, or 0 when the line is missing
if stock > 0: return name + ': ' + stock + ' left'
otherwise:    return name + ': sold out'
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function stockStatus(product) {
  const stock = product.stock ?? 0;
  if (stock > 0) {
    return `${product.name}: ${stock} left`;
  }
  return `${product.name}: sold out`;
}

assert.equal(stockStatus({ name: 'Pen', stock: 12 }), 'Pen: 12 left');
assert.equal(stockStatus({ name: 'Ink', stock: 0 }), 'Ink: sold out');
assert.equal(stockStatus({ name: 'Cap' }), 'Cap: sold out');
console.log(stockStatus({ name: 'Pen', stock: 12 }));
```

```output
Pen: 12 left
```

**Trace of the call for `{ name: 'Cap' }`.**

| Step | Line | `product.stock` | `stock` | Result |
|---|---|---|---|---|
| 1 | call with `{ name: 'Cap' }` | `undefined` (no such line) | (none) | |
| 2 | `const stock = product.stock ?? 0;` | `undefined` | 0 | |
| 3 | `if (stock > 0)` is `0 > 0`, false | `undefined` | 0 | skip the block |
| 4 | `return` the second template | `undefined` | 0 | `'Cap: sold out'` |

**Why `??`?** It means "use the right side when the left side is `undefined` or `null`". `product.stock || 0` would also work here, but `||` replaces every falsy value, so it can hide a real `0` in other problems.

### Worked Example 2: Cheapest Product

**Restate the task.** `products` is an array of cards `{ name, price }`. Write `cheapestName` so that it returns the name of the product with the lowest price (the first one if two tie), or `null` when the array is empty.

**Solve it by hand first.** For Pen 3, Ink 5, Cap 2: remember the cheapest card seen so far. Pen is the start. Ink (5) is not cheaper than 3. Cap (2) is cheaper than 3, so Cap becomes the best. The answer is `Cap`. This "best so far" idea is the same one used to find the smallest number in an array. The only change is that the thing we remember is a **card**, and we compare one of its lines.

**Plan in pseudocode.**

```text
if products has no items: return null
best = products[0]
for each product in products:
    if product.price < best.price: best = product
return best.name
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function cheapestName(products) {
  if (products.length === 0) {
    return null;
  }
  let best = products[0];
  for (const product of products) {
    if (product.price < best.price) {
      best = product;
    }
  }
  return best.name;
}

const shelf = [
  { name: 'Pen', price: 3 },
  { name: 'Ink', price: 5 },
  { name: 'Cap', price: 2 },
];
assert.equal(cheapestName(shelf), 'Cap');
assert.equal(cheapestName([{ name: 'Solo', price: 9 }]), 'Solo');
assert.equal(cheapestName([]), null);
assert.equal(cheapestName([{ name: 'A', price: 4 }, { name: 'B', price: 4 }]), 'A');
console.log(cheapestName(shelf));
```

```output
Cap
```

**Trace of the first call.**

| Step | `product` | `product.price < best.price` | `best` after the step |
|---|---|---|---|
| setup | (not set) | | Pen card |
| 1 | Pen card | `3 < 3` is false | Pen card |
| 2 | Ink card | `5 < 3` is false | Pen card |
| 3 | Cap card | `2 < 3` is true | Cap card |

Then `return best.name` gives `'Cap'`. Note that `best` holds an **arrow** to a card. Reassigning `best` moves the arrow and never changes any card.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C and G.
2. **Do the problems in order.** Problems 01 to 10 use one idea each. Later problems reuse the earlier ones.
3. **For every problem:**
   - Read the description and the example. Draw the card (and its arrow) on paper, and work the example out by hand.
   - Copy the starter code into a new file such as `problem-01.js`, add the `assert` line, and write one check for each example.
   - Run `node problem-01.js` and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - Only after you have a passing version (or an honest attempt) open the matching solution and compare it with yours.
4. **Tick the Practice status boxes** as you go.
5. **In place or new?** Some problems **change** the card you give them (the description says so), and some **return a new** object and must leave the input untouched. Read that line before you start.
6. **Allowed tools.** Loops, `Object.keys/values/entries`, `for...in`, spread, destructuring, `?.`, `??`, `JSON`, `map`, `filter`, `push` and `slice`. Problem 41 uses `sort` and explains it. Classes are not used in this topic.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Build a Contact Card | Beginner | writing an object literal |
| 2 | Read One Line | Beginner | dot access |
| 3 | Fill the Card from Inputs | Beginner | a literal built from parameters |
| 4 | Read with Brackets | Beginner | bracket access, label held in a variable |
| 5 | Change a Line | Beginner | assigning to an existing property in place |
| 6 | Add a New Line | Beginner | assignment adds a new label |
| 7 | Remove a Line | Beginner | `delete` |
| 8 | Missing Means Undefined | Beginner | reading a missing label, with a fallback |
| 9 | Does the Card Have This Line? | Beginner | `in` versus reading `undefined` |
| 10 | Reach Inside a Nested Card | Beginner | chained dots |
| 11 | Shorthand Property Names | Beginner | `{ x, y }` shorthand |
| 12 | Count the Lines | Beginner | `Object.keys(...).length` |
| 13 | List the Values | Beginner | `Object.values` |
| 14 | Label and Value Lines | Beginner | `Object.entries` with `for...of` and destructuring |
| 15 | Add Up a Record | Beginner | `for...in`, brackets and an accumulator |
| 16 | Change a Nested Line | Beginner | assignment through a chain |
| 17 | Add to a List Inside a Card | Beginner | an array property and `push` |
| 18 | Read from a List of Cards | Beginner | array index, then dot |
| 19 | Total Price of a List of Cards | Beginner | looping over an array of objects |
| 20 | Fix the Misspelt Label | Beginner | a typo in a label reads `undefined` |
| 21 | Pick the First Line That Exists | Basic | bracket access in a loop, skipping missing lines |
| 22 | Safe Deep Read | Basic | `?.` and `??` |
| 23 | Swap Two Lines | Basic | swapping two properties with a spare variable |
| 24 | Two Names, One Card | Basic | aliasing |
| 25 | Same Card or Same Lines? | Basic | `===` identity versus comparing fields |
| 26 | Copy with a Change | Basic | spread copy with an override |
| 27 | Fix the Loop Over a Card | Basic | `for...of` on an object fails, so use entries |
| 28 | Count the Adults | Basic | counting cards that match a condition |
| 29 | Find a Card by Id | Basic | linear search in an array of objects |
| 30 | Build a Card from Two Lists | Basic | bracket assignment creates lines |
| 31 | Export a Contact as Text | Intermediate | choosing lines, then `JSON.stringify` |
| 32 | Total from JSON Text | Intermediate | `JSON.parse`, then a loop |
| 33 | What Survives JSON? | Intermediate | what `JSON.stringify` drops |
| 34 | A Counter with a Method | Intermediate | a method and `this` |
| 35 | A Wallet That Refuses Overdrafts | Intermediate | methods that enforce a rule |
| 36 | Fix the Arrow Method | Intermediate | arrow function versus method, `this` |
| 37 | Unpack with Destructuring | Intermediate | destructuring with defaults and renaming |
| 38 | Destructure in a Loop | Intermediate | destructuring in a `for...of` head |
| 39 | The Shallow Copy Trap | Intermediate | nested objects stay shared in a shallow copy |
| 40 | Merge Settings | Intermediate | combining two cards, later lines win |
| 41 | Leaderboard | Medium | sorting a copy of an array of objects |
| 42 | Pick Some Lines | Medium | building a new card from chosen labels |
| 43 | Flatten One Level | Medium | nested card to flat card with joined labels |
| 44 | What Changed? | Medium | comparing two cards line by line |
| 45 | Follow the Path | Medium | walking a path of labels safely |
| 46 | Rename by Id Without Mutating | Medium | immutable update in a list of cards |
| 47 | Gradebook Summary | Medium | one pass that computes several results |
| 48 | Walk a Chain of Cards | Medium | following `next` references |
| 49 | A Shopping Cart Object | Medium | state in an object, methods calling methods |
| 50 | The Library Desk | Medium | checking rules and updating nested state |

## Problems

### Problem 01: Build a Contact Card

- **Difficulty:** Beginner
- **Concepts:** object literal, properties, `return`
- **Problem description:** An object is a card of labelled lines, written inside curly braces as `label: value`, with commas between the lines. Fill in `makeContactCard` so that it hands back a card with three lines: `name` is the string `'Maya Lopez'`, `age` is the number `30`, and `phone` is the string `'555-0101'`. A card written straight into the code is called an object literal.
- **Input:** none.
- **Output:** an object with the three properties `name`, `age` and `phone`.
- **Constraints:** no inputs. Use exactly these three labels, spelt exactly like this. The age is a number, not text.
- **Example:**

  ```text
  Input:  makeContactCard()
  Output: { name: 'Maya Lopez', age: 30, phone: '555-0101' }
  Input:  makeContactCard().age + 1
  Output: 31
  ```

- **Explanation:** The function returns one card with three lines. Because `age` holds the number 30, adding 1 gives 31. If it held the text `'30'`, the `+` would join text instead.
- **Hints:**
  - **Hint 1:** Look at the three lines of the card and write them as label, colon, value.
  - **Hint 2:** Put the lines between `{` and `}`, separated by commas. Strings need quotes and numbers do not.
  - **Hint 3:** `return { name: ..., age: ..., phone: ... };` with the real values in place of the dots.
- **Starter code:**

  ```js
  function makeContactCard() {
    // TODO: return an object with name 'Maya Lopez', age 30 and phone '555-0101'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Read One Line

- **Difficulty:** Beginner
- **Concepts:** dot access, property
- **Problem description:** To read one line of a card, write the card's name, a dot, and the label: `card.label`. Fill in `getCity` so that it returns the `city` line of the person it receives.
- **Input:** `person`, an object that always has a `city` line.
- **Output:** the value stored under `city`.
- **Constraints:** `person` always has a `city` line. Return it unchanged.
- **Example:**

  ```text
  Input:  getCity({ name: 'Maya', city: 'Lyon' })
  Output: 'Lyon'
  Input:  getCity({ city: '' })
  Output: ''
  ```

- **Explanation:** The first card has `city: 'Lyon'`, so reading `.city` gives `'Lyon'`. In the second card the line exists and holds an empty string, so that is what comes back (it is not `undefined`).
- **Hints:**
  - **Hint 1:** The parameter `person` is a card. Which line do you want from it?
  - **Hint 2:** A dot followed by the label reads one line.
  - **Hint 3:** `return`, the name of the parameter, a dot, `city`, then a semicolon.
- **Starter code:**

  ```js
  function getCity(person) {
    // TODO: return the city line of person
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Fill the Card from Inputs

- **Difficulty:** Beginner
- **Concepts:** object literal, parameters as values
- **Problem description:** A literal does not have to contain fixed text. A line's value can be any expression, including a parameter. Fill in `makePerson` so that it returns a new card with two lines: `name` holding the first input and `age` holding the second input.
- **Input:** `name` (a string) and `age` (a number).
- **Output:** a new object `{ name, age }` with the given values.
- **Constraints:** any string and any number are allowed. The card must have exactly the labels `name` and `age`.
- **Example:**

  ```text
  Input:  makePerson('Maya', 30)
  Output: { name: 'Maya', age: 30 }
  Input:  makePerson('', 0)
  Output: { name: '', age: 0 }
  ```

- **Explanation:** For `('Maya', 30)` the box `name` holds `'Maya'` and the box `age` holds `30`. In each line of the literal the first word is the label and the value is read from the matching variable when the line runs, so the card gets `name: 'Maya'` and `age: 30`. The empty string and zero are valid values and are kept.
- **Hints:**
  - **Hint 1:** You are building a card, so start with `{` and end with `}`.
  - **Hint 2:** Each line is `label: value`. The value is the parameter with the same name as the label.
  - **Hint 3:** A `return`, then braces holding two `label: value` lines. In each line the value is the parameter that has the same name as the label.
- **Starter code:**

  ```js
  function makePerson(name, age) {
    // TODO: return a card with a name line and an age line built from the inputs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Read with Brackets

- **Difficulty:** Beginner
- **Concepts:** bracket access, label in a variable
- **Problem description:** A dot needs the label written in your code. But sometimes the label arrives as an input, for example when a user picks a field to look at. Then use brackets: `card[label]` works out the variable `label` first and reads that line. Fill in `readLine` so that it returns the line of `card` whose label is the string `label`. If the card has no such line, the answer is `undefined`.
- **Input:** `card`, an object, and `label`, a string.
- **Output:** the value stored under that label, or `undefined` when there is none.
- **Constraints:** `label` is always a string. Do not search the card yourself.
- **Example:**

  ```text
  Input:  readLine({ colour: 'red', size: 9 }, 'size')
  Output: 9
  Input:  readLine({ colour: 'red' }, 'weight')
  Output: undefined
  ```

- **Explanation:** The first call reads `card['size']`, which is `9`. The second asks for a line the card does not have, and a missing line is `undefined`, not an error. Note that `card.label` would look for a line literally named `label`, which is the classic mistake.
- **Hints:**
  - **Hint 1:** The label is stored in a variable, so a dot cannot be used.
  - **Hint 2:** Square brackets after the card hold an expression that is worked out first.
  - **Hint 3:** `return`, then the card, then square brackets that contain the variable `label`, then a semicolon.
- **Starter code:**

  ```js
  function readLine(card, label) {
    // TODO: return the line of card whose label is the string label
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Change a Line

- **Difficulty:** Beginner
- **Concepts:** assigning to a property, changing an object in place
- **Problem description:** You change a line by assigning to it: `card.label = newValue;`. Fill in `haveBirthday` so that it adds 1 to the `age` line of the card it receives. The function **changes that card in place** and does not need to return anything. The caller sees the change because the function and the caller share the one card.
- **Input:** `person`, an object with a numeric `age` and other lines.
- **Output:** nothing returned. After the call, `person.age` is one higher and the other lines are untouched.
- **Constraints:** `person.age` is a whole number from 0 to 120.
- **Example:**

  ```text
  Input:  const p = { name: 'Maya', age: 30 };  haveBirthday(p);  p.age
  Output: 31
  Input:  const q = { name: 'Omar', age: 0 };  haveBirthday(q);  q
  Output: { name: 'Omar', age: 1 }
  ```

- **Explanation:** `p` and the parameter `person` are two names for one card, so assigning to `person.age` changes what the caller sees. The right side of an assignment is worked out first (30 + 1), then stored back under the same label.
- **Hints:**
  - **Hint 1:** You need the old age to work out the new age.
  - **Hint 2:** Assign to `person.age` the value `person.age + 1`.
  - **Hint 3:** One line: `person.age` on the left of `=`, and the same `person.age` plus 1 on the right. A `return` is not needed.
- **Starter code:**

  ```js
  function haveBirthday(person) {
    // TODO: add 1 to person.age, changing the card in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Add a New Line

- **Difficulty:** Beginner
- **Concepts:** assignment adds a property, changing an object in place
- **Problem description:** Assigning to a label that the card does not have yet **adds** a new line, using the same syntax as changing one. Fill in `addEmail` so that it puts an `email` line on the card it receives, holding the given address. Change the card in place; nothing needs to be returned.
- **Input:** `contact`, an object, and `email`, a string.
- **Output:** nothing returned. Afterwards `contact.email` equals `email`.
- **Constraints:** if the card already has an `email` line, the new address replaces it.
- **Example:**

  ```text
  Input:  const c = { name: 'Maya' };  addEmail(c, 'maya@example.com');  c
  Output: { name: 'Maya', email: 'maya@example.com' }
  Input:  const d = { name: 'Omar', email: 'old@example.com' };  addEmail(d, 'new@example.com');  d.email
  Output: 'new@example.com'
  ```

- **Explanation:** In the first call the card has no `email` line, so the assignment creates one at the end. In the second the line exists, so the assignment replaces its value. It is the same statement either way, which is also why a typo in a label silently adds a new line.
- **Hints:**
  - **Hint 1:** Think about what `contact.age = 31;` did in the last problem.
  - **Hint 2:** The same kind of statement works when the label is new.
  - **Hint 3:** Write `contact.email` on the left of `=` and the parameter `email` on the right.
- **Starter code:**

  ```js
  function addEmail(contact, email) {
    // TODO: store email under the label email on the contact card, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Remove a Line

- **Difficulty:** Beginner
- **Concepts:** `delete`, `in`
- **Problem description:** `delete card.label;` removes a line completely: the label and its value. Fill in `forgetPhone` so that it removes the `phone` line from the card it receives, in place. If the card has no `phone` line, nothing happens. Setting the value to `undefined` would **not** be enough, because the label would still be there.
- **Input:** `contact`, an object that may or may not have a `phone` line.
- **Output:** nothing returned. Afterwards `'phone' in contact` is `false`.
- **Constraints:** do not change any other line.
- **Example:**

  ```text
  Input:  const c = { name: 'Maya', phone: '555-0101' };  forgetPhone(c);  c
  Output: { name: 'Maya' }
  Input:  const d = { name: 'Omar' };  forgetPhone(d);  d
  Output: { name: 'Omar' }
  ```

- **Explanation:** The first card loses its `phone` line. The second never had one, and deleting a missing label is not an error, so it stays as it was.
- **Hints:**
  - **Hint 1:** There is a keyword that removes a line from an object.
  - **Hint 2:** It is `delete`, followed by the card and the label with a dot.
  - **Hint 3:** One statement: `delete`, then `contact`, a dot, `phone`, then a semicolon.
- **Starter code:**

  ```js
  function forgetPhone(contact) {
    // TODO: remove the phone line from contact, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Missing Means Undefined

- **Difficulty:** Beginner
- **Concepts:** reading a missing property, `undefined`, fallback value
- **Problem description:** Not every card has every line. Reading a line that is not there does not crash; it gives `undefined`. Fill in `getNickname` so that it returns the person's `nickname` line when there is one, and the text `'no nickname'` when there is none.
- **Input:** `person`, an object that may have a `nickname` line (a non-empty string).
- **Output:** the nickname, or the string `'no nickname'`.
- **Constraints:** the `nickname`, when it exists, is never `undefined` or `null`.
- **Example:**

  ```text
  Input:  getNickname({ name: 'Maya', nickname: 'May' })
  Output: 'May'
  Input:  getNickname({ name: 'Omar' })
  Output: 'no nickname'
  ```

- **Explanation:** The first card has the line, so it is returned. The second has no `nickname` line, so `person.nickname` is `undefined` and the fallback text is returned instead.
- **Hints:**
  - **Hint 1:** What does `person.nickname` give for the second card?
  - **Hint 2:** Compare it with `undefined`, or use the `??` operator that picks the right side when the left side is missing.
  - **Hint 3:** Either an `if` that tests `person.nickname === undefined` and returns the fallback, or one `return` using `??`.
- **Starter code:**

  ```js
  function getNickname(person) {
    // TODO: return person.nickname, or 'no nickname' when the line is missing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Does the Card Have This Line?

- **Difficulty:** Beginner
- **Concepts:** `in` operator, missing line versus `undefined` value
- **Problem description:** Reading a missing label gives `undefined`, but so does reading a line whose value **is** `undefined`. So a read cannot tell "no such line" from "line exists, value is `undefined`". The `in` operator can: `'age' in card` is `true` exactly when the card has a line with that label. Fill in `hasLine` so that it answers that question.
- **Input:** `card`, an object, and `label`, a string.
- **Output:** `true` if the card has a line with that label (whatever its value), otherwise `false`.
- **Constraints:** `label` is an ordinary name; it is never a built-in name such as `'toString'`.
- **Example:**

  ```text
  Input:  hasLine({ a: 1 }, 'a')
  Output: true
  Input:  hasLine({ a: 1 }, 'b')
  Output: false
  Input:  hasLine({ note: undefined }, 'note')
  Output: true
  ```

- **Explanation:** Card one has the label `a`. Card two does not have `b`. In the third card the line `note` exists and holds `undefined`, so the answer is `true`, even though `card.note` would read `undefined` just like a missing line.
- **Hints:**
  - **Hint 1:** Which keyword asks "is this label on the card?".
  - **Hint 2:** The label goes on the left of `in` as a string, and the card on the right.
  - **Hint 3:** Return the result of `in` directly. It already is `true` or `false`.
- **Starter code:**

  ```js
  function hasLine(card, label) {
    // TODO: return true when the card has a line labelled label, otherwise false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Reach Inside a Nested Card

- **Difficulty:** Beginner
- **Concepts:** nested objects, chained dots
- **Problem description:** A line's value can itself be a card. A user has an `address` line, and that address is another card with `street` and `city` lines. Each dot follows one arrow, so `user.address.street` reads the street. Fill in `getStreet` so that it returns the street of a user's address.
- **Input:** `user`, an object that has an `address` object, which has a `street` line.
- **Output:** the street string.
- **Constraints:** both `address` and `street` always exist.
- **Example:**

  ```text
  Input:  getStreet({ name: 'Maya', address: { street: '12 Rose Lane', city: 'Lyon' } })
  Output: '12 Rose Lane'
  Input:  getStreet({ address: { street: '5 Nile Road' } })
  Output: '5 Nile Road'
  ```

- **Explanation:** `user.address` is the inner card. Reading `.street` from it gives the street string. The outer card's other lines (such as `name`) play no part.
- **Hints:**
  - **Hint 1:** Draw the outer card with an arrow from its `address` line to the inner card.
  - **Hint 2:** Read `address` first, then read `street` from the result.
  - **Hint 3:** `return`, then `user`, a dot, `address`, a dot, `street`.
- **Starter code:**

  ```js
  function getStreet(user) {
    // TODO: return the street from the user's address
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Shorthand Property Names

- **Difficulty:** Beginner
- **Concepts:** shorthand property names, object literal
- **Problem description:** When a variable already has the same name as the label you want, JavaScript lets you write the name once: `{ name, age }` means `{ name: name, age: age }`. Fill in `makePoint` so that it returns a card with the lines `x` and `y`, built from the two parameters, **using the shorthand**.
- **Input:** `x` and `y`, two numbers.
- **Output:** a new object `{ x, y }`.
- **Constraints:** any numbers are allowed, including negatives and zero.
- **Example:**

  ```text
  Input:  makePoint(3, 4)
  Output: { x: 3, y: 4 }
  Input:  makePoint(0, -2)
  Output: { x: 0, y: -2 }
  ```

- **Explanation:** The parameters are named `x` and `y`, which are exactly the labels wanted. With the shorthand, each name written once inside the braces is used as the label, and the variable's contents become the value.
- **Hints:**
  - **Hint 1:** Compare the parameter names with the labels in the example output.
  - **Hint 2:** When the label and the variable have one name, write it only once inside the braces.
  - **Hint 3:** `return` followed by braces that contain just the two names, separated by a comma.
- **Starter code:**

  ```js
  function makePoint(x, y) {
    // TODO: return a card with the lines x and y, using shorthand property names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Count the Lines

- **Difficulty:** Beginner
- **Concepts:** `Object.keys`, `.length`
- **Problem description:** An array knows its `.length`, but a plain object does not: `card.length` is just `undefined`. To count the lines, ask for the list of labels with `Object.keys(card)`, which returns an **array** of the labels, and measure that. Fill in `countLines` so that it returns how many lines the card has.
- **Input:** `card`, an object (it may be empty).
- **Output:** the number of properties, as a number.
- **Constraints:** count only the card's own lines.
- **Example:**

  ```text
  Input:  countLines({ a: 1, b: 2, c: 3 })
  Output: 3
  Input:  countLines({})
  Output: 0
  ```

- **Explanation:** `Object.keys({ a: 1, b: 2, c: 3 })` is `['a', 'b', 'c']`, and that array has length 3. For the empty card the array is empty, so the answer is 0.
- **Hints:**
  - **Hint 1:** What does `card.length` give for an object? Try it in a scratch file.
  - **Hint 2:** `Object.keys(card)` turns the labels into an array.
  - **Hint 3:** Take the length of that array and return it.
- **Starter code:**

  ```js
  function countLines(card) {
    // TODO: return how many lines (properties) the card has
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: List the Values

- **Difficulty:** Beginner
- **Concepts:** `Object.values`
- **Problem description:** `Object.values(card)` returns an array of all the values on a card, in the order the lines were written, without the labels. Fill in `listValues` so that it returns that array. This is useful when you only care about the data, for example to add up all the numbers in a record.
- **Input:** `card`, an object.
- **Output:** a new array holding every value, in order.
- **Constraints:** the card may be empty.
- **Example:**

  ```text
  Input:  listValues({ name: 'Maya', age: 30 })
  Output: ['Maya', 30]
  Input:  listValues({})
  Output: []
  ```

- **Explanation:** The card has two lines. Their values, in order, are `'Maya'` and `30`. The labels are left out. An empty card has no values, so the array is empty.
- **Hints:**
  - **Hint 1:** There are three `Object.` helpers that start with `keys`, `values` and `entries`. Which one fits?
  - **Hint 2:** The one named after what you want back is `Object.values`.
  - **Hint 3:** Pass the card to it and return the result.
- **Starter code:**

  ```js
  function listValues(card) {
    // TODO: return an array of all the values on the card
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Label and Value Lines

- **Difficulty:** Beginner
- **Concepts:** `Object.entries`, `for...of`, destructuring, template literals
- **Problem description:** `Object.entries(card)` returns an array of `[label, value]` pairs, and `for (const [label, value] of ...)` unpacks each pair into two variables. Fill in `describeCard` so that it returns an array of strings, one per line of the card, each written as `label: value` (a colon and one space). Keep the card's own order.
- **Input:** `card`, an object whose values are strings or numbers.
- **Output:** a new array of strings.
- **Constraints:** the card may be empty, which gives an empty array.
- **Example:**

  ```text
  Input:  describeCard({ name: 'Maya', age: 30 })
  Output: ['name: Maya', 'age: 30']
  Input:  describeCard({})
  Output: []
  ```

- **Explanation:** The two pairs are `['name', 'Maya']` and `['age', 30]`. For each pair, joining the label, `': '` and the value gives one string, and each string is pushed onto the result.
- **Hints:**
  - **Hint 1:** A plain object cannot be looped with `for...of`, but its entries can.
  - **Hint 2:** Start an empty array, loop over `Object.entries(card)`, and push one string per pair.
  - **Hint 3:** In the loop head write `const [label, value]`. The string is the label, then `': '`, then the value. A template literal with two placeholders does it in one piece.
- **Starter code:**

  ```js
  function describeCard(card) {
    // TODO: return an array of 'label: value' strings, one per line of the card
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Add Up a Record

- **Difficulty:** Beginner
- **Concepts:** `for...in`, bracket access, accumulator
- **Problem description:** A record of marks has one line per subject, like `{ math: 90, art: 72 }`. `for (const subject in marks)` visits the **labels** one by one, and `marks[subject]` (brackets, because the label is in a variable) reads the value. Fill in `sumMarks` so that it returns the total of all the marks, using `for...in`.
- **Input:** `marks`, an object whose values are all numbers (it may be empty).
- **Output:** the sum of the values.
- **Constraints:** the total of an empty record is 0.
- **Example:**

  ```text
  Input:  sumMarks({ math: 90, art: 72, music: 85 })
  Output: 247
  Input:  sumMarks({})
  Output: 0
  ```

- **Explanation:** The loop visits `math`, `art` and `music`. The running total goes 0, 90, 162, 247. With no labels the loop body never runs, so the starting total, 0, is returned.
- **Hints:**
  - **Hint 1:** You need a running total that starts at 0, like when you add up an array.
  - **Hint 2:** `for...in` gives only the label. How do you get the value from a label held in a variable?
  - **Hint 3:** Inside the loop, add `marks[subject]` to the total. Return the total after the loop.
- **Starter code:**

  ```js
  function sumMarks(marks) {
    // TODO: add up every value in the record using for...in, and return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Change a Nested Line

- **Difficulty:** Beginner
- **Concepts:** nested objects, assignment through a chain
- **Problem description:** A chain of dots can also be used on the **left** of `=`. The assignment `user.address.city = 'Paris';` follows the arrow from `user` to the inner address card and replaces its `city` line. Fill in `moveToCity` so that it changes the user's `address.city` to the new city. Change the card in place and return nothing.
- **Input:** `user`, an object with an `address` object (which has a `city` line), and `city`, a string.
- **Output:** nothing returned. Afterwards `user.address.city` equals `city`, and every other line is unchanged.
- **Constraints:** `address` always exists.
- **Example:**

  ```text
  Input:  const u = { name: 'Maya', address: { city: 'Lyon', zip: '69001' } };  moveToCity(u, 'Paris');  u
  Output: { name: 'Maya', address: { city: 'Paris', zip: '69001' } }
  Input:  const v = { address: { city: 'Cairo' } };  moveToCity(v, 'Giza');  v.address.city
  Output: 'Giza'
  ```

- **Explanation:** The dots on the left of `=` walk to the inner card, and the assignment replaces only its `city`. The `zip` line sits on the same inner card and is not touched.
- **Hints:**
  - **Hint 1:** Which card holds the `city` line: the outer one or the inner one?
  - **Hint 2:** Reach the inner card with `user.address`, then name its `city` line.
  - **Hint 3:** One assignment: `user`, a dot, `address`, a dot, `city` on the left of `=`, and the parameter `city` on the right.
- **Starter code:**

  ```js
  function moveToCity(user, city) {
    // TODO: set the city inside the user's address, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Add to a List Inside a Card

- **Difficulty:** Beginner
- **Concepts:** array property, `push`
- **Problem description:** A card line can hold an **array**. A blog post has a `tags` line that holds a list of strings. To add a tag you reach the array through the card and call `push` on it: `post.tags.push(tag)`. Fill in `addTag` so that it adds the tag to the end of the post's `tags` array, in place. Nothing needs to be returned.
- **Input:** `post`, an object with a `title` and a `tags` array, and `tag`, a string.
- **Output:** nothing returned. Afterwards the `tags` array ends with `tag`.
- **Constraints:** `tags` always exists (it may be empty). Duplicates are allowed.
- **Example:**

  ```text
  Input:  const p = { title: 'Hi', tags: ['news'] };  addTag(p, 'sport');  p.tags
  Output: ['news', 'sport']
  Input:  const q = { title: 'Yo', tags: [] };  addTag(q, 'a');  q
  Output: { title: 'Yo', tags: ['a'] }
  ```

- **Explanation:** `post.tags` is the array, and `push` appends to that same array, so the card shows the change. The `title` line is untouched.
- **Hints:**
  - **Hint 1:** You already know how to add an item to the end of an array.
  - **Hint 2:** First reach the array: `post.tags`. Then call the array method on it.
  - **Hint 3:** The statement reaches the array through the card, then calls the array method with the new tag inside the parentheses.
- **Starter code:**

  ```js
  function addTag(post, tag) {
    // TODO: add tag to the end of the post's tags array, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Read from a List of Cards

- **Difficulty:** Beginner
- **Concepts:** array of objects, index then dot
- **Problem description:** A bookshelf is an **array of objects**: each item is a card with a `title`. First pick the card by its position, `books[1]`, then read a line from it with a dot. Fill in `secondBookTitle` so that it returns the `title` of the second book (index 1).
- **Input:** `books`, an array of objects, each with a `title` string. It has at least two books.
- **Output:** the title of the book at index 1.
- **Constraints:** at least two books. Remember that indexes start at 0.
- **Example:**

  ```text
  Input:  secondBookTitle([{ title: 'Dune' }, { title: 'Emma' }, { title: 'Ulysses' }])
  Output: 'Emma'
  Input:  secondBookTitle([{ title: 'A' }, { title: 'B' }])
  Output: 'B'
  ```

- **Explanation:** `books[1]` is the card `{ title: 'Emma' }`, because index 0 is the first book. Reading `.title` from that card gives `'Emma'`.
- **Hints:**
  - **Hint 1:** Which index is the second item of an array?
  - **Hint 2:** Square brackets choose the card, and a dot then chooses the line.
  - **Hint 3:** `return`, then `books`, the index in brackets, then a dot and `title`.
- **Starter code:**

  ```js
  function secondBookTitle(books) {
    // TODO: return the title of the book at index 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Total Price of a List of Cards

- **Difficulty:** Beginner
- **Concepts:** looping over an array of objects, accumulator
- **Problem description:** A shopping basket is an array of cards, each with a `name` and a `price`. Looping with `for (const item of items)` hands you one card at a time, and `item.price` reads its price. Fill in `totalPrice` so that it returns the sum of all the prices.
- **Input:** `items`, an array of objects with a numeric `price` (it may be empty).
- **Output:** the sum of the prices, as a number.
- **Constraints:** the total of an empty basket is 0. Prices are whole numbers or halves.
- **Example:**

  ```text
  Input:  totalPrice([{ name: 'Pen', price: 3 }, { name: 'Ink', price: 5 }])
  Output: 8
  Input:  totalPrice([])
  Output: 0
  ```

- **Explanation:** The running total goes 0, then 3, then 8. For an empty basket the loop never runs and the starting 0 is returned.
- **Hints:**
  - **Hint 1:** It is the same running-total idea as summing an array of numbers.
  - **Hint 2:** The loop variable is a card, so you must read a line from it before you can add.
  - **Hint 3:** Start `let total = 0;`, loop with `for...of`, add `item.price` each time, then return the total.
- **Starter code:**

  ```js
  function totalPrice(items) {
    // TODO: return the sum of the price of every item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Misspelt Label

- **Difficulty:** Beginner
- **Concepts:** reading a missing property, spelling and capital letters
- **Problem description:** This function should join a person's first and last name, but it returns text like `'Maya undefined'`. The cards have the labels `firstName` and `lastName`. Find the mistake in the starter code and fix it so that the function returns the first name, one space, then the last name.
- **Input:** `person`, an object with a `firstName` and a `lastName` string.
- **Output:** the full name as one string.
- **Constraints:** do not change the first line (the function name and parameter).
- **Example:**

  ```text
  Input:  getFullName({ firstName: 'Maya', lastName: 'Lopez' })
  Output: 'Maya Lopez'
  Input:  getFullName({ firstName: 'Omar', lastName: 'Aziz' })
  Output: 'Omar Aziz'
  ```

- **Explanation:** The broken version reads `person.lastname` with a small `n`. Capital letters matter in labels, so no such line exists and the read gives `undefined`. Joining `undefined` onto a string produces the text `undefined`, with no error message to point at the typo.
- **Hints:**
  - **Hint 1:** Compare each label in the code, letter by letter, with the labels in the example card.
  - **Hint 2:** Look at the capital letters in `lastName`.
  - **Hint 3:** The first name is read correctly. Only the label after the second `person.` needs to change.
- **Starter code:**

  ```js
  function getFullName(person) {
    // TODO: fix the bug in the line below
    return person.firstName + ' ' + person.lastname;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Pick the First Line That Exists

- **Difficulty:** Basic
- **Concepts:** bracket access inside a loop, missing lines, early `return`
- **Problem description:** A contact might store a phone number under `mobile`, `home` or `work`, and you prefer them in some order. Fill in `firstPresent` so that it goes through the array `labels` in order and returns the value of the **first** label that the card actually has. If the card has none of them, return `null`. A line "is there" when reading it does not give `undefined`; values such as `0` and `''` count as present.
- **Input:** `card`, an object, and `labels`, an array of strings in order of preference (it may be empty).
- **Output:** the value of the first label found on the card, or `null`.
- **Constraints:** no line on the card holds `undefined` as its value. Stop at the first match; do not keep looking.
- **Example:**

  ```text
  Input:  firstPresent({ mobile: '555-1', home: '555-2' }, ['work', 'mobile', 'home'])
  Output: '555-1'
  Input:  firstPresent({ name: 'Maya' }, ['phone', 'email'])
  Output: null
  ```

- **Explanation:** In the first call `work` is missing, `mobile` is found, so `'555-1'` is returned and `home` is never looked at. In the second call neither label exists, so after the loop the function returns `null`.
- **Hints:**
  - **Hint 1:** Loop over the labels, not over the card.
  - **Hint 2:** The label is in a variable, so read the card with brackets, and compare the result with `undefined`.
  - **Hint 3:** Inside the loop, if `card[label]` is not `undefined`, return it right away. Return `null` only after the loop ends.
- **Starter code:**

  ```js
  function firstPresent(card, labels) {
    // TODO: return the value of the first label in labels that the card has, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Safe Deep Read

- **Difficulty:** Basic
- **Concepts:** optional chaining `?.`, nullish fallback `??`
- **Problem description:** Reading `user.address.zip` crashes with a `TypeError` when the user has no `address`. **Optional chaining** is the safe step: `user.address?.zip` gives `undefined` instead of crashing when `address` is `undefined` or `null`. Then `?? 'unknown'` supplies a fallback for `undefined` (or `null`). Fill in `safeZip` so that it returns the user's zip code, or the string `'unknown'` when there is no address or the address has no zip.
- **Input:** `user`, an object that may lack `address`, may have `address` set to `null`, or may have an address without a `zip` line.
- **Output:** the zip string, or `'unknown'`.
- **Constraints:** never throw for any of the cases above.
- **Example:**

  ```text
  Input:  safeZip({ name: 'Maya', address: { zip: '69001' } })
  Output: '69001'
  Input:  safeZip({ name: 'Lena' })
  Output: 'unknown'
  Input:  safeZip({ address: null })
  Output: 'unknown'
  ```

- **Explanation:** In the first call the chain succeeds. In the second, `user.address` is `undefined`, so `?.` stops and gives `undefined`, and `??` turns that into `'unknown'`. In the third, `address` is `null`, which `?.` also treats as "nothing there".
- **Hints:**
  - **Hint 1:** Where in the chain can a value be missing?
  - **Hint 2:** Put `?.` after the part that might be missing, before the next dot.
  - **Hint 3:** Put `?.` before the part that might be missing, and follow the whole read with `??` and the fallback text.
- **Starter code:**

  ```js
  function safeZip(user) {
    // TODO: return the zip of the user's address, or 'unknown' when it is missing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Swap Two Lines

- **Difficulty:** Basic
- **Concepts:** reading and writing properties, spare variable
- **Problem description:** A data-entry clerk typed every name the wrong way round: the `firstName` line holds the family name and the `lastName` line holds the given name. Fill in `swapNames` so that it **swaps the values** of the two lines on the card, in place. To swap two boxes you need a spare variable to keep one value safe while the other is copied over it.
- **Input:** `person`, an object with `firstName` and `lastName` lines.
- **Output:** nothing returned. Afterwards the two values have traded places.
- **Constraints:** both lines exist. Do not change any other line.
- **Example:**

  ```text
  Input:  const p = { firstName: 'Lopez', lastName: 'Maya' };  swapNames(p);  p
  Output: { firstName: 'Maya', lastName: 'Lopez' }
  Input:  const q = { firstName: 'Ng', lastName: 'Ng', age: 8 };  swapNames(q);  q
  Output: { firstName: 'Ng', lastName: 'Ng', age: 8 }
  ```

- **Explanation:** In the first call `'Lopez'` is saved in a spare box, `'Maya'` is copied into `firstName`, and then the saved `'Lopez'` goes into `lastName`. In the second call both values are the same, so the swap changes nothing, and `age` is not touched.
- **Hints:**
  - **Hint 1:** What happens if you copy `lastName` over `firstName` first, without saving it?
  - **Hint 2:** Save the first value in a `const` before overwriting it.
  - **Hint 3:** Three lines: save `firstName`; write `lastName` into `firstName`; write the saved value into `lastName`.
- **Starter code:**

  ```js
  function swapNames(person) {
    // TODO: swap the firstName and lastName lines of the card, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Two Names, One Card

- **Difficulty:** Basic
- **Concepts:** aliasing, reference versus copied value
- **Problem description:** Two variables can point at **one** card, and a card can also be built from a number copied out of another card. Write `scoresAfterAlias` so that it does these steps in order and returns `[original.score, copy.score]`. **Predict the answer for `start = 5` on paper before you write any code.**
  1. `original` is a new card `{ score: start }`.
  2. `alias` is a second name for the same card (`const alias = original;`).
  3. `copy` is a new card `{ score: original.score }`.
  4. Through `alias`, add 10 to `score`.
  5. Through `copy`, add 1 to `score`.
- **Input:** `start`, a number.
- **Output:** an array of two numbers: the final `original.score` and the final `copy.score`.
- **Constraints:** any number is allowed.
- **Example:**

  ```text
  Input:  scoresAfterAlias(5)
  Output: [15, 6]
  Input:  scoresAfterAlias(0)
  Output: [10, 1]
  ```

- **Explanation:** `alias` and `original` are one card, so adding 10 through `alias` changes `original.score` to 15. `copy` took only the **number** 5 out of the card, so it is a separate card, and adding 1 makes it 6. The first change never reaches it.
- **Hints:**
  - **Hint 1:** Draw three variables and ask how many cards exist.
  - **Hint 2:** `alias` makes no new card. `copy`, written with braces, does.
  - **Hint 3:** Write the five steps as five lines, then return the two scores in an array.
- **Starter code:**

  ```js
  function scoresAfterAlias(start) {
    // TODO: follow the five steps, then return [original.score, copy.score]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Same Card or Same Lines?

- **Difficulty:** Basic
- **Concepts:** `===` identity versus comparing fields
- **Problem description:** `a === b` on two objects asks "are they the very same card?", not "do they say the same thing?". Two separate cards with identical lines are **not** `===`. Fill in `compareCards` so that it answers both questions for two person cards that have `name` and `age` lines. Return a card of two booleans: `sameCard` (identity) and `sameLines` (both `name` and `age` match).
- **Input:** `a` and `b`, objects with `name` and `age` lines.
- **Output:** `{ sameCard, sameLines }`, both booleans.
- **Constraints:** compare only `name` and `age`.
- **Example:**

  ```text
  Input:  const x = { name: 'Ana', age: 30 };  compareCards(x, x)
  Output: { sameCard: true, sameLines: true }
  Input:  compareCards({ name: 'Ana', age: 30 }, { name: 'Ana', age: 30 })
  Output: { sameCard: false, sameLines: true }
  Input:  compareCards({ name: 'Ana', age: 30 }, { name: 'Ana', age: 31 })
  Output: { sameCard: false, sameLines: false }
  ```

- **Explanation:** The first call passes one card twice, so it is the same card. In the second call the two literals are different cards that happen to hold equal values. In the third, one age differs, so even the lines do not match.
- **Hints:**
  - **Hint 1:** Which operator asks "the very same object?".
  - **Hint 2:** For the lines, compare `a.name` with `b.name` and `a.age` with `b.age`, and combine with `&&`.
  - **Hint 3:** Return a card with two lines: `sameCard: a === b`, and `sameLines:` the combined comparison.
- **Starter code:**

  ```js
  function compareCards(a, b) {
    // TODO: return { sameCard, sameLines } as described
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Copy with a Change

- **Difficulty:** Basic
- **Concepts:** spread copy, override a line, not changing the input
- **Problem description:** Sometimes you want a changed version of a card while keeping the original as it was. The spread syntax `{ ...person }` writes every line of `person` into a **new** card, and lines written after it override copied ones: `{ ...person, age: 31 }`. Fill in `renamedCopy` so that it returns a new card with all of the person's lines, but with `name` set to `newName`. The original card must not change.
- **Input:** `person`, an object (it may have any lines), and `newName`, a string.
- **Output:** a new object equal to `person` except that `name` is `newName`.
- **Constraints:** do not change `person`. If `person` has no `name` line, the new card gets one.
- **Example:**

  ```text
  Input:  const p = { name: 'Ana', age: 30 };  renamedCopy(p, 'Bea')
  Output: { name: 'Bea', age: 30 }   (and p is still { name: 'Ana', age: 30 })
  Input:  renamedCopy({ age: 5 }, 'Zed')
  Output: { age: 5, name: 'Zed' }
  ```

- **Explanation:** The spread copies `name: 'Ana'` and `age: 30` into a new card, and the later `name: newName` replaces the copied name. Because the result is a new card, `p` is untouched. In the second call there is no `name` to replace, so the line is added.
- **Hints:**
  - **Hint 1:** If you changed `person.name` directly, what would the caller see?
  - **Hint 2:** Build a new card with braces, and begin it with the three dots and the old card.
  - **Hint 3:** After the spread, add a line for `name` whose value is the new name. Later lines win.
- **Starter code:**

  ```js
  function renamedCopy(person, newName) {
    // TODO: return a new card like person but with name set to newName; leave person alone
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Fix the Loop Over a Card

- **Difficulty:** Basic
- **Concepts:** `for...of` on an object, `Object.entries`
- **Problem description:** This function should return the labels of all the lines whose value is a number, in the card's order. But it stops with `TypeError: card is not iterable`. A plain object is not a list, so `for...of` cannot walk it directly. Fix the loop so that it walks the card's `[label, value]` pairs instead.
- **Input:** `card`, an object with values of any type (it may be empty).
- **Output:** an array of the labels whose values are numbers.
- **Constraints:** keep the check `typeof value === 'number'`. Do not change the first line of the function.
- **Example:**

  ```text
  Input:  numericLabels({ name: 'Maya', age: 30, height: 1.5 })
  Output: ['age', 'height']
  Input:  numericLabels({})
  Output: []
  ```

- **Explanation:** `age` and `height` hold numbers, while `name` holds a string. The labels come out in the order the lines were written. For an empty card the loop never runs and the empty array is returned.
- **Hints:**
  - **Hint 1:** Read the error: what exactly is not iterable?
  - **Hint 2:** Which helper turns an object into an array of `[label, value]` pairs?
  - **Hint 3:** Loop over `Object.entries(card)` instead of `card`; the part before `of` can stay.
- **Starter code:**

  ```js
  function numericLabels(card) {
    const labels = [];
    // TODO: the loop below throws "TypeError: card is not iterable"; fix it
    for (const [label, value] of card) {
      if (typeof value === 'number') {
        labels.push(label);
      }
    }
    return labels;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Count the Adults

- **Difficulty:** Basic
- **Concepts:** array of objects, condition on a property, counter
- **Problem description:** A club keeps its members as an array of cards, each with a `name` and an `age`. Fill in `countAdults` so that it returns how many members are **18 or older**. Looping over the array gives you one card at a time, and `person.age` is the line to test.
- **Input:** `people`, an array of objects with a numeric `age` (it may be empty).
- **Output:** the number of people whose age is at least 18.
- **Constraints:** 18 itself counts as an adult.
- **Example:**

  ```text
  Input:  countAdults([{ name: 'A', age: 17 }, { name: 'B', age: 18 }, { name: 'C', age: 40 }])
  Output: 2
  Input:  countAdults([])
  Output: 0
  ```

- **Explanation:** The 17-year-old is not counted. The 18-year-old is, because the test is "at least 18", and so is the 40-year-old. An empty list never enters the loop, so the count stays 0.
- **Hints:**
  - **Hint 1:** You need a counter that starts at 0.
  - **Hint 2:** For each card, decide with an `if` whether to add 1.
  - **Hint 3:** The test is `person.age >= 18`. Return the counter after the loop.
- **Starter code:**

  ```js
  function countAdults(people) {
    // TODO: return how many people have an age of 18 or more
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Find a Card by Id

- **Difficulty:** Basic
- **Concepts:** linear search over an array of objects, early `return`, identity
- **Problem description:** Items in a list each have a unique `id` line. Fill in `findById` so that it returns the card whose `id` equals the given id, or `null` when there is none. Return **the card itself**, not a copy: the caller may want to change it. Use a loop with an early `return`, and do not use `find`.
- **Input:** `items`, an array of objects that each have an `id`, and `id`, the id to look for.
- **Output:** the matching object (the very same object that is in the array), or `null`.
- **Constraints:** ids are unique, so the first match is the only match. The array may be empty.
- **Example:**

  ```text
  Input:  findById([{ id: 1, name: 'Pen' }, { id: 2, name: 'Ink' }], 2)
  Output: { id: 2, name: 'Ink' }
  Input:  findById([{ id: 1, name: 'Pen' }], 9)
  Output: null
  ```

- **Explanation:** The loop meets the `Pen` card (id 1, no match), then the `Ink` card, whose id matches, and returns it immediately. In the second call no card matches, so the loop ends and `null` is returned.
- **Hints:**
  - **Hint 1:** Check each card in turn, from the start.
  - **Hint 2:** As soon as one id matches, you know the answer and can stop.
  - **Hint 3:** In the loop, if this card's id equals the wanted id, return the card immediately. Return `null` only after the loop ends.
- **Starter code:**

  ```js
  function findById(items, id) {
    // TODO: return the card whose id equals id, or null when no card matches
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Build a Card from Two Lists

- **Difficulty:** Basic
- **Concepts:** bracket assignment, building an object in a loop
- **Problem description:** A spreadsheet row arrives as two parallel lists: the column names and the cell values. Fill in `cardFromLists` so that it builds **one card** where each label is paired with the value at the same position. You cannot write `card.label = value` here, because the label is held in a variable. Assign with brackets instead: `card[labelVariable] = value;` creates the line.
- **Input:** `labels`, an array of distinct strings, and `values`, an array of the same length.
- **Output:** a new object whose lines are `labels[i]: values[i]`.
- **Constraints:** `labels` and `values` have the same length (possibly 0), and the labels are distinct.
- **Example:**

  ```text
  Input:  cardFromLists(['name', 'age'], ['Maya', 30])
  Output: { name: 'Maya', age: 30 }
  Input:  cardFromLists([], [])
  Output: {}
  ```

- **Explanation:** Position 0 pairs `'name'` with `'Maya'`, and position 1 pairs `'age'` with `30`. Each pair becomes one line. With empty lists there are no lines, so the card stays empty.
- **Hints:**
  - **Hint 1:** Start with an empty card, `{}`, and add lines to it.
  - **Hint 2:** Loop over the positions `0` up to the length. The same index picks a label and its value.
  - **Hint 3:** Inside the loop, store `values[i]` under the label `labels[i]`, using brackets. Return the card after the loop.
- **Starter code:**

  ```js
  function cardFromLists(labels, values) {
    // TODO: build and return a card pairing each label with the value at the same position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Export a Contact as Text

- **Difficulty:** Intermediate
- **Concepts:** building a smaller card, `JSON.stringify`
- **Problem description:** A contact card holds private lines such as `phone` that must not be shared. Fill in `exportContact` so that it returns the JSON **text** of a card that has only the `name` and `email` lines, in that order. Build the small card first by reading the two lines, then turn it into text with `JSON.stringify`. JSON drops any line whose value is `undefined`, so a contact with no email exports only the name.
- **Input:** `contact`, an object with a `name` line, maybe an `email` line, and maybe others.
- **Output:** a string of JSON text.
- **Constraints:** the output uses `name` first, then `email`. Do not export any other line.
- **Example:**

  ```text
  Input:  exportContact({ name: 'Maya', email: 'maya@example.com', phone: '555-0101' })
  Output: '{"name":"Maya","email":"maya@example.com"}'
  Input:  exportContact({ name: 'Lena' })
  Output: '{"name":"Lena"}'
  ```

- **Explanation:** The small card for Maya has two lines, and `JSON.stringify` writes them with double quotes and no spaces. For Lena `contact.email` is `undefined`, so the small card has an `email` line holding `undefined`, and `JSON.stringify` leaves that line out.
- **Hints:**
  - **Hint 1:** Which lines should the text contain, and which must stay out?
  - **Hint 2:** Make a new card containing only those two lines, reading each from `contact`.
  - **Hint 3:** Pass that small card to `JSON.stringify` and return the string.
- **Starter code:**

  ```js
  function exportContact(contact) {
    // TODO: return JSON text of a card with only the name and email lines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Total from JSON Text

- **Difficulty:** Intermediate
- **Concepts:** `JSON.parse`, array of objects, accumulator
- **Problem description:** A web service sends its answer as **text**. This text is a JSON array of order cards. A string has no `.amount`, so you must first turn the text back into real data with `JSON.parse(text)`, then loop over the resulting array. Fill in `totalFromJson` so that it returns the sum of the `amount` lines of all the orders.
- **Input:** `text`, a string of valid JSON holding an array of objects that each have a numeric `amount`.
- **Output:** the sum of the amounts (0 for an empty array).
- **Constraints:** the text is always valid JSON. Amounts are whole numbers or halves.
- **Example:**

  ```text
  Input:  totalFromJson('[{"item":"pen","amount":3},{"item":"ink","amount":5}]')
  Output: 8
  Input:  totalFromJson('[]')
  Output: 0
  ```

- **Explanation:** Parsing the first text gives an array of two cards. The running total goes 0, 3, 8. Parsing `'[]'` gives an empty array, so the loop does not run and the answer is 0.
- **Hints:**
  - **Hint 1:** Try `text.length` and `text[0]`. The text is just characters, not an array of cards yet.
  - **Hint 2:** `JSON.parse(text)` builds the real array.
  - **Hint 3:** Parse once, keep the array in a variable, then add `order.amount` for every order in a loop.
- **Starter code:**

  ```js
  function totalFromJson(text) {
    // TODO: parse the JSON text and return the sum of every order's amount
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: What Survives JSON?

- **Difficulty:** Intermediate
- **Concepts:** what `JSON.stringify` drops, `Object.keys`
- **Problem description:** JSON can only hold strings, numbers, booleans, `null`, arrays and plain objects. When a card is written as JSON and read back, lines whose values are `undefined` or functions disappear. Fill in `survivingLabels` so that it writes the card to JSON text, reads it back with `JSON.parse`, and returns the labels of the card that came back, in order. **Predict the answer for the first example before running anything.**
- **Input:** `card`, an object whose values may be strings, numbers, booleans, `null`, `undefined`, arrays, nested objects or functions.
- **Output:** an array of the labels that survive the round trip.
- **Constraints:** any card of the kinds above is allowed. The result keeps the original order.
- **Example:**

  ```text
  Input:  survivingLabels({ a: 1, b: undefined, c: 'x', d() {} })
  Output: ['a', 'c']
  Input:  survivingLabels({})
  Output: []
  ```

- **Explanation:** The line `b` holds `undefined` and `d` is a function, and JSON has no way to write either, so both are dropped when the text is made. The text `{"a":1,"c":"x"}` then parses into a card with the labels `a` and `c`.
- **Hints:**
  - **Hint 1:** Do the round trip in two steps: object to text, then text to object.
  - **Hint 2:** `JSON.stringify` makes the text and `JSON.parse` reads it back into a brand-new object.
  - **Hint 3:** Call `Object.keys` on the object that `JSON.parse` returns.
- **Starter code:**

  ```js
  function survivingLabels(card) {
    // TODO: round-trip the card through JSON and return the labels of the result
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: A Counter with a Method

- **Difficulty:** Intermediate
- **Concepts:** methods, `this`, factory function
- **Problem description:** A card can carry **methods**, functions stored in its lines. Inside a method written as `name() { ... }`, the word `this` means "the card the method was called on" (the card to the left of the dot). Write `makeCounter(start)` so that it returns a card with these lines: `start` (the starting number), `value` (the current number, equal to `start` at first), a method `increment()` that adds 1 to `value`, and a method `reset()` that sets `value` back to `start`.
- **Input:** `start`, a number.
- **Output:** a counter object as described.
- **Constraints:** each call creates an independent counter. Write the methods in the short form (not as arrow functions), and use `this`.
- **Example:**

  ```text
  Input:  const c = makeCounter(5);  c.increment();  c.increment();  c.value
  Output: 7
  Input:  c.reset();  c.value
  Output: 5
  ```

- **Explanation:** `c.increment()` is called on `c`, so inside it `this` is `c`, and `this.value` is `c.value`. After two calls the value is 7. `reset` copies `this.start` (still 5) back into `value`.
- **Hints:**
  - **Hint 1:** The function returns a card, so you can put methods inside its braces.
  - **Hint 2:** In a method, read and write the card's own lines through `this`: `this.value`.
  - **Hint 3:** `increment` reads `this.value` and stores one more in `this.value`. `reset` copies `this.start` into `this.value`.
- **Starter code:**

  ```js
  function makeCounter(start) {
    // TODO: return a card with start, value, an increment() method and a reset() method
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: A Wallet That Refuses Overdrafts

- **Difficulty:** Intermediate
- **Concepts:** methods with rules, `this`, returning a boolean
- **Problem description:** Methods can protect the card's data by enforcing a rule. Write `makeWallet(startBalance)` so that it returns a card with a `balance` line and two methods. `deposit(amount)` adds the amount to the balance. `spend(amount)` subtracts the amount and returns `true` **only if the balance is big enough**. Otherwise it leaves the balance alone and returns `false`. Spending exactly the whole balance is allowed.
- **Input:** `startBalance`, a number of at least 0. The amounts passed to the methods are numbers of at least 0.
- **Output:** a wallet object as described.
- **Constraints:** `deposit` returns nothing. Use `this.balance` inside the methods.
- **Example:**

  ```text
  Input:  const w = makeWallet(50);  w.spend(20)
  Output: true   (w.balance is now 30)
  Input:  w.spend(100)
  Output: false  (w.balance is still 30)
  ```

- **Explanation:** 20 is not more than 50, so the spend succeeds and the balance drops to 30. Then 100 is more than 30, so the method returns `false` without changing anything. This is how a real account refuses an overdraft.
- **Hints:**
  - **Hint 1:** What must be checked before subtracting?
  - **Hint 2:** Compare the amount with `this.balance` first. Return early when it is too big.
  - **Hint 3:** In `spend`: if the amount is greater than the balance, return `false`; otherwise subtract it and return `true`.
- **Starter code:**

  ```js
  function makeWallet(startBalance) {
    // TODO: return a card with balance, deposit(amount) and spend(amount)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Fix the Arrow Method

- **Difficulty:** Intermediate
- **Concepts:** arrow function versus method, `this`
- **Problem description:** This visitor counter should add 1 to `visits` and remember the visitor's name each time `visit` is called, but `counter.visits` stays at 0. The method was written as an **arrow function**, and an arrow function does not get its own `this`: it uses the `this` from the place where it was written, which is not the counter card. (In a file that starts with `'use strict'` you would see a `TypeError` instead of a silent 0.) Fix the method so that `this` is the counter.
- **Input:** none for `makeVisitCounter`. The method `visit(name)` receives a string.
- **Output:** a card with `visits` (starts at 0), `lastVisitor` (starts as `null`) and a working `visit(name)` method.
- **Constraints:** keep the line labels. Change only how the method is written.
- **Example:**

  ```text
  Input:  const c = makeVisitCounter();  c.visit('Ana');  c.visit('Bo');  c.visits
  Output: 2
  Input:  c.lastVisitor
  Output: 'Bo'
  ```

- **Explanation:** `c.visit('Ana')` is called on `c`, so in a proper method `this` is `c`. The first call makes `visits` 1 and `lastVisitor` `'Ana'`; the second makes them 2 and `'Bo'`.
- **Hints:**
  - **Hint 1:** Compare how `visit` is written with how `deposit(amount) { ... }` was written in the earlier problems.
  - **Hint 2:** The arrow `=> {` form must become the short method form.
  - **Hint 3:** Replace `visit: (name) => { ... }` with `visit(name) { ... }`. The body stays the same.
- **Starter code:**

  ```js
  function makeVisitCounter() {
    // TODO: fix the bug: visit is an arrow function, so this is not the counter card
    return {
      visits: 0,
      lastVisitor: null,
      visit: (name) => {
        this.visits = this.visits + 1;
        this.lastVisitor = name;
      },
    };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Unpack with Destructuring

- **Difficulty:** Intermediate
- **Concepts:** object destructuring, defaults, renaming
- **Problem description:** Destructuring unpacks lines into variables in one statement: `const { theme } = options;`. You can give a variable a different name with `size: fontSize`, and a default with `= 14`, which is used only when the line is missing (or `undefined`). Write `readSettings` so that it unpacks `theme` (default `'light'`), `size` as the variable `fontSize` (default `14`) and `tips` as the variable `showTips` (default `true`), and returns a card with the three lines `theme`, `fontSize` and `showTips`.
- **Input:** `options`, an object that may have any of the lines `theme`, `size` and `tips`.
- **Output:** a new object `{ theme, fontSize, showTips }`.
- **Constraints:** a line that is present must be kept even if it is falsy: `tips: false` stays `false` and `size: 0` stays `0`.
- **Example:**

  ```text
  Input:  readSettings({})
  Output: { theme: 'light', fontSize: 14, showTips: true }
  Input:  readSettings({ theme: 'dark', size: 18, tips: false })
  Output: { theme: 'dark', fontSize: 18, showTips: false }
  ```

- **Explanation:** For `{}` every line is missing, so all three defaults apply. In the second call every line exists, so the defaults are ignored, including for `tips: false`, because a default only reacts to a missing or `undefined` value.
- **Hints:**
  - **Hint 1:** Destructuring has the shape `const { a, b } = source;`.
  - **Hint 2:** Rename with a colon (`size: fontSize`) and add a default with `=` after the variable name.
  - **Hint 3:** The pattern for `size` is `size: fontSize = 14`. After the destructuring line, return a card built with shorthand from the three variables.
- **Starter code:**

  ```js
  function readSettings(options) {
    // TODO: destructure theme, size (as fontSize) and tips (as showTips) with defaults, then return them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Destructure in a Loop

- **Difficulty:** Intermediate
- **Concepts:** destructuring in a `for...of` head, array of objects
- **Problem description:** When you loop over an array of cards, you can unpack the lines you need right in the loop head: `for (const { name, score } of players)` creates the variables `name` and `score` for each card. Write `listHighScorers` so that it returns an array with the **names** of the players whose score is at least `minScore`, in the original order. Use destructuring in the loop head.
- **Input:** `players`, an array of objects with a `name` string and a numeric `score` (it may be empty), and `minScore`, a number.
- **Output:** a new array of names.
- **Constraints:** a score equal to `minScore` qualifies.
- **Example:**

  ```text
  Input:  listHighScorers([{ name: 'Ana', score: 90 }, { name: 'Bo', score: 70 }, { name: 'Cy', score: 85 }], 80)
  Output: ['Ana', 'Cy']
  Input:  listHighScorers([], 10)
  Output: []
  ```

- **Explanation:** Ana (90) and Cy (85) are at least 80, and Bo (70) is not. The names come out in the order of the input. With no players the loop never runs and the empty array is returned.
- **Hints:**
  - **Hint 1:** You need an empty result array and a loop over `players`.
  - **Hint 2:** Instead of `const player`, write braces with the two line names inside.
  - **Hint 3:** `for (const { name, score } of players)`. If `score >= minScore`, push `name`.
- **Starter code:**

  ```js
  function listHighScorers(players, minScore) {
    // TODO: return the names of players whose score is at least minScore, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: The Shallow Copy Trap

- **Difficulty:** Intermediate
- **Concepts:** shallow copy, nested objects stay shared, copy the inner card too
- **Problem description:** This function should return a **new** user card with a different address city and leave the original untouched, but it also changes the original. `{ ...user }` is a **shallow** copy: the new card has its own top-level lines, yet its `address` line still points at the **same inner card**. Fix the function so that neither the user card nor its address card is changed.
- **Input:** `user`, an object with a `name` and an `address` object (which has `city` and other lines), and `city`, a string.
- **Output:** a new user object with the new city in a **new** address object. The original `user` and `user.address` are unchanged.
- **Constraints:** `address` always exists. The result must not share its address card with the input.
- **Example:**

  ```text
  Input:  const u = { name: 'Maya', address: { city: 'Lyon', zip: '69001' } };  const m = copyWithNewCity(u, 'Paris');  m.address.city
  Output: 'Paris'
  Input:  u.address.city
  Output: 'Lyon'
  ```

- **Explanation:** The spread copies the `address` arrow, not the card it points at. The inner card needs its own copy, with the city replaced.
- **Hints:**
  - **Hint 1:** Draw the two user cards. How many address cards does the buggy version create?
  - **Hint 2:** The inner card needs its own copy, written with the same spread syntax.
  - **Hint 3:** Build the result in one step: spread `user`, then give `address` a new value that spreads `user.address` and sets `city`.
- **Starter code:**

  ```js
  function copyWithNewCity(user, city) {
    // TODO: this version also changes the ORIGINAL address card; fix it
    const copy = { ...user };
    copy.address.city = city;
    return copy;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Merge Settings

- **Difficulty:** Intermediate
- **Concepts:** combining two objects, later lines win, not changing the inputs
- **Problem description:** An app has default settings, and a user may override some of them or add new ones. Write `mergeSettings` so that it returns a **new** card that has every line of `defaults`, with each line of `overrides` replacing the default of the same label (or being added if the label is new). Neither input may change. A good first approach is to copy `defaults`, then walk the entries of `overrides` and assign each one.
- **Input:** `defaults` and `overrides`, objects with string, number or boolean values.
- **Output:** a new merged object.
- **Constraints:** do not modify `defaults` or `overrides`. An override value of `false` or `0` still wins.
- **Example:**

  ```text
  Input:  mergeSettings({ theme: 'light', size: 14 }, { size: 18, tips: true })
  Output: { theme: 'light', size: 18, tips: true }
  Input:  mergeSettings({ a: 1 }, {})
  Output: { a: 1 }
  ```

- **Explanation:** `theme` is kept because the overrides do not mention it. `size` is replaced with 18. `tips` is new and is added. With no overrides the result is a copy of the defaults.
- **Hints:**
  - **Hint 1:** Start from a copy of `defaults` so the original stays safe.
  - **Hint 2:** Loop over `Object.entries(overrides)`. For each pair, assign with brackets.
  - **Hint 3:** Inside the loop, store each value under its label with brackets. Return `merged` afterwards.
- **Starter code:**

  ```js
  function mergeSettings(defaults, overrides) {
    // TODO: return a new card: all lines of defaults, with overrides replacing or adding lines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Leaderboard

- **Difficulty:** Medium
- **Concepts:** sorting an array of objects by a line, tie-breaking, not changing the input
- **Problem description:** A game stores its players as cards `{ name, score }`. Write `leaderboard` so that it returns the players' **names**, best score first, with equal scores ordered by name, A to Z. `sort` takes a **compare function** `(a, b) => ...` that returns a negative number when `a` must come first, a positive number when `b` must come first, and `0` for a tie (`b.score - a.score` puts higher scores first). `sort` changes the array it is called on, so sort a **copy** (`players.slice()`) and leave the caller's array as it was.
- **Input:** `players`, an array of objects with a unique `name` string and a numeric `score` (it may be empty).
- **Output:** a new array of names in rank order.
- **Constraints:** names are unique, so the order is always fully decided. Do not change `players`.
- **Example:**

  ```text
  Input:  leaderboard([{ name: 'Cy', score: 85 }, { name: 'Ana', score: 90 }, { name: 'Bo', score: 85 }])
  Output: ['Ana', 'Bo', 'Cy']
  Input:  leaderboard([])
  Output: []
  ```

- **Explanation:** Ana has the highest score, so she is first. Bo and Cy tie at 85, so the name decides: `'Bo'` comes before `'Cy'` alphabetically. An empty list gives an empty list.
- **Hints:**
  - **Hint 1:** Copy the array before sorting, or the caller's array will be reordered.
  - **Hint 2:** In the compare function, first deal with different scores, and only when the scores are equal compare the names.
  - **Hint 3:** If the scores differ, return `b.score - a.score`. Otherwise return -1 when `a.name < b.name`, 1 when it is greater, and 0 when equal. Finish with `.map` to take the names.
- **Starter code:**

  ```js
  function leaderboard(players) {
    // TODO: return the names ordered by score (highest first), ties by name A to Z; do not change players
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Pick Some Lines

- **Difficulty:** Medium
- **Concepts:** building a new object from chosen labels, `in`, bracket access and assignment
- **Problem description:** Programs often need a smaller version of a card, for example only the lines that are safe to show publicly. Write `pickLines` so that it returns a **new** card with only the lines of `card` whose labels are in the array `labels`. A label the card does not have is skipped (it is not added with the value `undefined`). A line holding a falsy value (`0`, `false`, `''`) is kept.
- **Input:** `card`, an object, and `labels`, an array of strings.
- **Output:** a new object with the chosen lines.
- **Constraints:** do not change `card`. Listing the same label twice is allowed and does not add a line twice.
- **Example:**

  ```text
  Input:  pickLines({ name: 'Maya', age: 30, phone: '555-0101' }, ['name', 'phone'])
  Output: { name: 'Maya', phone: '555-0101' }
  Input:  pickLines({ a: 1 }, ['b'])
  Output: {}
  ```

- **Explanation:** `name` and `phone` exist, so both are copied. In the second call `b` is not a line of the card, so nothing is copied and the result is empty. Reading `card['b']` would give `undefined`, so a test with `in` is needed to leave it out.
- **Hints:**
  - **Hint 1:** Start with an empty result card and loop over `labels`.
  - **Hint 2:** For each label, first ask whether the card has it.
  - **Hint 3:** For each label, if the card has it, copy that line into the result using brackets. Return the result at the end.
- **Starter code:**

  ```js
  function pickLines(card, labels) {
    // TODO: return a new card with only the lines of card whose labels are in labels
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Flatten One Level

- **Difficulty:** Medium
- **Concepts:** nested objects, `Object.entries` in two loops, building labels with a template
- **Problem description:** Data often arrives nested, like `{ id: 7, user: { name: 'Ana', age: 30 } }`, while spreadsheets want flat cards. Write `flattenOnce` so that every line whose value is an object is replaced by one line per inner line, labelled `outer.inner` (for example `'user.name'`). Other lines stay unchanged. Treat `null` as an ordinary value. Go only one level deep.
- **Input:** `nested`, an object whose values are numbers, strings, booleans, `null`, or plain objects (no arrays). The inner objects contain no further objects.
- **Output:** a new flat object.
- **Constraints:** keep the original order of lines. An inner object with no lines adds nothing.
- **Example:**

  ```text
  Input:  flattenOnce({ id: 7, user: { name: 'Ana', age: 30 } })
  Output: { id: 7, 'user.name': 'Ana', 'user.age': 30 }
  Input:  flattenOnce({ a: 1, b: null })
  Output: { a: 1, b: null }
  ```

- **Explanation:** `id` stays. The two lines of `user` are lifted out with `user.` in front of their labels. In the second call `typeof null` is `'object'` too, but `null` is kept as a plain value.
- **Hints:**
  - **Hint 1:** Loop over the entries of `nested`, and look at each value's type.
  - **Hint 2:** `typeof value === 'object'` is also true for `null`, so check for `null` as well.
  - **Hint 3:** For an object value, loop over its entries, build each new label with a template literal (outer label, a dot, inner label) and assign it with brackets. Otherwise assign `flat[label] = value`.
- **Starter code:**

  ```js
  function flattenOnce(nested) {
    // TODO: return a flat card where inner lines get labels like 'outer.inner'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: What Changed?

- **Difficulty:** Medium
- **Concepts:** comparing two objects line by line, `in`, `Object.keys`
- **Problem description:** Two versions of a record are saved: `before` and `after`. Write `changedLines` so that it returns the labels that are **different** between them, in this order: first the labels of `before` (in its order) that were removed or have a different value, then the labels that exist only in `after` (in its order). A label counts as removed when `after` does not have it, even if the old value was `undefined`.
- **Input:** `before` and `after`, objects whose values are strings, numbers, booleans, `null` or `undefined`.
- **Output:** an array of labels.
- **Constraints:** compare values with `===`. Do not change either card.
- **Example:**

  ```text
  Input:  changedLines({ name: 'Ana', age: 30, city: 'Lyon' }, { name: 'Ana', age: 31, email: 'a@x.com' })
  Output: ['age', 'city', 'email']
  Input:  changedLines({ a: 1 }, { a: 1 })
  Output: []
  ```

- **Explanation:** `name` is equal, so it is skipped. `age` changed from 30 to 31. `city` was removed. `email` is new, so it comes last. When nothing differs, the result is empty.
- **Hints:**
  - **Hint 1:** There are three kinds of difference: a changed value, a removed label, a new label.
  - **Hint 2:** Walk the labels of `before`, then walk the labels of `after`.
  - **Hint 3:** First loop: push the label if `!(label in after)` or the values differ. Second loop: push the label if `!(label in before)`.
- **Starter code:**

  ```js
  function changedLines(before, after) {
    // TODO: return the labels that were changed, removed or added, in the order described
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Follow the Path

- **Difficulty:** Medium
- **Concepts:** walking through nested objects and arrays, safe stepping, `undefined`
- **Problem description:** A path is a list of steps through nested data: `['users', 1, 'name']` means "the `users` line, then item 1 of it, then its `name`". Write `getAtPath` so that it follows the steps from `root` and returns where it ends up. If a step cannot be taken because the current value is `undefined` or `null`, return `undefined` instead of crashing. (Keeping a current position and moving it along is also how a linked chain is walked.)
- **Input:** `root`, any value, and `path`, an array of strings and numbers (it may be empty).
- **Output:** the value at the end of the path, or `undefined` when the path breaks. An empty path returns `root` itself.
- **Constraints:** the path can be any length, so you cannot write a fixed chain of dots.
- **Example:**

  ```text
  Input:  getAtPath({ users: [{ name: 'Ana' }, { name: 'Bo' }] }, ['users', 1, 'name'])
  Output: 'Bo'
  Input:  getAtPath({ a: { b: 1 } }, ['a', 'x', 'y'])
  Output: undefined
  ```

- **Explanation:** The first path goes `users`, item 1, `name` and ends at `'Bo'`. In the second, `a` leads to `{ b: 1 }`, then `x` is missing and gives `undefined`. The next step would read `y` from `undefined`, so the function stops and returns `undefined`.
- **Hints:**
  - **Hint 1:** Keep one variable that always holds "where I am now".
  - **Hint 2:** Before each step, check whether where you are is `undefined` or `null`.
  - **Hint 3:** Loop over the steps: if `current` is missing, return `undefined`. Otherwise set `current = current[step]`. Return `current` after the loop.
- **Starter code:**

  ```js
  function getAtPath(root, path) {
    // TODO: follow the path from root and return the value found, or undefined if the path breaks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Rename by Id Without Mutating

- **Difficulty:** Medium
- **Concepts:** immutable update of an array of objects, copy only what changes, identity
- **Problem description:** Some programs never change the data they are given and return a new version instead. Write `renameById` so that it returns a **new array** in which the card with the given `id` is replaced by a **renamed copy**. Every other card must be the **very same object** as in the input. The input array and its cards must not change.
- **Input:** `items`, an array of objects with `id` and `name` lines (and maybe more), `id`, a number, and `newName`, a string.
- **Output:** a new array of the same length.
- **Constraints:** ids are unique. If no card has that id, the result is still a new array holding the same cards.
- **Example:**

  ```text
  Input:  renameById([{ id: 1, name: 'Pen' }, { id: 2, name: 'Ink' }], 2, 'Gel')
  Output: [{ id: 1, name: 'Pen' }, { id: 2, name: 'Gel' }]
  Input:  renameById([{ id: 1, name: 'Pen' }], 9, 'Gel')
  Output: [{ id: 1, name: 'Pen' }]
  ```

- **Explanation:** In the first call the second card is replaced by `{ id: 2, name: 'Gel' }`, a new card, while the first card is the same object as before. In the second call nothing matches, so every card is kept as it was.
- **Hints:**
  - **Hint 1:** `map` builds a new array from an old one, one item at a time.
  - **Hint 2:** In the callback, return a changed copy for the matching card and the card itself for every other card.
  - **Hint 3:** Inside the callback: if this card's id matches, return a copy with the new name (spread, then the changed line); otherwise return the card itself.
- **Starter code:**

  ```js
  function renameById(items, id, newName) {
    // TODO: return a new array; the card with this id is replaced by a renamed copy, the others are reused
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Gradebook Summary

- **Difficulty:** Medium
- **Concepts:** one pass computing several results, best-so-far with objects, arrays of objects
- **Problem description:** A teacher keeps students as cards `{ name, grade }`. Write `summarizeGrades` so that it returns one summary card with four lines: `count` (how many students), `average` (the mean grade), `best` (the name of the student with the highest grade, the first one if two tie) and `passing` (an array of the names of students with a grade of at least 60, in order). Compute everything in **one loop** instead of four. For an empty list return `{ count: 0, average: 0, best: null, passing: [] }`.
- **Input:** `students`, an array of objects with a `name` string and a numeric `grade` from 0 to 100.
- **Output:** a summary object as described.
- **Constraints:** no rounding: the average is the sum divided by the count.
- **Example:**

  ```text
  Input:  summarizeGrades([{ name: 'Ana', grade: 90 }, { name: 'Bo', grade: 50 }, { name: 'Cy', grade: 70 }])
  Output: { count: 3, average: 70, best: 'Ana', passing: ['Ana', 'Cy'] }
  Input:  summarizeGrades([])
  Output: { count: 0, average: 0, best: null, passing: [] }
  ```

- **Explanation:** The grades add up to 210, and 210 divided by 3 is 70. Ana has the highest grade. Bo's 50 is below 60, so only Ana and Cy are passing. An empty list is handled first, which also avoids dividing by zero.
- **Hints:**
  - **Hint 1:** Handle the empty list before the loop.
  - **Hint 2:** Keep a running sum, a variable for the best student so far (a card), and a `passing` array. Update all three in the same loop.
  - **Hint 3:** Start `bestStudent` as `students[0]`. Replace it only when a grade is **strictly greater**, so that ties keep the first. Divide the sum by the length after the loop.
- **Starter code:**

  ```js
  function summarizeGrades(students) {
    // TODO: return { count, average, best, passing } computed in one pass
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Walk a Chain of Cards

- **Difficulty:** Medium
- **Concepts:** objects that point at objects, `null` as the end, `while` loop over references
- **Problem description:** In a treasure hunt every clue holds a prize and tells you where the **next** clue is. As data, each clue is a card `{ value, next }`, where `next` is either another such card or `null` for the last clue. Only the first card (the **head**) is handed to you. Write `chainToArray` so that it walks from the head, following `next` each time, and returns an array of all the values in order. An empty chain is `null` and gives `[]`. (Linked lists, later in the course, are built the same way.)
- **Input:** `head`, a chain card or `null`.
- **Output:** a new array holding every `value` in order.
- **Constraints:** the chain is finite and ends with `next: null`. It never points back to an earlier card.
- **Example:**

  ```text
  Input:  chainToArray({ value: 1, next: { value: 2, next: { value: 3, next: null } } })
  Output: [1, 2, 3]
  Input:  chainToArray(null)
  Output: []
  ```

- **Explanation:** Start at the card holding 1, record it, then follow `next` to the card holding 2, record it, follow `next` again to 3, record it, and then `next` is `null`, so the walk stops. For `null` the loop never starts.
- **Hints:**
  - **Hint 1:** Keep a variable for "the card I am looking at now".
  - **Hint 2:** Repeat while that variable is not `null`.
  - **Hint 3:** Inside the loop push `current.value`, then move with `current = current.next`.
- **Starter code:**

  ```js
  function chainToArray(head) {
    // TODO: walk the chain from head and return the values in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: A Shopping Cart Object

- **Difficulty:** Medium
- **Concepts:** state inside an object, methods that call other methods, array of objects, `this`
- **Problem description:** Write `makeCart()` so that it returns a cart card with an `items` line (an empty array at first) and four methods. `add(name, price, quantity)` pushes a new item card `{ name, price, quantity }` onto `items`. `itemCount()` returns the total of all quantities. `total()` returns the sum of `price * quantity` over all items. `summary()` returns the text `'<count> items, total <total>'` and must get both numbers by calling the other two methods through `this`.
- **Input:** none for `makeCart`. The methods take the arguments shown.
- **Output:** a cart object as described.
- **Constraints:** each call of `makeCart` creates its own `items` array. Prices are whole numbers or halves. The summary always uses the word `items`.
- **Example:**

  ```text
  Input:  const cart = makeCart();  cart.add('Pen', 2, 3);  cart.add('Ink', 5, 1);  cart.summary()
  Output: '4 items, total 11'
  Input:  makeCart().summary()
  Output: '0 items, total 0'
  ```

- **Explanation:** Three pens at 2 cost 6 and one ink at 5 costs 5, so the total is 11, and the quantities add up to 4. In `summary`, `this.itemCount()` and `this.total()` are calls on the same cart. An empty cart has count and total 0.
- **Hints:**
  - **Hint 1:** The cart's data is the `items` array. Every method works on `this.items`.
  - **Hint 2:** `itemCount` and `total` are two loops over `this.items`, each with its own running sum.
  - **Hint 3:** `summary` needs no loop. Build the text from `this.itemCount()` and `this.total()` with a template literal.
- **Starter code:**

  ```js
  function makeCart() {
    // TODO: return a card with items, add, itemCount, total and summary
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: The Library Desk

- **Difficulty:** Medium
- **Concepts:** rules checked in order, finding a card, updating nested state, return codes
- **Problem description:** A library keeps `{ books: [...] }`, where each book card is `{ title, borrowedBy }`: `borrowedBy` is `null` while the book is on the shelf, or else the borrower's name. Write `borrowBook(library, title, member)` to check these rules **in order**. No book has that title: return `'no such book'`. The book is already borrowed: return `'already borrowed'`. The member already holds 2 books: return `'limit reached'`. Otherwise set the book's `borrowedBy` to `member` and return `'ok'`. Only the last case changes anything. Use **one loop** over the books.
- **Input:** `library`, an object with a `books` array, `title`, a string, and `member`, a string.
- **Output:** one of the four strings above. The library is changed in place only when the result is `'ok'`.
- **Constraints:** titles are unique. Member names are non-empty strings.
- **Example:**

  ```text
  Input:  const lib = { books: [{ title: 'Dune', borrowedBy: null }, { title: 'Emma', borrowedBy: 'Ana' }] };  borrowBook(lib, 'Dune', 'Bo')
  Output: 'ok'   (and lib.books[0].borrowedBy is now 'Bo')
  Input:  borrowBook(lib, 'Emma', 'Bo')
  Output: 'already borrowed'
  Input:  borrowBook(lib, 'Zed', 'Bo')
  Output: 'no such book'
  ```

- **Explanation:** Dune is on the shelf, so the first call succeeds and Dune now belongs to Bo. Emma is held by Ana, so the second call is refused. No book is titled Zed, so the third is refused. The order of the checks matters: a member at the limit who asks for a borrowed book hears `'already borrowed'`.
- **Hints:**
  - **Hint 1:** In one pass you can remember the matching book and also count how many books the member holds.
  - **Hint 2:** Start `book` as `null` and `held` as 0, then update both inside the loop.
  - **Hint 3:** After the loop, test the three refusals in the order given, each with an early `return`. Only then change `book.borrowedBy`.
- **Starter code:**

  ```js
  function borrowBook(library, title, member) {
    // TODO: apply the rules in order and return 'no such book', 'already borrowed', 'limit reached' or 'ok'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write an object literal and read it with a dot and with brackets.
- [ ] I can change, add and delete properties, and say why `const` allows it.
- [ ] I can say what a missing property gives and test for it with `in` and `??`.
- [ ] I can read and change values in nested objects and arrays of objects, guarding with `?.`.
- [ ] I can loop over an object with `Object.keys`, `Object.values`, `Object.entries` and `for...in`.
- [ ] I can fix the `for...of` on a plain object error.
- [ ] I can explain two names for one object, and tell `===` identity from equal contents.
- [ ] I can make a shallow copy with spread and say what it leaves shared.
- [ ] I can write a method with `this` and explain why an arrow function fails there.
- [ ] I can use shorthand properties and destructuring with a default.
- [ ] I can turn a card into JSON and back, and say what JSON drops.

## Solutions and Explanations

### Solution 01: Build a Contact Card

```js
const assert = require('node:assert/strict');

function makeContactCard() {
  return { name: 'Maya Lopez', age: 30, phone: '555-0101' };
}

assert.deepEqual(makeContactCard(), { name: 'Maya Lopez', age: 30, phone: '555-0101' });
assert.equal(makeContactCard().age + 1, 31); // additional test: the age is a number
assert.equal(makeContactCard() === makeContactCard(), false); // edge case: every call builds a new card
console.log('Solution 01: all tests passed');
```

**Approach:** The braces create the card and each `label: value` pair is one line. Strings go inside quotes and the number does not, so `age` stays a number you can calculate with. `return` hands back the finished card.

**Dry run:**

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call `makeContactCard()` starts. | |
| 2 | The literal builds a new card in memory with three lines. | |
| 3 | `return` hands back an arrow to that card and the function ends. | the card |
| 4 | The test reads `.age` from the card and adds 1: `30 + 1`. | 31 |

**Time complexity:** O(1). The card always has three lines, so the work does not depend on any input.

**Space complexity:** O(1) auxiliary. One new card of fixed size is created and returned.

**Edge cases:** There is no input to vary. Calling the function twice creates two separate cards, so `===` between the results is `false`. That is why the tests compare contents with `assert.deepEqual`.

**Additional test:** `makeContactCard().age + 1` returns `31` (also asserted in the code above).

### Solution 02: Read One Line

```js
const assert = require('node:assert/strict');

function getCity(person) {
  return person.city;
}

assert.equal(getCity({ name: 'Maya', city: 'Lyon' }), 'Lyon');
assert.equal(getCity({ city: '' }), ''); // edge case: an empty string is a real value
assert.equal(getCity({ city: 'Cairo', zip: '11511', age: 40 }), 'Cairo'); // additional test: other lines are ignored
console.log('Solution 02: all tests passed');
```

**Approach:** `person` points at a card. `person.city` follows the arrow and reads the line labelled `city`. The other lines are never touched, so the answer does not depend on them.

**Dry run:**

| Step | What happens | `person` | Handed back |
|---|---|---|---|
| 1 | The call starts and `person` points at the caller's card. | `{ name: 'Maya', city: 'Lyon' }` | |
| 2 | `person.city` follows the arrow and reads the `city` line. | same card | |
| 3 | `return` hands back `'Lyon'`. | same card | `'Lyon'` |

**Time complexity:** O(1). Reading one line is a single step (engines look a label up directly, though real timing can vary).

**Space complexity:** O(1) auxiliary. No new box or card is created.

**Edge cases:** An empty string city is returned as `''`, not turned into `undefined`. Extra lines on the card do not matter.

**Additional test:** `getCity({ city: 'Cairo', zip: '11511', age: 40 })` returns `'Cairo'` (also asserted in the code above).

### Solution 03: Fill the Card from Inputs

```js
const assert = require('node:assert/strict');

function makePerson(name, age) {
  return { name: name, age: age };
}

assert.deepEqual(makePerson('Maya', 30), { name: 'Maya', age: 30 });
assert.deepEqual(makePerson('', 0), { name: '', age: 0 }); // edge case: empty string and zero are kept
const first = makePerson('Omar', 41); // additional test: each call makes its own card
const second = makePerson('Omar', 41);
assert.equal(first === second, false);
assert.deepEqual(first, second);
console.log('Solution 03: all tests passed');
```

**Approach:** In `{ name: name, age: age }` the first word of each pair is the **label** (written text) and the second is an **expression** (the parameter's value is read when the line runs). The result is a new card every time the function is called.

**Dry run (the call with 'Maya' and 30):**

| Step | Piece | Value |
|---|---|---|
| 1 | parameter `name` | `'Maya'` |
| 2 | parameter `age` | `30` |
| 3 | line `name: name` | label `name` holds `'Maya'` |
| 4 | line `age: age` | label `age` holds `30` |
| 5 | `return` | the new card `{ name: 'Maya', age: 30 }` |

**Time complexity:** O(1). Two lines are written whatever the values are.

**Space complexity:** O(1) auxiliary. One new card with two lines is returned.

**Edge cases:** An empty string and `0` are kept, because the function copies whatever it is given. Two calls with the same inputs give equal but separate cards (the last two assertions show both facts).

**Additional test:** two calls `makePerson('Omar', 41)` give cards that are `deepEqual` but not `===` (asserted above).

### Solution 04: Read with Brackets

```js
const assert = require('node:assert/strict');

function readLine(card, label) {
  return card[label];
}

assert.equal(readLine({ colour: 'red', size: 9 }, 'size'), 9);
assert.equal(readLine({ colour: 'red' }, 'weight'), undefined); // edge case: a missing line is undefined
assert.equal(readLine({ 'home phone': '555-0101' }, 'home phone'), '555-0101'); // additional test: a label with a space
console.log('Solution 04: all tests passed');
```

**Approach:** Brackets contain an **expression**, so `card[label]` first replaces `label` with its text (for example `'size'`) and then reads that line. A dot cannot do this, because `card.label` always means the line literally named `label`. The bonus is that brackets also read labels that a dot cannot spell, such as `'home phone'`.

**Dry run (asking for the label 'size'):**

| Step | Piece | Value |
|---|---|---|
| 1 | `label` | `'size'` |
| 2 | `card[label]` becomes `card['size']` | |
| 3 | follow the arrow and read the `size` line | 9 |
| 4 | `return` | 9 |

**Time complexity:** O(1). One lookup.

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** A label the card does not have gives `undefined` instead of an error. A label with a space works because the brackets take a string.

**Additional test:** `readLine({ 'home phone': '555-0101' }, 'home phone')` returns `'555-0101'` (also asserted above).

### Solution 05: Change a Line

```js
const assert = require('node:assert/strict');

function haveBirthday(person) {
  person.age = person.age + 1;
}

const maya = { name: 'Maya', age: 30 };
haveBirthday(maya);
assert.equal(maya.age, 31);
assert.equal(maya.name, 'Maya'); // the other lines are untouched

const baby = { name: 'Omar', age: 0 }; // edge case: age 0
haveBirthday(baby);
assert.deepEqual(baby, { name: 'Omar', age: 1 });

const alias = maya; // additional test: two names, one card
haveBirthday(alias);
assert.equal(maya.age, 32);
console.log('Solution 05: all tests passed');
```

**Approach:** The parameter `person` is a second name for the caller's card, not a copy. Assigning to `person.age` therefore edits the shared card. On the right of `=` the old age is read, and 1 is added, and only then is the result stored back under `age`.

**Dry run (the call on the card maya):**

| Step | Line | `person.age` | `maya.age` (caller) |
|---|---|---|---|
| 1 | the call: `person` and `maya` point at one card | 30 | 30 |
| 2 | work out the right side: `person.age + 1` | 30 | 30 |
| 3 | store the answer: `person.age = 31` | 31 | 31 |
| 4 | the function ends (nothing returned) | 31 | 31 |

**Time complexity:** O(1). One read and one write.

**Space complexity:** O(1) auxiliary. The card is edited in place, so nothing new is made.

**Edge cases:** Age 0 becomes 1. Other lines such as `name` are not touched. Because the card is shared, calling through an alias has the same effect, so the age rises on every call.

**Additional test:** after `haveBirthday(alias)` where `alias` is `maya`, `maya.age` is `32` (also asserted above).

### Solution 06: Add a New Line

```js
const assert = require('node:assert/strict');

function addEmail(contact, email) {
  contact.email = email;
}

const maya = { name: 'Maya' };
addEmail(maya, 'maya@example.com');
assert.deepEqual(maya, { name: 'Maya', email: 'maya@example.com' });

const omar = { name: 'Omar', email: 'old@example.com' }; // edge case: the line already exists
addEmail(omar, 'new@example.com');
assert.equal(omar.email, 'new@example.com');

const empty = {}; // additional test: an empty card
addEmail(empty, 'a@b.c');
assert.deepEqual(empty, { email: 'a@b.c' });
console.log('Solution 06: all tests passed');
```

**Approach:** Assignment with a dot works the same for an existing label and a new one. If the card has no `email` line, JavaScript creates it. If it has one, the value is replaced. The caller's card and `contact` are one card, so the new line is visible outside the function.

**Dry run (the call on a card with only a name):**

| Step | Line | `contact` after the line |
|---|---|---|
| 1 | the call, `email` is `'maya@example.com'` | `{ name: 'Maya' }` |
| 2 | `contact.email = email;` has no `email` label, so a line is added | `{ name: 'Maya', email: 'maya@example.com' }` |
| 3 | the function ends | same card |

**Time complexity:** O(1). One assignment.

**Space complexity:** O(1) auxiliary. The card grows by one line, and the function creates nothing else.

**Edge cases:** A card that already has `email` gets the value replaced, and an empty card gets its first line. A typo such as `contact.emial = email` would add a wrong line and leave `email` unset, which is why tests should check the card.

**Additional test:** `addEmail({}, 'a@b.c')` leaves `{ email: 'a@b.c' }` (also asserted above).

### Solution 07: Remove a Line

```js
const assert = require('node:assert/strict');

function forgetPhone(contact) {
  delete contact.phone;
}

const maya = { name: 'Maya', phone: '555-0101' };
forgetPhone(maya);
assert.deepEqual(maya, { name: 'Maya' });

const omar = { name: 'Omar' }; // edge case: there is no phone line to remove
forgetPhone(omar);
assert.deepEqual(omar, { name: 'Omar' });

const sam = { phone: '555-0199', age: 20 }; // additional test: the label is gone, not just emptied
forgetPhone(sam);
assert.equal('phone' in sam, false);
assert.deepEqual(Object.keys(sam), ['age']);
console.log('Solution 07: all tests passed');
```

**Approach:** `delete contact.phone;` removes the label together with its value. That is different from `contact.phone = undefined;`, which would keep a `phone` label holding `undefined`, and `'phone' in contact` would still be `true`. Deleting a label that is not there does nothing and raises no error.

**Dry run (the call on a card with a phone):**

| Step | Line | `contact` after the line |
|---|---|---|
| 1 | the call | `{ name: 'Maya', phone: '555-0101' }` |
| 2 | `delete contact.phone;` | `{ name: 'Maya' }` |
| 3 | the function ends | same card |

**Time complexity:** O(1). One removal.

**Space complexity:** O(1) auxiliary. The card shrinks; nothing new is created.

**Edge cases:** A card without a phone is unchanged. After the call, `'phone' in contact` is `false`, and `Object.keys` no longer lists `phone`.

**Additional test:** after `forgetPhone(sam)`, `Object.keys(sam)` is `['age']` (also asserted above).

### Solution 08: Missing Means Undefined

```js
const assert = require('node:assert/strict');

function getNickname(person) {
  if (person.nickname === undefined) {
    return 'no nickname';
  }
  return person.nickname;
}

assert.equal(getNickname({ name: 'Maya', nickname: 'May' }), 'May');
assert.equal(getNickname({ name: 'Omar' }), 'no nickname');
assert.equal(getNickname({}), 'no nickname'); // edge case: an empty card
assert.equal(getNickname({ nickname: 'Lu', age: 9 }), 'Lu'); // additional test: other lines are ignored
console.log('Solution 08: all tests passed');
```

**Approach:** Reading a label that is not on the card gives `undefined`, so the function reads `person.nickname` and compares it with `undefined`. If it is `undefined`, return the fallback text. Otherwise return the nickname. (A one-line version is `return person.nickname ?? 'no nickname';`, where `??` means "use the right side when the left side is `undefined` or `null`".)

**Dry run (the call on a card without a nickname):**

| Step | Line | `person.nickname` | Result |
|---|---|---|---|
| 1 | the call with `{ name: 'Omar' }` | `undefined` | |
| 2 | `if (person.nickname === undefined)` is true | `undefined` | enter the block |
| 3 | `return 'no nickname';` | `undefined` | `'no nickname'` |

**Time complexity:** O(1). One read and one comparison.

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** An empty card has no nickname, so it gets the fallback. The constraints promise that a real nickname is never `undefined` or `null`, so the test is safe.

**Additional test:** `getNickname({ nickname: 'Lu', age: 9 })` returns `'Lu'` (also asserted above).

### Solution 09: Does the Card Have This Line?

```js
const assert = require('node:assert/strict');

function hasLine(card, label) {
  return label in card;
}

assert.equal(hasLine({ a: 1 }, 'a'), true);
assert.equal(hasLine({ a: 1 }, 'b'), false);
assert.equal(hasLine({ note: undefined }, 'note'), true); // edge case: the line exists and holds undefined
assert.equal(hasLine({ count: 0, flag: false, text: '' }, 'flag'), true); // additional test: falsy values still count
assert.equal(({ note: undefined }).note !== undefined, false); // reading cannot tell the cases apart
console.log('Solution 09: all tests passed');
```

**Approach:** `label in card` asks the card whether it has that label, and the answer is already `true` or `false`, so it can be returned directly. Comparing `card[label] !== undefined` would be wrong for a line that exists but holds `undefined`: the read looks the same as for a missing line.

**Dry run (asking for the label 'note'):**

| Step | Piece | Value |
|---|---|---|
| 1 | `card` | `{ note: undefined }` |
| 2 | `label` | `'note'` |
| 3 | `'note' in card`: is there a `note` line? | `true` |
| 4 | for comparison, `card.note` reads | `undefined` |

**Time complexity:** O(1). One check.

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** Lines holding `0`, `false`, `''` or `undefined` still count as present. Names such as `'toString'` are excluded by the constraints, because `in` also looks at built-in names that every object shares.

**Additional test:** `hasLine({ count: 0, flag: false, text: '' }, 'flag')` returns `true` (also asserted above).

### Solution 10: Reach Inside a Nested Card

```js
const assert = require('node:assert/strict');

function getStreet(user) {
  return user.address.street;
}

assert.equal(getStreet({ name: 'Maya', address: { street: '12 Rose Lane', city: 'Lyon' } }), '12 Rose Lane');
assert.equal(getStreet({ address: { street: '5 Nile Road' } }), '5 Nile Road'); // edge case: only one line inside
assert.equal(getStreet({ street: 'wrong one', address: { street: 'right one' } }), 'right one'); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** Each dot follows one arrow. `user.address` follows the `address` arrow to the inner card, and `.street` reads a line from that inner card. Writing it as one expression, `user.address.street`, is the same as two steps with a variable in between.

**Dry run (the call with the Rose Lane card):**

| Step | Expression | Evaluates to |
|---|---|---|
| 1 | `user` | the outer card |
| 2 | `user.address` | the inner card `{ street: '12 Rose Lane', city: 'Lyon' }` |
| 3 | `user.address.street` | `'12 Rose Lane'` |

**Time complexity:** O(1). Two reads.

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** A `street` line on the outer card is ignored, because we read it from the inner card. If `address` were missing, `user.address` would be `undefined` and the second dot would throw a `TypeError`. The constraints promise it exists, and Problem 22 shows how to guard it.

**Additional test:** the card with two different `street` lines returns the inner one, `'right one'` (also asserted above).

### Solution 11: Shorthand Property Names

```js
const assert = require('node:assert/strict');

function makePoint(x, y) {
  return { x, y };
}

assert.deepEqual(makePoint(3, 4), { x: 3, y: 4 });
assert.deepEqual(makePoint(0, -2), { x: 0, y: -2 }); // edge case: zero and a negative number
assert.deepEqual(makePoint(1.5, 2), { x: 1.5, y: 2 }); // additional test: a decimal
assert.deepEqual(makePoint(1, 2), { x: 1, y: 2 });
console.log('Solution 11: all tests passed');
```

**Approach:** `{ x, y }` is the shorthand for `{ x: x, y: y }`. For every name in the braces, the label is the name and the value is whatever the variable of that name holds. It only works when the label and the variable have the same name, which is why the parameters are called `x` and `y`.

**Dry run (the call with 3 and 4):**

| Step | Piece | Meaning |
|---|---|---|
| 1 | parameters | `x` holds 3 and `y` holds 4 |
| 2 | `x` inside the braces | the line `x: 3` |
| 3 | `y` inside the braces | the line `y: 4` |
| 4 | `return` | the new card `{ x: 3, y: 4 }` |

**Time complexity:** O(1). Two lines are written.

**Space complexity:** O(1) auxiliary. One new card of two lines.

**Edge cases:** Zero and negative numbers are ordinary values. If a parameter were named differently, such as `px`, the shorthand would create a line labelled `px` instead.

**Additional test:** `makePoint(1.5, 2)` returns `{ x: 1.5, y: 2 }` (also asserted above).

### Solution 12: Count the Lines

```js
const assert = require('node:assert/strict');

function countLines(card) {
  return Object.keys(card).length;
}

assert.equal(countLines({ a: 1, b: 2, c: 3 }), 3);
assert.equal(countLines({}), 0); // edge case: an empty card
assert.equal(countLines({ list: [1, 2, 3, 4] }), 1); // additional test: an inner array is one line
assert.equal(countLines({ note: undefined }), 1); // a line holding undefined still counts
console.log('Solution 12: all tests passed');
```

**Approach:** A plain object has no `.length`, so we first turn its labels into an array with `Object.keys(card)`, then measure the array. Every line has exactly one label, so the number of labels is the number of lines. A line whose value is another object or array still counts as one.

**Dry run (counting the card with labels a, b and c):**

| Step | Piece | Value |
|---|---|---|
| 1 | `card` | `{ a: 1, b: 2, c: 3 }` |
| 2 | `Object.keys(card)` | `['a', 'b', 'c']` |
| 3 | `.length` of that array | 3 |
| 4 | `return` | 3 |

**Time complexity:** O(n), where n is the number of lines on the card, because the array of labels has n items.

**Space complexity:** O(n) auxiliary for the temporary array of labels (engines may optimise this away).

**Edge cases:** An empty card gives 0. A line holding `undefined` is still a line. Inner arrays and objects count as one line each.

**Additional test:** `countLines({ list: [1, 2, 3, 4] })` returns `1` (also asserted above).

### Solution 13: List the Values

```js
const assert = require('node:assert/strict');

function listValues(card) {
  return Object.values(card);
}

assert.deepEqual(listValues({ name: 'Maya', age: 30 }), ['Maya', 30]);
assert.deepEqual(listValues({}), []); // edge case: an empty card
assert.deepEqual(listValues({ a: 1, b: 1 }), [1, 1]); // additional test: repeated values are all kept
const card = { x: 1 };
listValues(card).push(99); // the result is a new array, so the card is unaffected
assert.deepEqual(card, { x: 1 });
console.log('Solution 13: all tests passed');
```

**Approach:** `Object.values` does exactly the job: it walks the card's lines in order and collects each value into a new array. The labels are dropped. Because the array is new, changing it never changes the card.

**Dry run (the call with name and age):**

| Step | Piece | Value |
|---|---|---|
| 1 | `card` | `{ name: 'Maya', age: 30 }` |
| 2 | first line's value | `'Maya'` |
| 3 | second line's value | `30` |
| 4 | `return` the collected array | `['Maya', 30]` |

**Time complexity:** O(n), where n is the number of lines, since every value is collected once.

**Space complexity:** O(n) for the returned array. Auxiliary space is O(1) beyond that array.

**Edge cases:** An empty card gives an empty array. Equal values are kept as separate items. The result is independent of the card.

**Additional test:** `listValues({ a: 1, b: 1 })` returns `[1, 1]` (also asserted above).

### Solution 14: Label and Value Lines

```js
const assert = require('node:assert/strict');

function describeCard(card) {
  const lines = [];
  for (const [label, value] of Object.entries(card)) {
    lines.push(`${label}: ${value}`);
  }
  return lines;
}

assert.deepEqual(describeCard({ name: 'Maya', age: 30 }), ['name: Maya', 'age: 30']);
assert.deepEqual(describeCard({}), []); // edge case: an empty card
assert.deepEqual(describeCard({ ok: false, note: '' }), ['ok: false', 'note: ']); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** `Object.entries(card)` gives a list of `[label, value]` pairs, which an ordinary `for...of` can walk. The brackets in `const [label, value]` unpack each pair into two variables. The template literal builds one string per pair, and `push` adds it to the result in the card's order.

**Dry run (the call with name and age):**

| Step | `label` | `value` | string pushed | `lines` after |
|---|---|---|---|---|
| setup | (none) | (none) | | `[]` |
| 1 | `'name'` | `'Maya'` | `'name: Maya'` | `['name: Maya']` |
| 2 | `'age'` | `30` | `'age: 30'` | `['name: Maya', 'age: 30']` |

There are no more pairs, so the loop ends and `lines` is returned.

**Time complexity:** O(n), where n is the number of lines. Each line is handled once (counting each short text as constant work).

**Space complexity:** O(n) for the returned array of strings, and O(n) for the temporary array of entries.

**Edge cases:** An empty card gives `[]`. A value of `false` or `''` is still written (`'ok: false'`, `'note: '`), because the template turns any value into text.

**Additional test:** `describeCard({ ok: false, note: '' })` returns `['ok: false', 'note: ']` (also asserted above).

### Solution 15: Add Up a Record

```js
const assert = require('node:assert/strict');

function sumMarks(marks) {
  let total = 0;
  for (const subject in marks) {
    total += marks[subject];
  }
  return total;
}

assert.equal(sumMarks({ math: 90, art: 72, music: 85 }), 247);
assert.equal(sumMarks({}), 0); // edge case: no subjects at all
assert.equal(sumMarks({ only: -5 }), -5); // additional test: one negative value
assert.equal(sumMarks({ a: 0.5, b: 0.25 }), 0.75);
console.log('Solution 15: all tests passed');
```

**Approach:** `let total = 0;` is the running total. `for (const subject in marks)` hands us each **label**, and the brackets in `marks[subject]` read the value, because the label is held in a variable (a dot would look for a line literally named `subject`). With no lines the loop never runs and the starting total 0 is correct.

**Dry run (the call with three subjects):**

| Step | `subject` | `marks[subject]` | `total` after the line |
|---|---|---|---|
| setup | (none) | | 0 |
| 1 | `'math'` | 90 | 90 |
| 2 | `'art'` | 72 | 162 |
| 3 | `'music'` | 85 | 247 |

**Time complexity:** O(n), where n is the number of subjects. One addition per line.

**Space complexity:** O(1) auxiliary. Only `total` and the loop variable are used.

**Edge cases:** An empty record gives 0. Negative and decimal marks work like any numbers (halves and quarters are exact).

**Additional test:** `sumMarks({ only: -5 })` returns `-5` (also asserted above).

### Solution 16: Change a Nested Line

```js
const assert = require('node:assert/strict');

function moveToCity(user, city) {
  user.address.city = city;
}

const maya = { name: 'Maya', address: { city: 'Lyon', zip: '69001' } };
moveToCity(maya, 'Paris');
assert.deepEqual(maya, { name: 'Maya', address: { city: 'Paris', zip: '69001' } });

const omar = { address: { city: 'Cairo' } };
moveToCity(omar, 'Giza');
assert.equal(omar.address.city, 'Giza');

const sam = { name: 'Sam', address: { city: 'Rome' } }; // edge case: moving to the same city
moveToCity(sam, 'Rome');
assert.deepEqual(sam, { name: 'Sam', address: { city: 'Rome' } });
console.log('Solution 16: all tests passed');
```

**Approach:** On the left of `=` the dots are read from left to right. `user.address` leads to the inner card, and `.city = city` then replaces the `city` line **on that inner card**. The outer card keeps pointing at the same inner card, and the `zip` line next to `city` is not touched.

**Dry run (moving Maya to Paris):**

| Step | Piece | Value |
|---|---|---|
| 1 | `user.address` | the inner card `{ city: 'Lyon', zip: '69001' }` |
| 2 | assign `city` on the inner card | `{ city: 'Paris', zip: '69001' }` |
| 3 | `user` seen from outside | `{ name: 'Maya', address: { city: 'Paris', zip: '69001' } }` |

**Time complexity:** O(1). Two steps along arrows and one write.

**Space complexity:** O(1) auxiliary. The card is changed in place.

**Edge cases:** Moving to the city the user already lives in changes nothing visible. If `address` were missing the function would throw, which the constraints rule out.

**Additional test:** the Rome-to-Rome move leaves the card equal to what it was (also asserted above).

### Solution 17: Add to a List Inside a Card

```js
const assert = require('node:assert/strict');

function addTag(post, tag) {
  post.tags.push(tag);
}

const news = { title: 'Hi', tags: ['news'] };
addTag(news, 'sport');
assert.deepEqual(news.tags, ['news', 'sport']);

const fresh = { title: 'Yo', tags: [] }; // edge case: an empty list
addTag(fresh, 'a');
assert.deepEqual(fresh, { title: 'Yo', tags: ['a'] });

addTag(fresh, 'a'); // additional test: duplicates are allowed
assert.deepEqual(fresh.tags, ['a', 'a']);
console.log('Solution 17: all tests passed');
```

**Approach:** The `tags` line holds an arrow to an array. `post.tags` follows that arrow, and `push` appends to that very array, so the card owned by the caller sees the new tag. The card itself never needs a new line.

**Dry run (adding sport to the news post):**

| Step | Piece | Value |
|---|---|---|
| 1 | `post.tags` | the array `['news']` |
| 2 | `.push('sport')` appends to it | `['news', 'sport']` |
| 3 | `post` seen from outside | `{ title: 'Hi', tags: ['news', 'sport'] }` |

**Time complexity:** O(1). Appending to the end of an array takes one step (amortized).

**Space complexity:** O(1) auxiliary. The array grows by one item.

**Edge cases:** An empty `tags` array works. The same tag can be added twice. The function returns `undefined`, so the tests inspect the card.

**Additional test:** adding `'a'` twice gives `['a', 'a']` (also asserted above).

### Solution 18: Read from a List of Cards

```js
const assert = require('node:assert/strict');

function secondBookTitle(books) {
  return books[1].title;
}

assert.equal(secondBookTitle([{ title: 'Dune' }, { title: 'Emma' }, { title: 'Ulysses' }]), 'Emma');
assert.equal(secondBookTitle([{ title: 'A' }, { title: 'B' }]), 'B'); // edge case: exactly two books
assert.equal(secondBookTitle([{ title: 'X', pages: 9 }, { title: 'Y', pages: 7 }]), 'Y'); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** There are two steps along arrows. `books[1]` picks the card at index 1 (indexes start at 0, so this is the second book), and `.title` reads the line from that card. Mixing up the order, such as `books.title[1]`, would try to read `title` from the array.

**Dry run (the call with Dune, Emma and Ulysses):**

| Step | Expression | Evaluates to |
|---|---|---|
| 1 | `books` | the array of three cards |
| 2 | `books[1]` | the card `{ title: 'Emma' }` |
| 3 | `books[1].title` | `'Emma'` |

**Time complexity:** O(1). One index and one read.

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** With exactly two books, index 1 is the last card. Extra lines on the cards do not matter. With fewer than two books, `books[1]` would be `undefined` and the dot would throw, which the constraints exclude.

**Additional test:** cards with extra `pages` lines still return `'Y'` (also asserted above).

### Solution 19: Total Price of a List of Cards

```js
const assert = require('node:assert/strict');

function totalPrice(items) {
  let total = 0;
  for (const item of items) {
    total += item.price;
  }
  return total;
}

assert.equal(totalPrice([{ name: 'Pen', price: 3 }, { name: 'Ink', price: 5 }]), 8);
assert.equal(totalPrice([]), 0); // edge case: an empty basket
assert.equal(totalPrice([{ name: 'Gum', price: 0.5 }, { name: 'Tea', price: 2.5 }]), 3); // additional test: halves
console.log('Solution 19: all tests passed');
```

**Approach:** The loop gives one card at a time as `item`. Reading `item.price` turns the card into a number, which is added to the running total. The total starts at 0, so an empty basket needs no special case.

**Dry run (the call with Pen and Ink):**

| Step | `item` | `item.price` | `total` after the line |
|---|---|---|---|
| setup | (none) | | 0 |
| 1 | the Pen card | 3 | 3 |
| 2 | the Ink card | 5 | 8 |

**Time complexity:** O(n), where n is the number of items. One addition per item.

**Space complexity:** O(1) auxiliary. One running total.

**Edge cases:** An empty basket gives 0. Halves such as 0.5 and 2.5 add exactly. If a card had no `price`, `undefined` would turn the total into `NaN`, but the constraints promise a number.

**Additional test:** two items at 0.5 and 2.5 give `3` (also asserted above).

### Solution 20: Fix the Misspelt Label

```js
const assert = require('node:assert/strict');

function getFullName(person) {
  return person.firstName + ' ' + person.lastName;
}

assert.equal(getFullName({ firstName: 'Maya', lastName: 'Lopez' }), 'Maya Lopez');
assert.equal(getFullName({ firstName: 'Omar', lastName: 'Aziz' }), 'Omar Aziz');
assert.equal(getFullName({ firstName: 'Ana', lastName: 'de la Cruz' }), 'Ana de la Cruz'); // edge case: a name with spaces
const broken = { firstName: 'Maya', lastName: 'Lopez' }; // additional test: the wrong spelling reads undefined
assert.equal(broken.lastname, undefined);
console.log('Solution 20: all tests passed');
```

**Approach:** The bug was `person.lastname`. The card's label is `lastName` with a capital N, and JavaScript treats labels as exact text, so the misspelt read finds no line and gives `undefined`. No error is raised, and `+` turns `undefined` into the word `undefined`. The fix is to copy the label exactly. When a value is unexpectedly `undefined`, print the whole card with `console.log(person)` and compare the labels.

**Dry run (the fixed code with Maya Lopez):**

| Step | Expression | Value |
|---|---|---|
| 1 | `person.firstName` | `'Maya'` |
| 2 | `' '` | `' '` |
| 3 | `person.lastName` | `'Lopez'` |
| 4 | the joined text, returned | `'Maya Lopez'` |

**Time complexity:** O(n), where n is the total number of characters in the two names, because joining text copies each character once (for short names this is a few steps).

**Space complexity:** O(n) for the returned string. No other data is created.

**Edge cases:** A last name with spaces is kept whole. The broken spelling `lastname` reads `undefined`, as the last assertion shows.

**Additional test:** `broken.lastname` (small n) is `undefined` (also asserted above).

### Solution 21: Pick the First Line That Exists

```js
const assert = require('node:assert/strict');

function firstPresent(card, labels) {
  for (const label of labels) {
    if (card[label] !== undefined) {
      return card[label];
    }
  }
  return null;
}

assert.equal(firstPresent({ mobile: '555-1', home: '555-2' }, ['work', 'mobile', 'home']), '555-1');
assert.equal(firstPresent({ name: 'Maya' }, ['phone', 'email']), null);
assert.equal(firstPresent({ a: 1 }, []), null); // edge case: no labels to try
assert.equal(firstPresent({ count: 0, note: '' }, ['missing', 'count']), 0); // additional test: 0 counts as present
assert.equal(firstPresent({ note: '' }, ['note']), ''); // an empty string counts too
console.log('Solution 21: all tests passed');
```

**Approach:** Walk the labels in order of preference. The label is held in a variable, so the card is read with brackets. As soon as a read is not `undefined`, that value is returned and the loop stops. Only a loop that finishes without finding anything reaches `return null`. Testing with `!== undefined` (rather than "is the value truthy") keeps `0` and `''`.

**Dry run (the call with work, mobile and home):**

| Step | `label` | `card[label]` | Action |
|---|---|---|---|
| 1 | `'work'` | `undefined` | not found, continue |
| 2 | `'mobile'` | `'555-1'` | found: `return '555-1'` |

The label `'home'` is never visited.

**Time complexity:** O(k), where k is the number of labels in the preference list (at most k reads).

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** An empty label list returns `null`. Falsy values such as `0` and `''` are real values and are returned. A line that exists but holds `undefined` would be skipped, which the constraints rule out.

**Additional test:** `firstPresent({ count: 0, note: '' }, ['missing', 'count'])` returns `0` (also asserted above).

### Solution 22: Safe Deep Read

```js
const assert = require('node:assert/strict');

function safeZip(user) {
  return user.address?.zip ?? 'unknown';
}

assert.equal(safeZip({ name: 'Maya', address: { zip: '69001' } }), '69001');
assert.equal(safeZip({ name: 'Lena' }), 'unknown');
assert.equal(safeZip({ address: null }), 'unknown');
assert.equal(safeZip({ address: {} }), 'unknown'); // edge case: an address without a zip line
assert.equal(safeZip({ address: { zip: '' } }), ''); // additional test: an empty zip is kept
console.log('Solution 22: all tests passed');
```

**Approach:** `user.address?.zip` reads `zip` only when `address` is something. If `address` is `undefined` or `null`, the `?.` stops the chain and the whole expression is `undefined`. Then `??` replaces `undefined` (or `null`) with `'unknown'`. Using `??` rather than `||` matters: an empty zip `''` is a real value and must not be replaced.

**Dry run (the call on a card with no address):**

| Step | Piece | Value |
|---|---|---|
| 1 | `user.address` | `undefined` |
| 2 | `?.zip` has `undefined` on its left, so it stops | `undefined` |
| 3 | `undefined ?? 'unknown'` | `'unknown'` |
| 4 | `return` | `'unknown'` |

**Time complexity:** O(1). A fixed number of reads.

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** Missing address, `null` address and an address with no zip all give `'unknown'`. An empty string zip stays `''`, because `??` only reacts to `undefined` and `null`.

**Additional test:** `safeZip({ address: { zip: '' } })` returns `''` (also asserted above).

### Solution 23: Swap Two Lines

```js
const assert = require('node:assert/strict');

function swapNames(person) {
  const spare = person.firstName;
  person.firstName = person.lastName;
  person.lastName = spare;
}

const maya = { firstName: 'Lopez', lastName: 'Maya' };
swapNames(maya);
assert.deepEqual(maya, { firstName: 'Maya', lastName: 'Lopez' });

const twin = { firstName: 'Ng', lastName: 'Ng', age: 8 }; // edge case: equal values
swapNames(twin);
assert.deepEqual(twin, { firstName: 'Ng', lastName: 'Ng', age: 8 });

swapNames(maya); // additional test: swapping twice restores the card
assert.deepEqual(maya, { firstName: 'Lopez', lastName: 'Maya' });
console.log('Solution 23: all tests passed');
```

**Approach:** Writing `person.firstName = person.lastName;` first would destroy the old first name before it could be copied. The `spare` variable keeps it safe. The three steps are save, overwrite, restore. This is the same swap used for two plain variables, applied to two properties of one card.

**Dry run (swapping Lopez and Maya):**

| Step | Line | `spare` | `firstName` | `lastName` |
|---|---|---|---|---|
| 1 | the call | (none) | `'Lopez'` | `'Maya'` |
| 2 | `const spare = person.firstName;` | `'Lopez'` | `'Lopez'` | `'Maya'` |
| 3 | `person.firstName = person.lastName;` | `'Lopez'` | `'Maya'` | `'Maya'` |
| 4 | `person.lastName = spare;` | `'Lopez'` | `'Maya'` | `'Lopez'` |

**Time complexity:** O(1). Two reads and two writes.

**Space complexity:** O(1) auxiliary. One spare variable.

**Edge cases:** Equal values stay equal. Other lines such as `age` are untouched. Swapping twice puts the card back as it was.

**Additional test:** two swaps in a row restore the original card (also asserted above).

### Solution 24: Two Names, One Card

```js
const assert = require('node:assert/strict');

function scoresAfterAlias(start) {
  const original = { score: start };
  const alias = original;
  const copy = { score: original.score };
  alias.score = alias.score + 10;
  copy.score = copy.score + 1;
  return [original.score, copy.score];
}

assert.deepEqual(scoresAfterAlias(5), [15, 6]);
assert.deepEqual(scoresAfterAlias(0), [10, 1]);
assert.deepEqual(scoresAfterAlias(-10), [0, -9]); // additional test: negative start
console.log('Solution 24: all tests passed');
```

**Approach:** Count the cards. `{ score: start }` creates card 1, and `alias` is only another name for it. The braces in step 3 create card 2, whose `score` is a copy of the number found in card 1 at that moment. After that the two cards are independent: adding 10 through `alias` changes card 1, and adding 1 through `copy` changes card 2.

**Dry run (start is 5):**

| Step | Line | `original.score` (card 1) | `copy.score` (card 2) |
|---|---|---|---|
| 1 | `const original = { score: start };` | 5 | (no card 2 yet) |
| 2 | `const alias = original;` (same card, no new card) | 5 | (no card 2 yet) |
| 3 | `const copy = { score: original.score };` | 5 | 5 |
| 4 | `alias.score = alias.score + 10;` | 15 | 5 |
| 5 | `copy.score = copy.score + 1;` | 15 | 6 |

The function returns `[15, 6]`.

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary. Two small cards and a two-item result.

**Edge cases:** Zero and negative starts follow the same steps. The rule to remember: assigning an object copies the arrow, but copying a number out of a card copies the number.

**Additional test:** `scoresAfterAlias(-10)` returns `[0, -9]` (also asserted above).

### Solution 25: Same Card or Same Lines?

```js
const assert = require('node:assert/strict');

function compareCards(a, b) {
  return {
    sameCard: a === b,
    sameLines: a.name === b.name && a.age === b.age,
  };
}

const ana = { name: 'Ana', age: 30 };
assert.deepEqual(compareCards(ana, ana), { sameCard: true, sameLines: true });
assert.deepEqual(
  compareCards({ name: 'Ana', age: 30 }, { name: 'Ana', age: 30 }),
  { sameCard: false, sameLines: true },
);
assert.deepEqual(
  compareCards({ name: 'Ana', age: 30 }, { name: 'Ana', age: 31 }),
  { sameCard: false, sameLines: false },
);
assert.deepEqual(compareCards({ name: 'Ana', age: 30 }, { name: 'Bo', age: 30 }), { sameCard: false, sameLines: false }); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** Two different questions need two different tools. `a === b` compares the **arrows**: it is `true` only when both variables point at the same card. To ask whether the cards say the same thing, compare the lines you care about one by one and join the results with `&&`, so every line must match.

**Dry run (two separate cards with equal lines):**

| Step | Expression | Value |
|---|---|---|
| 1 | `a === b` (two different cards) | `false` |
| 2 | `a.name === b.name` | `true` |
| 3 | `a.age === b.age` | `true` |
| 4 | `true && true` | `true` |
| 5 | `return` | `{ sameCard: false, sameLines: true }` |

**Time complexity:** O(1). Three comparisons.

**Space complexity:** O(1) auxiliary. One small result card.

**Edge cases:** Passing the same card twice makes both answers `true`. If one line differs, `sameLines` is `false`. This version knows exactly which two lines to compare; Problem 44 compares cards with any labels.

**Additional test:** `compareCards({ name: 'Ana', age: 30 }, { name: 'Bo', age: 30 })` gives `sameLines: false` (also asserted above).

### Solution 26: Copy with a Change

```js
const assert = require('node:assert/strict');

function renamedCopy(person, newName) {
  return { ...person, name: newName };
}

const ana = { name: 'Ana', age: 30 };
const bea = renamedCopy(ana, 'Bea');
assert.deepEqual(bea, { name: 'Bea', age: 30 });
assert.deepEqual(ana, { name: 'Ana', age: 30 }); // the original is untouched
assert.equal(bea === ana, false); // a new card, not an alias
assert.deepEqual(renamedCopy({ age: 5 }, 'Zed'), { age: 5, name: 'Zed' }); // edge case: no name line to replace
assert.deepEqual(renamedCopy({}, 'Q'), { name: 'Q' }); // additional test: an empty card
console.log('Solution 26: all tests passed');
```

**Approach:** The braces create a new card. `...person` writes every line of `person` into it. Then `name: newName` is written **after** the spread, so it replaces a copied `name` line (or adds one if there was none). Order matters: with the spread last, the old name would win. This is a shallow copy, which is fine here because only top-level lines are involved.

**Dry run (renaming Ana to Bea):**

| Step | What is written into the new card | New card so far |
|---|---|---|
| 1 | spread: `name: 'Ana'` | `{ name: 'Ana' }` |
| 2 | spread: `age: 30` | `{ name: 'Ana', age: 30 }` |
| 3 | `name: newName` replaces the copied line | `{ name: 'Bea', age: 30 }` |

The original `ana` card never changed.

**Time complexity:** O(n), where n is the number of lines on the card, because each line is copied once.

**Space complexity:** O(n) for the new card (the card is the output).

**Edge cases:** A card with no `name` line gets one. An empty card gives `{ name: newName }`. Nested objects on the card would be shared, not copied (Problem 39).

**Additional test:** `renamedCopy({}, 'Q')` returns `{ name: 'Q' }` (also asserted above).

### Solution 27: Fix the Loop Over a Card

```js
const assert = require('node:assert/strict');

function numericLabels(card) {
  const labels = [];
  for (const [label, value] of Object.entries(card)) {
    if (typeof value === 'number') {
      labels.push(label);
    }
  }
  return labels;
}

assert.deepEqual(numericLabels({ name: 'Maya', age: 30, height: 1.5 }), ['age', 'height']);
assert.deepEqual(numericLabels({}), []); // edge case: an empty card
assert.deepEqual(numericLabels({ a: '1', b: true, c: null }), []); // additional test: no numbers at all
assert.deepEqual(numericLabels({ zero: 0, n: 5 }), ['zero', 'n']); // 0 is a number too
console.log('Solution 27: all tests passed');
```

**Approach:** `for...of` walks a **list**, and a plain object is not one, hence `card is not iterable`. `Object.entries(card)` converts the card into a list of `[label, value]` pairs, which `for...of` can walk. The loop head `const [label, value]` already expected pairs, so only the thing being looped over changes.

**Dry run (the call with name, age and height):**

| Step | `label` | `value` | `typeof value` | `labels` after |
|---|---|---|---|---|
| setup | (none) | (none) | | `[]` |
| 1 | `'name'` | `'Maya'` | `'string'` | `[]` |
| 2 | `'age'` | `30` | `'number'` | `['age']` |
| 3 | `'height'` | `1.5` | `'number'` | `['age', 'height']` |

**Time complexity:** O(n), where n is the number of lines. Each line is checked once.

**Space complexity:** O(n) for the array of entries and the result.

**Edge cases:** An empty card gives `[]`. `0` is a number, so a line holding `0` is included. Strings that look like numbers (`'1'`) are not.

**Additional test:** `numericLabels({ a: '1', b: true, c: null })` returns `[]` (also asserted above).

### Solution 28: Count the Adults

```js
const assert = require('node:assert/strict');

function countAdults(people) {
  let count = 0;
  for (const person of people) {
    if (person.age >= 18) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countAdults([{ name: 'A', age: 17 }, { name: 'B', age: 18 }, { name: 'C', age: 40 }]), 2);
assert.equal(countAdults([]), 0); // edge case: nobody in the list
assert.equal(countAdults([{ name: 'K', age: 5 }, { name: 'L', age: 9 }]), 0); // additional test: all children
assert.equal(countAdults([{ name: 'X', age: 18 }]), 1); // boundary: exactly 18
console.log('Solution 28: all tests passed');
```

**Approach:** The loop hands over one card at a time. `person.age >= 18` is a yes/no question about that card, and each "yes" adds 1 to a counter that began at 0. The boundary case is built into the comparison: `>=` includes 18, while `>` would not.

**Dry run (the call with ages 17, 18 and 40):**

| Step | `person.age` | `person.age >= 18` | `count` after |
|---|---|---|---|
| setup | | | 0 |
| 1 | 17 | false | 0 |
| 2 | 18 | true | 1 |
| 3 | 40 | true | 2 |

**Time complexity:** O(n), where n is the number of people.

**Space complexity:** O(1) auxiliary. One counter.

**Edge cases:** An empty list gives 0. A list of children gives 0. A single 18-year-old counts.

**Additional test:** two children give `0` (also asserted above).

### Solution 29: Find a Card by Id

```js
const assert = require('node:assert/strict');

function findById(items, id) {
  for (const item of items) {
    if (item.id === id) {
      return item;
    }
  }
  return null;
}

const shelf = [{ id: 1, name: 'Pen' }, { id: 2, name: 'Ink' }];
assert.deepEqual(findById(shelf, 2), { id: 2, name: 'Ink' });
assert.equal(findById(shelf, 2), shelf[1]); // additional test: the very same card, not a copy
assert.equal(findById(shelf, 9), null);
assert.equal(findById([], 1), null); // edge case: an empty list
findById(shelf, 1).name = 'Pencil'; // changing the found card changes the card in the array
assert.equal(shelf[0].name, 'Pencil');
console.log('Solution 29: all tests passed');
```

**Approach:** This is a linear search: look at the cards from the start and stop at the first whose `id` matches. Returning `item` hands back the **arrow** to the card stored in the array, not a copy, so the caller can change the card in place (the last two assertions show this). Only a loop that ends without a match returns `null`.

**Dry run (looking for id 2):**

| Step | `item` | `item.id === 2` | Action |
|---|---|---|---|
| 1 | `{ id: 1, name: 'Pen' }` | false | next card |
| 2 | `{ id: 2, name: 'Ink' }` | true | `return item` |

**Time complexity:** O(n) in the worst case, where n is the number of cards (the match may be last or absent). It is O(1) when the match is first.

**Space complexity:** O(1) auxiliary. No new data.

**Edge cases:** An empty list or a missing id gives `null`. Because the result is the card itself, `findById(shelf, 2) === shelf[1]` is `true`.

**Additional test:** `findById(shelf, 2)` is `===` to `shelf[1]` (also asserted above).

### Solution 30: Build a Card from Two Lists

```js
const assert = require('node:assert/strict');

function cardFromLists(labels, values) {
  const card = {};
  for (let i = 0; i < labels.length; i += 1) {
    card[labels[i]] = values[i];
  }
  return card;
}

assert.deepEqual(cardFromLists(['name', 'age'], ['Maya', 30]), { name: 'Maya', age: 30 });
assert.deepEqual(cardFromLists([], []), {}); // edge case: empty lists give an empty card
assert.deepEqual(cardFromLists(['home phone'], ['555']), { 'home phone': '555' }); // additional test: a label with a space
assert.deepEqual(cardFromLists(['a', 'b', 'c'], [1, 2, 3]), { a: 1, b: 2, c: 3 });
console.log('Solution 30: all tests passed');
```

**Approach:** Start with an empty card. For each position `i`, `labels[i]` is the label and `values[i]` is the value. Because the label is only known while the program runs, the assignment uses brackets: `card[labels[i]] = values[i];` works the label out first and then creates the line. A dot would create a line literally named `labels`.

**Dry run (the call with name and age):**

| Step | `i` | `labels[i]` | `values[i]` | `card` after |
|---|---|---|---|---|
| setup | | | | `{}` |
| 1 | 0 | `'name'` | `'Maya'` | `{ name: 'Maya' }` |
| 2 | 1 | `'age'` | `30` | `{ name: 'Maya', age: 30 }` |

**Time complexity:** O(n), where n is the number of labels. One assignment per pair.

**Space complexity:** O(n) for the new card (the output).

**Edge cases:** Empty lists give `{}`. A label with a space works, because brackets accept any string. Repeated labels would overwrite earlier lines, which the constraints exclude.

**Additional test:** `cardFromLists(['home phone'], ['555'])` returns `{ 'home phone': '555' }` (also asserted above).

### Solution 31: Export a Contact as Text

```js
const assert = require('node:assert/strict');

function exportContact(contact) {
  const exported = { name: contact.name, email: contact.email };
  return JSON.stringify(exported);
}

assert.equal(
  exportContact({ name: 'Maya', email: 'maya@example.com', phone: '555-0101' }),
  '{"name":"Maya","email":"maya@example.com"}',
);
assert.equal(exportContact({ name: 'Lena' }), '{"name":"Lena"}'); // edge case: no email, so the line is dropped
assert.equal(exportContact({ email: 'a@b.c', name: 'Zed' }), '{"name":"Zed","email":"a@b.c"}'); // additional test: our order wins
console.log('Solution 31: all tests passed');
```

**Approach:** First build a small card that contains only the lines we are willing to share, writing `name` before `email`. Then let `JSON.stringify` turn it into text. Building the small card ourselves is what keeps `phone` out, and it also fixes the order of the lines in the text. When `contact.email` is `undefined`, the small card holds an `email` line with `undefined`, which JSON leaves out.

**Dry run (the call with Maya):**

| Step | Piece | Value |
|---|---|---|
| 1 | `contact.name` | `'Maya'` |
| 2 | `contact.email` | `'maya@example.com'` |
| 3 | `exported` | `{ name: 'Maya', email: 'maya@example.com' }` |
| 4 | `JSON.stringify(exported)` | `'{"name":"Maya","email":"maya@example.com"}'` |

**Time complexity:** O(L), where L is the number of characters written (the text is built once).

**Space complexity:** O(L) for the returned string, plus a two-line card.

**Edge cases:** A missing email shortens the text to just the name. The order of lines in the output does not depend on the order in the input card. Never export by passing the whole contact: the phone would leak.

**Additional test:** a contact whose lines are in the order `email`, `name` still exports `name` first (also asserted above).

### Solution 32: Total from JSON Text

```js
const assert = require('node:assert/strict');

function totalFromJson(text) {
  const orders = JSON.parse(text);
  let total = 0;
  for (const order of orders) {
    total += order.amount;
  }
  return total;
}

assert.equal(totalFromJson('[{"item":"pen","amount":3},{"item":"ink","amount":5}]'), 8);
assert.equal(totalFromJson('[]'), 0); // edge case: an empty array of orders
assert.equal(totalFromJson('[ { "item": "tea", "amount": 2.5 } ]'), 2.5); // additional test: spaces and a half
assert.equal(typeof '[1]', 'string'); // the text itself is only a string until it is parsed
console.log('Solution 32: all tests passed');
```

**Approach:** The input is a string, so it cannot be read with `.amount` yet. `JSON.parse(text)` builds a real array of real cards, and from there the solution is the familiar loop with a running total. Parse **once**, outside the loop, and keep the result in a variable.

**Dry run (the call with the pen and ink orders):**

| Step | `order` | `order.amount` | `total` after the line |
|---|---|---|---|
| setup: `JSON.parse` gives an array of two cards | (none) | | 0 |
| 1 | `{ item: 'pen', amount: 3 }` | 3 | 3 |
| 2 | `{ item: 'ink', amount: 5 }` | 5 | 8 |

**Time complexity:** O(L), where L is the length of the text: parsing reads every character, and the loop over the n parsed orders is no larger than that.

**Space complexity:** O(L) for the parsed array of cards.

**Edge cases:** `'[]'` parses into an empty array and gives 0. Spaces and line breaks in the JSON do not matter. Text that is not valid JSON would throw a `SyntaxError`, which the constraints exclude.

**Additional test:** `totalFromJson('[ { "item": "tea", "amount": 2.5 } ]')` returns `2.5` (also asserted above).

### Solution 33: What Survives JSON?

```js
const assert = require('node:assert/strict');

function survivingLabels(card) {
  const copy = JSON.parse(JSON.stringify(card));
  return Object.keys(copy);
}

assert.deepEqual(survivingLabels({ a: 1, b: undefined, c: 'x', d() {} }), ['a', 'c']);
assert.deepEqual(survivingLabels({}), []); // edge case: an empty card
assert.deepEqual(survivingLabels({ n: null, list: [1, 2], inner: { ok: true } }), ['n', 'list', 'inner']); // additional test
assert.deepEqual(survivingLabels({ bad: NaN }), ['bad']); // NaN is written as null, so the label stays
assert.equal(JSON.parse(JSON.stringify({ bad: NaN })).bad, null);
console.log('Solution 33: all tests passed');
```

**Approach:** `JSON.stringify` writes only what JSON can describe. A line holding `undefined` or a function is left out of the text completely, so when `JSON.parse` builds a new card from that text, those labels are not there. `null`, arrays, nested objects and numbers survive. (`NaN` also survives as a label, but its value is written as `null`.) `Object.keys` then lists what is left.

**Dry run (the call with a, b, c and d):**

| Step | Piece | Value |
|---|---|---|
| 1 | `JSON.stringify(card)` skips `b` (`undefined`) and `d` (function) | `'{"a":1,"c":"x"}'` |
| 2 | `JSON.parse(...)` builds a new card | `{ a: 1, c: 'x' }` |
| 3 | `Object.keys(copy)` | `['a', 'c']` |

**Time complexity:** O(L), where L is the size of the data in the card: it is written to text and read back once.

**Space complexity:** O(L) for the temporary text and the new card.

**Edge cases:** An empty card stays empty. `null`, nested objects and arrays survive. `undefined` and functions never do. This is why JSON is a good format for plain data but not for cards with methods.

**Additional test:** `survivingLabels({ n: null, list: [1, 2], inner: { ok: true } })` returns all three labels (also asserted above).

### Solution 34: A Counter with a Method

```js
const assert = require('node:assert/strict');

function makeCounter(start) {
  return {
    start: start,
    value: start,
    increment() {
      this.value = this.value + 1;
    },
    reset() {
      this.value = this.start;
    },
  };
}

const c = makeCounter(5);
c.increment();
c.increment();
assert.equal(c.value, 7);
c.reset();
assert.equal(c.value, 5);

const other = makeCounter(-1); // edge case: a negative start, and two independent counters
other.increment();
assert.equal(other.value, 0);
assert.equal(c.value, 5); // additional test: c is unaffected by other
console.log('Solution 34: all tests passed');
```

**Approach:** The factory function builds and returns a new card each time, so every counter has its own `start` and `value`. Inside a method written as `increment() { ... }`, `this` is the card to the left of the dot in the call. Calling `c.increment()` makes `this` equal to `c`, so `this.value` is `c.value`. The same method text therefore works for any counter.

**Dry run (the counter c):**

| Step | Call | `this` is | `value` after |
|---|---|---|---|
| 1 | `makeCounter(5)` | | 5 (and `start` is 5) |
| 2 | `c.increment()` | `c` | 6 |
| 3 | `c.increment()` | `c` | 7 |
| 4 | `c.reset()` | `c` | 5 (copied from `this.start`) |

**Time complexity:** O(1) for `makeCounter` and for each method call.

**Space complexity:** O(1) auxiliary per counter. Each counter stores two numbers and two methods.

**Edge cases:** A negative start works the same way. Two counters never interfere, because each call of `makeCounter` creates a new card. An arrow function in place of `increment() {}` would break the use of `this` (Problem 36).

**Additional test:** the counter `other` reaches `0` while `c.value` stays `5` (also asserted above).

### Solution 35: A Wallet That Refuses Overdrafts

```js
const assert = require('node:assert/strict');

function makeWallet(startBalance) {
  return {
    balance: startBalance,
    deposit(amount) {
      this.balance = this.balance + amount;
    },
    spend(amount) {
      if (amount > this.balance) {
        return false;
      }
      this.balance = this.balance - amount;
      return true;
    },
  };
}

const w = makeWallet(50);
assert.equal(w.spend(20), true);
assert.equal(w.balance, 30);
assert.equal(w.spend(100), false);
assert.equal(w.balance, 30); // a refused spend changes nothing
w.deposit(5);
assert.equal(w.balance, 35);
assert.equal(w.spend(35), true); // edge case: spending exactly the whole balance
assert.equal(w.balance, 0);
assert.equal(w.spend(1), false); // additional test: nothing left
console.log('Solution 35: all tests passed');
```

**Approach:** The rule lives inside `spend`. First compare the amount with `this.balance`: if it is too big, return `false` immediately, with no change. Otherwise subtract and return `true`. Because the check uses `>`, an amount equal to the balance is allowed. `deposit` is a plain update of `this.balance`.

**Dry run (the wallet w):**

| Step | Call | `amount > this.balance` | `balance` after | Returns |
|---|---|---|---|---|
| 1 | `makeWallet(50)` | | 50 | |
| 2 | `w.spend(20)` | `20 > 50` false | 30 | `true` |
| 3 | `w.spend(100)` | `100 > 30` true | 30 | `false` |
| 4 | `w.deposit(5)` | | 35 | |
| 5 | `w.spend(35)` | `35 > 35` false | 0 | `true` |

**Time complexity:** O(1) per method call.

**Space complexity:** O(1) auxiliary per wallet.

**Edge cases:** Spending the exact balance succeeds and leaves 0. Any positive spend from an empty wallet is refused. A refused spend returns `false` and does not change the balance.

**Additional test:** `w.spend(1)` on a balance of 0 returns `false` (also asserted above).

### Solution 36: Fix the Arrow Method

```js
const assert = require('node:assert/strict');

function makeVisitCounter() {
  return {
    visits: 0,
    lastVisitor: null,
    visit(name) {
      this.visits = this.visits + 1;
      this.lastVisitor = name;
    },
  };
}

const c = makeVisitCounter();
assert.equal(c.visits, 0);
assert.equal(c.lastVisitor, null);
c.visit('Ana');
c.visit('Bo');
assert.equal(c.visits, 2);
assert.equal(c.lastVisitor, 'Bo');

const d = makeVisitCounter(); // additional test: a second counter is independent
d.visit('Cy');
assert.equal(d.visits, 1);
assert.equal(c.visits, 2);
console.log('Solution 36: all tests passed');
```

**Approach:** The bug was the arrow `visit: (name) => { ... }`. An arrow function has no `this` of its own, so `this` was taken from the surrounding code, and that is not the counter card. The fix changes only the shape: `visit(name) { ... }` is a method, so when the call is `c.visit('Ana')`, `this` is `c`. The body did not need to change.

**Dry run (the counter c):**

| Step | Call | `this` is | `visits` | `lastVisitor` |
|---|---|---|---|---|
| 1 | `makeVisitCounter()` | | 0 | `null` |
| 2 | `c.visit('Ana')` | `c` | 1 | `'Ana'` |
| 3 | `c.visit('Bo')` | `c` | 2 | `'Bo'` |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary per counter.

**Edge cases:** A fresh counter reports 0 visits and no visitor. Counters made by separate calls do not share anything. Rule to remember: use the `name() {}` form for any function in an object that needs `this`.

**Additional test:** a second counter `d` has `visits` 1 while `c.visits` stays 2 (also asserted above).

### Solution 37: Unpack with Destructuring

```js
const assert = require('node:assert/strict');

function readSettings(options) {
  const { theme = 'light', size: fontSize = 14, tips: showTips = true } = options;
  return { theme, fontSize, showTips };
}

assert.deepEqual(readSettings({}), { theme: 'light', fontSize: 14, showTips: true });
assert.deepEqual(
  readSettings({ theme: 'dark', size: 18, tips: false }),
  { theme: 'dark', fontSize: 18, showTips: false },
);
assert.deepEqual(readSettings({ size: 0 }), { theme: 'light', fontSize: 0, showTips: true }); // edge case: 0 is kept
assert.deepEqual(readSettings({ tips: undefined }), { theme: 'light', fontSize: 14, showTips: true }); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** The destructuring line reads three lines at once. `theme = 'light'` creates a variable `theme` that holds the card's `theme` or, if there is none, `'light'`. `size: fontSize = 14` reads the `size` line into a variable called `fontSize` with default 14, and `tips: showTips = true` does the same for `tips`. The result is built with shorthand. A default is used only for `undefined`, which is why `false` and `0` survive (an `||` fallback would have replaced them).

**Dry run (the call with theme dark, size 18 and tips false):**

| Step | Line | Variable | Value |
|---|---|---|---|
| 1 | `theme` is present | `theme` | `'dark'` |
| 2 | `size` is present, renamed | `fontSize` | 18 |
| 3 | `tips` is present, renamed | `showTips` | `false` (the default `true` is ignored) |
| 4 | `return { theme, fontSize, showTips }` | | `{ theme: 'dark', fontSize: 18, showTips: false }` |

**Time complexity:** O(1). Three reads.

**Space complexity:** O(1) auxiliary. A new card of three lines is returned.

**Edge cases:** `{}` gives all defaults. `size: 0` and `tips: false` are kept. A line explicitly set to `undefined` counts as missing, so the default applies.

**Additional test:** `readSettings({ tips: undefined })` uses the default `true` (also asserted above).

### Solution 38: Destructure in a Loop

```js
const assert = require('node:assert/strict');

function listHighScorers(players, minScore) {
  const names = [];
  for (const { name, score } of players) {
    if (score >= minScore) {
      names.push(name);
    }
  }
  return names;
}

const players = [{ name: 'Ana', score: 90 }, { name: 'Bo', score: 70 }, { name: 'Cy', score: 85 }];
assert.deepEqual(listHighScorers(players, 80), ['Ana', 'Cy']);
assert.deepEqual(listHighScorers([], 10), []); // edge case: no players
assert.deepEqual(listHighScorers(players, 85), ['Ana', 'Cy']); // additional test: 85 equals the minimum, so Cy qualifies
assert.deepEqual(listHighScorers(players, 100), []);
console.log('Solution 38: all tests passed');
```

**Approach:** In `for (const { name, score } of players)`, each card from the array is unpacked as it arrives: the variable `name` holds its `name` line and `score` holds its `score` line. That removes repeated `player.` prefixes. The `if` keeps the qualifying names, and `>=` includes a score equal to the minimum.

**Dry run (the call with minimum 80):**

| Step | `name` | `score` | `score >= 80` | `names` after |
|---|---|---|---|---|
| setup | | | | `[]` |
| 1 | `'Ana'` | 90 | true | `['Ana']` |
| 2 | `'Bo'` | 70 | false | `['Ana']` |
| 3 | `'Cy'` | 85 | true | `['Ana', 'Cy']` |

**Time complexity:** O(n), where n is the number of players.

**Space complexity:** O(k) for the result, where k is the number of qualifying players. Auxiliary space beyond the result is O(1).

**Edge cases:** No players gives `[]`. A score equal to the minimum qualifies. A minimum above every score gives `[]`.

**Additional test:** `listHighScorers(players, 85)` includes Cy (also asserted above).

### Solution 39: The Shallow Copy Trap

```js
const assert = require('node:assert/strict');

function copyWithNewCity(user, city) {
  return { ...user, address: { ...user.address, city } };
}

const u = { name: 'Maya', address: { city: 'Lyon', zip: '69001' } };
const m = copyWithNewCity(u, 'Paris');
assert.deepEqual(m, { name: 'Maya', address: { city: 'Paris', zip: '69001' } });
assert.equal(u.address.city, 'Lyon'); // the original is untouched
assert.equal(m.address === u.address, false); // the address card is a new card

const trap = { address: { city: 'Rome' } }; // additional test: a plain shallow copy shares the inner card
const shallow = { ...trap };
shallow.address.city = 'Oslo';
assert.equal(trap.address.city, 'Oslo');
console.log('Solution 39: all tests passed');
```

**Approach:** There are two cards to copy: the user and the address inside it. `{ ...user.address, city }` creates a **new** address card with the old lines and the new city (`city` is shorthand for `city: city`, written after the spread so it wins). Writing that as the value of `address`, after `...user`, replaces the shared arrow with an arrow to the new inner card. Nothing in the original is ever assigned to.

**Dry run (moving to Paris):**

| Step | What is built | Result |
|---|---|---|
| 1 | `...user` copies the outer lines | new user card with `name: 'Maya'` and the old `address` arrow |
| 2 | `...user.address` copies the inner lines | `city: 'Lyon'`, `zip: '69001'` |
| 3 | `city` after it replaces the city | new address card `{ city: 'Paris', zip: '69001' }` |
| 4 | `address: <new address card>` replaces the old arrow | the finished new user card |

The original user and address cards are not touched.

**Time complexity:** O(n + m), where n is the number of lines on the user and m the number on the address.

**Space complexity:** O(n + m) for the two new cards.

**Edge cases:** Every nested level you change must be copied. The last assertions show the trap: a plain shallow copy shares the inner card, so changing it changes the original.

**Additional test:** the plain shallow copy `{ ...trap }` shares the address card, so setting `shallow.address.city` changes `trap` (also asserted above).

### Solution 40: Merge Settings

```js
const assert = require('node:assert/strict');

function mergeSettings(defaults, overrides) {
  const merged = { ...defaults };
  for (const [label, value] of Object.entries(overrides)) {
    merged[label] = value;
  }
  return merged;
}

const defaults = { theme: 'light', size: 14 };
const overrides = { size: 18, tips: true };
assert.deepEqual(mergeSettings(defaults, overrides), { theme: 'light', size: 18, tips: true });
assert.deepEqual(defaults, { theme: 'light', size: 14 }); // neither input changed
assert.deepEqual(overrides, { size: 18, tips: true });
assert.deepEqual(mergeSettings({ a: 1 }, {}), { a: 1 }); // edge case: nothing to override
assert.deepEqual(mergeSettings({ on: true, n: 5 }, { on: false, n: 0 }), { on: false, n: 0 }); // additional test: falsy overrides win
console.log('Solution 40: all tests passed');
```

**Approach:** Start with a spread copy of `defaults`, so the original is safe. Then walk the pairs of `overrides` and assign each one by bracket: a label that already exists is replaced, and a new label is added. The overrides are applied last, so they win.

**Dry run (the call with size and tips overrides):**

| Step | `label` | `value` | `merged` after |
|---|---|---|---|
| setup | | | `{ theme: 'light', size: 14 }` |
| 1 | `'size'` | 18 | `{ theme: 'light', size: 18 }` |
| 2 | `'tips'` | true | `{ theme: 'light', size: 18, tips: true }` |

#### Improved approach: spread both cards

```js
const assert = require('node:assert/strict');

function mergeSettings(defaults, overrides) {
  return { ...defaults, ...overrides };
}

assert.deepEqual(mergeSettings({ theme: 'light', size: 14 }, { size: 18, tips: true }), { theme: 'light', size: 18, tips: true });
assert.deepEqual(mergeSettings({ a: 1 }, {}), { a: 1 });
assert.deepEqual(mergeSettings({ on: true }, { on: false }), { on: false });
console.log('Improved Solution 40: all tests passed');
```

**Trade-offs:** The loop shows exactly what merging means, and it is the place to add rules later (for example, skip `undefined` overrides). The double spread is shorter and does the same job: the later spread overwrites matching labels. Both are shallow, so nested objects stay shared.

**Time complexity:** O(n + m), where n is the number of default lines and m the number of override lines.

**Space complexity:** O(n + m) for the new card (the output).

**Edge cases:** No overrides gives a copy of the defaults. Overrides of `false` or `0` still win, because assignment does not care whether a value is falsy. The inputs are never changed.

**Additional test:** `mergeSettings({ on: true, n: 5 }, { on: false, n: 0 })` returns `{ on: false, n: 0 }` (also asserted above).

### Solution 41: Leaderboard

```js
const assert = require('node:assert/strict');

function leaderboard(players) {
  const ranked = players.slice();
  ranked.sort((a, b) => {
    if (a.score !== b.score) {
      return b.score - a.score;
    }
    if (a.name < b.name) {
      return -1;
    }
    if (a.name > b.name) {
      return 1;
    }
    return 0;
  });
  return ranked.map((player) => player.name);
}

const players = [{ name: 'Cy', score: 85 }, { name: 'Ana', score: 90 }, { name: 'Bo', score: 85 }];
assert.deepEqual(leaderboard(players), ['Ana', 'Bo', 'Cy']);
assert.deepEqual(players.map((player) => player.name), ['Cy', 'Ana', 'Bo']); // the input order is unchanged
assert.deepEqual(leaderboard([]), []); // edge case: no players
assert.deepEqual(leaderboard([{ name: 'Solo', score: 1 }]), ['Solo']); // additional test: one player
assert.deepEqual(leaderboard([{ name: 'B', score: 5 }, { name: 'A', score: 5 }]), ['A', 'B']); // everyone tied
console.log('Solution 41: all tests passed');
```

**Approach:** `slice()` makes a shallow copy of the array, so `sort` can reorder the copy without disturbing the caller's array. The compare function receives two cards. When the scores differ, `b.score - a.score` is negative if `a` has the higher score, which puts `a` first. When the scores tie, the names decide, and strings are compared with `<` and `>`. `map` then turns the ranked cards into their names.

**Dry run (the call with Cy, Ana and Bo):**

| Step | Action | Result |
|---|---|---|
| 1 | `players.slice()` | a new array `[Cy 85, Ana 90, Bo 85]` |
| 2 | sort: higher score first | Ana (90) goes before both 85s |
| 3 | sort: Bo and Cy tie at 85, so `'Bo' < 'Cy'` puts Bo first | `[Ana 90, Bo 85, Cy 85]` |
| 4 | `map` takes each `name` | `['Ana', 'Bo', 'Cy']` |

**Time complexity:** O(n log n), where n is the number of players, for the sort (the copy and the map are O(n)).

**Space complexity:** O(n) auxiliary for the copy, plus O(n) for the returned array of names.

**Edge cases:** An empty list and a single player work. When all scores tie, names alone decide. The original array keeps its order because only the copy was sorted.

**Additional test:** two players tied at 5 come out as `['A', 'B']` (also asserted above).

### Solution 42: Pick Some Lines

```js
const assert = require('node:assert/strict');

function pickLines(card, labels) {
  const picked = {};
  for (const label of labels) {
    if (label in card) {
      picked[label] = card[label];
    }
  }
  return picked;
}

const card = { name: 'Maya', age: 30, phone: '555-0101' };
assert.deepEqual(pickLines(card, ['name', 'phone']), { name: 'Maya', phone: '555-0101' });
assert.deepEqual(pickLines({ a: 1 }, ['b']), {}); // edge case: the label is not on the card
assert.deepEqual(pickLines({ zero: 0, no: false, blank: '' }, ['zero', 'no', 'blank']), { zero: 0, no: false, blank: '' }); // additional test
assert.deepEqual(pickLines(card, ['age', 'age']), { age: 30 }); // a repeated label adds one line
assert.deepEqual(card, { name: 'Maya', age: 30, phone: '555-0101' }); // the input is unchanged
console.log('Solution 42: all tests passed');
```

**Approach:** Start with an empty result and look at each requested label. The label is held in a variable, so both the test and the copy use brackets or `in`. The `in` test is what keeps absent labels out: `card[label]` would be `undefined` for an absent label, and assigning that would add a useless line. Lines holding `0`, `false` or `''` are present, so they are copied.

**Dry run (picking name and phone):**

| Step | `label` | `label in card` | `picked` after |
|---|---|---|---|
| setup | | | `{}` |
| 1 | `'name'` | true | `{ name: 'Maya' }` |
| 2 | `'phone'` | true | `{ name: 'Maya', phone: '555-0101' }` |

**Time complexity:** O(k), where k is the number of requested labels.

**Space complexity:** O(k) for the result card (the output).

**Edge cases:** No matching labels gives `{}`. Repeated labels are harmless because the second assignment writes the same value again. Falsy values are kept. (Built-in names such as `'toString'` would also pass an `in` test, so do not use them as labels.)

**Additional test:** `pickLines({ zero: 0, no: false, blank: '' }, ['zero', 'no', 'blank'])` returns all three lines (also asserted above).

### Solution 43: Flatten One Level

```js
const assert = require('node:assert/strict');

function flattenOnce(nested) {
  const flat = {};
  for (const [label, value] of Object.entries(nested)) {
    if (typeof value === 'object' && value !== null) {
      for (const [innerLabel, innerValue] of Object.entries(value)) {
        flat[`${label}.${innerLabel}`] = innerValue;
      }
    } else {
      flat[label] = value;
    }
  }
  return flat;
}

assert.deepEqual(flattenOnce({ id: 7, user: { name: 'Ana', age: 30 } }), { id: 7, 'user.name': 'Ana', 'user.age': 30 });
assert.deepEqual(flattenOnce({ a: 1, b: null }), { a: 1, b: null }); // edge case: null is a plain value
assert.deepEqual(flattenOnce({}), {});
assert.deepEqual(flattenOnce({ empty: {}, x: 1 }), { x: 1 }); // additional test: an empty inner card adds nothing
assert.deepEqual(flattenOnce({ p: { x: 1 }, q: { x: 2 } }), { 'p.x': 1, 'q.x': 2 }); // same inner label, different outer
console.log('Solution 43: all tests passed');
```

**Approach:** The outer loop visits each line. If the value is an object (and not `null`, which `typeof` also calls `'object'`), a second loop visits the inner lines, and each becomes a new top-level line whose label joins the outer and inner labels with a dot. Because the label is built while the program runs, the assignment uses brackets. All other values are copied as they are.

**Dry run (the call with id and user):**

| Step | `label` | `value` is an object? | Line written | `flat` after |
|---|---|---|---|---|
| setup | | | | `{}` |
| 1 | `'id'` | no | `id: 7` | `{ id: 7 }` |
| 2 | `'user'`, inner `'name'` | yes | `'user.name': 'Ana'` | `{ id: 7, 'user.name': 'Ana' }` |
| 3 | `'user'`, inner `'age'` | yes | `'user.age': 30` | `{ id: 7, 'user.name': 'Ana', 'user.age': 30 }` |

**Time complexity:** O(n), where n is the total number of lines, outer and inner. Each line is written once.

**Space complexity:** O(n) for the flat result (the output).

**Edge cases:** An empty card gives `{}`. `null` is kept as a value. An empty inner card contributes nothing. Two different outer labels with the same inner label do not collide, thanks to the prefix.

**Additional test:** `flattenOnce({ empty: {}, x: 1 })` returns `{ x: 1 }` (also asserted above).

### Solution 44: What Changed?

```js
const assert = require('node:assert/strict');

function changedLines(before, after) {
  const changed = [];
  for (const label of Object.keys(before)) {
    if (!(label in after) || before[label] !== after[label]) {
      changed.push(label);
    }
  }
  for (const label of Object.keys(after)) {
    if (!(label in before)) {
      changed.push(label);
    }
  }
  return changed;
}

assert.deepEqual(
  changedLines({ name: 'Ana', age: 30, city: 'Lyon' }, { name: 'Ana', age: 31, email: 'a@x.com' }),
  ['age', 'city', 'email'],
);
assert.deepEqual(changedLines({ a: 1 }, { a: 1 }), []);
assert.deepEqual(changedLines({}, {}), []); // edge case: two empty cards
assert.deepEqual(changedLines({ a: undefined }, {}), ['a']); // additional test: removing a line that held undefined
assert.deepEqual(changedLines({ a: undefined }, { a: undefined }), []); // both have the line, same value
console.log('Solution 44: all tests passed');
```

**Approach:** Two passes cover the three kinds of difference. The first walks the labels of `before`: a label is reported if `after` lacks it (removed) or if the values differ (changed). The second walks the labels of `after` and reports those that `before` lacks (added). Using `in` for the existence test is what separates "removed" from "value is `undefined`".

**Dry run (the call with name, age, city and email):**

| Step | Pass | `label` | Reason | `changed` after |
|---|---|---|---|---|
| 1 | before | `'name'` | `'Ana' === 'Ana'`, no difference | `[]` |
| 2 | before | `'age'` | 30 differs from 31 | `['age']` |
| 3 | before | `'city'` | not in `after` (removed) | `['age', 'city']` |
| 4 | after | `'name'`, `'age'` | both in `before` | same |
| 5 | after | `'email'` | not in `before` (added) | `['age', 'city', 'email']` |

**Time complexity:** O(n + m), where n and m are the numbers of lines in `before` and `after`.

**Space complexity:** O(d) for the result, where d is the number of differing labels. Auxiliary space is otherwise O(1) (the label lists are temporary).

**Edge cases:** Two empty cards give `[]`. Removing a line that held `undefined` is still a change. Keeping it with the same `undefined` value is not.

**Additional test:** `changedLines({ a: undefined }, {})` returns `['a']` (also asserted above).

### Solution 45: Follow the Path

```js
const assert = require('node:assert/strict');

function getAtPath(root, path) {
  let current = root;
  for (const step of path) {
    if (current === undefined || current === null) {
      return undefined;
    }
    current = current[step];
  }
  return current;
}

const data = { users: [{ name: 'Ana' }, { name: 'Bo' }] };
assert.equal(getAtPath(data, ['users', 1, 'name']), 'Bo');
assert.equal(getAtPath({ a: { b: 1 } }, ['a', 'x', 'y']), undefined);
assert.equal(getAtPath(data, []), data); // edge case: an empty path returns the root itself
assert.equal(getAtPath({ a: null }, ['a', 'b']), undefined); // additional test: null in the middle stops the walk
assert.equal(getAtPath({ a: null }, ['a']), null); // null at the very end is a real answer
console.log('Solution 45: all tests passed');
```

**Approach:** The variable `current` is a finger that always points at "where we are now", starting at `root`. For each step, first check that the finger is on something (`undefined` and `null` have no lines), then move it with `current[step]`. Brackets are needed because each step is a value held in a variable, and one expression handles both labels (`'users'`) and indexes (`1`). When the loop finishes, the finger rests on the answer. A `null` found only at the very end is returned, because the walk did not need to read from it.

**Dry run (the path users, 1, name):**

| Step | `step` | `current` before the move | `current` after |
|---|---|---|---|
| setup | | | the whole data card |
| 1 | `'users'` | the data card | the array of two cards |
| 2 | `1` | the array | the card `{ name: 'Bo' }` |
| 3 | `'name'` | the card `{ name: 'Bo' }` | `'Bo'` |

The loop ends and `'Bo'` is returned.

**Time complexity:** O(k), where k is the length of the path. One move per step.

**Space complexity:** O(1) auxiliary. Only the `current` variable.

**Edge cases:** An empty path returns the root. A broken path returns `undefined` at the first missing step instead of throwing. A path that ends on `null` returns `null`.

**Additional test:** `getAtPath({ a: null }, ['a', 'b'])` returns `undefined` (also asserted above).

### Solution 46: Rename by Id Without Mutating

```js
const assert = require('node:assert/strict');

function renameById(items, id, newName) {
  return items.map((item) => {
    if (item.id === id) {
      return { ...item, name: newName };
    }
    return item;
  });
}

const items = [{ id: 1, name: 'Pen' }, { id: 2, name: 'Ink' }];
const result = renameById(items, 2, 'Gel');
assert.deepEqual(result, [{ id: 1, name: 'Pen' }, { id: 2, name: 'Gel' }]);
assert.deepEqual(items, [{ id: 1, name: 'Pen' }, { id: 2, name: 'Ink' }]); // the input is unchanged
assert.equal(result === items, false); // a new array
assert.equal(result[0] === items[0], true); // the untouched card is reused, not copied
assert.equal(result[1] === items[1], false); // the renamed card is a new card
assert.deepEqual(renameById([{ id: 1, name: 'Pen' }], 9, 'Gel'), [{ id: 1, name: 'Pen' }]); // edge case: no match
assert.deepEqual(renameById([], 1, 'X'), []); // an empty array
console.log('Solution 46: all tests passed');
```

**Approach:** `map` builds a new array by running the callback once per card. For the matching card the callback returns a **new** card (`{ ...item, name: newName }`: all old lines, with the new name written last). For every other card it returns `item` itself, so unchanged cards are shared between the old and new arrays and nothing is copied that did not need to be. The old array and its cards are never assigned to.

**Dry run (renaming id 2 to Gel):**

| Step | `item` | `item.id === 2` | Callback returns | New array so far |
|---|---|---|---|---|
| 1 | the Pen card | false | the same Pen card | `[Pen]` |
| 2 | the Ink card | true | a new card `{ id: 2, name: 'Gel' }` | `[Pen, Gel]` |

**Time complexity:** O(n), where n is the number of cards, plus the cost of copying one card.

**Space complexity:** O(n) for the new array (the output), plus one new card.

**Edge cases:** An id that is not found returns a new array with all the same cards. An empty array gives an empty array. Sharing unchanged cards is safe only as long as nobody mutates them later, which is a trade-off of this style.

**Additional test:** `renameById([{ id: 1, name: 'Pen' }], 9, 'Gel')` returns `[{ id: 1, name: 'Pen' }]` (also asserted above).

### Solution 47: Gradebook Summary

```js
const assert = require('node:assert/strict');

function summarizeGrades(students) {
  if (students.length === 0) {
    return { count: 0, average: 0, best: null, passing: [] };
  }
  let sum = 0;
  let bestStudent = students[0];
  const passing = [];
  for (const student of students) {
    sum += student.grade;
    if (student.grade > bestStudent.grade) {
      bestStudent = student;
    }
    if (student.grade >= 60) {
      passing.push(student.name);
    }
  }
  return {
    count: students.length,
    average: sum / students.length,
    best: bestStudent.name,
    passing,
  };
}

assert.deepEqual(
  summarizeGrades([{ name: 'Ana', grade: 90 }, { name: 'Bo', grade: 50 }, { name: 'Cy', grade: 70 }]),
  { count: 3, average: 70, best: 'Ana', passing: ['Ana', 'Cy'] },
);
assert.deepEqual(summarizeGrades([]), { count: 0, average: 0, best: null, passing: [] }); // edge case: nobody
assert.equal(summarizeGrades([{ name: 'A', grade: 80 }, { name: 'B', grade: 80 }]).best, 'A'); // additional test: a tie keeps the first
assert.equal(summarizeGrades([{ name: 'A', grade: 80 }, { name: 'B', grade: 81 }]).average, 80.5);
assert.deepEqual(summarizeGrades([{ name: 'Lo', grade: 59 }]).passing, []); // 59 is below the pass mark
console.log('Solution 47: all tests passed');
```

**Approach:** Instead of four separate loops (count, sum, best, passing) there is one loop that updates three running results: the sum, the best student so far (a card, as in the cheapest-product worked example) and the passing names. The count is just `students.length`. The best student is replaced only when a grade is **strictly greater**, so a tie keeps the earlier student. The empty list is handled first so that we never divide by zero.

**Dry run (the call with Ana 90, Bo 50 and Cy 70):**

| Step | `student` | `sum` | `bestStudent` | `passing` |
|---|---|---|---|---|
| setup | | 0 | Ana (90) | `[]` |
| 1 | Ana | 90 | Ana (`90 > 90` is false) | `['Ana']` |
| 2 | Bo | 140 | Ana | `['Ana']` (50 is below 60) |
| 3 | Cy | 210 | Ana | `['Ana', 'Cy']` |

After the loop: `average` is `210 / 3`, which is 70.

**Time complexity:** O(n), where n is the number of students. A single pass.

**Space complexity:** O(p) for the `passing` array, where p is the number of passing students. Auxiliary space is otherwise O(1).

**Edge cases:** An empty list returns the fixed empty summary. Ties keep the first student. A grade of 59 does not pass, and 60 does.

**Additional test:** `summarizeGrades([{ name: 'A', grade: 80 }, { name: 'B', grade: 80 }]).best` is `'A'` (also asserted above).

### Solution 48: Walk a Chain of Cards

```js
const assert = require('node:assert/strict');

function chainToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const chain = { value: 1, next: { value: 2, next: { value: 3, next: null } } };
assert.deepEqual(chainToArray(chain), [1, 2, 3]);
assert.deepEqual(chainToArray(null), []); // edge case: an empty chain
assert.deepEqual(chainToArray({ value: 'only', next: null }), ['only']); // additional test: one card
assert.deepEqual(chainToArray({ value: 0, next: { value: null, next: null } }), [0, null]); // falsy values are values too
assert.equal(chain.next.next.next, null); // the chain itself was not changed
console.log('Solution 48: all tests passed');
```

**Approach:** The variable `current` is a finger on the card being looked at. While the finger is on a real card (`!== null`), record its `value` and move the finger along the arrow with `current = current.next`. After the last card, `current` becomes `null` and the loop ends. Testing `current !== null` rather than `current.value` matters: a card holding `0` or `null` as its value is still a card.

**Dry run (the chain 1, 2, 3):**

| Step | `current` | `values` after the push | `current` after the move |
|---|---|---|---|
| setup | the card holding 1 | `[]` | |
| 1 | the card holding 1 | `[1]` | the card holding 2 |
| 2 | the card holding 2 | `[1, 2]` | the card holding 3 |
| 3 | the card holding 3 | `[1, 2, 3]` | `null` |

`current` is `null`, so the loop stops.

**Time complexity:** O(n), where n is the number of cards in the chain. One step per card.

**Space complexity:** O(n) for the returned array. Auxiliary space is O(1) (the finger).

**Edge cases:** `null` gives `[]`. A one-card chain gives one value. Values such as `0` and `null` are recorded. If a chain ever pointed back to an earlier card the loop would never end, which the constraints rule out.

**Additional test:** `chainToArray({ value: 'only', next: null })` returns `['only']` (also asserted above).

### Solution 49: A Shopping Cart Object

```js
const assert = require('node:assert/strict');

function makeCart() {
  return {
    items: [],
    add(name, price, quantity) {
      this.items.push({ name, price, quantity });
    },
    itemCount() {
      let count = 0;
      for (const item of this.items) {
        count += item.quantity;
      }
      return count;
    },
    total() {
      let sum = 0;
      for (const { price, quantity } of this.items) {
        sum += price * quantity;
      }
      return sum;
    },
    summary() {
      return `${this.itemCount()} items, total ${this.total()}`;
    },
  };
}

const cart = makeCart();
cart.add('Pen', 2, 3);
cart.add('Ink', 5, 1);
assert.equal(cart.summary(), '4 items, total 11');
assert.equal(cart.itemCount(), 4);
assert.equal(cart.total(), 11);
assert.equal(makeCart().summary(), '0 items, total 0'); // edge case: an empty cart
const other = makeCart(); // additional test: carts are independent and halves add exactly
other.add('Gum', 0.5, 4);
assert.equal(other.total(), 2);
assert.equal(cart.items.length, 2);
console.log('Solution 49: all tests passed');
```

**Approach:** The cart's data is its `items` array, and every method reaches it through `this.items`. `add` pushes a small card (shorthand properties `name, price, quantity`). `itemCount` and `total` are two ordinary loops with a running sum each (the second unpacks `price` and `quantity` in the loop head). `summary` needs no loop of its own: it calls the other two methods **through `this`**, so it always agrees with them. Each `makeCart()` call creates a new `items` array, so carts do not share items.

**Dry run (Pen 2 times 3, then Ink 5 times 1):**

| Step | Call | `this.items` | Result |
|---|---|---|---|
| 1 | `cart.add('Pen', 2, 3)` | one card | |
| 2 | `cart.add('Ink', 5, 1)` | two cards | |
| 3 | `cart.itemCount()` adds 3 and 1 | two cards | 4 |
| 4 | `cart.total()` adds `2 * 3` and `5 * 1` (6 and 5) | two cards | 11 |
| 5 | `cart.summary()` | two cards | `'4 items, total 11'` |

**Time complexity:** `add` is O(1). `itemCount`, `total` and `summary` are O(n), where n is the number of item cards in the cart.

**Space complexity:** O(n) to store the n item cards. The methods use O(1) auxiliary space.

**Edge cases:** An empty cart summarises as `'0 items, total 0'`. Decimals that are halves add exactly. Two carts keep separate item lists.

**Additional test:** one cart with 4 gums at 0.5 has a total of `2` (also asserted above).

### Solution 50: The Library Desk

```js
const assert = require('node:assert/strict');

function borrowBook(library, title, member) {
  let book = null;
  let held = 0;
  for (const candidate of library.books) {
    if (candidate.title === title) {
      book = candidate;
    }
    if (candidate.borrowedBy === member) {
      held += 1;
    }
  }
  if (book === null) {
    return 'no such book';
  }
  if (book.borrowedBy !== null) {
    return 'already borrowed';
  }
  if (held >= 2) {
    return 'limit reached';
  }
  book.borrowedBy = member;
  return 'ok';
}

function makeLibrary() {
  return {
    books: [
      { title: 'Dune', borrowedBy: null },
      { title: 'Emma', borrowedBy: 'Ana' },
      { title: 'Ulysses', borrowedBy: 'Bo' },
      { title: 'Hamlet', borrowedBy: 'Bo' },
      { title: 'Walden', borrowedBy: null },
    ],
  };
}

const lib = makeLibrary();
assert.equal(borrowBook(lib, 'Dune', 'Cy'), 'ok');
assert.equal(lib.books[0].borrowedBy, 'Cy'); // only a successful borrow changes the library
assert.equal(borrowBook(lib, 'Emma', 'Cy'), 'already borrowed');
assert.equal(borrowBook(lib, 'Zed', 'Cy'), 'no such book');
assert.equal(borrowBook(lib, 'Walden', 'Bo'), 'limit reached'); // Bo already holds two books
assert.equal(lib.books[4].borrowedBy, null); // a refused request changes nothing
assert.equal(borrowBook(lib, 'Emma', 'Bo'), 'already borrowed'); // the rule order: borrowed comes before limit
assert.equal(borrowBook({ books: [] }, 'Dune', 'Cy'), 'no such book'); // edge case: an empty library
console.log('Solution 50: all tests passed');
```

**Approach:** One loop collects the two facts the rules need: the book with the requested title (`book`) and how many books the member already holds (`held`). After the loop the rules are checked in the required order, each with an early `return`, so only a request that passes all three reaches the line that changes `book.borrowedBy`. Because `book` is the actual card from the array, assigning to it updates the library itself.

**Dry run (Bo asks for Walden):**

| Step | `candidate` | title matches? | `borrowedBy` is Bo? | `book` | `held` |
|---|---|---|---|---|---|
| setup | | | | `null` | 0 |
| 1 | Dune | no | no (`null`) | `null` | 0 |
| 2 | Emma | no | no (Ana) | `null` | 0 |
| 3 | Ulysses | no | yes | `null` | 1 |
| 4 | Hamlet | no | yes | `null` | 2 |
| 5 | Walden | yes | no (`null`) | Walden card | 2 |

After the loop: the book exists, it is not borrowed, and `held` is 2, so the result is `'limit reached'` and nothing changes.

**Time complexity:** O(n), where n is the number of books. One pass, with a few O(1) checks afterwards.

**Space complexity:** O(1) auxiliary. Two variables.

**Edge cases:** An empty library gives `'no such book'`. The order of the checks decides the message when several rules fail at once. A member with exactly 1 book can still borrow, since the limit is reached at 2.

**Additional test:** `borrowBook(lib, 'Emma', 'Bo')` is `'already borrowed'` even though Bo is at the limit (also asserted above).

