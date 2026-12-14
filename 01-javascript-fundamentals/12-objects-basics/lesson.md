# Objects and Object Properties

> **Phase 1 · Topic 12 of 14 · Level 1 · Estimated time: 10 hours**
> **Prerequisites:** [Arrays and Array Operations](../11-arrays-basics/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

So far a variable held one value, and an array held a numbered row of values. Real things have several facts that each mean something different: a person has a name, an age and an email. In an array, `['Maya', 30, 'maya@example.com']`, every reader must remember that position 1 is the age. An **object** puts a **label** on every fact instead: `person.name`, `person.age`, `person.email`.

You will meet objects everywhere:

- **In real programs.** A user profile, a cart item, a game character and a settings screen are all objects. When a website asks a server for data, the answer arrives as text called **JSON** (this lesson's last idea), which turns straight into objects and arrays.
- **In data structures and algorithms (DSA).** A linked-list node is an object with a `value` and a `next`, and a tree node has a `value`, a `left` and a `right`. Interview inputs are often arrays of objects such as `[{ id: 1, score: 90 }]`. Later topics use objects as dictionaries.
- **In debugging.** Many beginner bugs come from one idea: an object is reached through an arrow (a **reference**), so two names can point at the same object. Drawing the arrow, as this lesson does, makes those bugs visible.

## B. Prerequisites

You should be comfortable with:

- Variables, `const` and `let`: [Values and Variables](../01-values-and-variables/lesson.md).
- `undefined` and `null`, and `typeof`: [Primitive Data Types](../02-primitive-data-types/lesson.md).
- `??` (the "use this if the left side is missing" operator): [Operators](../04-operators/lesson.md).
- Template literals: [Strings and Template Literals](../05-strings-and-template-literals/lesson.md).
- `if`, `for` and `for...of` loops: [Conditionals](../06-conditionals/lesson.md), [Loops](../07-loops/lesson.md).
- Functions with parameters and `return`: [Functions](../09-functions/lesson.md), and arrow functions: [Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md).
- Arrays, `push`, indexing, `.length`, `map`, `filter` and `forEach`: [Arrays and Array Operations](../11-arrays-basics/lesson.md).

## C. Explanation from zero

### C1. Facts that belong together: the contact card

Picture a paper contact card from an address book:

```text
+---------------------------+
| name:   Maya Lopez        |
| age:    30                |
| phone:  555-0101          |
+---------------------------+
```

Every line has a **label** on the left and a **value** on the right. You find a fact by reading its label, not by counting lines. An **object** is exactly this card. Each line is a **property**. The label is the property's **key** (or name), and the answer next to it is its **value**. A box of cards, like an address book, is an array of objects.

### C2. Writing a card in code

```js
const contact = { name: 'Maya Lopez', age: 30, phone: '555-0101' };
```

The curly braces `{ }` hold the card. Each line is `label: value`, and commas separate the lines. Code that writes an object straight into the program is called an **object literal**, just as `42` is a number literal.

### C3. Where the card lives: the memory picture

A number or a boolean is small, so the variable's box holds it directly. A card can be large, so the computer keeps it somewhere else in memory (picture a shelf), and the variable's box holds a **reference**: a note saying "the card is over there".

```text
 variable          the shelf (memory)
+---------+        +-------------------------+
| contact |------> | name:  'Maya Lopez'     |
+---------+        | age:   30               |
                   | phone: '555-0101'       |
                   +-------------------------+
```

You never follow the arrow by hand. Writing `contact.age` means "go to the card that `contact` points at and read its `age` line". Arrays work the same way (an array is a special kind of object). Section C9 returns to this arrow.

### C4. Reading a field: dot and brackets

There are two ways to say which line you want:

```js
console.log(contact.name);      // dot: the label is written right here
const wanted = 'phone';
console.log(contact[wanted]);   // brackets: the label is the value inside a variable
console.log(contact['age']);    // brackets with a quoted label: the same as contact.age
```

Use the **dot** when you know the label while writing the code. Use **brackets** when the label is stored in a variable, or when it contains a space or hyphen that a dot cannot handle (`card['home phone']`). The brackets hold an expression that is worked out first, so `contact[wanted]` becomes `contact['phone']`. Writing `contact.wanted` instead would look for a line literally labelled `wanted`.

Reading a label that does not exist is not an error: it gives `undefined`. The operator `in` asks directly: `'email' in contact` is `true` or `false`. This differs from reading `undefined`, because a line can exist and hold `undefined`.

### C5. Changing the card: change, add and delete

```js
contact.age = 31;                    // the label exists: its value is replaced
contact.email = 'maya@example.com';  // the label is new: a line is added
delete contact.phone;                // the whole line is removed
```

Change and add use the same syntax, so a typo in a label quietly **adds a new line** instead of changing the old one. `delete` removes the label together with its value (setting a value to `undefined` leaves the label in place).

`const contact = {...}` seals the **note** (the variable always points at this card), not the **card**. You can still write on the card. What `const` forbids is `contact = somethingElse;`.

### C6. Cards inside cards, and lists of cards

A value can be anything: a number, a string, an array, even another object.

```text
 user          +-------------------------+
+----+         | name:    'Maya'         |
| *--+-------> | address: *--------------+------> +---------------+
+----+         | tags:    *-----+        |        | city: 'Lyon'  |
               +----------------+--------+        | zip:  '69001' |
                                |                 +---------------+
                                +------> [ 'friend', 'work' ]
```

Read `user.address.city` from left to right: follow `user` to the card, follow its `address` arrow to the inner card, read `city`. Each dot is one step along an arrow. `user.tags[1]` follows the `tags` arrow to the array and takes index 1, which is `'work'`. A list of cards is an array of objects, so `contacts[2].name` means "item 2 of the array, then its `name` line".

If one step lands on `undefined`, the next dot has nothing to read and JavaScript stops with `TypeError: Cannot read properties of undefined`. **Optional chaining**, `?.`, is the safe step: `user.address?.city` gives `undefined` instead of an error when `address` is missing, and `user.address?.city ?? 'unknown'` supplies a fallback.

### C7. Looking at every line of a card

Three built-in helpers turn an object into arrays you already know how to loop over:

- `Object.keys(card)` returns an array of the labels.
- `Object.values(card)` returns an array of the values.
- `Object.entries(card)` returns an array of `[label, value]` pairs, each pair a two-item array.

There are two loops to choose from. `for (const label in card)` gives each **label** in turn (read the value with `card[label]`). `for (const [label, value] of Object.entries(card))` gives both at once. The square brackets on the left are **array destructuring**: `const [label, value] = pair;` unpacks a two-item array into two variables. A plain object is not a list, so `for (const x of card)` is an error; always go through `Object.entries`, `Object.keys` or `Object.values` when you use `for...of`.

Labels are always strings (`{ 1: 'a' }` has the label `'1'`). They come out in the order they were added, except that whole-number labels come first, in numeric order.

### C8. Methods: a card that can do things

A value may also be a function. A function stored in an object is called a **method**:

```js
const wallet = {
  balance: 50,
  deposit(amount) {
    this.balance = this.balance + amount;
  },
};
wallet.deposit(25);
```

Inside a method, `this` means **the object the method was called on**, the thing to the left of the dot in the call. In `wallet.deposit(25)` that is `wallet`, so `this.balance` is `wallet.balance`. Using `this` instead of the variable's name lets the same method serve any object built from the same recipe. Write methods in the short form `name(parameters) { ... }`. An arrow function does not get its own `this`, so an arrow method such as `deposit: (amount) => {...}` cannot use `this.balance`.

### C9. Two names, one card, and how to copy

Assigning an object to a second variable copies the **arrow**, not the card:

```text
 a  -----+
         +-----> +--------------+
 b  -----+       | name: 'Ana'  |
                 +--------------+
```

`b.name = 'Bea'` changes the one card, so `a.name` also reads `'Bea'`. The comparison `a === b` asks "are they the same card?", not "do the cards say the same thing?". Two separate cards with identical lines are **not** `===`.

To make a second, independent card, **spread** the first one: `const copy = { ...original };`. The three dots mean "write every line of `original` here", so the braces make a new card holding the same lines. Add or override lines after it: `{ ...original, age: 31 }`. This is a **shallow copy**: lines whose values are other objects or arrays are copied as arrows, so the inner cards are still shared. Deep copies come later in [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).

### C10. Shorthand and destructuring

When a variable has the same name as the label you want, you may write the name once. This is **shorthand property** syntax:

```js
const name = 'Maya';
const age = 30;
const card = { name, age };   // the same as { name: name, age: age }
```

**Destructuring** is the reverse: unpack several lines into variables in one statement.

```js
const { name, age } = card;               // new variables name and age
const { name: fullName } = card;          // rename: the variable is called fullName
const { city = 'unknown' } = card;        // default, used when the line is missing
```

It also works in a parameter list, `function greet({ name, age }) { ... }`, and in a loop head, `for (const { name } of contacts)`.

### C11. JSON: a card written as text

Programs save objects to files and send them across the internet as **text**. The standard format is **JSON** (JavaScript Object Notation). `JSON.stringify(value)` turns a value into a JSON string, and `JSON.parse(text)` turns the text back into brand-new objects and arrays. JSON is stricter than an object literal: labels and strings use double quotes, and functions and `undefined` values are dropped. A parsed card is a new object, so it is never `===` to the one you stringified.

## D. Syntax and rules

| You write | It means |
|---|---|
| `{ name: 'Maya', age: 30 }` | an object literal with two properties |
| `card.name` / `card[label]` | read a value by label: written label / label held in a variable |
| `card.age = 31;` | change a value, or add the line if the label is new |
| `delete card.phone;` | remove the line |
| `'age' in card` | `true` if the label exists, even when its value is `undefined` |
| `card.address?.city` | read `city`, or give `undefined` if `address` is `undefined` or `null` |
| `Object.keys(card)`, `Object.values(card)`, `Object.entries(card)` | arrays of labels, values, or `[label, value]` pairs |
| `for (const label in card)` | loop over the labels of an object |
| `{ ...card }` | a shallow copy; `{ ...card, age: 31 }` copies, then overrides |
| `const { name, age = 0 } = card;` | destructuring with a default |
| `JSON.stringify(card)` / `JSON.parse(text)` | object to text / text to object |

The first line, character by character: `const contact = { name: 'Maya', age: 30 };`

- `{` opens the card and `}` closes it. The `;` ends the statement, as always.
- `name` is a label. Labels follow the naming rules you know and need no quotes. A label with a space or hyphen needs quotes: `{ 'home phone': '555-0101' }`.
- `:` separates a label from its value. `'Maya'` is the value (a string literal). `,` separates one line from the next, and a comma after the last line is allowed.

Rules, each with its reason:

1. **Labels are strings**, so `card[1]` and `card['1']` read the same line.
2. **A missing label reads as `undefined`.** Check for it before arithmetic, because `undefined + 1` is `NaN`.
3. **Brackets when the label is in a variable.** A dot always means the literal text after it.
4. **`const` freezes the variable, not the object.** The arrow never changes, the card may.
5. **Assigning an object copies the arrow.** Spread (`{ ...card }`) makes a shallow copy instead.
6. **`===` on objects asks about identity**, so compare the lines you care about.
7. **Guard long chains** with `?.`, because a dot after `undefined` throws.
8. **In a method, `this` is the object left of the dot.** Use the short method form, not an arrow.

## E. Code examples

### Example 1: Make a card, read it, change it

**Problem.** Create a contact card, read a line with a dot and with a variable, change a line, add one, delete one, and see what a missing label gives.

**Plan.** Write the literal. Read `contact.name`, then `contact[label]`. Assign to `age` and `email`, `delete` the phone, print the card, read `nickname`, then ask `in`.

**Code and verified output.**

```js
const contact = {
  name: 'Maya Lopez',
  age: 30,
  phone: '555-0101',
};

console.log(contact.name);
const label = 'phone';
console.log(contact[label]);

contact.age = 31;
contact.email = 'maya@example.com';
delete contact.phone;

console.log(contact);
console.log(contact.nickname);
console.log('email' in contact, 'phone' in contact);
```

```output
Maya Lopez
555-0101
{ name: 'Maya Lopez', age: 31, email: 'maya@example.com' }
undefined
true false
```

**Line-by-line explanation.**

1. The literal has three lines. `const` means the variable `contact` will always point at this card.
2. `contact.name` follows the arrow and reads `name`, so `Maya Lopez` is printed.
3. `contact[label]` first works out `label` (`'phone'`), then reads `contact['phone']`.
4. `contact.age = 31;` replaces the old value. `contact.email = ...` adds a new line, and `delete contact.phone;` removes one. `const` did not get in the way because the variable never changed.
5. `console.log(contact)` shows the card as it is now: the phone is gone and the email is last, because new lines are added at the end.
6. `contact.nickname` has no such line, so the answer is `undefined` with no error. `'email' in contact` is `true` and `'phone' in contact` is `false`.

### Example 2: Cards inside cards, in an array

**Problem.** An address book has three people. Some have an address, and one has no address at all. Print each name with a zip code (or `no zip`) and the number of tags, without crashing.

**Plan.** Make an array of objects. Read deep values with dots and `[ ]`. In a `for...of` loop, read `person.address?.zip` and use `??` for the fallback.

**Code and verified output.**

```js
const contacts = [
  { name: 'Maya', address: { city: 'Lyon', zip: '69001' }, tags: ['friend', 'work'] },
  { name: 'Omar', address: { city: 'Cairo' }, tags: [] },
  { name: 'Lena', tags: ['family'] },
];

console.log(contacts[0].address.city);
console.log(contacts[0].tags[1]);

for (const person of contacts) {
  const zip = person.address?.zip ?? 'no zip';
  console.log(person.name + ': ' + zip + ', tags: ' + person.tags.length);
}
console.log(contacts[2].address?.city);
```

```output
Lyon
work
Maya: 69001, tags: 2
Omar: no zip, tags: 0
Lena: no zip, tags: 1
undefined
```

**Line-by-line explanation.**

1. `contacts[0]` is Maya's card, `.address` is the inner card and `.city` is `'Lyon'`.
2. `contacts[0].tags[1]` follows `tags` to the array and takes index 1.
3. `for (const person of contacts)` gives each card in turn, because `contacts` is an array.
4. `person.address?.zip` is `'69001'` for Maya. Omar has an address but no zip, so the result is `undefined`, and `??` replaces it with `'no zip'`. Lena has no address, and `?.` stops there instead of crashing.
5. `person.tags.length` is the length of the inner array.
6. The last line reads `contacts[2].address?.city`. Lena has no address, so the chain stops and `undefined` is printed (the trace is in Dry run 3).

### Example 3: Keys, values and entries

**Problem.** A record holds marks per subject. Show its labels, values and pairs, add the marks up with `for...in`, and print each pair with `for...of`.

**Plan.** `Object.keys`, `Object.values`, `Object.entries` first. Then `for...in` with a running total. Then `for...of` over the entries with `[subject, mark]`.

**Code and verified output.**

```js
const marks = { math: 90, art: 72, music: 85 };

console.log(Object.keys(marks));
console.log(Object.values(marks));
console.log(Object.entries(marks));

let total = 0;
for (const subject in marks) {
  total += marks[subject];
}
console.log('total', total);

for (const [subject, mark] of Object.entries(marks)) {
  console.log(subject + ' -> ' + mark);
}
```

```output
[ 'math', 'art', 'music' ]
[ 90, 72, 85 ]
[ [ 'math', 90 ], [ 'art', 72 ], [ 'music', 85 ] ]
total 247
math -> 90
art -> 72
music -> 85
```

**Line-by-line explanation.**

1. The three helpers each return an ordinary array, and `entries` returns an array of two-item arrays.
2. `let total = 0;` is a running total (an accumulator), the same pattern as summing an array.
3. `for (const subject in marks)` gives `'math'`, then `'art'`, then `'music'`. Only the label arrives, so `marks[subject]` (brackets, because the label is in a variable) reads the mark. A dot would look for a line called `subject`.
4. `for (const [subject, mark] of Object.entries(marks))` receives a pair each time, and `[subject, mark]` unpacks it into two variables.

### Example 4: Methods, two names and a copy

**Problem.** Build a wallet whose methods change and describe itself. Then show that a second variable shares the same wallet, and that spreading makes an independent card.

**Plan.** Methods use `this.balance`. Assign `sameWallet = wallet` and compare with `===`. Then use a plain card, one alias and one spread copy, and change each.

**Code and verified output.**

```js
const wallet = {
  owner: 'Sam',
  balance: 50,
  deposit(amount) {
    this.balance = this.balance + amount;
  },
  describe() {
    return this.owner + ' has ' + this.balance;
  },
};

wallet.deposit(25);
console.log(wallet.describe());

const sameWallet = wallet;
sameWallet.deposit(5);
console.log(wallet.balance, sameWallet === wallet);

const card = { name: 'Ana', age: 30 };
const alias = card;
const copy = { ...card };
alias.age = 31;
copy.name = 'Bea';
console.log(card);
console.log(copy);
console.log(card === alias, card === copy);
```

```output
Sam has 75
80 true
{ name: 'Ana', age: 31 }
{ name: 'Bea', age: 30 }
true false
```

**Line-by-line explanation.**

1. `deposit(amount) { ... }` is a method. When `wallet.deposit(25)` runs, `this` is `wallet`, so the line adds 25 to `wallet.balance` (50 becomes 75).
2. `describe()` returns a string built from `this.owner` and `this.balance`, so `Sam has 75` is printed.
3. `const sameWallet = wallet;` copies the arrow. `sameWallet.deposit(5)` therefore changes the one wallet (75 becomes 80), and `sameWallet === wallet` is `true`.
4. `alias` points at the same card as `card`, so `alias.age = 31` shows up in `card`. `{ ...card }` creates a second card, so `copy.name = 'Bea'` leaves `card` alone, and `card === copy` is `false`.

### Example 5: Shorthand, destructuring and JSON

**Problem.** Build a card from two variables with shorthand, unpack it with a default, turn it into JSON text, and read the text back.

**Plan.** `{ name, age }`, then `const { name: cardName, age: cardAge, city = 'unknown' } = card`. Stringify, check `typeof`, parse, and compare the objects. Finish by showing what JSON leaves out.

**Code and verified output.**

```js
const name = 'Maya';
const age = 30;
const card = { name, age };

const { name: cardName, age: cardAge, city = 'unknown' } = card;
console.log(cardName, cardAge, city);

const text = JSON.stringify(card);
console.log(text);
console.log(typeof text);

const back = JSON.parse(text);
console.log(back.age + 1, back === card);
console.log(JSON.stringify({ a: 1, b: [true, null], c: undefined, d() {} }));
```

```output
Maya 30 unknown
{"name":"Maya","age":30}
string
31 false
{"a":1,"b":[true,null]}
```

**Line-by-line explanation.**

1. `{ name, age }` is the shorthand for `{ name: name, age: age }`.
2. In the destructuring line, `name: cardName` reads the `name` line into a variable called `cardName` (renaming avoids clashing with the existing `name`). `city = 'unknown'` is a default, used because `card` has no `city` line.
3. `JSON.stringify(card)` gives a string with double quotes and no spaces. `typeof text` is `'string'`, so `text.age` would not work.
4. `JSON.parse(text)` builds a brand-new object, so `back === card` is `false`.
5. In the last line the `c` line (value `undefined`) and the `d` method are silently dropped. JSON can only hold strings, numbers, booleans, `null`, arrays and objects.

## F. Manual dry runs

### Dry run 1: Two names, one card

```js
const a = { score: 1 };
const b = a;
const c = { score: a.score };
b.score = 5;
c.score = 9;
```

| Step | After this line | `a` points at | `b` points at | `c` points at | card 1 `score` | card 2 `score` |
|---|---|---|---|---|---|---|
| 1 | `const a = { score: 1 };` | card 1 | (not made yet) | (not made yet) | 1 | (no card 2) |
| 2 | `const b = a;` | card 1 | card 1 | (not made yet) | 1 | (no card 2) |
| 3 | `const c = { score: a.score };` | card 1 | card 1 | card 2 | 1 | 1 |
| 4 | `b.score = 5;` | card 1 | card 1 | card 2 | **5** | 1 |
| 5 | `c.score = 9;` | card 1 | card 1 | card 2 | 5 | **9** |

Step 3 builds a new card and copies only the **number** 1 into it. So at the end `a.score` is `5` (it is card 1, which `b` changed) and `c.score` is `9`.

### Dry run 2: Adding up a record with `for...in`

Using Example 3: `marks` is `{ math: 90, art: 72, music: 85 }`.

| Step | `subject` | `marks[subject]` | `total` after the line |
|---|---|---|---|
| setup | (not set) | | 0 |
| 1 | `'math'` | 90 | 90 |
| 2 | `'art'` | 72 | 162 |
| 3 | `'music'` | 85 | 247 |

There are no more labels, so the loop ends and `total` is `247`.

### Dry run 3: Following a chain, with and without `?.`

Using Example 2, evaluate `contacts[2].address?.city`:

| Piece worked out | Result |
|---|---|
| `contacts` | the array of three cards |
| `contacts[2]` | Lena's card, `{ name: 'Lena', tags: ['family'] }` |
| `contacts[2].address` | `undefined`, because Lena's card has no `address` line |
| `...address?.city` | the left side is `undefined`, so `?.` stops and the whole chain is `undefined` |

Without the question mark, the last step would try `undefined.city` and stop the program with `TypeError: Cannot read properties of undefined (reading 'city')`.

## G. Common mistakes

### Mistake 1: A misspelt label reads `undefined`

**What you will see.** Strange text such as `Hello undefined`, or `NaN` from arithmetic.

```js
const person = { firstName: 'Maya' };
console.log('Hello ' + person.firstname);
```

```output
Hello undefined
```

**Why.** The card has `firstName` but the code asked for `firstname`. Capital letters matter, and a missing line is `undefined`, not an error. Assigning to `person.firstname` would silently **add** a second line.

**Fix.** Copy the label exactly. When a value is unexpectedly `undefined`, print the card with `console.log(person)` and compare the labels.

### Mistake 2: Dot where brackets are needed

**What you will see.** `undefined`, even though the line exists.

```js
const card = { colour: 'red' };
const label = 'colour';
console.log(card.label);
console.log(card[label]);
```

```output
undefined
red
```

**Why.** `card.label` looks for a line literally labelled `label`. Brackets work out the variable first.

**Fix.** Use `card[label]` whenever the label is held in a variable or a parameter.

### Mistake 3: Reading a property of `undefined`

**What you will see.**

```text
TypeError: Cannot read properties of undefined (reading 'city')
```

**Why.** The middle step, `user.address`, was `undefined`, and a dot after `undefined` has nothing to read. The error names the property it was reading (`city`); the missing object is the step just before it.

**Fix.** Check the data with `console.log(user)`, then guard the chain: `user.address?.city ?? 'unknown'`.

### Mistake 4: Believing `const copy = original` makes a copy

**What you will see.** Changing "the copy" changes the original.

```js
const original = { score: 1 };
const copy = original;
copy.score = 99;
console.log(original.score);
```

```output
99
```

**Why.** Assignment copies the arrow, so there is only one card, and `const` does not protect it.

**Fix.** Make a new card: `const copy = { ...original };`. Inner objects are still shared by this shallow copy.

### Mistake 5: Comparing objects with `===`

**What you will see.** Two cards that look identical are "not equal".

```js
console.log({ x: 1 } === { x: 1 });
const p = { x: 1 };
const q = p;
console.log(p === q);
```

```output
false
true
```

**Why.** `===` on objects asks "same card?", and two separately written literals are two cards.

**Fix.** Compare the lines you care about: `a.x === b.x`.

### Mistake 6: Using `for...of` on a plain object

**What you will see.**

```text
TypeError: card is not iterable
```

**Why.** `for...of` walks a list, and a card is not a list.

**Fix.** Loop over `Object.keys(card)`, `Object.values(card)` or `Object.entries(card)`, or use `for...in` to get the labels.

### Mistake 7: Joining an object into a string

**What you will see.** The unhelpful text `[object Object]`.

```js
const card = { name: 'Ana' };
console.log('Card: ' + card);
console.log('Card:', card);
console.log('Card: ' + JSON.stringify(card));
```

```output
Card: [object Object]
Card: { name: 'Ana' }
Card: {"name":"Ana"}
```

**Why.** `+` with a string turns the object into text, and the default text for any object is `[object Object]`.

**Fix.** Print a field (`card.name`), pass the object as its own argument to `console.log`, or use `JSON.stringify`.

### Mistake 8: An arrow function as a method that uses `this`

**What you will see.** The counter never counts, with no error message.

```js
const counter = {
  count: 0,
  increment: () => {
    this.count = this.count + 1; // WRONG: this is not counter here
  },
};
```

**Why.** An arrow function has no `this` of its own, so `this` is not the `counter` card.

**Fix.** Use the method form: `increment() { this.count = this.count + 1; }`.

## H. Guided exercises

### Guided exercise 1: Predict, then run

Work out what this prints before you run it. Draw the arrows after each line.

```js
const original = { name: 'Ana', tags: ['a'] };
const alias = original;
const copy = { ...original };
alias.name = 'Bea';
copy.tags.push('b');
console.log(original.name, copy.name);
console.log(original.tags.length, original.tags === copy.tags);
```

<details><summary>Check your answer</summary>

It prints `Bea Ana`, then `2 true`.

- `alias` and `original` are the same card, so `alias.name = 'Bea'` changes `original.name`.
- `copy` is a new card, so `copy.name` is still `'Ana'`.
- But the spread copied the `tags` **arrow**, not the array, so `copy.tags` and `original.tags` are one array. The `push('b')` makes its length 2 and `===` on the two is `true`. A shallow copy only separates the top-level lines.

</details>

### Guided exercise 2: A safe address line

Write `cityOf(user)` that returns the user's city, or `'unknown'` when the user has no address or the address has no city. Do not let it crash for `{ name: 'Lena' }`.

<details><summary>Check your answer</summary>

```js
function cityOf(user) {
  return user.address?.city ?? 'unknown';
}
```

`user.address?.city` is `undefined` if the address or its city is missing, and `??` replaces that with `'unknown'`. For `{ name: 'Lena' }` it returns `'unknown'`; for `{ address: { city: 'Lyon' } }` it returns `'Lyon'`.

</details>

### Guided exercise 3: Loop over a record

Write `countNumbers(record)` that returns how many values in the record are numbers (use `typeof value === 'number'`). For `{ a: 1, b: 'x', c: 3 }` it should return `2`.

<details><summary>Check your answer</summary>

```js
function countNumbers(record) {
  let count = 0;
  for (const value of Object.values(record)) {
    if (typeof value === 'number') {
      count += 1;
    }
  }
  return count;
}
```

`Object.values` turns the record into an array of values, so the ordinary `for...of` works. Looping over the object itself with `for...of` would throw `TypeError: record is not iterable`.

</details>

### Guided exercise 4: Array or object?

For each case choose an array, an object, or an array of objects, and say why: (1) the names of the seven weekdays in order; (2) one person's name, age and email; (3) a class of 30 students, each with a name and a grade.

<details><summary>Check your answer</summary>

1. **Array.** The items are the same kind of thing, in an order, found by position.
2. **Object.** Each fact means something different, so each needs a label.
3. **Array of objects.** Many items of one kind (array), each with labelled facts (object): `students[0].grade`.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They go from writing and reading a card to changing it, nesting, looping, copying, methods, destructuring and JSON, and end with small applications.

Suggested pacing: **problems 1-10** after sections C to E (draw the card and its arrow on paper each time); **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** over two sittings; then a few of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can write an object literal with three properties and draw the card and the variable's arrow.
- [ ] I can read a property with a dot and with brackets, and say when each is needed.
- [ ] I can change, add and delete a property, and explain why `const` still allows it.
- [ ] I can predict what a missing property gives (`undefined`) and test for it with `in` or `=== undefined`.
- [ ] I can read and change values inside nested objects and arrays of objects.
- [ ] I can guard a chain with `?.` and give a fallback with `??`.
- [ ] I can loop over an object with `Object.keys`, `Object.values`, `Object.entries`, and with `for...in`.
- [ ] I can write a method that uses `this`, and say why an arrow function does not work there.
- [ ] I can explain why two variables can share one object, and make a shallow copy with spread.
- [ ] I can use shorthand properties and basic destructuring, including a default value.
- [ ] I can turn an object into JSON text and back, and say what JSON leaves out.

## K. Revision

### Recap

An object is a card of labelled lines: each property has a key and a value. A variable holds an arrow to the card, so `const` seals the arrow but not the card, and two variables can point at the same card. Read with `card.label` or `card[labelVariable]`, change and add with assignment, remove with `delete`, and guard deep reads with `?.`. `Object.keys`, `Object.values` and `Object.entries` turn a card into arrays you can loop over. A function stored in a property is a method, and `this` is the object left of the dot. Spread makes a shallow copy, destructuring unpacks properties, and JSON writes a card as text.

### Rules to remember

- A missing label reads as `undefined`. Check the spelling before you look elsewhere.
- Dot for a label you can type, brackets for a label in a variable.
- `const` seals the variable, not the object.
- `b = a` shares one object. `{ ...a }` makes a shallow copy (inner objects stay shared).
- `===` on objects asks "the same card?".
- `for...of` needs a list: use `Object.entries(card)`. `for...in` gives the labels.
- Guard chains that may hit `undefined`: `a.b?.c ?? fallback`.
- Write methods as `name() {}` and use `this` for the object itself.
- JSON drops functions and `undefined`, and parsing gives a brand-new object.

### Self-test

1. What is the difference between `card.label` and `card[label]`?

<details><summary>Answer</summary>

`card.label` reads the line literally labelled `label`. `card[label]` first works out the variable `label`, then reads the line with that label. Use brackets when the label is held in a variable.

</details>

2. After `const b = a;` (where `a` is an object) and `b.size = 10;`, what is `a.size`?

<details><summary>Answer</summary>

It is `10`. Both variables point at the same object, so a change through one name is visible through the other.

</details>

3. What does `user.address?.city` give when `user` has no `address`?

<details><summary>Answer</summary>

`undefined`, with no error. The `?.` stops the chain when the value on its left is `undefined` or `null`.

</details>

4. Which loop gives you both the label and the value of every property?

<details><summary>Answer</summary>

`for (const [label, value] of Object.entries(card)) { ... }`. (`for...in` gives only the label, though you can read the value with `card[label]`.)

</details>

5. Why is `{ x: 1 } === { x: 1 }` false?

<details><summary>Answer</summary>

`===` compares objects by identity: are they the very same object? Two separately written literals create two separate objects, even when their contents match.

</details>

**Previous:** [Arrays and Array Operations](../11-arrays-basics/lesson.md) · **Next:** [Input and Output](../13-input-and-output/lesson.md)
