# Type Conversion and Coercion

> **Phase 1 · Topic 3 of 14 · Level 0 · Estimated time: 8 hours**
> **Prerequisites:** [Primitive Data Types](../02-primitive-data-types/lesson.md) (which builds on [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md))
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Information rarely reaches a program in the shape the program wants. Whatever a person types into a form, or a program reads from a file or the internet, comes in as **text**, even when it looks like a number. The text `'19'` is two characters, not the number nineteen. Before you can add or compare it, you have to **convert** it.

Two tiny lines show why this matters:

```js
console.log('5' + 3);
console.log('5' - 3);
```

```output
53
2
```

The inputs are the same and one symbol changed, yet the first answer is text and the second is a number. By the end of this lesson you will predict both without running anything.

You will meet the same ideas everywhere:

- **In real programs.** A checkout form hands you `'3'` for the quantity, a settings file says `'true'`, a sensor sends `'21.5C'`, and an `if` must tell "zero points" from "no score yet".
- **In data structures and algorithms (DSA).** Contest and interview inputs arrive as lines of text that must become numbers before any algorithm starts. Turning numbers into text builds keys such as `'3,4'` for a grid cell, shows a number's binary digits, and joins `9` and `34` into `934`. A `NaN` check (explained below) stops an algorithm from quietly producing garbage.
- **In interviews.** "What is `'5' + 3`? What is `0 == ''`?" are classic warm-up questions.

## B. Prerequisites

- You know the types **number**, **string** (text), **boolean**, **undefined** and **null**, that `NaN` and `Infinity` exist, and that `typeof` names a value's type ([Primitive Data Types](../02-primitive-data-types/lesson.md)).
- You can use `const`, `let` and the practice template that ends in `return` ([Values and Variables, section C9](../01-values-and-variables/lesson.md)), and you know that `===` asks "are these the same?"

You do **not** need `if` or comparison symbols yet. This lesson teaches the few pieces it needs (D3 and D4); the full treatment comes in [Operators](../04-operators/lesson.md) and [Conditionals](../06-conditionals/lesson.md).

## C. Explanation from zero

### C1. Two ways a value changes type

Imagine you are in a shop in Paris that takes only euros, and you are holding dollars. There are two ways out:

1. You walk to the exchange desk, hand over dollars, and ask for euros. You chose to do it and you now hold euros. This is **explicit conversion**: you write code that says "turn this into that".
2. The cashier looks at your dollars, picks a rate on the spot, and accepts them. This is **implicit conversion**, which programmers call **coercion**: JavaScript converts a value **without being asked**, because an operator or statement needs a different type from the one it was given.

The exchange desk does exactly what you asked. The cashier follows rules you may not know, so you are sometimes surprised. JavaScript's cashier is not random: the rules are fixed, and this lesson teaches them. The habit to build is to **use the exchange desk**: convert explicitly, so a reader can see what happens.

One fact holds for every conversion: **it produces a new value and never changes the original box.** `const quantity = Number(quantityText);` leaves `quantityText` as it was.

### C2. Explicit conversion: three converters

JavaScript provides one converter for each destination type:

```text
            Number(...)
   text  ---------------->  number          '42'  ->  42
            String(...)
 number  ---------------->  text            42    ->  '42'
           Boolean(...)
anything ---------------->  boolean         '0'   ->  true
```

Each takes any value and gives back a value of the named type. This example prints each result with its type, because `console.log` shows the text `42` and the number `42` identically, with no quotes to tell them apart:

```js
function show(label, value) {
  console.log(label, '->', value, '(' + typeof value + ')');
}

show("Number('42')", Number('42'));
show('String(42)', String(42));
show("Boolean('')", Boolean(''));
```

```output
Number('42') -> 42 (number)
String(42) -> 42 (string)
Boolean('') -> false (boolean)
```

The next sections give the rules for each converter.

### C3. Converting to a number: the strict inspector

Think of `Number(text)` as a strict inspector at a border. It reads the **whole** text, and the text must be one clean number. If anything else is in there, the inspector rejects it and the answer is `NaN` (explained in C4).

| Text you give | `Number(text)` | Why |
|---|---|---|
| `'42'` | `42` | clean digits |
| `'  42  '` | `42` | spaces, tabs and line breaks at the two edges are ignored |
| `'-5'` and `'+5'` | `-5` and `5` | a sign belongs to a number |
| `'3.14'`, `'.5'`, `'5.'` | `3.14`, `0.5`, `5` | a decimal point is fine |
| `'1e3'` | `1000` | scientific notation: 1 times 10 to the power 3 |
| `'12px'` | `NaN` | leftover letters spoil it |
| `'abc'` | `NaN` | no number at all |
| `''` and `'   '` | `0` | **empty or blank text counts as zero** (a trap, see Mistake 2) |
| `'0x1F'` | `31` | the `0x` prefix means base 16 (hexadecimal) |

Values that are not text convert like this:

| Value | `Number(value)` |
|---|---|
| `true` | `1` |
| `false` | `0` |
| `null` | `0` |
| `undefined` | `NaN` |

So `null` quietly becomes `0` and `undefined` becomes `NaN`. That difference decides whether `null + 1` works (it gives `1`) or breaks (`undefined + 1` gives `NaN`).

### C4. NaN: the "maths failed" value

When a conversion cannot find a number, the answer is the special value **`NaN`**, short for **Not a Number**. It is the calculator's `Error` display. Oddly, its type is `'number'` (as the previous lesson showed): it is the "no valid number here" member of the number family.

`NaN` has two behaviours you must know:

1. **It spreads.** Any arithmetic that touches `NaN` gives `NaN`, like one spoiled ingredient ruining the soup: `Number('abc') + 1 + 2` is `NaN`, not `3`.
2. **It is not equal to anything, not even itself.** `NaN === NaN` is `false`, so `value === NaN` can never detect it.

The correct detector is **`Number.isNaN(value)`**. It answers `true` only for the real `NaN` value and converts nothing first:

```js
const broken = Number('abc');
console.log(broken === NaN);
console.log(Number.isNaN(broken));
console.log(Number.isNaN('abc'));
console.log(Number.isNaN(broken + 1 + 2));
```

```output
false
true
false
true
```

Line 3 answers `false` because `'abc'` is text, not the value `NaN`. `Number.isNaN` asks "is this value literally NaN?", not "would it turn into NaN?". For that, convert first: `Number.isNaN(Number('abc'))`.

Two relatives: `Number.isFinite(value)` is `true` only for ordinary numbers, and `false` for `NaN`, `Infinity` and `-Infinity` (`5 / 0` gives `Infinity`, `0 / 0` gives `NaN`). `Number.isInteger(value)` is `true` only for whole numbers. Neither converts its input, so `Number.isFinite('5')` is `false`.

### C5. Parsing: the lenient reader

Sometimes the number sits at the **front** of messy text: `'12px'`, `'2.5kg'`, `'45% off'`. Two functions read from the front and stop at the first character that does not fit:

- **`parseInt(text, 10)`** reads a **whole number** and drops any decimal part (it truncates, it does not round).
- **`parseFloat(text)`** reads a **decimal number**.

Reading `parseInt('42.7px', 10)`: the characters `4` and `2` are digits, so the value so far is 42; the `.` is not part of a whole number, so reading stops and the answer is `42`. If the very first character does not fit, there is nothing to read and the answer is `NaN`.

The second input of `parseInt`, the **radix**, is the number system. `10` means ordinary decimal. Always write it, because without it a text starting `0x` is read as hexadecimal. Other bases work too: `parseInt('1010', 2)` is `10` and `parseInt('ff', 16)` is `255`.

Compare the three tools on the same texts. Choosing the wrong one is a common source of bugs:

| Text | `Number(text)` | `parseInt(text, 10)` | `parseFloat(text)` |
|---|---|---|---|
| `'42'` | `42` | `42` | `42` |
| `'3.9'` | `3.9` | `3` | `3.9` |
| `'12px'` | `NaN` | `12` | `12` |
| `'2.5kg'` | `NaN` | `2` | `2.5` |
| `'1e3'` | `1000` | `1` | `1000` |
| `'0x1F'` | `31` | `0` | `0` |
| `''` | `0` | `NaN` | `NaN` |

`Number` is the strict inspector; the parse functions are lenient readers who look at the front of the label and ignore the rest. Use `Number` when the text must be exactly one number, and a parse function when a unit or suffix is expected. Note the `''` row: for blank text the tools disagree, and Example 4 uses that to detect blank input.

### C6. Converting to text

`String(value)` writes any value as text, exactly as `console.log` would print it:

| Value | `String(value)` |
|---|---|
| `42`, `-7`, `3.5` | `'42'`, `'-7'`, `'3.5'` |
| `true` | `'true'` |
| `null` | `'null'` |
| `undefined` | `'undefined'` |
| `NaN` | `'NaN'` |

The result is always a string, so joining it with `+` joins text. A number can also write itself in another base: `n.toString(2)` gives the binary digits as text (explained in D2).

### C7. Converting to boolean: truthy and falsy

`Boolean(value)` answers one question: "does this value count as **empty-handed**?" The values that answer `false` are called **falsy**; every other value is **truthy**. JavaScript has exactly eight falsy values:

| Falsy (becomes `false`) | Truthy (becomes `true`) |
|---|---|
| `false` | `true` |
| `0` and `-0` | any other number: `1`, `-1`, `0.5`, `Infinity` |
| `0n` (bigint zero) | any other bigint |
| `''` (empty text) | any other text: `'a'`, `'0'`, `'false'`, `' '` |
| `null` | |
| `undefined` | |
| `NaN` | |

To remember them, think of **empty or missing things**: zero of something, empty text, nothing, never-set, no valid number. Everything else is truthy, including surprises that trip everyone once: `'0'` is a box holding one character, so it is not empty; `'false'` is a box holding a note that says the word *false*, which is still not an empty box; and `' '` (one space) holds a character. (The empty arrays and objects of later lessons are truthy too.)

### C8. Where the computer converts to boolean by itself: `if`

An `if` statement runs some code only when a condition holds. JavaScript does not insist that the condition be a boolean. It converts whatever you write, exactly as `Boolean(...)` would:

```js
function stockMessage(count) {
  if (count) {
    return 'in stock';
  }
  return 'sold out';
}

console.log(stockMessage(5));
console.log(stockMessage(0));
```

```output
in stock
sold out
```

The count `5` is truthy, so the block runs. The count `0` is falsy, so the block is skipped and the next line runs. This shortcut is convenient and also dangerous: it treats a real `0` as "nothing". Section G shows the bug it causes.

### C9. Implicit coercion with `+`, `-`, `*`, `/` and comparisons

Now the cashier's rules. Operators coerce their inputs, and each operator has its own habit.

**The `+` rule: look for text.** If either side of `+` is text, the other side is turned into text and the two are **joined**. Otherwise both sides become numbers and are **added**.

**The `-`, `*`, `/` rule: always numbers.** These cannot join text, so they convert both sides with the same rules as `Number(...)`.

| Expression | Result | Why |
|---|---|---|
| `5 + 3` | `8` | both numbers: add |
| `'5' + 3` | `'53'` | one side is text: join |
| `'5' - 3` | `2` | `-` never joins: both sides become numbers |
| `'abc' - 1` | `NaN` | `'abc'` cannot become a number |
| `true + 1` | `2` | `true` becomes `1` |
| `null + 1` | `1` | `null` becomes `0` |
| `undefined + 1` | `NaN` | `undefined` becomes `NaN` |
| `1 + 2 + '3'` | `'33'` | left to right: `3`, then `3 + '3'` joins |
| `'1' + 2 + 3` | `'123'` | left to right: `'12'`, then `'123'` |

The last two rows matter: `+` works **one pair at a time, from left to right**, so the position of the text decides where joining starts.

**Comparisons.** The symbols `<` and `>` (less than, greater than) give a boolean. If **both sides are text**, JavaScript compares them like words in a dictionary, character by character. Otherwise it converts both sides to numbers. This is why numbers stored as text compare wrongly:

```js
console.log('10' < '9');
console.log(10 < 9);
console.log('10' < 9);
```

```output
true
false
false
```

Line 1 compares text: the first characters are `'1'` and `'9'`, and `'1'` comes first, so `'10'` counts as "before" `'9'`. Line 3 has a number on one side, so `'10'` becomes `10` and the answer is numeric.

### C10. `==` versus `===`

You have used `===` since the first lesson: it asks whether two values have the **same type and the same content**, with no conversion. Its looser cousin `==` first **coerces**, then compares. The rules for the types you know are three:

1. **Same type:** `==` behaves exactly like `===`.
2. **`null` and `undefined`** are equal to each other and to nothing else.
3. **Otherwise** both sides are converted to numbers (`true` is `1`, `false` is `0`, text goes through `Number(...)`) and the numbers are compared.

| Left | Right | `==` | `===` | Why `==` says so |
|---|---|---|---|---|
| `5` | `'5'` | `true` | `false` | rule 3: `'5'` becomes `5` |
| `0` | `''` | `true` | `false` | rule 3: `''` becomes `0` |
| `''` | `'0'` | `false` | `false` | rule 1: both are text, and the texts differ |
| `false` | `0` | `true` | `false` | rule 3: `false` becomes `0` |
| `true` | `'true'` | `false` | `false` | rule 3: `1` against `NaN` |
| `null` | `undefined` | `true` | `false` | rule 2 |
| `null` | `0` | `false` | `false` | rule 2: `null` equals only `undefined` |
| `NaN` | `NaN` | `false` | `false` | `NaN` equals nothing |

The rows `0 == ''`, `0 == '0'` and `'' == '0'` show that `==` can say A equals B, B equals C, yet A does **not** equal C. The course rule is: **write `===`**, and convert on purpose when you want a loose match. The one pattern you may see in other people's code is `value == null`, which is `true` for `null` and `undefined` and nothing else.

## D. Syntax and rules

### D1. Calling a converter, character by character

```js
const quantity = Number(quantityText);
```

1. **`Number`** is the name of a ready-made recipe built into JavaScript, like the practice templates except that someone else wrote the body.
2. **`(` and `)`** wrap the input you hand to the recipe, called the **argument**.
3. **`quantityText`** is the value to convert: a variable, a literal or any expression.
4. The whole call is an **expression** that evaluates to the converted value, so it can stand wherever a value can: `Number(a) + Number(b)`. Store or use it, or it is lost.

`String(...)` and `Boolean(...)` are called the same way.

### D2. Dotted names, `parseInt`'s radix and `toString`

- **`Number.isNaN(x)`**: `Number` is a toolbox, `.isNaN` one tool in it, `(x)` the input. `Number(x)` (the converter) and `Number.isNaN(x)` (the checker) are different tools. `Number.isFinite` and `Number.isInteger` are written the same way.
- **`parseInt(text, 10)`**: two arguments separated by a comma. The second is the **radix**.
- **`n.toString(2)`**: the value before the dot is asked to do something to itself, here to write itself as text in base 2. For a number written directly, add parentheses: `(10).toString(2)` is `'1010'`, and `(255).toString(16)` is `'ff'`.
- **Old twins to avoid.** Plain `isNaN(x)` and `isFinite(x)` **convert first**: `isNaN('hello')` is `true`, but `Number.isNaN('hello')` is `false`. Use the `Number.` versions.

### D3. The `if` statement, character by character

```js
if (count) {
  return 'in stock';
}
```

1. **`if`** is a keyword meaning "decide whether to run the next block".
2. **`(count)`** is the **condition**, converted to a boolean as `Boolean(count)` would.
3. **`{ ... }`** is the **block**. It runs only when the condition is truthy; otherwise the computer skips it.
4. Whatever follows the closing `}` runs afterwards when the block was skipped. Because `return` ends the function, that code is effectively "everything else".

You may add `else { ... }`, which runs when the condition was falsy. The [Conditionals lesson](../06-conditionals/lesson.md) covers `if` fully.

### D4. Comparison symbols

`<` (smaller), `>` (bigger), `<=` (smaller or equal) and `>=` (bigger or equal) each give a boolean: `3 < 5` is `true`, `3 > 5` is `false`, `5 <= 5` is `true`, `4 >= 5` is `false`. A function can `return` that boolean or an `if` can use it. Their coercion habit is in C9.

### D5. Rules to follow, and shortcuts to recognise

1. **Convert at the boundary.** The moment text enters your code, convert it once and keep the number in a box.
2. **Test the exact thing.** `Number.isNaN(x)` or `x === ''`, never a truthiness test, when `0`, `''` or `false` are valid answers.
3. **Use `===`.** Reach for `==` only to demonstrate it, or in `value == null`.

Other people's code uses short forms of the converters. Be able to read them, but write the explicit version:

| Short form | What it does | Explicit spelling |
|---|---|---|
| `+text` | text to number | `Number(text)` |
| `text * 1`, `text - 0` | text to number through arithmetic | `Number(text)` |
| `'' + n` | number to text through joining | `String(n)` |
| `!!value` | to boolean (the `!` symbol arrives in [Operators](../04-operators/lesson.md)) | `Boolean(value)` |

## E. Code examples

The same ideas, with checks, are collected in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: A gallery of conversions

**Problem in words.** Convert a few values with the converters and the parse functions, and print each result with its type.

**Plan.** Write a helper, `show`, that prints a label, the value and its `typeof`; call it once per conversion.

```js
function show(label, value) {
  console.log(label, '->', value, '(' + typeof value + ')');
}

show("Number('42')", Number('42'));
show("Number('  42  ')", Number('  42  '));
show("Number('')", Number(''));
show("Number('12px')", Number('12px'));
show('Number(true)', Number(true));
show('String(null)', String(null));
show("Boolean('0')", Boolean('0'));
show("parseInt('12px', 10)", parseInt('12px', 10));
show("parseFloat('2.5kg')", parseFloat('2.5kg'));
```

**Line by line.**

1. `function show(label, value) {` is a recipe with two input boxes: a description and the value to display.
2. `console.log(label, '->', value, '(' + typeof value + ')');` prints the label, an arrow, the value, and its type in brackets (the brackets are joined on with `+`).
3. `show("Number('42')", Number('42'));` uses double quotes for the label so the single quotes inside it are ordinary characters. The second argument is the real call whose result we want to see. The remaining lines repeat the pattern; notice `''` giving `0` and `'12px'` giving `NaN`.

**Verified output.**

```output
Number('42') -> 42 (number)
Number('  42  ') -> 42 (number)
Number('') -> 0 (number)
Number('12px') -> NaN (number)
Number(true) -> 1 (number)
String(null) -> null (string)
Boolean('0') -> true (boolean)
parseInt('12px', 10) -> 12 (number)
parseFloat('2.5kg') -> 2.5 (number)
```

### Example 2: Why 3 plus 2 can be 32

**Problem in words.** A box holds `'3'` muffins (text, as typed into a form) and 2 extra muffins arrive (a number). Show what `+` does, what `Number(...)` fixes, and what `*` does.

**Plan.** Compute the joined, added and multiplied results, and print each with its type.

```js
const muffinsInBox = '3';
const muffinsExtra = 2;

const joined = muffinsInBox + muffinsExtra;
const added = Number(muffinsInBox) + muffinsExtra;
const multiplied = muffinsInBox * muffinsExtra;

console.log(joined, typeof joined);
console.log(added, typeof added);
console.log(multiplied, typeof multiplied);
```

**Line by line.**

1. `const muffinsInBox = '3';` is text, even though it looks like a number. `const muffinsExtra = 2;` is a real number.
2. `muffinsInBox + muffinsExtra` finds text on the left, so it turns `2` into `'2'` and joins: `'32'`.
3. `Number(muffinsInBox) + muffinsExtra` converts first, so both sides are numbers and are added: `5`.
4. `muffinsInBox * muffinsExtra` cannot join, so it turns `'3'` into `3` by itself: `6`.
5. The `console.log` lines show each result with its type.

**Verified output.**

```output
32 string
5 number
6 number
```

The `*` happened to work, which is why the `+` surprise is so unfair: the same variables behave differently with different operators. Convert first and the surprise disappears.

### Example 3: What does `if` think?

**Problem in words.** Report whether values are truthy or falsy, by letting `if` do the converting.

**Plan.** Write `truthiness(value)` with an `if`; call it with the falsy values, then with surprising truthy ones.

```js
function truthiness(value) {
  if (value) {
    return 'truthy';
  }
  return 'falsy';
}

console.log('0 is', truthiness(0));
console.log("'' is", truthiness(''));
console.log('NaN is', truthiness(NaN));
console.log('null is', truthiness(null));
console.log('undefined is', truthiness(undefined));
console.log('false is', truthiness(false));
console.log('-1 is', truthiness(-1));
console.log("'hello' is", truthiness('hello'));
console.log("'0' is", truthiness('0'));
console.log("'false' is", truthiness('false'));
console.log("' ' is", truthiness(' '));
```

**Line by line.**

1. `function truthiness(value) {` receives any value in the box `value`.
2. `if (value) {` converts the box's content to a boolean.
3. `return 'truthy';` runs only for truthy values and ends the function.
4. `return 'falsy';` is reached only when the block was skipped.
5. The calls test the six falsy values first. The last three lines are the surprises: `'0'`, `'false'` and `' '` are non-empty text.

**Verified output.**

```output
0 is falsy
'' is falsy
NaN is falsy
null is falsy
undefined is falsy
false is falsy
-1 is truthy
'hello' is truthy
'0' is truthy
'false' is truthy
' ' is truthy
```

### Example 4: Safe parsing of messy numeric text

**Problem in words.** Write `readNumber(text)` that returns the number in `text` when the text is exactly one number (spaces around it are fine) and `NaN` otherwise. Blank text and leftovers such as `'12px'` must be rejected.

**Plan.** `Number` rejects leftovers but treats blank text as `0`; `parseFloat` treats blank text as `NaN`. Use both:

```text
1. wholeThing = Number(text)
2. if wholeThing is NaN       -> reject (junk in the text)
3. if parseFloat(text) is NaN -> reject (blank text)
4. otherwise                  -> hand back wholeThing
```

```js
function readNumber(text) {
  const wholeThing = Number(text);
  if (Number.isNaN(wholeThing)) {
    return NaN;
  }
  if (Number.isNaN(parseFloat(text))) {
    return NaN;
  }
  return wholeThing;
}

console.log("readNumber('42') ->", readNumber('42'));
console.log("readNumber('  42  ') ->", readNumber('  42  '));
console.log("readNumber('3.5') ->", readNumber('3.5'));
console.log("readNumber('') ->", readNumber(''));
console.log("readNumber('   ') ->", readNumber('   '));
console.log("readNumber('12px') ->", readNumber('12px'));
console.log("readNumber('abc') ->", readNumber('abc'));
```

**Line by line.**

1. `const wholeThing = Number(text);` runs the strict inspector. `'12px'` and `'abc'` become `NaN`; blank text becomes `0`.
2. `if (Number.isNaN(wholeThing)) {` asks whether the inspector rejected the text; `return NaN;` stops junk here.
3. `if (Number.isNaN(parseFloat(text))) {` runs the lenient reader, which finds no number in blank text; `return NaN;` stops the blank text that `Number` accepted as `0`.
4. `return wholeThing;` is reached only when both readers found a number.

**Verified output.**

```output
readNumber('42') -> 42
readNumber('  42  ') -> 42
readNumber('3.5') -> 3.5
readNumber('') -> NaN
readNumber('   ') -> NaN
readNumber('12px') -> NaN
readNumber('abc') -> NaN
```

## F. Manual dry runs

A dry run means working through the code by hand and writing down what happens at each step.

### Dry run 1: `+` works left to right

`1 + 2 + '3'`: the first `+` is worked out, then its answer feeds the second.

| Step | Pair being worked out | Types | Result |
|---|---|---|---|
| 1 | `1 + 2` | number and number: add | `3` |
| 2 | `3 + '3'` | number and text: join | `'33'` |

`'1' + 2 + 3`: the text is met first, so every later `+` joins.

| Step | Pair being worked out | Types | Result |
|---|---|---|---|
| 1 | `'1' + 2` | text and number: join | `'12'` |
| 2 | `'12' + 3` | text and number: join | `'123'` |

To add first and join afterwards, use parentheses: `'Total: ' + (1 + 2)` gives `'Total: 3'`.

### Dry run 2: Calling `readNumber` on three inputs

This traces Example 4.

| Call | `Number(text)` | First check: is it `NaN`? | `parseFloat(text)` | Second check: is it `NaN`? | Handed back |
|---|---|---|---|---|---|
| `readNumber('12px')` | `NaN` | yes, stop | (not reached) | (not reached) | `NaN` |
| `readNumber('')` | `0` | no, continue | `NaN` | yes, stop | `NaN` |
| `readNumber(' 42 ')` | `42` | no, continue | `42` | no, continue | `42` |

Each rejected input is stopped by a different check, so the function needs both.

## G. Common mistakes

### Mistake 1: Adding text and getting joined text

**What you will see:** `'19' + 3` is `'193'`, not `22`. No error appears; the answer is simply wrong, and can travel a long way before anyone notices.

**Why it happens.** The `+` rule: if either side is text, the result is joined text. Values from forms, files and the network are text.

**Fix.** Convert at the boundary: `Number(priceText) + 3`. When a total looks like two numbers stuck together, look for text.

### Mistake 2: Blank text becomes zero

**What you will see:**

```js
console.log(Number(''));
console.log(Number('   '));
```

```output
0
0
```

**Why it happens.** `Number` treats empty and blank text as `0`. A user who left a field empty looks like a user who typed zero, and a check for `NaN` does not catch it.

**Fix.** Test for blank text before, or alongside, the conversion. Example 4 shows a robust way.

### Mistake 3: Detecting NaN with `===`

**What you will see:** `value === NaN` is always `false`, so the "invalid input" branch never runs. The older global `isNaN('hello')` returns `true`, though `'hello'` is not `NaN`.

**Why it happens.** `NaN` is not equal to anything, including itself, and the old `isNaN` converts its input first.

**Fix.** Use `Number.isNaN(value)`. For text, convert first: `Number.isNaN(Number(text))`.

### Mistake 4: Trusting `parseInt` and `parseFloat` to reject junk

**What you will see:**

```js
console.log(parseInt('12abc', 10));
console.log(parseInt('3.9', 10));
console.log(parseInt('1e3', 10));
```

```output
12
3
1
```

**Why it happens.** The parse functions read from the front and stop quietly. `'12abc'` gives `12`, `'3.9'` is cut to `3` (not rounded to `4`), and `'1e3'` gives `1` because the reading stops at the `e`.

**Fix.** Use `Number` when the whole text must be a number. Use a parse function only when trailing characters are expected (units such as `px` or `%`).

### Mistake 5: Treating zero (or empty text) as "missing"

**What you will see:** `if (score) { ... } else { ... }` says "no score" for a player who scored `0`.

**Why it happens.** `0`, `''` and `false` are falsy, and `if` cannot tell "empty" from "a real zero".

**Fix.** Test for the exact situation: `Number.isNaN(score)` when `NaN` means missing, or `text === ''` for empty text.

### Mistake 6: Believing `'false'` is falsy, and trusting `==` and text comparisons

**What you will see:** a setting read as the text `'false'` still switches a feature **on**. `0 == ''` and `'0' == false` are `true`, and `'10' < '9'` is `true`.

**Why it happens.** Any non-empty text is truthy, whatever it says (C7). `==` coerces (C10), and `<` compares two texts as words (C9).

**Fix.** Compare the text itself: `text === 'true'`. Write `===`. To compare numbers that arrive as text, convert both first: `Number(a) < Number(b)`.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the result

What does each expression evaluate to? Write the value and its type.

```text
a)  '8' - '3'
b)  '8' + '3'
c)  1 + '1' + 1
d)  true + true + '!'
e)  Number('') + Number('5')
f)  Boolean('0')
```

<details>
<summary>Check your answer</summary>

| | Work | Result |
|---|---|---|
| a | `-` converts both sides: `8 - 3` | `5` (number) |
| b | text on both sides: join | `'83'` (text) |
| c | `1 + '1'` joins to `'11'`, then `'11' + 1` joins | `'111'` (text) |
| d | `true + true` is `1 + 1`, which is `2`; then `2 + '!'` joins | `'2!'` (text) |
| e | `0 + 5`, both numbers | `5` (number) |
| f | `'0'` is non-empty text | `true` (boolean) |

</details>

### Guided exercise 2: Find the bug

`averageOfTwo('4', '6')` should return `5` but returns `23`. Why, and what is the fix?

```js
function averageOfTwo(firstText, secondText) {
  return (firstText + secondText) / 2;
}
```

<details>
<summary>Check your answer</summary>

Both inputs are text, so `firstText + secondText` joins them into `'46'`. Then `/ 2` coerces `'46'` to `46` and halves it: `23`. Convert before adding:

```js
const assert = require('node:assert/strict');

function averageOfTwo(firstText, secondText) {
  const first = Number(firstText);
  const second = Number(secondText);
  return (first + second) / 2;
}

assert.equal(averageOfTwo('4', '6'), 5);
assert.equal(averageOfTwo('0', '0'), 0);
assert.equal(averageOfTwo('3', '4'), 3.5);
console.log('averageOfTwo works');
```

```output
averageOfTwo works
```

</details>

### Guided exercise 3: Fill in the template

Complete `readWholePercent(text)` so that it returns the whole number at the front of `text`: `'45%'` gives `45`, `'7.9%'` gives `7`, and `'abc'` gives `NaN`.

```js
function readWholePercent(text) {
  // TODO: read the whole number at the front of the text
}
```

<details>
<summary>Check your answer</summary>

`Number('45%')` would be `NaN` because of the leftover `%`. A parse function reads the front and ignores the rest, and `parseInt` drops the decimal part.

```js
const assert = require('node:assert/strict');

function readWholePercent(text) {
  return parseInt(text, 10);
}

assert.equal(readWholePercent('45%'), 45);
assert.equal(readWholePercent('7.9%'), 7);
assert.equal(Number.isNaN(readWholePercent('abc')), true);
console.log('readWholePercent works');
```

```output
readWholePercent works
```

</details>

## I. Practice problems

[Open the 50 practice problems](./problems.md). They start with one converter at a time, move through parsing, `NaN`, truthiness and `==`, then combine everything into small validators and parsers. The practice template and `assert.equal` checks were explained in [Values and Variables, section C9](../01-values-and-variables/lesson.md).

Suggested pacing: do **Problems 01 to 10**, then re-read sections C3 to C5 and do **11 to 20**. Before **21 to 30**, re-read section G. For **31 to 50**, write the expected result for each input on paper before you type.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can predict `'5' + 3`, `'5' - 3` and `1 + 2 + '3'`, and say which rule decides each one.
- [ ] I can choose between `Number`, `parseInt(text, 10)` and `parseFloat` for `'42'`, `'12px'` and `'2.5kg'`.
- [ ] I can say what `Number('')`, `Number(null)` and `Number(undefined)` give, and why blank input is a trap.
- [ ] I can explain why `NaN === NaN` is `false`, and test for `NaN` with `Number.isNaN`.
- [ ] I can list the eight falsy values, and say why `'0'`, `'false'` and `' '` are truthy.
- [ ] I can apply the three rules of `==` to `0 == ''`, `null == undefined` and `null == 0`, and explain why I write `===`.
- [ ] I can write a function that turns messy numeric text into a number or `NaN`, using at least two tools from this lesson.

## K. Revision

### Recap

Values change type **explicitly**, with `Number`, `String`, `Boolean`, `parseInt` and `parseFloat`, or **implicitly** (coercion), when an operator or `if` needs another type. `Number(text)` is strict: one clean number, `NaN` for leftovers, `0` for blank text. The parse functions read the front of the text and ignore the rest. `NaN` spreads, never equals anything, and is detected with `Number.isNaN`. Eight values are falsy; everything else, including `'0'` and `'false'`, is truthy. `+` joins when either side is text; `-`, `*` and `/` use numbers; `==` coerces and `===` does not.

### Rules to remember

- A conversion makes a new value and never changes the original box.
- `+` joins if either side is text, one pair at a time from the left. `-`, `*` and `/` convert to numbers.
- `Number('')` is `0`, `Number(null)` is `0`, `Number(undefined)` is `NaN`.
- `parseInt(text, 10)` and `parseFloat(text)` stop quietly at the first character that does not fit. Always give `parseInt` the radix.
- Test for `NaN` with `Number.isNaN`, never `=== NaN`.
- Falsy: `false`, `0`, `-0`, `0n`, `''`, `null`, `undefined`, `NaN`. Everything else is truthy.
- Write `===`. Convert both sides before comparing numbers that arrive as text.

### Self-test

**1.** What do `'4' + 5` and `'4' * 5` evaluate to, and why do they differ?

<details>
<summary>Answer</summary>

`'4' + 5` is `'45'` and `'4' * 5` is `20`. With `+`, one side is text, so the two are joined as text. `*` only multiplies numbers, so it converts `'4'` to `4` first.

</details>

**2.** What does `Number('')` give, and why does it matter when you validate user input?

<details>
<summary>Answer</summary>

It gives `0`. An empty form field looks like a typed zero, and a `NaN` check does not catch it, so check for blank text separately.

</details>

**3.** How do you test whether a value is `NaN`, and why does `value === NaN` fail?

<details>
<summary>Answer</summary>

Use `Number.isNaN(value)`. `NaN` is not equal to anything, not even itself, so `value === NaN` is always `false`, even when `value` is `NaN`.

</details>

**4.** Which are falsy: `'0'`, `0`, `'false'`, `null`?

<details>
<summary>Answer</summary>

`0` and `null` are falsy. `'0'` and `'false'` are non-empty text, so they are truthy.

</details>

**5.** `5 == '5'` is `true` and `5 === '5'` is `false`. Which should you write, and why?

<details>
<summary>Answer</summary>

Write `===`. `==` quietly converts first and breaks ordinary logic (`'' == 0` and `0 == '0'` are `true` but `'' == '0'` is `false`). For a numeric match, convert on purpose: `Number('5') === 5`.

</details>

**Previous:** [Primitive Data Types](../02-primitive-data-types/lesson.md) · **Next:** [Operators](../04-operators/lesson.md)
