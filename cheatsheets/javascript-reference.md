# JavaScript Reference

A compact reference to the language features used in this course, with the traps that matter in coding challenges. For a first explanation of anything here, follow the link to the lesson. All examples use Node.js 22 or newer.

## 1. Running code

```bash
node file.js            # run a file
node                    # interactive prompt (leave with Ctrl+D)
node --version          # check the version
```

Print with `console.log(a, b)`. Print text for a human with `console.error` (goes to the error stream).

## 2. Variables and values

| Keyword | Meaning | Reassign? | Scope |
|---|---|---|---|
| `const` | a name that always refers to the same value | no | block |
| `let` | a name whose value can change | yes | block |
| `var` | older form, avoid in new code | yes | function |

`const` does **not** freeze objects or arrays: `const list = []; list.push(1);` is allowed. See [Values and Variables](../01-javascript-fundamentals/01-values-and-variables/lesson.md).

Naming: letters, digits, `_`, `$`; cannot start with a digit; case-sensitive; use `camelCase`.

## 3. Primitive types

| Type | Examples | Notes |
|---|---|---|
| `number` | `42`, `3.14`, `-7`, `NaN`, `Infinity` | one type for integers and decimals; 64-bit floating point |
| `string` | `'hi'`, `"hi"`, `` `hi ${1 + 1}` `` | immutable text |
| `boolean` | `true`, `false` | |
| `undefined` | `undefined` | a variable with no value yet |
| `null` | `null` | "no value", set on purpose |
| `bigint` | `12345678901234567890n` | whole numbers of any size; cannot mix with `number` |
| `symbol` | `Symbol('id')` | unique identifiers (rarely needed here) |

Falsy values (they behave as `false` in a condition): `false`, `0`, `-0`, `0n`, `''`, `null`, `undefined`, `NaN`. Everything else is truthy, including `'0'`, `[]` and `{}`.

```js
console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log(typeof null);
console.log(Number.MAX_SAFE_INTEGER);
console.log(NaN === NaN);
```

```output
0.30000000000000004
false
object
9007199254740991
false
```

Lessons: [Data Types](../01-javascript-fundamentals/02-primitive-data-types/lesson.md), [Conversion](../01-javascript-fundamentals/03-type-conversion-and-coercion/lesson.md).

## 4. Conversion

| To | Use | Examples |
|---|---|---|
| number | `Number(x)`, `parseInt(s, 10)`, `parseFloat(s)`, unary `+x` | `Number('42')` is 42; `Number('')` is 0; `Number('abc')` is NaN; `parseInt('12px', 10)` is 12 |
| string | `String(x)`, `` `${x}` ``, `x.toString()`, `n.toFixed(2)` | `toFixed` returns a **string** |
| boolean | `Boolean(x)`, `!!x` | |

Check for NaN with `Number.isNaN(x)`. Always pass the radix `10` to `parseInt`.

## 5. Operators

| Group | Operators |
|---|---|
| Arithmetic | `+ - * / % **` and `++ --` |
| Comparison | `=== !== < > <= >=` (use `===` and `!==`; `==` converts types) |
| Logical | `&& \|\| !` and `??` (nullish: use the right side only for `null`/`undefined`) |
| Assignment | `= += -= *= /= %= **= &&= \|\|= ??=` |
| Other | `cond ? a : b`, `typeof x`, `a?.b` (optional chaining), `...spread` |

`%` gives the remainder: `7 % 3` is 1, and `-7 % 3` is -1 (the sign follows the left side). Integer division: `Math.floor(a / b)` for non-negative numbers, or `Math.trunc(a / b)` to cut toward zero.

Precedence (high to low, roughly): `()` then `**` then `* / %` then `+ -` then comparisons then `&&` then `||` then `??` then `?:` then assignment. When unsure, add brackets.

## 6. Strings

```js
const word = 'Hello';
console.log(word.length, word[0], word.at(-1), word.slice(1, 3), word.toUpperCase());
console.log(word.indexOf('l'), word.includes('ell'), word.startsWith('He'), 'ab'.repeat(2));
console.log('a-b-c'.split('-'), ['x', 'y'].join('+'), '  pad '.trim(), '5'.padStart(3, '0'));
console.log('b'.localeCompare('a'), 'a'.charCodeAt(0), String.fromCharCode(98));
```

```output
5 H o el HELLO
2 true true abab
[ 'a', 'b', 'c' ] x+y pad 005
1 97 b
```

| Method | Returns |
|---|---|
| `length` | number of UTF-16 code units |
| `s[i]`, `s.at(i)`, `s.charAt(i)` | one character (`at(-1)` counts from the end) |
| `slice(a, b)`, `substring(a, b)` | part of the string from `a` up to but not including `b` |
| `indexOf(t)`, `lastIndexOf(t)`, `includes(t)` | position (or -1), or true/false |
| `startsWith`, `endsWith` | true/false |
| `toUpperCase()`, `toLowerCase()`, `trim()` | a new string |
| `split(sep)` | array of parts; `split('')` splits into characters |
| `replace(a, b)`, `replaceAll(a, b)` | a new string |
| `repeat(n)`, `padStart(n, c)`, `padEnd(n, c)` | a new string |
| `charCodeAt(i)`, `String.fromCharCode(code)` | number, character |
| `localeCompare(other)` | negative, 0 or positive, for ordering |

Strings are **immutable**: methods return new strings. Lesson: [Strings](../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md).

## 7. Decisions and loops

```js
if (score >= 90) { /* ... */ } else if (score >= 50) { /* ... */ } else { /* ... */ }

switch (day) {
  case 'sat':
  case 'sun':
    kind = 'weekend';
    break;
  default:
    kind = 'weekday';
}

for (let i = 0; i < n; i += 1) { /* runs n times */ }
for (const item of list) { /* each element */ }
for (const key in object) { /* each key (not for arrays) */ }
while (condition) { /* repeat while true */ }
do { /* runs at least once */ } while (condition);
```

`break` leaves the nearest loop; `continue` skips to its next round. Labelled breaks (`outer: for ...` and `break outer;`) exit nested loops.

## 8. Functions

```js
function add(a, b = 0) {
  return a + b;
}

const double = (x) => x * 2;
const sumAll = (...numbers) => numbers.reduce((total, n) => total + n, 0);
```

- A function without `return` gives back `undefined`.
- Parameters are the names in the definition; arguments are the values you pass.
- `let`/`const` live inside their block `{ }`; a function can see variables from the outside (closure), not the other way round.
- Arrow functions `(a, b) => a + b` return the expression automatically when there is no `{ }`.

## 9. Arrays

```js
const list = [3, 1, 2];
list.push(4);                     // [3, 1, 2, 4]  (mutates)
const copy = [...list];           // shallow copy
const sorted = [...list].sort((a, b) => a - b);
console.log(list, sorted);
```

```output
[ 3, 1, 2, 4 ] [ 1, 2, 3, 4 ]
```

| Mutates the array | Returns a new value |
|---|---|
| `push`, `pop`, `shift`, `unshift` | `slice`, `concat`, `[...arr]` |
| `splice(start, deleteCount, ...items)` | `map`, `filter`, `flat`, `flatMap` |
| `sort(compare)`, `reverse()`, `fill(v)` | `join`, `indexOf`, `includes`, `find`, `findIndex`, `some`, `every`, `reduce` |
| (Node 20+ copies instead: `toSorted`, `toReversed`, `toSpliced`, `with`) | `Array.from(iterable, mapFn)`, `Array(n).fill(v)` |

Gotchas:

- `sort()` without a comparator sorts as **text**: `[10, 9, 1].sort()` gives `[1, 10, 9]`. Use `(a, b) => a - b`.
- `Array(3).fill([])` puts the **same** inner array in all three slots. Use `Array.from({ length: 3 }, () => [])`.
- `shift`/`unshift`/`splice` move elements: O(n).
- `arr.length = 0` empties an array; `delete arr[i]` leaves a hole, so avoid it.

Lessons: [Arrays](../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Traversal and mutation](../03-javascript-for-dsa/01-array-traversal-and-mutation/lesson.md), [Sorting basics](../03-javascript-for-dsa/03-sorting-basics/lesson.md).

## 10. Objects, Map and Set

```js
const student = { name: 'Ana', age: 20 };
student.grade = 'A';
console.log(Object.keys(student), 'age' in student, Object.hasOwn(student, 'zip'));

const counts = new Map();
for (const letter of 'banana') {
  counts.set(letter, (counts.get(letter) ?? 0) + 1);
}
console.log([...counts], new Set([3, 1, 3, 2]).size);
```

```output
[ 'name', 'age', 'grade' ] true false
[ [ 'b', 1 ], [ 'a', 3 ], [ 'n', 2 ] ] 3
```

| | Object | Map | Set |
|---|---|---|---|
| Keys | strings and symbols | any value | n/a (stores unique values) |
| Order | insertion order (integer-like keys first, ascending) | insertion order | insertion order |
| Size | `Object.keys(o).length` | `map.size` | `set.size` |
| Check/get/set | `k in o`, `o[k]`, `o[k] = v` | `has`, `get`, `set`, `delete` | `has`, `add`, `delete` |
| Use when | a fixed set of named fields | a dynamic lookup table | uniqueness and "seen before?" |

Object keys inherited from the prototype (`'constructor'`, `'toString'`) can fool `o[k]`; use `Object.hasOwn(o, k)` or a `Map`.

Copying: `{ ...obj }` and `[...arr]` are **shallow** (inner objects are shared); `structuredClone(x)` is a deep copy. Lessons: [Objects](../01-javascript-fundamentals/12-objects-basics/lesson.md), [Map and Set](../03-javascript-for-dsa/06-map-and-set/lesson.md), [References and copying](../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).

## 11. Math

`Math.floor`, `Math.ceil`, `Math.round` (note: `Math.round(-2.5)` is -2), `Math.trunc`, `Math.abs`, `Math.max(...list)`, `Math.min(...list)`, `Math.pow(a, b)` or `a ** b`, `Math.sqrt`, `Math.log2`, `Math.hypot`. Useful constants: `Number.MAX_SAFE_INTEGER` (2⁵³ - 1), `Number.EPSILON` (for float comparison), `Infinity`.

Compare decimals with a tolerance: `Math.abs(a - b) < Number.EPSILON * 10` or a chosen small number.

## 12. Errors

```js
function parseAge(text) {
  const age = Number(text);
  if (!Number.isInteger(age) || age < 0) {
    throw new RangeError(`Invalid age: ${text}`);
  }
  return age;
}

try {
  parseAge('abc');
} catch (error) {
  console.log(error.name + ': ' + error.message);
} finally {
  console.log('done');
}
```

```output
RangeError: Invalid age: abc
done
```

Common error types: `SyntaxError` (grammar), `ReferenceError` (unknown name), `TypeError` (wrong kind of value, for example calling `undefined`), `RangeError` (value out of range, for example infinite recursion or `new Array(-1)`). Lesson: [Error handling and debugging](../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md).

## 13. Classes (used from the data-structures phase)

```js
class Counter {
  constructor() {
    this.count = 0;
  }

  increment() {
    this.count += 1;
    return this;
  }
}

const counter = new Counter().increment().increment();
console.log(counter.count);
```

```output
2
```

`constructor` runs on `new`; `this` is the object being built; methods go in the class body, separated by blank lines (no commas).

## 14. Recursion template

```js
function solve(input) {
  if (isSmallest(input)) {      // base case: answer directly, no more calls
    return knownAnswer;
  }
  const smaller = shrink(input); // make the problem smaller
  return combine(solve(smaller)); // trust the recursive call, then combine
}
```

Every recursive function needs a base case that is always reached. Each call uses stack space; deep recursion (about 10,000 calls) throws `RangeError: Maximum call stack size exceeded`. Lesson: [Recursion and the call stack](../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).

## 15. Testing with `assert`

```js
const assert = require('node:assert/strict');

assert.equal(2 + 2, 4);                   // same value (strict)
assert.deepEqual([1, 2], [1, 2]);          // same contents
assert.throws(() => parseAge('x'));        // must throw
```

A failing assertion stops the program with an `AssertionError` that shows the expected and actual values.

## 16. Habits that prevent bugs

- Initialise accumulators before the loop (`let total = 0;`).
- Check loop boundaries: `i < n` versus `i <= n`.
- Test the empty case, the one-item case, and a case with duplicates.
- Do not change an array while looping over it with `for...of`.
- Prefer `===`; convert types on purpose.
- Name things by what they hold or do.
