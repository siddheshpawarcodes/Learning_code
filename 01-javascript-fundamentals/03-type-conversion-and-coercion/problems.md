# Type Conversion and Coercion: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 0**
> **Prerequisites:** [Primitive Data Types](../02-primitive-data-types/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Convert between text, numbers and booleans on purpose, with `Number`, `String`, `Boolean`, `parseInt` and `parseFloat`.
- Predict what `+`, `-`, `*`, `/`, `<` and `>` do when the two sides have different types.
- Explain and use truthy and falsy values, and know when a truthiness test hides a bug (a real `0`, an empty text).
- Recognise `NaN`, explain why `NaN === NaN` is `false`, and test for it with `Number.isNaN`.
- Predict `==` from its three rules, and say why you write `===`.
- Turn messy numeric text into a number or a clear "invalid" answer, without being fooled by blank text, leftover letters or `Infinity`.
- Use numbers as text for DSA-style tricks: keys such as `'3,4'`, joined digits, and numbers in other bases.

## The concept in brief

A **conversion** turns a value of one type into a value of another type. You can ask for it (**explicit**: `Number('42')`) or JavaScript can do it for you when an operator or an `if` needs a different type (**implicit**, called **coercion**: `'5' - 3`). The three converters are `Number`, `String` and `Boolean`; `parseInt` and `parseFloat` read a number from the front of messy text. `NaN` is the result of a failed numeric conversion. Eight values are falsy (`false`, `0`, `-0`, `0n`, `''`, `null`, `undefined`, `NaN`) and every other value is truthy. `+` joins when either side is text; `-`, `*` and `/` always work with numbers. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
Number(value)           to number     '42' -> 42     '' -> 0     '12px' -> NaN
String(value)           to text       42 -> '42'     null -> 'null'
Boolean(value)          to boolean    '' -> false    '0' -> true
parseInt(text, 10)      whole number from the front of text   '12px' -> 12   '3.9' -> 3
parseFloat(text)        decimal number from the front         '2.5kg' -> 2.5
Number.isNaN(x)         true only for the value NaN (no conversion)
Number.isFinite(x)      false for NaN, Infinity and -Infinity
Number.isInteger(x)     true only for whole numbers
n.toString(2)           a number written as text in base 2
if (condition) { ... }  runs the block when the condition is truthy
a < b   a > b           smaller / bigger (two texts compare like dictionary words)
a == b                  loose equality (converts); a === b is strict (never converts)
```

**What you may use.** Everything above, plus the `+ - * /` of earlier lessons. There are no arrays, objects or loops here, and no `&&`, `||` or `!` yet (those come with [Operators](../04-operators/lesson.md)). When a problem needs two conditions, use one `if` after another and an early `return`.

**Testing `NaN`.** `NaN` is never equal to anything, so `assert.equal(result, NaN)` always fails. When a problem says a function returns `NaN`, test it with:

```js
assert.equal(Number.isNaN(result), true);
```

**The practice template.** Every problem is a function with a `TODO` body, exactly as in [Values and Variables, section C9](../01-values-and-variables/lesson.md). Write your code between the curly braces, end with `return`, and check your work with `assert.equal(actual, expected)`.

## Worked examples

### Worked Example 1: Ticket Cost from Typed Counts

**Restate the task.** A cinema sells adult tickets at 12 and child tickets at 7. A booking form gives the number of adults and the number of children as **text**. Write `ticketCost` so that it returns the total cost as a number.

**Inputs and output.**

- `adultsText`, `childrenText`: texts holding whole numbers, such as `'2'`.
- Output: the total cost, a number.

**Solve it by hand first.** For `'2'` adults and `'3'` children: `2 * 12 = 24` and `3 * 7 = 21`, so the total is `24 + 21 = 45`. The trap is hidden in a step you might add later, such as counting the tickets. Adding the two texts joins them:

```js
const adultsText = '2';
const childrenText = '3';
console.log('tickets (wrong):', adultsText + childrenText);
console.log('tickets (right):', Number(adultsText) + Number(childrenText));
```

```output
tickets (wrong): 23
tickets (right): 5
```

So convert each text once, at the start, into a named number. Everything after that is ordinary arithmetic.

**Plan in pseudocode.**

```text
adults   = Number(adultsText)
children = Number(childrenText)
return adults * 12 + children * 7
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function ticketCost(adultsText, childrenText) {
  const adults = Number(adultsText);
  const children = Number(childrenText);
  return adults * 12 + children * 7;
}

assert.equal(ticketCost('2', '3'), 45);
assert.equal(ticketCost('0', '4'), 28);
assert.equal(ticketCost('1', '0'), 12);
console.log('ticketCost works');
```

```output
ticketCost works
```

**Trace of the first call.**

| Step | Line | `adultsText` | `childrenText` | `adults` | `children` | Handed back |
|---|---|---|---|---|---|---|
| 1 | call `ticketCost('2', '3')` | `'2'` | `'3'` | (none) | (none) | |
| 2 | `const adults = Number(adultsText);` | `'2'` | `'3'` | 2 | (none) | |
| 3 | `const children = Number(childrenText);` | `'2'` | `'3'` | 2 | 3 | |
| 4 | `return adults * 12 + children * 7;` (24 + 21) | `'2'` | `'3'` | 2 | 3 | 45 |

### Worked Example 2: Temperature Text to Fahrenheit

**Restate the task.** A sensor sends readings such as `'25C'`: a number followed immediately by the letter `C`. Write `readingToFahrenheit` so that it returns the temperature in Fahrenheit, using the rule from [Values and Variables](../01-values-and-variables/lesson.md): multiply by 9, divide by 5, add 32.

**Inputs and output.** Input: `readingText`, a number (possibly with a decimal point or a minus sign) followed by `C`. Output: the Fahrenheit temperature, a number.

**Choose the right tool by hand.** The reading has a letter after the number, so the strict `Number` will reject it. Compare the three tools on `'21.5C'`:

| Tool | Result | Verdict |
|---|---|---|
| `Number('21.5C')` | `NaN` | rejects the leftover `C` |
| `parseInt('21.5C', 10)` | `21` | drops the `.5`, which loses data |
| `parseFloat('21.5C')` | `21.5` | reads the decimal and ignores `C` |

`parseFloat` fits. Collect answers to test with **before** writing code: `'0C'` is 32, `'100C'` is 212, `'-40C'` is -40, and `'25C'` is 77.

**Plan in pseudocode.**

```text
celsius = parseFloat(readingText)
return celsius * 9 / 5 + 32
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function readingToFahrenheit(readingText) {
  const celsius = parseFloat(readingText);
  return celsius * 9 / 5 + 32;
}

assert.equal(readingToFahrenheit('0C'), 32);
assert.equal(readingToFahrenheit('100C'), 212);
assert.equal(readingToFahrenheit('-40C'), -40);
assert.equal(readingToFahrenheit('25C'), 77);
console.log('readingToFahrenheit("25C") is', readingToFahrenheit('25C'));
```

```output
readingToFahrenheit("25C") is 77
```

**Trace of the call with `'25C'`.**

| Step | Line | `readingText` | `celsius` | Handed back |
|---|---|---|---|---|
| 1 | call `readingToFahrenheit('25C')` | `'25C'` | (none) | |
| 2 | `const celsius = parseFloat(readingText);` (reads 25, stops at `C`) | `'25C'` | 25 | |
| 3 | `return celsius * 9 / 5 + 32;` (225 / 5 = 45, then 45 + 32) | `'25C'` | 25 | 77 |

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C3 to C10 and G.
2. **Do the problems in order.** Problems 01 to 10 use one tool each; later problems combine them.
3. **For every problem:** read the description and examples; work the examples out by hand; copy the starter code into a new file; add `const assert = require('node:assert/strict');` at the top and one `assert.equal` line per example; write your code; run `node problem-01.js`. Read errors from the top.
4. **Hints in order.** Open Hint 1 only; if still stuck, Hint 2. Hint 3 gives the idea but never the finished code.
5. **Predict before you run.** Where a problem lists several inputs, write the result you expect for each first. Wrong predictions teach the most.
6. **Solutions last.** Open a solution only after a passing version or an honest attempt, then compare and read its trace table.
7. **Tick the Practice status boxes** as you go.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Text to Number | Beginner | `Number(text)` |
| 2 | Number to Text | Beginner | `String(number)` |
| 3 | Anything to Yes or No | Beginner | `Boolean(value)`, truthy and falsy |
| 4 | Add Two Typed Numbers | Beginner | convert before `+` |
| 5 | Label a Number | Beginner | `+` turns a number into text when joined |
| 6 | Half of Text | Beginner | `/` converts text to a number by itself |
| 7 | Leading Whole Number | Beginner | `parseInt(text, 10)` |
| 8 | Leading Decimal | Beginner | `parseFloat(text)` |
| 9 | Spot the NaN | Beginner | `Number.isNaN` |
| 10 | Count the Yeses | Beginner | booleans become 1 and 0 |
| 11 | Name or Guest | Beginner | `if` converts to boolean |
| 12 | Zero Is a Real Score | Beginner | fix a truthiness bug |
| 13 | Valid Number Text | Beginner | `NaN` after `Number(text)` |
| 14 | Loose Equals | Beginner | `==` |
| 15 | Same Number, Different Text | Beginner | compare numbers, not spellings |
| 16 | Result Type of Plus | Beginner | what `+` produces |
| 17 | Percent of a Total | Beginner | `parseFloat` with a `%` suffix |
| 18 | Text That Says False | Beginner | `'false'` is truthy |
| 19 | Compare as Text | Beginner | `<` on two texts |
| 20 | Bump a Number Text | Beginner | text to number to text |
| 21 | Number or Fallback | Basic | `NaN` check with a default |
| 22 | Parenthesise the Sum | Basic | `+` works left to right |
| 23 | Count the Truthy Values | Basic | counting with `if` |
| 24 | Strict, Loose or Neither | Basic | `===` against `==` |
| 25 | Compare as Numbers | Basic | convert before `<` |
| 26 | Pair Key | Basic | numbers joined into a text key |
| 27 | Nothing Check | Basic | `null` and `undefined` |
| 28 | Binary Text to Number | Basic | `parseInt` with a radix |
| 29 | Whole Number Text | Basic | `Number.isInteger` |
| 30 | Refuse to Guess | Basic | `typeof` instead of coercion |
| 31 | First Truthy of Three | Intermediate | early `return` and truthiness |
| 32 | Name That Falsy | Intermediate | telling falsy values apart |
| 33 | NaN Never Equals Itself | Intermediate | equality when `NaN` is involved |
| 34 | Empty Text Is Not Zero | Intermediate | the blank-text trap |
| 35 | Three Kinds of Number | Intermediate | `NaN`, infinite and finite |
| 36 | Skip the Junk | Intermediate | summing only valid texts |
| 37 | Default Only When Missing | Intermediate | missing versus falsy |
| 38 | Glue Two Numbers | Intermediate | numbers to text and back |
| 39 | Three Digits to a Number | Intermediate | digit texts to a number |
| 40 | Safe Average | Intermediate | all-or-nothing validation |
| 41 | Blank Detector | Medium | `Number` and `parseFloat` disagree |
| 42 | Canonical Number Text | Medium | round trip through `String(Number(text))` |
| 43 | Change the Base | Medium | `parseInt` and `toString` with radixes |
| 44 | Age Validator | Medium | several checks in order |
| 45 | Safe Division of Texts | Medium | validating inputs and results |
| 46 | Classify the Input | Medium | combining every parsing tool |
| 47 | Largest Joined Number | Medium | joining digits in both orders |
| 48 | Break the Chain | Medium | `==` is not transitive |
| 49 | Receipt Line | Medium | validate, convert and format |
| 50 | Strict Number Parser | Medium | a parser that rejects every bad input |

## Problems

### Problem 01: Text to Number

- **Difficulty:** Beginner
- **Concepts:** `Number(text)`, explicit conversion
- **Problem description:** A form hands your program numbers as **text**, such as `'42'`. Text is not a number you can calculate with, so it has to be converted first. Fill in `textToNumber` so that it hands back the number that the text contains. JavaScript has a built-in converter for this, written `Number(...)`.
- **Input:** `text`, a text holding one number, such as `'42'`, `'3.5'` or `'  7  '` (spaces around the number are fine).
- **Output:** that number, as a real number and not as text.
- **Constraints:** the text always holds one clean number, with no leftover letters.
- **Example:**

  ```text
  Input:  textToNumber('42')
  Output: 42
  Input:  textToNumber('  7  ')
  Output: 7
  ```

- **Explanation:** `Number` reads the text and gives back the number it spells. Spaces at the two edges are ignored. The answer is a real number, so `textToNumber('42') + 1` is `43`, not `'421'`.
- **Hints:**
  - **Hint 1:** JavaScript has three converters named after the type they produce. Which one produces a number?
  - **Hint 2:** Write its name, then parentheses with the input inside.
  - **Hint 3:** The line has three parts: `return`, the converter applied to `text`, and a semicolon.
- **Starter code:**

  ```js
  function textToNumber(text) {
    // TODO: return the number that the text contains
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Number to Text

- **Difficulty:** Beginner
- **Concepts:** `String(number)`, explicit conversion
- **Problem description:** Sometimes you need the opposite direction: a number written as text, for example to join it onto a message. Fill in `numberToText` so that it hands back the given number as a string. The converter that produces text is `String(...)`.
- **Input:** `number`, any ordinary number (whole or decimal, positive, negative or zero).
- **Output:** the same number written as text.
- **Constraints:** `number` is never `NaN` or infinite.
- **Example:**

  ```text
  Input:  numberToText(42)
  Output: '42'
  Input:  numberToText(-7)
  Output: '-7'
  Input:  numberToText(3.5)
  Output: '3.5'
  ```

- **Explanation:** The result looks the same when printed, but it is text: `numberToText(42) + 1` joins and gives `'421'`, while `42 + 1` adds and gives `43`.
- **Hints:**
  - **Hint 1:** Which converter produces text?
  - **Hint 2:** It is called like `Number(...)`: the name, then the input in parentheses.
  - **Hint 3:** `return`, `String(...)` applied to `number`, and a semicolon.
- **Starter code:**

  ```js
  function numberToText(number) {
    // TODO: return the number written as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Anything to Yes or No

- **Difficulty:** Beginner
- **Concepts:** `Boolean(value)`, truthy and falsy
- **Problem description:** Every value in JavaScript counts as either **truthy** (acts like `true`) or **falsy** (acts like `false`). Fill in `valueToBoolean` so that it hands back the boolean that the given value counts as. The converter is `Boolean(...)`. Before you code, look at the examples and the list of falsy values in the lesson (section C7).
- **Input:** `value`, any number, text, boolean, `null` or `undefined`.
- **Output:** `true` or `false`.
- **Constraints:** none; every value is allowed.
- **Example:**

  ```text
  Input:  valueToBoolean('hello')
  Output: true
  Input:  valueToBoolean(0)
  Output: false
  Input:  valueToBoolean('0')
  Output: true
  ```

- **Explanation:** `'hello'` is non-empty text, so it is truthy. `0` is one of the falsy values. `'0'` is text containing one character, so it is not empty and counts as `true`.
- **Hints:**
  - **Hint 1:** One of the three converters is named after the type `true` and `false` belong to.
  - **Hint 2:** Call it with `value` in the parentheses.
  - **Hint 3:** `return`, `Boolean(...)` applied to `value`, and a semicolon. Then check your function against the list of falsy values.
- **Starter code:**

  ```js
  function valueToBoolean(value) {
    // TODO: return the boolean that value counts as
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Add Two Typed Numbers

- **Difficulty:** Beginner
- **Concepts:** explicit conversion before `+`, the join trap
- **Problem description:** A form gives you two numbers as text. Adding the two texts with `+` would **join** them (`'19' + '3'` is `'193'`), which is a classic bug. Fill in `addTypedNumbers` so that it converts both texts to numbers first and returns their sum as a number.
- **Input:** `firstText` and `secondText`, texts that each hold one clean number.
- **Output:** the sum of the two numbers, as a number.
- **Constraints:** both texts are clean numbers (no letters, not blank).
- **Example:**

  ```text
  Input:  addTypedNumbers('19', '3')
  Output: 22
  Input:  addTypedNumbers('1.5', '2.5')
  Output: 4
  ```

- **Explanation:** `Number('19')` is `19` and `Number('3')` is `3`; `19 + 3` is `22`. Without the conversion the answer would be the text `'193'`.
- **Hints:**
  - **Hint 1:** What type are the two inputs? What does `+` do with that type?
  - **Hint 2:** Convert each input into its own `const` box, then add the boxes.
  - **Hint 3:** `const first = Number(firstText);` and the same for the second, then `return first + second;`.
- **Starter code:**

  ```js
  function addTypedNumbers(firstText, secondText) {
    // TODO: convert both texts to numbers, then return their sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Label a Number

- **Difficulty:** Beginner
- **Concepts:** implicit conversion, `+` with text
- **Problem description:** Programs constantly build messages such as `'Score: 10'` from a label and a number. Fill in `scoreLabel` so that it returns the text `'Score: '` followed by the score. You do not need `String(...)` here: when one side of `+` is text, JavaScript turns the other side into text for you and joins them. This is the same rule that causes the bug in Problem 04, now used on purpose.
- **Input:** `score`, a number.
- **Output:** the text `'Score: '` (with the space) followed by the number.
- **Constraints:** `score` is a normal number (not `NaN`).
- **Example:**

  ```text
  Input:  scoreLabel(10)
  Output: 'Score: 10'
  Input:  scoreLabel(-3)
  Output: 'Score: -3'
  ```

- **Explanation:** `'Score: ' + 10` has text on the left, so the `10` becomes `'10'` and the two are joined.
- **Hints:**
  - **Hint 1:** Look at the left side of `+`. What type is it?
  - **Hint 2:** The label ends with a space, and the space is part of the text.
  - **Hint 3:** `return` the label text, `+`, then `score`.
- **Starter code:**

  ```js
  function scoreLabel(score) {
    // TODO: return the text 'Score: ' followed by the score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Half of Text

- **Difficulty:** Beginner
- **Concepts:** implicit conversion with `/`, converting on purpose
- **Problem description:** Unlike `+`, the operators `-`, `*` and `/` cannot join text, so they convert both sides to numbers by themselves: `'9' / 2` is `4.5`. Fill in `halfOfText` so that it returns half of the number held in the text. Even though `/` would convert for you, convert **explicitly** first so a reader can see your intent.
- **Input:** `text`, a text holding one clean number.
- **Output:** half of that number, as a number.
- **Constraints:** the text is a clean number (no letters, not blank).
- **Example:**

  ```text
  Input:  halfOfText('9')
  Output: 4.5
  Input:  halfOfText('10')
  Output: 5
  Input:  halfOfText('-3')
  Output: -1.5
  ```

- **Explanation:** `Number('9')` is `9`, and `9 / 2` is `4.5`. Halving a negative number gives a negative number.
- **Hints:**
  - **Hint 1:** The input is text. Which converter turns it into a number?
  - **Hint 2:** Store the converted number in a `const` box first.
  - **Hint 3:** Divide that box by 2 and return the result.
- **Starter code:**

  ```js
  function halfOfText(text) {
    // TODO: return half of the number held in the text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Leading Whole Number

- **Difficulty:** Beginner
- **Concepts:** `parseInt(text, 10)`, reading from the front
- **Problem description:** Real text is often messy: `'42 apples'` or `'7.9'`. `Number('42 apples')` rejects it with `NaN`, but `parseInt` reads a **whole number from the front** of the text and stops at the first character that does not fit. Fill in `leadingWholeNumber` using `parseInt`. Always pass `10` as the second argument (the radix, meaning ordinary decimal numbers).
- **Input:** `text`, any text.
- **Output:** the whole number at the front of the text, or `NaN` when the text does not start with a number.
- **Constraints:** none; any text is allowed.
- **Example:**

  ```text
  Input:  leadingWholeNumber('42 apples')
  Output: 42
  Input:  leadingWholeNumber('7.9')
  Output: 7
  Input:  leadingWholeNumber('apples')
  Output: NaN
  ```

- **Explanation:** Reading `'42 apples'` stops at the space, so the result is `42`. `'7.9'` stops at the point, and the decimal part is dropped (cut off, not rounded). `'apples'` has no digit at the front, so there is nothing to read.
- **Hints:**
  - **Hint 1:** Which tool reads a number from the front of text and ignores the rest?
  - **Hint 2:** It takes two arguments: the text, then the radix.
  - **Hint 3:** Inside the parentheses of `parseInt` put the text, a comma, and `10`; then return the result.
- **Starter code:**

  ```js
  function leadingWholeNumber(text) {
    // TODO: return the whole number at the front of the text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Leading Decimal

- **Difficulty:** Beginner
- **Concepts:** `parseFloat(text)`, whole versus decimal reading
- **Problem description:** Measurements carry units: `'3.5kg'`, `'12cm'`. `parseInt` would cut `3.5` down to `3`, which loses information, so use its decimal sibling, `parseFloat`. Fill in `leadingDecimal` so that it returns the decimal number at the front of the text.
- **Input:** `text`, any text.
- **Output:** the number at the front of the text, or `NaN` when there is none.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  leadingDecimal('3.5kg')
  Output: 3.5
  Input:  leadingDecimal('12')
  Output: 12
  Input:  leadingDecimal('kg')
  Output: NaN
  ```

- **Explanation:** Reading `'3.5kg'` takes `3.5` and stops at the `k`. The plain `'12'` is read completely. `'kg'` starts with a letter, so nothing can be read.
- **Hints:**
  - **Hint 1:** Compare with Problem 07: you need the tool that keeps the decimal part.
  - **Hint 2:** Its name starts with `parse` and ends with `Float`.
  - **Hint 3:** Put the text inside its parentheses and return the result. No radix is needed.
- **Starter code:**

  ```js
  function leadingDecimal(text) {
    // TODO: return the decimal number at the front of the text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Spot the NaN

- **Difficulty:** Beginner
- **Concepts:** `NaN`, `Number.isNaN`
- **Problem description:** `NaN` ("Not a Number") is what a failed conversion gives, and it is never equal to anything, not even itself, so `value === NaN` can never be `true`. Fill in `isNotANumber` so that it returns `true` only when the given value is the special value `NaN`. Use the checker built for the job: `Number.isNaN(...)`.
- **Input:** `value`, any number, text, boolean, `null` or `undefined`.
- **Output:** `true` if `value` is `NaN`, otherwise `false`.
- **Constraints:** none. Note that the **text** `'abc'` is not the value `NaN`.
- **Example:**

  ```text
  Input:  isNotANumber(NaN)
  Output: true
  Input:  isNotANumber(5)
  Output: false
  Input:  isNotANumber('abc')
  Output: false
  ```

- **Explanation:** Only the third line may surprise you: `Number.isNaN` asks "is this value literally `NaN`?" and does not convert anything. The text `'abc'` is text, so the answer is `false`. (`isNotANumber(Number('abc'))` is `true`, because the converted value is `NaN`.)
- **Hints:**
  - **Hint 1:** Why does `value === NaN` not work? Re-read section C4 if you are unsure.
  - **Hint 2:** The checker lives in the `Number` toolbox, written with a dot.
  - **Hint 3:** Hand `value` to the checker and return what it answers.
- **Starter code:**

  ```js
  function isNotANumber(value) {
    // TODO: return true only when value is the special value NaN
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Count the Yeses

- **Difficulty:** Beginner
- **Concepts:** booleans become `1` and `0`, `Number(boolean)`
- **Problem description:** Converted to a number, `true` becomes `1` and `false` becomes `0`. That gives a neat way to count: add the converted booleans. Fill in `countYeses` so that it returns how many of the three answers are `true`.
- **Input:** `first`, `second` and `third`, each `true` or `false`.
- **Output:** a number from 0 to 3.
- **Constraints:** each input is a real boolean.
- **Example:**

  ```text
  Input:  countYeses(true, false, true)
  Output: 2
  Input:  countYeses(false, false, false)
  Output: 0
  ```

- **Explanation:** `Number(true)` is 1, `Number(false)` is 0, `Number(true)` is 1, and `1 + 0 + 1` is 2.
- **Hints:**
  - **Hint 1:** What number does `Number(true)` give? And `Number(false)`?
  - **Hint 2:** Convert each input, then add.
  - **Hint 3:** Pseudocode: `total = convert(first) + convert(second) + convert(third)`, then return `total`.
- **Starter code:**

  ```js
  function countYeses(first, second, third) {
    // TODO: return how many of the three booleans are true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Name or Guest

- **Difficulty:** Beginner
- **Concepts:** `if`, truthiness, falsy values
- **Problem description:** A website greets visitors by name. When no name is available, the name is empty text (`''`), `null` or `undefined`, and the site should say `'Guest'` instead. All three of those "no name" values are **falsy**, and an `if` converts its condition to a boolean, so `if (name) { ... }` runs its block only when there really is a name. Fill in `displayName` using an `if` and an early `return`.
- **Input:** `name`, a text, `null` or `undefined`.
- **Output:** the name itself when there is one, otherwise the text `'Guest'`.
- **Constraints:** a name consisting of one space (`' '`) counts as a real name, because that text is not empty.
- **Example:**

  ```text
  Input:  displayName('Maya')
  Output: 'Maya'
  Input:  displayName('')
  Output: 'Guest'
  Input:  displayName(null)
  Output: 'Guest'
  ```

- **Explanation:** `'Maya'` is non-empty text, so it is truthy and the `if` block runs and returns it. `''` and `null` are falsy, so the block is skipped and the last line returns `'Guest'`.
- **Hints:**
  - **Hint 1:** Which of the three inputs `''`, `null` and `undefined` are falsy? (Check the list in section C7.)
  - **Hint 2:** The pattern is `if (name) { return ...; }` followed by one more `return`.
  - **Hint 3:** Pseudocode: if `name` is truthy, return `name`; otherwise return `'Guest'`.
- **Starter code:**

  ```js
  function displayName(name) {
    // TODO: return the name, or 'Guest' when there is no name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Zero Is a Real Score

- **Difficulty:** Beginner
- **Concepts:** fixing a truthiness bug, `Number.isNaN`
- **Problem description:** In a game, a player's score is a number, and `NaN` marks "no score yet" (for example after a failed conversion). The starter code below has a bug: because `0` is falsy, a player who really scored **zero** is told `'No score yet'`. Fix it so that only `NaN` produces that message.
- **Input:** `score`, a number or `NaN`.
- **Output:** `'Score: '` followed by the score, or `'No score yet'` when the score is `NaN`.
- **Constraints:** `score` is never `undefined` or `null`.
- **Example:**

  ```text
  Input:  scoreMessage(7)
  Output: 'Score: 7'
  Input:  scoreMessage(0)
  Output: 'Score: 0'
  Input:  scoreMessage(NaN)
  Output: 'No score yet'
  ```

- **Explanation:** The buggy `if (score)` is falsy for `0` and for `NaN`, so it cannot tell them apart. The fix tests exactly the situation you mean: is the score `NaN`?
- **Hints:**
  - **Hint 1:** Run the starter code with `0` and watch it fail the second example.
  - **Hint 2:** Replace the vague test "is the score truthy?" with a precise one about `NaN`.
  - **Hint 3:** `if (Number.isNaN(score)) { return 'No score yet'; }`, then a plain `return` of the label.
- **Starter code:**

  ```js
  function scoreMessage(score) {
    // TODO: this version says 'No score yet' for a score of 0. Fix it.
    if (score) {
      return 'Score: ' + score;
    }
    return 'No score yet';
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Valid Number Text

- **Difficulty:** Beginner
- **Concepts:** `NaN` after `Number(text)`, boolean result
- **Problem description:** Before using text as a number, a program often asks "is this a number at all?". Fill in `isValidNumberText` so that it returns `true` when the text converts to a real number and `false` when the conversion fails. A failed conversion gives `NaN`, and you detect `NaN` with `Number.isNaN`.
- **Input:** `text`, any text that is **not blank** (not empty and not only spaces).
- **Output:** `true` or `false`.
- **Constraints:** blank text is never given. (`Number('')` is `0`, which looks valid; Problems 34 and 41 deal with that trap.)
- **Example:**

  ```text
  Input:  isValidNumberText('42')
  Output: true
  Input:  isValidNumberText('-3.5')
  Output: true
  Input:  isValidNumberText('12px')
  Output: false
  ```

- **Explanation:** `Number('42')` is `42` and `Number('-3.5')` is `-3.5`, both real numbers. `Number('12px')` is `NaN` because of the leftover letters, so the answer is `false`.
- **Hints:**
  - **Hint 1:** First convert the text, and keep the result in a box.
  - **Hint 2:** The question is the opposite of Problem 09: you want `true` when the converted value is **not** `NaN`.
  - **Hint 3:** Use `Number.isNaN(...)` in an `if`: when it is `true`, return `false`; otherwise return `true`.
- **Starter code:**

  ```js
  function isValidNumberText(text) {
    // TODO: return true when the text converts to a real number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Loose Equals

- **Difficulty:** Beginner
- **Concepts:** `==`, its three rules
- **Problem description:** This is the one time you write `==` on purpose, so that you can **see** its conversions at work. Fill in `looseEquals` so that it returns the result of comparing the two values with `==`. Before you run it, write down what you expect for each example, using the three rules in section C10 of the lesson: same type behaves like `===`; `null` and `undefined` equal only each other; otherwise both sides become numbers.
- **Input:** `left` and `right`, any numbers, texts, booleans, `null` or `undefined`.
- **Output:** `true` or `false`, the result of `left == right`.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  looseEquals(5, '5')
  Output: true
  Input:  looseEquals(null, undefined)
  Output: true
  Input:  looseEquals(null, 0)
  Output: false
  Input:  looseEquals(NaN, NaN)
  Output: false
  ```

- **Explanation:** `5 == '5'` follows rule 3: the text becomes `5`. `null == undefined` follows rule 2. `null == 0` is `false` because `null` equals only `undefined`. `NaN` equals nothing, not even itself.
- **Hints:**
  - **Hint 1:** The symbol is two equals signs, not three.
  - **Hint 2:** The function only has to return the result of the comparison; the interesting part is predicting it.
  - **Hint 3:** `return left == right;`. After it passes, try `looseEquals(0, '')` and `looseEquals('', '0')` and predict first.
- **Starter code:**

  ```js
  function looseEquals(left, right) {
    // TODO: return the result of comparing left and right with ==
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Same Number, Different Text

- **Difficulty:** Beginner
- **Concepts:** comparing numbers instead of spellings, `Number`, `===`
- **Problem description:** The texts `'10'` and `'10.0'` are different spellings of the same number, so `'10' === '10.0'` is `false`. A program that compares quantities typed by users must compare the **numbers**, not the characters. Fill in `sameQuantity` so that it returns `true` when the two texts name the same number.
- **Input:** `firstText` and `secondText`, texts that each hold one clean number.
- **Output:** `true` or `false`.
- **Constraints:** both texts are valid numbers.
- **Example:**

  ```text
  Input:  sameQuantity('10', '10.0')
  Output: true
  Input:  sameQuantity('5', '05')
  Output: true
  Input:  sameQuantity('5', '6')
  Output: false
  ```

- **Explanation:** `Number('10.0')` and `Number('10')` are both `10`. `Number('05')` is `5`: the leading zero is just a spelling.
- **Hints:**
  - **Hint 1:** Why does `===` on the two texts give the wrong answer?
  - **Hint 2:** Convert both texts, then compare the converted values.
  - **Hint 3:** `return` the strict comparison of the two numbers.
- **Starter code:**

  ```js
  function sameQuantity(firstText, secondText) {
    // TODO: return true when both texts name the same number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Result Type of Plus

- **Difficulty:** Beginner
- **Concepts:** the `+` rule, `typeof`
- **Problem description:** The `+` operator has one rule: if either side is text, the other side is converted to text and the two are joined; otherwise both sides become numbers and are added. So the **type** of `left + right` depends on the types of its inputs. Fill in `plusResultType` so that it returns the type of `left + right` as the text `'string'` or `'number'`. Use `typeof` from the previous lesson, which gives a value's type as text.
- **Input:** `left` and `right`, any numbers, texts, booleans, `null` or `undefined`.
- **Output:** `'string'` or `'number'`.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  plusResultType(5, 5)
  Output: 'number'
  Input:  plusResultType(5, '5')
  Output: 'string'
  Input:  plusResultType(true, 1)
  Output: 'number'
  Input:  plusResultType(null, 'x')
  Output: 'string'
  ```

- **Explanation:** `5 + 5` adds. `5 + '5'` finds text, so it joins. `true + 1` has no text, so `true` becomes `1` and the numbers add. `null + 'x'` has text, so it joins to `'nullx'`.
- **Hints:**
  - **Hint 1:** Work out `left + right` first and keep the result in a box.
  - **Hint 2:** `typeof` gives the type of the value that follows it.
  - **Hint 3:** `typeof` binds tightly, so `typeof left + right` is wrong. Store the sum in a box, then return `typeof` that box.
- **Starter code:**

  ```js
  function plusResultType(left, right) {
    // TODO: return the type of left + right as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Percent of a Total

- **Difficulty:** Beginner
- **Concepts:** `parseFloat` with a suffix, percentages
- **Problem description:** A form field sends a discount as text, such as `'25%'`. `Number('25%')` gives `NaN` because of the `%`, but `parseFloat` reads the number at the front and ignores the rest. Fill in `percentOfTotal` so that it returns that percentage of the total: 25 percent of 200 is `200 * 25 / 100`.
- **Input:** `percentText`, a number (possibly with a decimal point) followed by `%`; and `total`, a number.
- **Output:** the percentage of the total, as a number.
- **Constraints:** `percentText` always starts with a valid number. The examples use values whose answers are exact.
- **Example:**

  ```text
  Input:  percentOfTotal('25%', 200)
  Output: 50
  Input:  percentOfTotal('12.5%', 80)
  Output: 10
  Input:  percentOfTotal('0%', 10)
  Output: 0
  ```

- **Explanation:** `parseFloat('25%')` is `25`, and `25 * 200 / 100` is `50`. The decimal `12.5` survives because `parseFloat` (unlike `parseInt`) keeps the decimal part.
- **Hints:**
  - **Hint 1:** Why is `Number` the wrong tool for `'25%'`?
  - **Hint 2:** Pick the reader that keeps decimals, and store the percentage in a `const` box.
  - **Hint 3:** Pseudocode: `percent = parseFloat(percentText)`, then `percent * total / 100`.
- **Starter code:**

  ```js
  function percentOfTotal(percentText, total) {
    // TODO: return the given percentage of the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Text That Says False

- **Difficulty:** Beginner
- **Concepts:** non-empty text is truthy, comparing text with `===`
- **Problem description:** A settings file stores switches as text: `'true'` or `'false'`. A tempting shortcut is `Boolean(text)`, but every non-empty text is truthy, so `Boolean('false')` is `true` and the feature switches **on**. Fill in `settingIsOn` so that it returns `true` only when the text is exactly `'true'`.
- **Input:** `text`, a text such as `'true'`, `'false'` or `''`.
- **Output:** the boolean `true` when `text` is exactly `'true'`, otherwise `false`.
- **Constraints:** only the exact lowercase text `'true'` means on; anything else means off.
- **Example:**

  ```text
  Input:  settingIsOn('true')
  Output: true
  Input:  settingIsOn('false')
  Output: false
  Input:  settingIsOn('')
  Output: false
  ```

- **Explanation:** The text itself carries the meaning, so compare the text with `'true'`. The comparison `text === 'true'` already evaluates to the boolean you need.
- **Hints:**
  - **Hint 1:** What does `Boolean('false')` give, and why?
  - **Hint 2:** Instead of converting, ask a question about the text.
  - **Hint 3:** `return` the strict comparison of `text` with the text `'true'`.
- **Starter code:**

  ```js
  function settingIsOn(text) {
    // TODO: return true only when the text is exactly 'true'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Compare as Text

- **Difficulty:** Beginner
- **Concepts:** `<` on two texts, dictionary order
- **Problem description:** When **both** sides of `<` are text, JavaScript compares them like words in a dictionary, one character at a time from the left, and the first difference decides. This surprises people who store numbers as text. Fill in `comesBeforeAsText` so that it returns whether `first` comes before `second` under this rule, using `<`.
- **Input:** `first` and `second`, two texts.
- **Output:** `true` if `first < second`, otherwise `false`.
- **Constraints:** both inputs are texts (not numbers).
- **Example:**

  ```text
  Input:  comesBeforeAsText('apple', 'banana')
  Output: true
  Input:  comesBeforeAsText('10', '9')
  Output: true
  Input:  comesBeforeAsText('a', 'a')
  Output: false
  ```

- **Explanation:** `'a'` comes before `'b'`, so `'apple'` comes first. For `'10'` and `'9'` the first characters are `'1'` and `'9'`, and `'1'` comes first, so `'10'` counts as "before" `'9'` even though the number ten is bigger. Equal texts are not "before" each other.
- **Hints:**
  - **Hint 1:** The comparison symbols `<` and `>` are explained in section D4 of the lesson.
  - **Hint 2:** You do not need to convert anything; the point is to see what `<` does with two texts.
  - **Hint 3:** `return first < second;`. Then predict `comesBeforeAsText('Zebra', 'apple')` and test it.
- **Starter code:**

  ```js
  function comesBeforeAsText(first, second) {
    // TODO: return true when first comes before second in dictionary order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Bump a Number Text

- **Difficulty:** Beginner
- **Concepts:** text to number to text, `Number`, `String`
- **Problem description:** A page shows a counter as text, such as `'41'`, and a "plus one" button must produce `'42'`. Adding `1` to the text directly would join and give `'411'`. Fill in `bumpNumberText` so that it converts the text to a number, adds `1`, and converts the result back to text.
- **Input:** `text`, a text holding one clean number (it may be negative or have decimals).
- **Output:** the number plus one, written as text.
- **Constraints:** `text` is a valid number.
- **Example:**

  ```text
  Input:  bumpNumberText('41')
  Output: '42'
  Input:  bumpNumberText('9')
  Output: '10'
  Input:  bumpNumberText('-1')
  Output: '0'
  ```

- **Explanation:** `'9'` becomes `9`, `9 + 1` is `10`, and `10` written as text is `'10'`. For `'-1'`, `-1 + 1` is `0`, and `String(0)` is `'0'`.
- **Hints:**
  - **Hint 1:** The job has three steps: text to number, add one, number to text.
  - **Hint 2:** Give each step its own `const` box so you can see the type change.
  - **Hint 3:** `const number = Number(text);`, then add 1 into a second box, then return `String(...)` of that box.
- **Starter code:**

  ```js
  function bumpNumberText(text) {
    // TODO: return the number in the text plus one, as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Number or Fallback

- **Difficulty:** Basic
- **Concepts:** `Number`, `Number.isNaN`, default values
- **Problem description:** A settings page reads a number the user typed, but if the text is not a valid number the program must carry on with a safe default instead of spreading `NaN` through its calculations. Fill in `numberOrFallback` so that it returns the number in the text, or `fallback` when the text does not convert to a real number. Be careful: a real `0` is a valid answer and must be kept.
- **Input:** `text`, a text that is **not blank**; and `fallback`, a number.
- **Output:** the converted number, or `fallback` when the conversion gives `NaN`.
- **Constraints:** blank text is never given.
- **Example:**

  ```text
  Input:  numberOrFallback('42', 0)
  Output: 42
  Input:  numberOrFallback('abc', 0)
  Output: 0
  Input:  numberOrFallback('12px', -1)
  Output: -1
  Input:  numberOrFallback('0', 5)
  Output: 0
  ```

- **Explanation:** `'42'` converts fine. `'abc'` and `'12px'` give `NaN`, so the fallback is returned. For `'0'` the conversion succeeds with a real `0`, so the fallback `5` must **not** be used.
- **Hints:**
  - **Hint 1:** Convert the text first and keep the result in a `const` box.
  - **Hint 2:** Decide with `Number.isNaN`, not with a plain truthiness test, so that `0` survives.
  - **Hint 3:** If the converted value is `NaN`, return `fallback`; otherwise return the converted value.
- **Starter code:**

  ```js
  function numberOrFallback(text, fallback) {
    // TODO: return the number in the text, or fallback when it is not a number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Parenthesise the Sum

- **Difficulty:** Basic
- **Concepts:** `+` works left to right, parentheses
- **Problem description:** The starter code is meant to build a message such as `'Total: 7'` from two numbers, but it returns `'Total: 34'` for `(3, 4)`. The cause is that `+` works one pair at a time from the left: `'Total: ' + 3` joins to `'Total: 3'`, and only then is `4` joined on. Fix the function so that the two numbers are **added first**, and the sum is joined to the label.
- **Input:** `first` and `second`, two numbers.
- **Output:** the text `'Total: '` followed by the sum of the two numbers.
- **Constraints:** both inputs are normal numbers.
- **Example:**

  ```text
  Input:  totalMessage(3, 4)
  Output: 'Total: 7'
  Input:  totalMessage(1.5, 2.5)
  Output: 'Total: 4'
  Input:  totalMessage(0, 0)
  Output: 'Total: 0'
  ```

- **Explanation:** Parentheses are worked out first, so `(first + second)` is a number addition that finishes before the label is joined.
- **Hints:**
  - **Hint 1:** Trace the buggy line pair by pair, as in the lesson's Dry run 1.
  - **Hint 2:** Which part of the expression should happen first?
  - **Hint 3:** Put `first + second` inside parentheses.
- **Starter code:**

  ```js
  function totalMessage(first, second) {
    // TODO: this returns 'Total: 34' for (3, 4). Make it return 'Total: 7'.
    return 'Total: ' + first + second;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Count the Truthy Values

- **Difficulty:** Basic
- **Concepts:** truthiness, `if`, counting with a `let` box
- **Problem description:** Fill in `countTruthy` so that it returns how many of its three inputs are truthy. The inputs can be any kind of value, and the eight falsy values (`false`, `0`, `-0`, `0n`, `''`, `null`, `undefined`, `NaN`) do not count. Use a counter that starts at `0` and an `if` for each input.
- **Input:** `first`, `second` and `third`, any numbers, texts, booleans, `null` or `undefined`.
- **Output:** a number from 0 to 3.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  countTruthy(1, 0, 'a')
  Output: 2
  Input:  countTruthy('', null, undefined)
  Output: 0
  Input:  countTruthy('0', 'false', ' ')
  Output: 3
  ```

- **Explanation:** In the first call `1` and `'a'` are truthy and `0` is not. In the third call all three are non-empty text, so all three are truthy, even though they look like "nothing".
- **Hints:**
  - **Hint 1:** Start a counter, as in the score-keeper example of the first lesson.
  - **Hint 2:** An `if (value)` block runs only for truthy values.
  - **Hint 3:** For each input: if it is truthy, add 1 to the counter. Then return the counter.
- **Starter code:**

  ```js
  function countTruthy(first, second, third) {
    // TODO: return how many of the three values are truthy
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Strict, Loose or Neither

- **Difficulty:** Basic
- **Concepts:** `===` against `==`, comparing the two side by side
- **Problem description:** `===` never converts; `==` converts first. For a given pair of values there are three possibilities: they are equal even with `===` (**strict**), they are equal only because `==` converted them (**loose only**), or they are different even after conversion. Fill in `compareEqualities` so that it returns `'strict'`, `'loose only'` or `'different'`.
- **Input:** `left` and `right`, any numbers, texts, booleans, `null` or `undefined`.
- **Output:** one of the three texts above.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  compareEqualities(5, 5)
  Output: 'strict'
  Input:  compareEqualities(5, '5')
  Output: 'loose only'
  Input:  compareEqualities(5, 6)
  Output: 'different'
  Input:  compareEqualities(NaN, NaN)
  Output: 'different'
  ```

- **Explanation:** `5 === 5` is `true`. `5 === '5'` is `false` but `5 == '5'` is `true`, so the pair is "loose only". `5` and `6` differ either way. `NaN` equals nothing, not even itself, with either operator.
- **Hints:**
  - **Hint 1:** Ask the strict question first. If it says yes, you are done.
  - **Hint 2:** Only then ask the loose question. Use an early `return` after each.
  - **Hint 3:** Three steps: if `===`, return `'strict'`; if `==`, return `'loose only'`; otherwise return `'different'`.
- **Starter code:**

  ```js
  function compareEqualities(left, right) {
    // TODO: return 'strict', 'loose only' or 'different'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Compare as Numbers

- **Difficulty:** Basic
- **Concepts:** convert before `<`, text versus numeric comparison
- **Problem description:** In Problem 19 you saw that `'10' < '9'` is `true`, because two texts are compared character by character. When the texts hold **numbers**, you want the numeric answer instead. Fill in `isLessAsNumbers` so that it returns `true` when the number in `firstText` is smaller than the number in `secondText`.
- **Input:** `firstText` and `secondText`, texts that each hold one clean number.
- **Output:** `true` or `false`.
- **Constraints:** both texts are valid numbers.
- **Example:**

  ```text
  Input:  isLessAsNumbers('9', '10')
  Output: true
  Input:  isLessAsNumbers('10', '9')
  Output: false
  Input:  isLessAsNumbers('5', '5')
  Output: false
  ```

- **Explanation:** As numbers, 9 is smaller than 10, so the first answer is `true`, the opposite of what `'9' < '10'` gives. Equal numbers are not "less".
- **Hints:**
  - **Hint 1:** What does `<` do when both sides are texts? What does it do when both are numbers?
  - **Hint 2:** Convert both texts before comparing.
  - **Hint 3:** Store the two converted numbers in boxes, then return the result of `<` on them.
- **Starter code:**

  ```js
  function isLessAsNumbers(firstText, secondText) {
    // TODO: return true when the first number is smaller than the second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Pair Key

- **Difficulty:** Basic
- **Concepts:** numbers joined into text, `+` with a text separator
- **Problem description:** Algorithms on grids and graphs often need one **text key** that stands for a pair of numbers, such as the cell in row 3, column 4 written as `'3,4'`. Fill in `pairKey` so that it returns the row, a comma and the column joined into one text. The comma matters: without it the pairs `(12, 3)` and `(1, 23)` would both become `'123'` and be confused with each other.
- **Input:** `row` and `column`, whole numbers that are zero or more.
- **Output:** a text of the form `'row,column'`.
- **Constraints:** both inputs are non-negative whole numbers.
- **Example:**

  ```text
  Input:  pairKey(3, 4)
  Output: '3,4'
  Input:  pairKey(0, 0)
  Output: '0,0'
  Input:  pairKey(12, 3)
  Output: '12,3'
  Input:  pairKey(1, 23)
  Output: '1,23'
  ```

- **Explanation:** Joining a number with a text turns the number into text. The last two keys differ only because of the comma.
- **Hints:**
  - **Hint 1:** Which operator joins text, and what happens when one side is a number?
  - **Hint 2:** The separator `','` is text, and `+` works left to right.
  - **Hint 3:** Join `row`, then the text `','`, then `column`.
- **Starter code:**

  ```js
  function pairKey(row, column) {
    // TODO: return the row, a comma and the column joined into one text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Nothing Check

- **Difficulty:** Basic
- **Concepts:** `null` and `undefined`, rule 2 of `==`
- **Problem description:** `null` ("deliberately nothing") and `undefined` ("never set") both mean "there is no value here", and they are different from `0`, `''` and `false`, which are real values that merely happen to be falsy. Fill in `isNothing` so that it returns `true` for `null` and `undefined` and `false` for every other value.
- **Input:** `value`, any number, text, boolean, `null` or `undefined`.
- **Output:** `true` or `false`.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  isNothing(null)
  Output: true
  Input:  isNothing(undefined)
  Output: true
  Input:  isNothing(0)
  Output: false
  Input:  isNothing('')
  Output: false
  ```

- **Explanation:** A truthiness test would wrongly say "nothing" for `0` and `''`, because they are falsy. Only `null` and `undefined` should answer `true`.
- **Hints:**
  - **Hint 1:** Why is a plain `if (value)` test wrong here? Which falsy values must give `false`?
  - **Hint 2:** Check for the two exact values with `===`, using an early `return` for each.
  - **Hint 3:** If `value === null` return `true`; if `value === undefined` return `true`; otherwise return `false`. (The improved solution shows a one-line version.)
- **Starter code:**

  ```js
  function isNothing(value) {
    // TODO: return true only for null and undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Binary Text to Number

- **Difficulty:** Basic
- **Concepts:** `parseInt` with a radix, base 2
- **Problem description:** Computers store numbers in **binary** (base 2), using only the digits `0` and `1`. The text `'1010'` in base 2 means 1 eight, 0 fours, 1 two and 0 ones: ten. The second input of `parseInt`, the radix, tells it which number system the text uses. Fill in `binaryTextToNumber` so that it returns the ordinary number that the binary text stands for.
- **Input:** `text`, a non-empty text made only of the characters `0` and `1`.
- **Output:** the number it represents, in ordinary decimal.
- **Constraints:** the text is never empty and contains only `0` and `1`.
- **Example:**

  ```text
  Input:  binaryTextToNumber('1010')
  Output: 10
  Input:  binaryTextToNumber('1')
  Output: 1
  Input:  binaryTextToNumber('11111111')
  Output: 255
  ```

- **Explanation:** `'1010'` is `8 + 0 + 2 + 0 = 10`. Eight ones are `128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255`.
- **Hints:**
  - **Hint 1:** In earlier problems you always passed `10` as the second argument of `parseInt`. What number system is `10`?
  - **Hint 2:** Binary is base 2.
  - **Hint 3:** `parseInt(text, 2)`; return its result.
- **Starter code:**

  ```js
  function binaryTextToNumber(text) {
    // TODO: return the decimal number that the binary text stands for
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Whole Number Text

- **Difficulty:** Basic
- **Concepts:** `Number.isInteger`, validating numeric text
- **Problem description:** A quantity field must hold a **whole** number. Fill in `isWholeNumberText` so that it returns `true` when the text holds a number with no fractional part, and `false` for decimals and for text that is not a number. Convert first, then use the checker `Number.isInteger(...)`, which answers `true` only for whole numbers and does not convert by itself.
- **Input:** `text`, any text that is **not blank**.
- **Output:** `true` or `false`.
- **Constraints:** blank text is never given.
- **Example:**

  ```text
  Input:  isWholeNumberText('42')
  Output: true
  Input:  isWholeNumberText('3.5')
  Output: false
  Input:  isWholeNumberText('4.0')
  Output: true
  Input:  isWholeNumberText('abc')
  Output: false
  ```

- **Explanation:** `'4.0'` converts to the number `4`, which is a whole number, so the answer is `true`: the **value** matters, not the spelling. `'abc'` converts to `NaN`, which is not a whole number.
- **Hints:**
  - **Hint 1:** Convert the text into a number first.
  - **Hint 2:** `Number.isInteger` is in the same toolbox as `Number.isNaN`.
  - **Hint 3:** Hand the converted number to the checker and return its answer.
- **Starter code:**

  ```js
  function isWholeNumberText(text) {
    // TODO: return true when the text holds a whole number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Refuse to Guess

- **Difficulty:** Basic
- **Concepts:** `typeof`, avoiding implicit coercion
- **Problem description:** Because `*` converts text automatically, `'4' * 2` quietly gives `8`. Sometimes a function should **not** guess, and should insist on a real number. Fill in `doubleIfNumber` so that it returns the input doubled when the input is a number, and `null` for every other type (text, boolean, `undefined`, and so on). Use `typeof`.
- **Input:** `value`, any number, text, boolean, `null` or `undefined` (never `NaN`).
- **Output:** `value * 2` when `value` is a number, otherwise `null`.
- **Constraints:** `value` is never `NaN`.
- **Example:**

  ```text
  Input:  doubleIfNumber(4)
  Output: 8
  Input:  doubleIfNumber('4')
  Output: null
  Input:  doubleIfNumber(true)
  Output: null
  Input:  doubleIfNumber(2.5)
  Output: 5
  ```

- **Explanation:** `typeof 4` is `'number'`, so it is doubled. `typeof '4'` is `'string'`, so the function refuses to guess what the text means and returns `null`.
- **Hints:**
  - **Hint 1:** Which tool, from the previous lesson, tells you the type of a value?
  - **Hint 2:** Compare its answer with the text `'number'` using `===`.
  - **Hint 3:** If the type is `'number'`, return the doubled value; otherwise return `null`.
- **Starter code:**

  ```js
  function doubleIfNumber(value) {
    // TODO: return value doubled when it is a number, otherwise null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: First Truthy of Three

- **Difficulty:** Intermediate
- **Concepts:** truthiness, early `return`, fallback chains
- **Problem description:** Many programs look for a setting in order: the user's choice first, then the team's, then the default. A value counts as "set" when it is truthy. Fill in `firstTruthyOfThree` so that it returns the first truthy value among `first`, `second` and `third`, checked in that order. If none of the first two is truthy, return `third`, whatever it is.
- **Input:** `first`, `second` and `third`, any numbers, texts, booleans, `null` or `undefined`.
- **Output:** the first truthy value in order, or `third` if `first` and `second` are both falsy.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  firstTruthyOfThree(0, '', 'hi')
  Output: 'hi'
  Input:  firstTruthyOfThree('a', 'b', 'c')
  Output: 'a'
  Input:  firstTruthyOfThree(0, 5, 'x')
  Output: 5
  Input:  firstTruthyOfThree(0, null, undefined)
  Output: undefined
  ```

- **Explanation:** In the first call `0` and `''` are falsy, so the search reaches `'hi'`. In the third call the search stops at `5`; `'x'` is never reached. In the last call nothing is truthy, so the answer is `third`, which is `undefined`.
- **Hints:**
  - **Hint 1:** Test the values in order, and stop at the first success.
  - **Hint 2:** An early `return` inside an `if` ends the function immediately.
  - **Hint 3:** If `first` is truthy return it; if `second` is truthy return it; after those two checks return `third`.
- **Starter code:**

  ```js
  function firstTruthyOfThree(first, second, third) {
    // TODO: return the first truthy value, or third if the first two are falsy
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Name That Falsy

- **Difficulty:** Intermediate
- **Concepts:** the falsy values and how to tell them apart
- **Problem description:** `Boolean(value)` only says "falsy"; it cannot say **which** falsy value you have. Fill in `nameTheFalsy` so that it returns a name for the falsy value it receives: `'false'`, `'zero'`, `'empty text'`, `'null'`, `'undefined'` or `'NaN'`. For any truthy value it returns `'truthy'`. Remember that `NaN` is not equal to itself, so it needs `Number.isNaN`.
- **Input:** `value`, any number, text, boolean, `null` or `undefined` (no bigints).
- **Output:** one of the seven texts above.
- **Constraints:** `-0` counts as `'zero'`.
- **Example:**

  ```text
  Input:  nameTheFalsy(0)
  Output: 'zero'
  Input:  nameTheFalsy('')
  Output: 'empty text'
  Input:  nameTheFalsy(NaN)
  Output: 'NaN'
  Input:  nameTheFalsy('0')
  Output: 'truthy'
  ```

- **Explanation:** `0` is the number zero. `''` is text with no characters. `NaN` is detected with its own checker. The text `'0'` is not empty, so it is truthy.
- **Hints:**
  - **Hint 1:** Make a checklist of the six falsy values from section C7 (leave out bigint zero).
  - **Hint 2:** Test each with an exact check: `===` for most, `Number.isNaN` for `NaN`. Use an early `return` for each.
  - **Hint 3:** After all six checks fail, the value must be truthy, so return `'truthy'`.
- **Starter code:**

  ```js
  function nameTheFalsy(value) {
    // TODO: return the name of the falsy value, or 'truthy'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: NaN Never Equals Itself

- **Difficulty:** Intermediate
- **Concepts:** equality when `NaN` is involved
- **Problem description:** Because `NaN === NaN` is `false`, a function that compares two computed results will say two failed calculations are "different". Sometimes you want them treated as the same. Fill in `sameNumber` so that it returns `true` when the two numbers are equal **or** when both are `NaN`, and `false` otherwise.
- **Input:** `first` and `second`, numbers (either may be `NaN`).
- **Output:** `true` or `false`.
- **Constraints:** both inputs are numbers (possibly `NaN`).
- **Example:**

  ```text
  Input:  sameNumber(5, 5)
  Output: true
  Input:  sameNumber(5, 6)
  Output: false
  Input:  sameNumber(NaN, NaN)
  Output: true
  Input:  sameNumber(NaN, 5)
  Output: false
  ```

- **Explanation:** The first two calls are ordinary comparisons. In the third, `===` would say `false`, but both are `NaN`, so the function must say `true`. In the fourth, only one is `NaN`, so the answer is `false`.
- **Hints:**
  - **Hint 1:** Start with the ordinary strict comparison; what does it miss?
  - **Hint 2:** `Number.isNaN` can ask the question for each input separately. You have no `&&` yet, so use one `if` inside another.
  - **Hint 3:** If `first === second` return `true`. If `first` is `NaN`, then if `second` is also `NaN` return `true`. Otherwise return `false`.
- **Starter code:**

  ```js
  function sameNumber(first, second) {
    // TODO: return true when the numbers are equal, or when both are NaN
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Empty Text Is Not Zero

- **Difficulty:** Intermediate
- **Concepts:** the blank-text trap, `Number('')` is `0`
- **Problem description:** A form has a quantity field. If the user leaves it **empty**, the program should treat it as "no quantity" (`NaN`), not as an order of zero items. The starter code simply returns `Number(text)`, which turns empty text into `0`. Fix `readQuantity` so that empty text gives `NaN`, while a real `'0'` still gives `0`, and other texts convert as usual.
- **Input:** `text`, any text that is not made only of spaces.
- **Output:** the number in the text, or `NaN` for empty text or text that is not a number.
- **Constraints:** a text of only spaces is never given (Problem 41 covers that).
- **Example:**

  ```text
  Input:  readQuantity('3')
  Output: 3
  Input:  readQuantity('')
  Output: NaN
  Input:  readQuantity('0')
  Output: 0
  Input:  readQuantity('abc')
  Output: NaN
  ```

- **Explanation:** `Number('')` is `0`, which looks like a legitimate "zero items" answer. Checking for empty text first prevents that. The text `'0'` is **not** empty, so it converts to a real `0`.
- **Hints:**
  - **Hint 1:** Run the starter code on `''` and read the failure.
  - **Hint 2:** Add one exact check before the conversion, using `===` against the empty text `''`.
  - **Hint 3:** If the text is empty, return `NaN`; otherwise return the conversion.
- **Starter code:**

  ```js
  function readQuantity(text) {
    // TODO: this returns 0 for empty text. Make it return NaN instead.
    return Number(text);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Three Kinds of Number

- **Difficulty:** Intermediate
- **Concepts:** `Number.isNaN`, `Number.isFinite`, `Infinity`
- **Problem description:** The number type contains ordinary numbers plus two special families: `NaN` ("not a number") and the infinities (`5 / 0` is `Infinity`, `-5 / 0` is `-Infinity`). Fill in `describeNumberKind` so that it classifies a number as `'not a number'`, `'infinite'` or `'finite'`. Test `NaN` first, because `Number.isFinite(NaN)` is `false` too.
- **Input:** `value`, any number, including `NaN`, `Infinity` and `-Infinity`.
- **Output:** `'not a number'`, `'infinite'` or `'finite'`.
- **Constraints:** `value` is always of type number.
- **Example:**

  ```text
  Input:  describeNumberKind(42)
  Output: 'finite'
  Input:  describeNumberKind(1 / 0)
  Output: 'infinite'
  Input:  describeNumberKind(0 / 0)
  Output: 'not a number'
  ```

- **Explanation:** `1 / 0` is `Infinity` and `0 / 0` is `NaN`. Both fail `Number.isFinite`, so the order of the checks matters: the `NaN` check must come first so that `NaN` is not mislabelled as infinite.
- **Hints:**
  - **Hint 1:** Which values make `Number.isFinite` answer `false`?
  - **Hint 2:** Separate those values: one check for `NaN`, then one for ordinary numbers.
  - **Hint 3:** If `NaN`, return `'not a number'`. If finite, return `'finite'`. Everything left is an infinity.
- **Starter code:**

  ```js
  function describeNumberKind(value) {
    // TODO: return 'not a number', 'infinite' or 'finite'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Skip the Junk

- **Difficulty:** Intermediate
- **Concepts:** `NaN` checks, accumulating only valid values
- **Problem description:** Three price boxes on a form were filled in by hand, and some contain junk such as `'n/a'`. Adding all three converted values would be ruined by one `NaN`, because `NaN` spreads through arithmetic. Fill in `sumValidTexts` so that it adds up only the texts that convert to real numbers, and skips the rest. A blank text converts to `0`, which adds nothing, so it needs no special care here.
- **Input:** `firstText`, `secondText` and `thirdText`, any texts.
- **Output:** the sum of the valid numbers (`0` if none is valid).
- **Constraints:** none.
- **Example:**

  ```text
  Input:  sumValidTexts('1', '2', '3')
  Output: 6
  Input:  sumValidTexts('1', 'abc', '3')
  Output: 4
  Input:  sumValidTexts('x', 'y', 'z')
  Output: 0
  ```

- **Explanation:** In the second call `'abc'` converts to `NaN` and is skipped, leaving `1 + 3`. In the third call nothing is valid, so the running total stays at its starting value `0`.
- **Hints:**
  - **Hint 1:** Start a running total at `0`, like the score-keeper in the first lesson.
  - **Hint 2:** Convert each text into its own box and test that box with `Number.isNaN`.
  - **Hint 3:** For each box: if it is **not** `NaN`, add it to the total. Return the total at the end.
- **Starter code:**

  ```js
  function sumValidTexts(firstText, secondText, thirdText) {
    // TODO: return the sum of the texts that are valid numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Default Only When Missing

- **Difficulty:** Intermediate
- **Concepts:** missing versus falsy, `NaN`, `null`, `undefined`
- **Problem description:** A value counts as **missing** when it is `null`, `undefined` or `NaN` (a failed conversion). Zero, empty text and `false` are real answers that merely happen to be falsy, and they must be kept. Fill in `valueOrDefault` so that it returns `fallback` when `value` is missing and `value` itself otherwise.
- **Input:** `value`, any number (including `NaN`), text, boolean, `null` or `undefined`; and `fallback`, any value.
- **Output:** `fallback` when `value` is `null`, `undefined` or `NaN`, otherwise `value`.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  valueOrDefault(5, 9)
  Output: 5
  Input:  valueOrDefault(0, 9)
  Output: 0
  Input:  valueOrDefault('', 9)
  Output: ''
  Input:  valueOrDefault(undefined, 9)
  Output: 9
  Input:  valueOrDefault(NaN, 9)
  Output: 9
  ```

- **Explanation:** `0` and `''` are falsy, but they are real values, so they are returned. `undefined` and `NaN` mean "no usable value", so the fallback is returned. A plain `if (value)` test would wrongly replace `0` and `''` (Problems 12 and 21 showed the same trap).
- **Hints:**
  - **Hint 1:** List the three missing values and the exact check for each (`NaN` is the odd one out).
  - **Hint 2:** Use an early `return fallback;` for each missing case.
  - **Hint 3:** After the three checks, return `value`.
- **Starter code:**

  ```js
  function valueOrDefault(value, fallback) {
    // TODO: return fallback only when value is null, undefined or NaN
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Glue Two Numbers

- **Difficulty:** Intermediate
- **Concepts:** number to text and back, joining digits
- **Problem description:** Writing two numbers side by side makes a bigger number: `12` next to `34` is `1234`. Arithmetic alone makes this awkward, but conversion makes it direct: turn both numbers into text, join the texts, and turn the result back into a number. Fill in `glueNumbers` that way.
- **Input:** `first` and `second`, non-negative whole numbers (small enough that the glued number is below 9007199254740991).
- **Output:** the number whose digits are those of `first` followed by those of `second`.
- **Constraints:** both inputs are non-negative whole numbers.
- **Example:**

  ```text
  Input:  glueNumbers(12, 34)
  Output: 1234
  Input:  glueNumbers(9, 34)
  Output: 934
  Input:  glueNumbers(5, 0)
  Output: 50
  Input:  glueNumbers(0, 5)
  Output: 5
  ```

- **Explanation:** `12` and `34` become `'12'` and `'34'`, which join to `'1234'`, which converts to `1234`. For `(0, 5)` the joined text is `'05'`, and `Number('05')` is `5`: leading zeros disappear.
- **Hints:**
  - **Hint 1:** What does `+` do with two numbers, and what does it do with two texts?
  - **Hint 2:** Convert each input with `String(...)` into its own box.
  - **Hint 3:** Join the two boxes with `+`, then convert the joined text with `Number(...)` and return it.
- **Starter code:**

  ```js
  function glueNumbers(first, second) {
    // TODO: return the number made by writing first and second side by side
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Three Digits to a Number

- **Difficulty:** Intermediate
- **Concepts:** digit texts to numbers, place values
- **Problem description:** A program has read a three-digit number one character at a time and holds the hundreds, tens and ones digits as three one-character texts, such as `'1'`, `'2'` and `'3'`. Fill in `digitsToNumber` so that it returns the number they spell: `123`. Convert each digit text into a number first, then multiply each by its place value (100, 10, 1) and add. This is the first step of how real parsers read numbers digit by digit.
- **Input:** `hundreds`, `tens` and `ones`, each a text of one character from `'0'` to `'9'`.
- **Output:** the three-digit number, as a number.
- **Constraints:** each input is exactly one digit character.
- **Example:**

  ```text
  Input:  digitsToNumber('1', '2', '3')
  Output: 123
  Input:  digitsToNumber('0', '0', '7')
  Output: 7
  Input:  digitsToNumber('0', '4', '0')
  Output: 40
  ```

- **Explanation:** `1 * 100 + 2 * 10 + 3 * 1` is `123`. With a leading zero, `0 * 100 + 0 * 10 + 7` is `7`.
- **Hints:**
  - **Hint 1:** What would `'1' + '2' + '3'` give, and why is that not a number?
  - **Hint 2:** Convert each digit first. Multiplication by a place value then works on real numbers.
  - **Hint 3:** `total = hundreds * 100 + tens * 10 + ones`, with each digit converted to a number first.
- **Starter code:**

  ```js
  function digitsToNumber(hundreds, tens, ones) {
    // TODO: return the number spelled by the three digit characters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Safe Average

- **Difficulty:** Intermediate
- **Concepts:** all-or-nothing validation, `NaN`, returning `null`
- **Problem description:** Compute the average of three numbers typed as text, but only when **all three** are valid. If any text is not a number, the function must return `null` ("no answer") instead of an average built on bad data. Fill in `averageOfThreeTexts`.
- **Input:** `firstText`, `secondText` and `thirdText`, texts that are never blank.
- **Output:** the average as a number, or `null` when any of the three texts is not a valid number.
- **Constraints:** none of the texts is blank. The examples use averages that are exact.
- **Example:**

  ```text
  Input:  averageOfThreeTexts('10', '20', '30')
  Output: 20
  Input:  averageOfThreeTexts('1.5', '2.5', '2')
  Output: 2
  Input:  averageOfThreeTexts('1', 'x', '3')
  Output: null
  ```

- **Explanation:** In the first call the sum is 60 and 60 / 3 is 20. In the third call `'x'` converts to `NaN`, so the function refuses to answer.
- **Hints:**
  - **Hint 1:** Convert all three texts into numbers first.
  - **Hint 2:** Decide validity before calculating: if any converted value is `NaN`, return `null` right away.
  - **Hint 3:** After the checks, return `(first + second + third) / 3`. (The improved solution shows a shorter check that uses how `NaN` spreads.)
- **Starter code:**

  ```js
  function averageOfThreeTexts(firstText, secondText, thirdText) {
    // TODO: return the average, or null when any text is not a valid number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Blank Detector

- **Difficulty:** Medium
- **Concepts:** `Number` and `parseFloat` disagree on blank text
- **Problem description:** Real input often arrives as spaces only. You cannot use `text === ''` for that, and you have no tool yet that trims spaces. But two tools **disagree** about blank text: `Number('')` and `Number('   ')` are `0`, while `parseFloat('')` and `parseFloat('   ')` are `NaN` (there is no number at the front to read). A real `'0'` gives `0` from both. Use that disagreement to fill in `isBlankText`, which returns `true` when the text is empty or made only of spaces.
- **Input:** `text`, a text made of spaces and ordinary characters.
- **Output:** `true` for empty text or spaces only, otherwise `false`.
- **Constraints:** the text never contains tabs or line breaks.
- **Example:**

  ```text
  Input:  isBlankText('')
  Output: true
  Input:  isBlankText('   ')
  Output: true
  Input:  isBlankText(' 0 ')
  Output: false
  Input:  isBlankText('abc')
  Output: false
  ```

- **Explanation:** For `'   '`: `Number` gives `0` and `parseFloat` gives `NaN`, the signature of blank text. For `' 0 '` both tools find the number `0`. For `'abc'`, `Number` gives `NaN`, so it is not even a candidate.
- **Hints:**
  - **Hint 1:** Make a small table of what `Number(text)` and `parseFloat(text)` give for `''`, `'   '`, `'0'` and `'abc'`.
  - **Hint 2:** Blank text is the only row where `Number` is `0` and `parseFloat` is `NaN`.
  - **Hint 3:** If `Number(text) === 0`, then if `Number.isNaN(parseFloat(text))`, return `true`. Otherwise return `false`.
- **Starter code:**

  ```js
  function isBlankText(text) {
    // TODO: return true when the text is empty or only spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Canonical Number Text

- **Difficulty:** Medium
- **Concepts:** round trip through `Number` and `String`
- **Problem description:** Different texts can name the same number: `'042'`, `' 42'` and `'4.2e1'` all convert to the number `42`. Some systems accept only the **standard spelling**, the exact text JavaScript itself would print for that number. A neat test is a round trip: convert the text to a number, convert the number back to text, and see whether you arrive where you started. Fill in `isCanonicalNumberText` so that it returns `true` only when the text is the standard spelling of a finite number.
- **Input:** `text`, any text.
- **Output:** `true` or `false`.
- **Constraints:** `'NaN'`, `'Infinity'` and `'-Infinity'` do not count as standard spellings of a number; return `false` for them.
- **Example:**

  ```text
  Input:  isCanonicalNumberText('42')
  Output: true
  Input:  isCanonicalNumberText('-7')
  Output: true
  Input:  isCanonicalNumberText('042')
  Output: false
  Input:  isCanonicalNumberText('4.50')
  Output: false
  Input:  isCanonicalNumberText('abc')
  Output: false
  ```

- **Explanation:** `String(Number('042'))` is `'42'`, which is not `'042'`, so the round trip changed the text: not standard. `'42'` survives the trip unchanged. `'abc'` converts to `NaN`, which is excluded.
- **Hints:**
  - **Hint 1:** Do the round trip on paper for `'4.50'` and `'42'`.
  - **Hint 2:** First reject anything that is not a finite number. `Number.isFinite` rejects `NaN` and the infinities.
  - **Hint 3:** After that check, return whether `String(` the converted number `)` is strictly equal to the original text.
- **Starter code:**

  ```js
  function isCanonicalNumberText(text) {
    // TODO: return true only when the text is the standard spelling of a finite number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Change the Base

- **Difficulty:** Medium
- **Concepts:** `parseInt` with a radix, `toString` with a radix
- **Problem description:** Programmers constantly move numbers between bases: binary (2), octal (8), decimal (10) and hexadecimal (16). Two tools do it: `parseInt(text, base)` reads a number written in that base, and `number.toString(base)` writes a number as text in that base. Fill in `changeBase` so that it reads `text` in `fromBase` and returns the same number written in `toBase`.
- **Input:** `text`, the digits of a non-negative whole number valid in `fromBase`; `fromBase` and `toBase`, whole numbers from 2 to 36.
- **Output:** the number written in `toBase`, as text (letters in lowercase).
- **Constraints:** every character of `text` is a valid digit in `fromBase`; the number is not negative.
- **Example:**

  ```text
  Input:  changeBase('1010', 2, 10)
  Output: '10'
  Input:  changeBase('ff', 16, 2)
  Output: '11111111'
  Input:  changeBase('255', 10, 16)
  Output: 'ff'
  ```

- **Explanation:** `'ff'` in base 16 is 15 * 16 + 15 = 255, and 255 written in base 2 is eight ones. The number in the middle is the same; only the way it is written changes.
- **Hints:**
  - **Hint 1:** The job has two steps with a plain number in between: text to number, then number to text.
  - **Hint 2:** For the first step `parseInt` takes the base as its second argument. For the second step, ask the number to write itself with `.toString(base)`.
  - **Hint 3:** Store the parsed number in a box, then return that box's `.toString(toBase)`.
- **Starter code:**

  ```js
  function changeBase(text, fromBase, toBase) {
    // TODO: read text in fromBase and return the number written in toBase
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Age Validator

- **Difficulty:** Medium
- **Concepts:** ordering several checks, `parseFloat`, `Number.isInteger`
- **Problem description:** A sign-up form accepts an age. A valid age is a **whole number from 0 to 120**; spaces around it are fine. Everything else is invalid: blank text, letters, leftovers such as `'12px'`, decimals, negative numbers and numbers above 120. Fill in `parseAge` so that it returns the age when the text is valid, and `-1` when it is not. Think about the order of the checks: blank text converts to `0`, which would look like a valid age if you only converted.
- **Input:** `text`, any text.
- **Output:** the age as a number, or `-1` for invalid input.
- **Constraints:** the text never starts with `0x` or `0b`.
- **Example:**

  ```text
  Input:  parseAge('25')
  Output: 25
  Input:  parseAge('  30  ')
  Output: 30
  Input:  parseAge('0')
  Output: 0
  Input:  parseAge('')
  Output: -1
  Input:  parseAge('12.5')
  Output: -1
  Input:  parseAge('121')
  Output: -1
  ```

- **Explanation:** `'0'` is a valid age. `''` is blank, `'12.5'` has a fractional part, and `'121'` is above the limit, so all three return `-1`.
- **Hints:**
  - **Hint 1:** List the ways text can be invalid: blank, not a number, not whole, below 0, above 120.
  - **Hint 2:** `parseFloat` gives `NaN` for blank text. `Number.isInteger` rejects `NaN`, decimals and infinities after `Number(text)`.
  - **Hint 3:** Use a chain of early returns: blank check, whole-number check, then the two range checks. Return the age at the end.
- **Starter code:**

  ```js
  function parseAge(text) {
    // TODO: return the age (0 to 120) or -1 when the text is not a valid age
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Safe Division of Texts

- **Difficulty:** Medium
- **Concepts:** validating inputs and results with one `Number.isFinite` check
- **Problem description:** Dividing two numbers typed as text can go wrong in three ways: a text is not a number (`NaN`), the denominator is zero (`Infinity`), or both are zero (`NaN`). Fill in `divideTexts` so that it returns the quotient as a number when it is an ordinary finite number, and `null` otherwise. Think about which single check catches all three failures after the division.
- **Input:** `numeratorText` and `denominatorText`, texts that are never blank.
- **Output:** the quotient, or `null` when the division did not produce an ordinary finite number.
- **Constraints:** neither text is blank.
- **Example:**

  ```text
  Input:  divideTexts('10', '4')
  Output: 2.5
  Input:  divideTexts('1', '0')
  Output: null
  Input:  divideTexts('0', '0')
  Output: null
  Input:  divideTexts('x', '2')
  Output: null
  ```

- **Explanation:** `10 / 4` is `2.5`. `1 / 0` is `Infinity` and `0 / 0` is `NaN`; neither is a usable answer. `Number('x')` is `NaN`, and `NaN` spreads through the division, so the quotient is `NaN`.
- **Hints:**
  - **Hint 1:** Convert both texts, divide, and look at the result.
  - **Hint 2:** Which values make `Number.isFinite` answer `false`? Compare that list with the three failures.
  - **Hint 3:** If the quotient is finite, return it; otherwise return `null`.
- **Starter code:**

  ```js
  function divideTexts(numeratorText, denominatorText) {
    // TODO: return the quotient, or null when the result is not a finite number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Classify the Input

- **Difficulty:** Medium
- **Concepts:** combining `Number`, `parseFloat`, `Number.isNaN` and `Number.isInteger`
- **Problem description:** A data-cleaning tool must sort every typed value into one of five categories, so that it can show the right error message. Fill in `classifyInput` so that it returns `'blank'` (empty or spaces only), `'integer'` (the whole text is a whole number), `'decimal'` (the whole text is a number with a fractional part), `'number with junk'` (a number at the front followed by leftovers, such as `'12px'`), or `'not a number'` (nothing usable at the front). The work is in checking the categories in a sensible order.
- **Input:** `text`, any text.
- **Output:** one of the five texts above.
- **Constraints:** the text never starts with `0x` or `0b` and is never `'Infinity'`.
- **Example:**

  ```text
  Input:  classifyInput('   ')
  Output: 'blank'
  Input:  classifyInput('-7')
  Output: 'integer'
  Input:  classifyInput('3.5')
  Output: 'decimal'
  Input:  classifyInput('3.5kg')
  Output: 'number with junk'
  Input:  classifyInput('abc')
  Output: 'not a number'
  ```

- **Explanation:** For `'3.5kg'`, `Number` gives `NaN` but `parseFloat` finds `3.5` at the front: a number plus junk. For `'abc'` both tools fail. For `'   '`, `Number` gives `0` and `parseFloat` gives `NaN`: blank text.
- **Hints:**
  - **Hint 1:** Make a table of what `Number(text)` and `parseFloat(text)` give for `''`, `'42'`, `'3.5'`, `'3.5kg'` and `'abc'`.
  - **Hint 2:** Handle blank first (Problem 41), then the case where `Number` gave `NaN`, and last the two number cases.
  - **Hint 3:** When `Number(text)` is `NaN`, ask whether `parseFloat(text)` is `NaN` too. Otherwise `Number.isInteger` separates integer from decimal.
- **Starter code:**

  ```js
  function classifyInput(text) {
    // TODO: return 'blank', 'integer', 'decimal', 'number with junk' or 'not a number'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Largest Joined Number

- **Difficulty:** Medium
- **Concepts:** joining numbers as text in both orders, comparing the results
- **Problem description:** Given two numbers, you can write them side by side in two orders: `9` then `34` gives `934`, and `34` then `9` gives `349`. Fill in `largestJoinedNumber` so that it returns the larger of the two joined numbers. This comparison is the heart of a well-known interview problem ("arrange numbers to form the largest number"). Reuse the idea from Problem 38, and compare the two candidates as **numbers**.
- **Input:** `first` and `second`, non-negative whole numbers (small enough that the joined numbers are below 9007199254740991).
- **Output:** the larger of the two numbers made by joining `first` and `second` in either order.
- **Constraints:** both inputs are non-negative whole numbers.
- **Example:**

  ```text
  Input:  largestJoinedNumber(9, 34)
  Output: 934
  Input:  largestJoinedNumber(3, 30)
  Output: 330
  Input:  largestJoinedNumber(10, 2)
  Output: 210
  Input:  largestJoinedNumber(5, 5)
  Output: 55
  ```

- **Explanation:** For `(3, 30)` the two joins are `330` and `303`, and `330` is larger. For `(10, 2)` they are `102` and `210`; the second wins even though `10` is the bigger input.
- **Hints:**
  - **Hint 1:** You need two candidates: first-then-second and second-then-first. Build each as in Problem 38.
  - **Hint 2:** Convert each joined text back to a number before comparing, so that `>` compares values and not dictionary order (Problem 19).
  - **Hint 3:** If the first candidate is larger, return it; otherwise return the second.
- **Starter code:**

  ```js
  function largestJoinedNumber(first, second) {
    // TODO: return the larger of the two numbers made by joining first and second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Break the Chain

- **Difficulty:** Medium
- **Concepts:** `==` is not transitive, applying the three rules by hand
- **Problem description:** Ordinary equality works like a chain: if A equals B and B equals C, then A equals C. Loose equality (`==`) breaks that law, which is the strongest argument for writing `===`. Fill in `isChainBroken` so that it returns `true` exactly when `first == second` and `second == third` are both `true` but `first == third` is `false`. You have no `&&` yet, so nest the `if` statements. Before you run anything, apply the three rules of `==` (section C10) to each example.
- **Input:** `first`, `second` and `third`, any numbers, texts, booleans, `null` or `undefined`.
- **Output:** `true` or `false`.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  isChainBroken('', 0, '0')
  Output: true
  Input:  isChainBroken(1, '1', true)
  Output: false
  Input:  isChainBroken(1, 2, 3)
  Output: false
  Input:  isChainBroken(null, undefined, 0)
  Output: false
  ```

- **Explanation:** `'' == 0` and `0 == '0'` are `true`, but `'' == '0'` is `false` (two texts compare as characters): broken. In the second call all three pairs are `true`, so the law holds. In the last call `undefined == 0` is `false`, so the chain never starts.
- **Hints:**
  - **Hint 1:** The function needs three questions: is `first == second`? is `second == third`? is `first == third`?
  - **Hint 2:** The chain is broken only when the first two are `true` and the third is `false`. Use one `if` inside another for "and".
  - **Hint 3:** Inside both `if` blocks, return `false` when `first == third` is `true`, and `true` otherwise. Outside, return `false`.
- **Starter code:**

  ```js
  function isChainBroken(first, second, third) {
    // TODO: return true when first == second and second == third but first != third
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Receipt Line

- **Difficulty:** Medium
- **Concepts:** validate, convert and format in one function
- **Problem description:** A till reads an item name, a quantity and a price, the last two as text from a form. Fill in `receiptLine` so that it returns a receipt line such as `'Muffin x3 = 12'` (the name, a space, `x`, the quantity, ` = `, the total). Validate first. A **clean** number is a text that is not blank and is entirely one number. The quantity must be a clean whole number of at least 1, and the price a clean finite number that is not negative. Return `'Invalid quantity'` if the quantity is invalid (checked first), then `'Invalid price'` if the price is.
- **Input:** `itemName`, a text; `quantityText` and `priceText`, texts.
- **Output:** the receipt line, or `'Invalid quantity'` or `'Invalid price'`.
- **Constraints:** the two texts never start with `0x` or `0b`. The examples have exact totals.
- **Example:**

  ```text
  Input:  receiptLine('Muffin', '3', '4')
  Output: 'Muffin x3 = 12'
  Input:  receiptLine('Tea', '2', '1.5')
  Output: 'Tea x2 = 3'
  Input:  receiptLine('Tea', 'two', '1.5')
  Output: 'Invalid quantity'
  Input:  receiptLine('Tea', '2', '')
  Output: 'Invalid price'
  Input:  receiptLine('Tea', '2.5', '1')
  Output: 'Invalid quantity'
  ```

- **Explanation:** In the first call `3 * 4` is `12`, joined to the name. `'two'` is not a number. A blank price would convert to `0`, so your validation must reject it. `2.5` is not a whole number.
- **Hints:**
  - **Hint 1:** Write a helper that turns text into a clean number or `NaN`, as in Example 4 of the lesson, and reuse it for both fields.
  - **Hint 2:** Check the quantity before the price, with an early `return` for each failure.
  - **Hint 3:** After both checks, compute `quantity * price` and join the pieces with `+`.
- **Starter code:**

  ```js
  function receiptLine(itemName, quantityText, priceText) {
    // TODO: return a receipt line, 'Invalid quantity' or 'Invalid price'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Strict Number Parser

- **Difficulty:** Medium
- **Concepts:** a parser that rejects every bad input, `Number` and `parseFloat` must agree
- **Problem description:** This capstone brings the whole topic together. Write `parseStrictNumber` so that it returns the number in `text` only when the text is a clean, finite number, and `NaN` otherwise. Outer spaces are allowed. Reject blank text, leftovers such as `'12px'`, prefixes such as `'0x1F'` (which `Number` quietly accepts as hexadecimal), `'Infinity'`, and text with no number. Accept ordinary numbers including `'3.5'`, `'-2'`, `'.5'` and the exponent form `'1e3'`. A clue: compare what `Number(text)` and `parseFloat(text)` give on each bad input.
- **Input:** `text`, any text.
- **Output:** the number, or `NaN`.
- **Constraints:** the text is never `'-0'`.
- **Example:**

  ```text
  Input:  parseStrictNumber('42')
  Output: 42
  Input:  parseStrictNumber('  3.5  ')
  Output: 3.5
  Input:  parseStrictNumber('1e3')
  Output: 1000
  Input:  parseStrictNumber('0x1F')
  Output: NaN
  Input:  parseStrictNumber('')
  Output: NaN
  ```

- **Explanation:** For `'0x1F'`, `Number` gives `31` while `parseFloat` reads only the leading `0`: they disagree. For `''` they disagree too (`0` against `NaN`). For `'42'` both give `42`, so it is accepted. For `'Infinity'` both agree, so it needs one more check.
- **Hints:**
  - **Hint 1:** Build a table with rows `'42'`, `'12px'`, `''`, `'0x1F'`, `'Infinity'` and `'abc'` and the columns `Number(text)` and `parseFloat(text)`. Where do the columns match?
  - **Hint 2:** Compare the two results with `===`. Remember that `NaN === NaN` is `false`, which conveniently rejects `'abc'`.
  - **Hint 3:** If the two readings are equal, and the value is finite (`Number.isFinite`), return it. In every other case return `NaN`. Use nested `if` statements for "and".
- **Starter code:**

  ```js
  function parseStrictNumber(text) {
    // TODO: return the number when the text is a clean finite number, otherwise NaN
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can convert with `Number`, `String`, `Boolean`, `parseInt(text, 10)` and `parseFloat`, and choose the right one for a given text.
- [ ] I can predict the result of `+`, `-`, `*`, `/` and `<` on mixed types, and fix a `+` that joined text.
- [ ] I can say what `Number('')`, `Number(null)` and `Number(undefined)` give.
- [ ] I can test for `NaN` with `Number.isNaN`, and explain why `=== NaN` never works.
- [ ] I can list the eight falsy values, and write a test that does not treat a real `0` as missing.
- [ ] I can predict `==` with its three rules, and say why I write `===`.
- [ ] I can write a function that turns messy text into a number or a clear "invalid" answer.
- [ ] I can detect blank text, leftover letters and `Infinity` in numeric input.
- [ ] I can convert numbers to text and back to build keys, join digits and change number bases.

## Solutions and Explanations

### Solution 01: Text to Number

```js
const assert = require('node:assert/strict');

function textToNumber(text) {
  return Number(text);
}

assert.equal(textToNumber('42'), 42);
assert.equal(textToNumber('  7  '), 7); // additional test: spaces at the edges are ignored
assert.equal(textToNumber('3.5'), 3.5);
assert.equal(textToNumber('42') + 1, 43); // edge case: a real number, so + adds instead of joining
console.log('Solution 01: all tests passed');
```

**Approach:** `Number(text)` is the explicit converter for numbers. It reads the whole text, ignores spaces at the two edges, and gives back a number. Because the function returns that number directly, no extra box is needed.

**Dry run:**

| Step | What happens | `text` | Handed back |
|---|---|---|---|
| 1 | The call `textToNumber('42')` starts. | `'42'` | |
| 2 | `Number(text)` reads the characters `4` and `2` and builds the number. | `'42'` | |
| 3 | `return` hands the number back. | `'42'` | `42` |

**Time complexity:** O(n), where n is the number of characters in `text`: the converter reads each character once. For the short texts here that is effectively constant.

**Space complexity:** O(1) auxiliary. No extra boxes are created.

**Edge cases:** Text with leftovers (`'12px'`) would give `NaN`, and blank text would give `0`; the constraints promise a clean number, and later problems deal with both.

**Additional test:** `textToNumber('  7  ')` returns `7` (also asserted in the code above).

### Solution 02: Number to Text

```js
const assert = require('node:assert/strict');

function numberToText(number) {
  return String(number);
}

assert.equal(numberToText(42), '42');
assert.equal(numberToText(-7), '-7');
assert.equal(numberToText(3.5), '3.5'); // additional test: a decimal keeps its point
assert.equal(numberToText(0), '0'); // edge case: zero is the text '0', not empty text
assert.equal(typeof numberToText(42), 'string');
assert.equal(numberToText(42) + 1, '421'); // it is text, so + joins
console.log('Solution 02: all tests passed');
```

**Approach:** `String(number)` writes the value as text, exactly as `console.log` would print it. The result is a genuine string, which is why adding `1` to it joins instead of adding.

**Dry run:**

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call `numberToText(42)` starts. | `42` | |
| 2 | `String(number)` writes the number as the characters `4` and `2`. | `42` | |
| 3 | `return` hands the text back. | `42` | `'42'` |

**Time complexity:** O(1). A number has at most about 25 characters when written as text, so the work does not grow with the value.

**Space complexity:** O(1) auxiliary. The returned text is bounded in size.

**Edge cases:** Zero becomes `'0'` (which is truthy text, unlike the number `0`). Negative numbers keep their minus sign.

**Additional test:** `numberToText(3.5)` returns `'3.5'` (also asserted in the code above).

### Solution 03: Anything to Yes or No

```js
const assert = require('node:assert/strict');

function valueToBoolean(value) {
  return Boolean(value);
}

assert.equal(valueToBoolean('hello'), true);
assert.equal(valueToBoolean(0), false);
assert.equal(valueToBoolean('0'), true); // additional test: non-empty text is truthy, even '0'
assert.equal(valueToBoolean(''), false); // edge case: empty text is falsy
assert.equal(valueToBoolean(null), false);
assert.equal(valueToBoolean(-1), true);
console.log('Solution 03: all tests passed');
```

**Approach:** `Boolean(value)` applies the truthy/falsy rule: it gives `false` for the eight falsy values (`false`, `0`, `-0`, `0n`, `''`, `null`, `undefined`, `NaN`) and `true` for everything else. There is nothing to compute; the converter is the whole job.

**Dry run:**

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call `valueToBoolean('0')` starts. | `'0'` | |
| 2 | `Boolean(value)` checks the falsy list: the text `'0'` is not empty and is not on the list. | `'0'` | |
| 3 | `return` hands back `true`. | `'0'` | `true` |

**Time complexity:** O(1). The check looks at the value only, not at its characters.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `'0'`, `'false'` and `' '` are all truthy because they are non-empty text. `-1` is truthy because only zero is a falsy number.

**Additional test:** `valueToBoolean('0')` returns `true` (also asserted in the code above).

### Solution 04: Add Two Typed Numbers

```js
const assert = require('node:assert/strict');

function addTypedNumbers(firstText, secondText) {
  const first = Number(firstText);
  const second = Number(secondText);
  return first + second;
}

assert.equal(addTypedNumbers('19', '3'), 22);
assert.equal(addTypedNumbers('1.5', '2.5'), 4); // additional test: decimals
assert.equal(addTypedNumbers('0', '0'), 0); // edge case: zero
assert.equal(addTypedNumbers('-5', '8'), 3);
console.log('Solution 04: all tests passed');
```

**Approach:** Convert at the boundary. Each text goes through `Number(...)` into its own `const` box, so by the time `+` runs, both sides are numbers and `+` adds. The bug-free order is always "convert, then calculate".

**Dry run:**

| Step | Line | `firstText` | `secondText` | `first` | `second` | Handed back |
|---|---|---|---|---|---|---|
| 1 | call `addTypedNumbers('19', '3')` | `'19'` | `'3'` | (none) | (none) | |
| 2 | `const first = Number(firstText);` | `'19'` | `'3'` | 19 | (none) | |
| 3 | `const second = Number(secondText);` | `'19'` | `'3'` | 19 | 3 | |
| 4 | `return first + second;` | `'19'` | `'3'` | 19 | 3 | 22 |

**Time complexity:** O(n), where n is the total number of characters in the two texts: each converter reads its text once.

**Space complexity:** O(1) auxiliary. Two extra number boxes.

**Edge cases:** Negative numbers work (`'-5'` converts to `-5`). The wrong version, `firstText + secondText`, would return `'193'`.

**Additional test:** `addTypedNumbers('1.5', '2.5')` returns `4` (also asserted in the code above).

### Solution 05: Label a Number

```js
const assert = require('node:assert/strict');

function scoreLabel(score) {
  return 'Score: ' + score;
}

assert.equal(scoreLabel(10), 'Score: 10');
assert.equal(scoreLabel(-3), 'Score: -3');
assert.equal(scoreLabel(2.5), 'Score: 2.5'); // additional test: a decimal
assert.equal(scoreLabel(0), 'Score: 0'); // edge case: zero still prints, because it becomes the text '0'
console.log('Solution 05: all tests passed');
```

**Approach:** The `+` rule says: if either side is text, turn the other side into text and join. The left side `'Score: '` is text, so `score` is converted automatically. This is implicit conversion used on purpose, and it works because the text is on the left (and `+` goes left to right).

**Dry run:**

| Step | What happens | `score` | Handed back |
|---|---|---|---|
| 1 | The call `scoreLabel(10)` starts. | `10` | |
| 2 | `'Score: ' + score` finds text on the left, so `10` becomes `'10'`. | `10` | |
| 3 | The two texts are joined: `'Score: 10'`. `return` hands it back. | `10` | `'Score: 10'` |

**Time complexity:** O(1). A number written as text is at most about 25 characters.

**Space complexity:** O(1) auxiliary. The returned text is bounded in size.

**Edge cases:** Zero works because the number `0` becomes the text `'0'` before joining (an `if (score)` test would have treated it as missing). `NaN` would print as `'Score: NaN'`.

**Additional test:** `scoreLabel(2.5)` returns `'Score: 2.5'` (also asserted in the code above).

### Solution 06: Half of Text

```js
const assert = require('node:assert/strict');

function halfOfText(text) {
  const number = Number(text);
  return number / 2;
}

assert.equal(halfOfText('9'), 4.5);
assert.equal(halfOfText('10'), 5);
assert.equal(halfOfText('-3'), -1.5); // additional test: a negative number
assert.equal(halfOfText('0'), 0); // edge case: zero
assert.equal('9' / 2, 4.5); // the operator / would have converted the text by itself
console.log('Solution 06: all tests passed');
```

**Approach:** Convert the text into a number, store it, then divide. `/` would also convert text on its own (the last assertion shows it), so the explicit `Number(text)` is not strictly required. We write it anyway: it states the intent, and the habit protects you on the day you use `+` instead, where the automatic conversion does the wrong thing.

**Dry run:**

| Step | Line | `text` | `number` | Handed back |
|---|---|---|---|---|
| 1 | call `halfOfText('9')` | `'9'` | (none) | |
| 2 | `const number = Number(text);` | `'9'` | 9 | |
| 3 | `return number / 2;` (9 / 2) | `'9'` | 9 | 4.5 |

**Time complexity:** O(n), where n is the number of characters in `text` (the conversion reads each one).

**Space complexity:** O(1) auxiliary. One extra number box.

**Edge cases:** Zero halves to zero. Negative text keeps its sign. If the text were `'abc'`, the answer would be `NaN`.

**Additional test:** `halfOfText('-3')` returns `-1.5` (also asserted in the code above).

### Solution 07: Leading Whole Number

```js
const assert = require('node:assert/strict');

function leadingWholeNumber(text) {
  return parseInt(text, 10);
}

assert.equal(leadingWholeNumber('42 apples'), 42);
assert.equal(leadingWholeNumber('7.9'), 7); // additional test: the decimal part is cut off, not rounded
assert.equal(Number.isNaN(leadingWholeNumber('apples')), true); // edge case: nothing to read
assert.equal(leadingWholeNumber('-5 degrees'), -5);
console.log('Solution 07: all tests passed');
```

**Approach:** `parseInt(text, 10)` reads digits from the front of the text (a leading minus sign is allowed) and stops at the first character that cannot be part of a whole number. Everything after that is ignored. The `10` is the radix: it says "ordinary decimal digits" and prevents surprises with texts that begin `0x`.

**Dry run (input '7.9'):**

| Step | Character read | Part of a whole number? | Value so far |
|---|---|---|---|
| 1 | `7` | yes | 7 |
| 2 | `.` | no, so reading stops | 7 |
| 3 | `return` | the rest (`.9`) is ignored | 7 is handed back |

**Time complexity:** O(n), where n is the number of characters in `text`; reading stops early at the first character that does not fit, so it is often faster.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No digit at the front gives `NaN` (`'apples'`). A decimal is truncated (`'7.9'` gives `7`, not `8`). Leading spaces are skipped.

**Additional test:** `leadingWholeNumber('7.9')` returns `7` (also asserted in the code above).

### Solution 08: Leading Decimal

```js
const assert = require('node:assert/strict');

function leadingDecimal(text) {
  return parseFloat(text);
}

assert.equal(leadingDecimal('3.5kg'), 3.5);
assert.equal(leadingDecimal('12'), 12);
assert.equal(leadingDecimal('.5x'), 0.5); // additional test: a number may start with the decimal point
assert.equal(Number.isNaN(leadingDecimal('kg')), true); // edge case: nothing to read
console.log('Solution 08: all tests passed');
```

**Approach:** `parseFloat(text)` works like `parseInt` but also accepts a decimal point (and an exponent such as `1e3`). It reads from the front and stops quietly at the first character that does not fit. It needs no radix because it only reads ordinary decimal numbers.

**Dry run (input '3.5kg'):**

| Step | Character read | Part of a decimal number? | Value so far |
|---|---|---|---|
| 1 | `3` | yes | 3 |
| 2 | `.` | yes, a decimal point | 3. |
| 3 | `5` | yes | 3.5 |
| 4 | `k` | no, so reading stops | 3.5 handed back |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A text starting with a letter gives `NaN`. A number with no decimal point is read as a whole number (`'12'` gives `12`).

**Additional test:** `leadingDecimal('.5x')` returns `0.5` (also asserted in the code above).

### Solution 09: Spot the NaN

```js
const assert = require('node:assert/strict');

function isNotANumber(value) {
  return Number.isNaN(value);
}

assert.equal(isNotANumber(NaN), true);
assert.equal(isNotANumber(5), false);
assert.equal(isNotANumber('abc'), false); // additional test: the text 'abc' is not the value NaN
assert.equal(isNotANumber(Number('abc')), true); // convert first to ask "would it fail?"
assert.equal(isNotANumber(0), false); // edge case: zero is falsy but it is a number
console.log('Solution 09: all tests passed');
```

**Approach:** `value === NaN` can never work, because `NaN` is not equal to anything, including itself. `Number.isNaN(value)` is the dedicated detector: it answers `true` only for the real `NaN` value and does no conversion. That is why `'abc'` gives `false` while the converted `Number('abc')` gives `true`.

**Dry run:**

| Step | Call | What `Number.isNaN` sees | Handed back |
|---|---|---|---|
| 1 | `isNotANumber(NaN)` | the value `NaN` | `true` |
| 2 | `isNotANumber('abc')` | a text, which is not `NaN` | `false` |
| 3 | `isNotANumber(Number('abc'))` | `Number('abc')` is `NaN` | `true` |

**Time complexity:** O(1). One check on one value.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0`, `''` and `undefined` are falsy but none of them is `NaN`, so all give `false`.

**Additional test:** `isNotANumber(Number('abc'))` returns `true` (also asserted in the code above).

### Solution 10: Count the Yeses

```js
const assert = require('node:assert/strict');

function countYeses(first, second, third) {
  const firstCount = Number(first);
  const secondCount = Number(second);
  const thirdCount = Number(third);
  return firstCount + secondCount + thirdCount;
}

assert.equal(countYeses(true, false, true), 2);
assert.equal(countYeses(false, false, false), 0); // edge case: no yeses
assert.equal(countYeses(true, true, true), 3); // additional test: all yeses
assert.equal(countYeses(false, true, false), 1);
console.log('Solution 10: all tests passed');
```

**Approach:** `Number(true)` is `1` and `Number(false)` is `0`, so a boolean converted to a number is "one if yes, zero if no". Adding the three converted values counts the yeses. This "add up the booleans" idea returns later whenever a program counts matches.

**Dry run (inputs true, false, true):**

| Step | Line | `firstCount` | `secondCount` | `thirdCount` | Handed back |
|---|---|---|---|---|---|
| 1 | call `countYeses(true, false, true)` | (none) | (none) | (none) | |
| 2 | `const firstCount = Number(first);` | 1 | (none) | (none) | |
| 3 | `const secondCount = Number(second);` | 1 | 0 | (none) | |
| 4 | `const thirdCount = Number(third);` | 1 | 0 | 1 | |
| 5 | `return firstCount + secondCount + thirdCount;` | 1 | 0 | 1 | 2 |

**Time complexity:** O(1). Three conversions and two additions.

**Space complexity:** O(1) auxiliary. Three extra boxes.

**Edge cases:** All `false` gives `0` and all `true` gives `3`. If an input were not a boolean the converter would still run (`Number('')` is `0`), which is why the constraints promise real booleans.

**Additional test:** `countYeses(true, true, true)` returns `3` (also asserted in the code above).

### Solution 11: Name or Guest

```js
const assert = require('node:assert/strict');

function displayName(name) {
  if (name) {
    return name;
  }
  return 'Guest';
}

assert.equal(displayName('Maya'), 'Maya');
assert.equal(displayName(''), 'Guest');
assert.equal(displayName(null), 'Guest'); // additional test: null means no name
assert.equal(displayName(undefined), 'Guest');
assert.equal(displayName(' '), ' '); // edge case: one space is non-empty text, so it counts as a name
console.log('Solution 11: all tests passed');
```

**Approach:** An `if` converts its condition to a boolean. The three "no name" values (`''`, `null`, `undefined`) are all falsy, and any non-empty text is truthy, so `if (name)` separates the two cases with a single test. If the block runs, `return` ends the function with the name; otherwise the last line returns the fallback.

**Dry run:**

| Step | Call | Is `name` truthy? | Block runs? | Handed back |
|---|---|---|---|---|
| 1 | `displayName('Maya')` | yes | yes, `return name;` | `'Maya'` |
| 2 | `displayName('')` | no, empty text is falsy | no, skip to the last line | `'Guest'` |
| 3 | `displayName(null)` | no, `null` is falsy | no, skip to the last line | `'Guest'` |

**Time complexity:** O(1). One truthiness check.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A name of one space is truthy, so it is returned unchanged. A text of only spaces is a different problem (blank text), handled in Problem 41.

**Additional test:** `displayName(null)` returns `'Guest'` (also asserted in the code above).

### Solution 12: Zero Is a Real Score

```js
const assert = require('node:assert/strict');

function scoreMessage(score) {
  if (Number.isNaN(score)) {
    return 'No score yet';
  }
  return 'Score: ' + score;
}

assert.equal(scoreMessage(7), 'Score: 7');
assert.equal(scoreMessage(0), 'Score: 0'); // edge case: a real zero is not "missing"
assert.equal(scoreMessage(NaN), 'No score yet');
assert.equal(scoreMessage(-2), 'Score: -2'); // additional test: a negative score
console.log('Solution 12: all tests passed');
```

**Approach:** `if (score)` asks "is the score truthy?", and `0` is falsy, so it confused a real zero with "no score". The precise question is "is the score `NaN`?", and `Number.isNaN(score)` answers exactly that. Only `NaN` takes the early return; every real number, including `0`, reaches the label.

**Dry run:**

| Step | Call | `Number.isNaN(score)` | Handed back |
|---|---|---|---|
| 1 | `scoreMessage(7)` | `false`, so skip the block | `'Score: 7'` |
| 2 | `scoreMessage(0)` | `false` (zero is a number), so skip the block | `'Score: 0'` |
| 3 | `scoreMessage(NaN)` | `true`, so the block runs | `'No score yet'` |

**Time complexity:** O(1). One check and one join.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` must give `'Score: 0'`, which was the bug. The general lesson: when `0`, `''` or `false` are valid answers, never use plain truthiness to detect "missing".

**Additional test:** `scoreMessage(-2)` returns `'Score: -2'` (also asserted in the code above).

### Solution 13: Valid Number Text

```js
const assert = require('node:assert/strict');

function isValidNumberText(text) {
  const converted = Number(text);
  if (Number.isNaN(converted)) {
    return false;
  }
  return true;
}

assert.equal(isValidNumberText('42'), true);
assert.equal(isValidNumberText('-3.5'), true);
assert.equal(isValidNumberText('12px'), false);
assert.equal(isValidNumberText('abc'), false); // additional test: no digits at all
assert.equal(isValidNumberText('1e3'), true); // edge case: scientific notation is a valid number
console.log('Solution 13: all tests passed');
```

**Approach:** Convert once and keep the result. A failed conversion produces `NaN`, so a number is valid exactly when the converted value is **not** `NaN`. The `if` asks the `NaN` question and returns the answer the other way round.

**Dry run:**

| Step | Call | `converted` | `Number.isNaN(converted)` | Handed back |
|---|---|---|---|---|
| 1 | `isValidNumberText('42')` | 42 | `false`, skip the block | `true` |
| 2 | `isValidNumberText('12px')` | `NaN` | `true`, block runs | `false` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Blank text would give `0` and be called valid, which is why the constraints exclude it. `'1e3'` is valid (it means 1000). `'Infinity'` also converts to a real value, so this function calls it valid.

**Additional test:** `isValidNumberText('1e3')` returns `true` (also asserted in the code above).

### Solution 14: Loose Equals

```js
const assert = require('node:assert/strict');

function looseEquals(left, right) {
  return left == right;
}

assert.equal(looseEquals(5, '5'), true);
assert.equal(looseEquals(null, undefined), true);
assert.equal(looseEquals(null, 0), false);
assert.equal(looseEquals(NaN, NaN), false); // edge case: NaN equals nothing
assert.equal(looseEquals(0, ''), true); // additional test: rule 3 turns '' into 0
assert.equal(looseEquals('', '0'), false); // both are text, so rule 1 compares the characters
console.log('Solution 14: all tests passed');
```

**Approach:** The function is one comparison; the learning is in predicting it. Rule 1: same type behaves like `===`. Rule 2: `null` and `undefined` equal only each other. Rule 3: otherwise both sides are converted to numbers and compared. Notice that `0 == ''` and `0 == '0'` are `true` but `'' == '0'` is `false`: `==` is not even transitive, which is why real code uses `===`.

**Dry run:**

| Step | Call | Rule used | Conversion | Handed back |
|---|---|---|---|---|
| 1 | `looseEquals(5, '5')` | 3 | `'5'` becomes 5, then `5 == 5` | `true` |
| 2 | `looseEquals(null, 0)` | 2 | none: `null` equals only `undefined` | `false` |
| 3 | `looseEquals(0, '')` | 3 | `''` becomes 0, then `0 == 0` | `true` |
| 4 | `looseEquals('', '0')` | 1 | none: two texts, different characters | `false` |

**Time complexity:** O(1) for numbers and short texts (comparing two texts takes time proportional to their length).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `NaN == NaN` is `false`. Mixing a boolean with a number or text also converts: `false == '0'` is `true`.

**Additional test:** `looseEquals(0, '')` returns `true` (also asserted in the code above).

### Solution 15: Same Number, Different Text

```js
const assert = require('node:assert/strict');

function sameQuantity(firstText, secondText) {
  const first = Number(firstText);
  const second = Number(secondText);
  return first === second;
}

assert.equal(sameQuantity('10', '10.0'), true);
assert.equal(sameQuantity('5', '05'), true); // additional test: a leading zero is only a spelling
assert.equal(sameQuantity('5', '6'), false);
assert.equal(sameQuantity('0', '-0'), true); // edge case: zero and negative zero are equal
assert.equal('10' === '10.0', false); // comparing the texts directly gives the wrong answer
console.log('Solution 15: all tests passed');
```

**Approach:** `===` on two texts compares characters, so different spellings of one number are "different". Converting first compares the **values**. Both conversions are stored in named boxes, and the strict comparison of the two numbers is the answer.

**Dry run:**

| Step | Line | `first` | `second` | Handed back |
|---|---|---|---|---|
| 1 | call `sameQuantity('10', '10.0')` | (none) | (none) | |
| 2 | `const first = Number(firstText);` | 10 | (none) | |
| 3 | `const second = Number(secondText);` | 10 | 10 | |
| 4 | `return first === second;` | 10 | 10 | `true` |

**Time complexity:** O(n), where n is the total number of characters in the two texts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If either text were not a number, the converted value would be `NaN`, and `NaN === NaN` is `false`. The constraints rule that out. Problem 33 deals with `NaN` equality.

**Additional test:** `sameQuantity('5', '05')` returns `true` (also asserted in the code above).

### Solution 16: Result Type of Plus

```js
const assert = require('node:assert/strict');

function plusResultType(left, right) {
  const result = left + right;
  return typeof result;
}

assert.equal(plusResultType(5, 5), 'number');
assert.equal(plusResultType(5, '5'), 'string');
assert.equal(plusResultType(true, 1), 'number');
assert.equal(plusResultType(null, 'x'), 'string');
assert.equal(plusResultType(undefined, 1), 'number'); // edge case: the result is NaN, which is still a number
assert.equal(plusResultType('', 0), 'string'); // additional test: empty text still counts as text
console.log('Solution 16: all tests passed');
```

**Approach:** Let JavaScript do the `+` and inspect the result. The sum goes into a box first because `typeof` applies to the value right after it: `typeof left + right` would apply `typeof` to `left` alone and then join the answer with `right`. The rule being practised: any text on either side makes the result text; otherwise the result is a number.

**Dry run:**

| Step | Call | Text on either side? | `result` | Handed back |
|---|---|---|---|---|
| 1 | `plusResultType(5, '5')` | yes, so join | `'55'` | `'string'` |
| 2 | `plusResultType(true, 1)` | no, so add (`true` is 1) | 2 | `'number'` |
| 3 | `plusResultType(undefined, 1)` | no, so add (`undefined` is `NaN`) | `NaN` | `'number'` |

**Time complexity:** O(1) for numbers; joining text takes time proportional to the lengths of the two texts.

**Space complexity:** O(1) auxiliary for numbers; a joined text takes space proportional to its length.

**Edge cases:** `undefined + 1` is `NaN`, whose type is `'number'`. The empty text `''` is still text, so `'' + 0` joins to `'0'`.

**Additional test:** `plusResultType('', 0)` returns `'string'` (also asserted in the code above).

### Solution 17: Percent of a Total

```js
const assert = require('node:assert/strict');

function percentOfTotal(percentText, total) {
  const percent = parseFloat(percentText);
  return percent * total / 100;
}

assert.equal(percentOfTotal('25%', 200), 50);
assert.equal(percentOfTotal('12.5%', 80), 10); // additional test: the decimal part is kept
assert.equal(percentOfTotal('0%', 10), 0); // edge case: zero percent
assert.equal(percentOfTotal('100%', 7), 7);
console.log('Solution 17: all tests passed');
```

**Approach:** The `%` after the number makes `Number('25%')` fail with `NaN`. `parseFloat` reads `25` from the front and ignores the rest. Then the usual formula applies: multiply by the percentage and divide by 100. Keeping the number in a named box separates the parsing step from the calculation.

**Dry run:**

| Step | Line | `percentText` | `percent` | Handed back |
|---|---|---|---|---|
| 1 | call `percentOfTotal('25%', 200)` | `'25%'` | (none) | |
| 2 | `const percent = parseFloat(percentText);` (reads 25, stops at `%`) | `'25%'` | 25 | |
| 3 | `return percent * total / 100;` (25 * 200 = 5000, then / 100) | `'25%'` | 25 | 50 |

**Time complexity:** O(n), where n is the number of characters in `percentText`; the arithmetic is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `'0%'` gives 0. `parseInt` would turn `'12.5%'` into `12`, which is why `parseFloat` is the right tool.

**Additional test:** `percentOfTotal('12.5%', 80)` returns `10` (also asserted in the code above).

### Solution 18: Text That Says False

```js
const assert = require('node:assert/strict');

function settingIsOn(text) {
  return text === 'true';
}

assert.equal(settingIsOn('true'), true);
assert.equal(settingIsOn('false'), false);
assert.equal(settingIsOn(''), false); // edge case: empty text is off
assert.equal(settingIsOn('TRUE'), false); // additional test: only the exact lowercase text counts
assert.equal(Boolean('false'), true); // the trap: non-empty text is truthy, whatever it says
console.log('Solution 18: all tests passed');
```

**Approach:** The meaning lives in the characters of the text, not in its truthiness, so compare the text itself. `text === 'true'` evaluates to a boolean, which is exactly the answer, so it can be returned directly without an `if`.

**Dry run:**

| Step | Call | `text === 'true'` asks | Handed back |
|---|---|---|---|
| 1 | `settingIsOn('true')` | are the two texts identical? yes | `true` |
| 2 | `settingIsOn('false')` | `'false'` against `'true'`: different | `false` |
| 3 | `settingIsOn('')` | empty text against `'true'`: different | `false` |

**Time complexity:** O(n), where n is the length of the shorter text being compared (at most 4 here, so effectively O(1)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Capitalisation matters (`'TRUE'` is off). Any other word, such as `'yes'`, is off as well, because only the exact text `'true'` turns the setting on.

**Additional test:** `settingIsOn('TRUE')` returns `false` (also asserted in the code above).

### Solution 19: Compare as Text

```js
const assert = require('node:assert/strict');

function comesBeforeAsText(first, second) {
  return first < second;
}

assert.equal(comesBeforeAsText('apple', 'banana'), true);
assert.equal(comesBeforeAsText('10', '9'), true); // the surprise: text is compared character by character
assert.equal(comesBeforeAsText('a', 'a'), false); // edge case: equal texts
assert.equal(comesBeforeAsText('b', 'a'), false);
assert.equal(comesBeforeAsText('Zebra', 'apple'), true); // additional test: capitals sort before small letters
console.log('Solution 19: all tests passed');
```

**Approach:** With two texts, `<` compares character by character from the left, and the first position where they differ decides. Nothing is converted to a number, so `'10'` against `'9'` is settled at the first character (`'1'` before `'9'`). Capital letters come before small letters in this ordering, so `'Zebra'` is before `'apple'`.

**Dry run (inputs '10' and '9'):**

| Step | Position compared | Characters | Decision |
|---|---|---|---|
| 1 | first | `'1'` against `'9'` | `'1'` comes first, so the comparison is settled |
| 2 | `return` | `'10' < '9'` is `true` | `true` is handed back |

**Time complexity:** O(n), where n is the length of the shorter text, because the comparison stops at the first difference.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal texts give `false`. A text that is a prefix of another comes first (`'app' < 'apple'`). Problem 25 shows how to compare the **numbers** instead.

**Additional test:** `comesBeforeAsText('Zebra', 'apple')` returns `true` (also asserted in the code above).

### Solution 20: Bump a Number Text

```js
const assert = require('node:assert/strict');

function bumpNumberText(text) {
  const number = Number(text);
  const bumped = number + 1;
  return String(bumped);
}

assert.equal(bumpNumberText('41'), '42');
assert.equal(bumpNumberText('9'), '10');
assert.equal(bumpNumberText('-1'), '0'); // edge case: the result is zero
assert.equal(bumpNumberText('2.5'), '3.5'); // additional test: a decimal
assert.equal('41' + 1, '411'); // the bug this function avoids
console.log('Solution 20: all tests passed');
```

**Approach:** Convert, calculate, convert back: three steps, three boxes (`number`, `bumped`, and the returned text). The calculation happens while the value is a number, so `+` adds. Only at the end is the answer turned back into text with `String(...)`, because the caller expects text.

**Dry run:**

| Step | Line | `text` | `number` | `bumped` | Handed back |
|---|---|---|---|---|---|
| 1 | call `bumpNumberText('9')` | `'9'` | (none) | (none) | |
| 2 | `const number = Number(text);` | `'9'` | 9 | (none) | |
| 3 | `const bumped = number + 1;` | `'9'` | 9 | 10 | |
| 4 | `return String(bumped);` | `'9'` | 9 | 10 | `'10'` |

**Time complexity:** O(n), where n is the number of characters in `text`; the addition and the final conversion are constant work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `'-1'` gives `'0'` (the text of zero). A decimal keeps its point. Text that is not a number would give `'NaN'`; the constraints rule it out.

**Additional test:** `bumpNumberText('2.5')` returns `'3.5'` (also asserted in the code above).

### Solution 21: Number or Fallback

```js
const assert = require('node:assert/strict');

function numberOrFallback(text, fallback) {
  const converted = Number(text);
  if (Number.isNaN(converted)) {
    return fallback;
  }
  return converted;
}

assert.equal(numberOrFallback('42', 0), 42);
assert.equal(numberOrFallback('abc', 0), 0);
assert.equal(numberOrFallback('12px', -1), -1); // additional test: leftover letters
assert.equal(numberOrFallback('0', 5), 0); // edge case: a real zero is kept, not replaced
console.log('Solution 21: all tests passed');
```

**Approach:** Convert once, then ask the precise question "is the result `NaN`?". Only then fall back. A plain truthiness test (`if (converted)`) would also fall back for a real `0`, which is the same bug as in Problem 12. Using `Number.isNaN` keeps zero.

**Dry run:**

| Step | Call | `converted` | `Number.isNaN(converted)` | Handed back |
|---|---|---|---|---|
| 1 | `numberOrFallback('42', 0)` | 42 | `false` | 42 |
| 2 | `numberOrFallback('12px', -1)` | `NaN` | `true`, so return `fallback` | -1 |
| 3 | `numberOrFallback('0', 5)` | 0 | `false` | 0 |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A real `0` is kept. Blank text would convert to `0` and be accepted, which is why the constraints exclude it (Problem 34 handles blank text).

**Additional test:** `numberOrFallback('12px', -1)` returns `-1` (also asserted in the code above).

### Solution 22: Parenthesise the Sum

```js
const assert = require('node:assert/strict');

function totalMessage(first, second) {
  return 'Total: ' + (first + second);
}

assert.equal(totalMessage(3, 4), 'Total: 7');
assert.equal(totalMessage(1.5, 2.5), 'Total: 4');
assert.equal(totalMessage(0, 0), 'Total: 0'); // edge case: zero
assert.equal('Total: ' + 3 + 4, 'Total: 34'); // the bug, for comparison
console.log('Solution 22: all tests passed');
```

**Approach:** `+` works left to right, one pair at a time. Without parentheses the first pair is `'Total: ' + 3`, which is text plus a number, so it joins; every later `+` then also meets text and joins. Parentheses are worked out first, so `(first + second)` is two numbers added into one number, and only that single number is joined to the label.

**Dry run (inputs 3 and 4):**

| Step | Expression part | Types | Result |
|---|---|---|---|
| 1 | `(first + second)`, worked out first | number and number: add | `7` |
| 2 | `'Total: ' + 7` | text and number: join | `'Total: 7'` |
| 3 | `return` | | `'Total: 7'` is handed back |

The buggy version instead computes `'Total: ' + 3` (giving `'Total: 3'`), then `'Total: 3' + 4` (giving `'Total: 34'`).

**Time complexity:** O(1). One addition and one join of short text.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `(0, 0)` gives `'Total: 0'`. If either input were text, the parenthesised `+` would join instead of adding, so convert text inputs first.

**Additional test:** `totalMessage(1.5, 2.5)` returns `'Total: 4'` (also asserted in the code above).

### Solution 23: Count the Truthy Values

```js
const assert = require('node:assert/strict');

function countTruthy(first, second, third) {
  let count = 0;
  if (first) {
    count = count + 1;
  }
  if (second) {
    count = count + 1;
  }
  if (third) {
    count = count + 1;
  }
  return count;
}

assert.equal(countTruthy(1, 0, 'a'), 2);
assert.equal(countTruthy('', null, undefined), 0);
assert.equal(countTruthy('0', 'false', ' '), 3); // additional test: non-empty text is always truthy
assert.equal(countTruthy(NaN, 0, false), 0); // edge case: more falsy values
console.log('Solution 23: all tests passed');
```

**Approach:** A `let` box named `count` starts at `0`. Each `if` converts one input to a boolean and, when it is truthy, adds one to the counter. The three `if` statements run one after another (none of them returns early), so every input gets its turn.

**Dry run (inputs 1, 0, 'a'):**

| Step | Line | Truthy? | `count` |
|---|---|---|---|
| 1 | `let count = 0;` | | 0 |
| 2 | `if (first)`: `1` | yes, so `count = count + 1` | 1 |
| 3 | `if (second)`: `0` | no, block skipped | 1 |
| 4 | `if (third)`: `'a'` | yes, so `count = count + 1` | 2 |
| 5 | `return count;` | | 2 is handed back |

**Time complexity:** O(1). Three checks.

**Space complexity:** O(1) auxiliary. One counter.

**Edge cases:** `'0'`, `'false'` and `' '` are truthy text. `NaN` and `0` are falsy numbers.

**Additional test:** `countTruthy('0', 'false', ' ')` returns `3` (also asserted in the code above).

#### Improved approach: convert each value to a number

```js
const assert = require('node:assert/strict');

function countTruthy(first, second, third) {
  return Number(Boolean(first)) + Number(Boolean(second)) + Number(Boolean(third));
}

assert.equal(countTruthy(1, 0, 'a'), 2);
assert.equal(countTruthy('', null, undefined), 0);
assert.equal(countTruthy('0', 'false', ' '), 3);
console.log('Solution 23 (improved): all tests passed');
```

**Trade-offs:** This chains two conversions you already know: `Boolean(value)` gives `true` or `false`, and `Number(...)` turns that into `1` or `0` (Problems 03 and 10), so the sum is the count. It is shorter, but it is harder to extend when each check needs its own condition; the `if` version can change one test without touching the others.

### Solution 24: Strict, Loose or Neither

```js
const assert = require('node:assert/strict');

function compareEqualities(left, right) {
  if (left === right) {
    return 'strict';
  }
  if (left == right) {
    return 'loose only';
  }
  return 'different';
}

assert.equal(compareEqualities(5, 5), 'strict');
assert.equal(compareEqualities(5, '5'), 'loose only');
assert.equal(compareEqualities(5, 6), 'different');
assert.equal(compareEqualities(NaN, NaN), 'different'); // edge case: NaN equals nothing
assert.equal(compareEqualities(null, undefined), 'loose only'); // additional test: rule 2 of ==
assert.equal(compareEqualities('', 0), 'loose only');
console.log('Solution 24: all tests passed');
```

**Approach:** The strict question comes first because it is the stronger claim: anything equal under `===` is also equal under `==`. If the pair is not strictly equal, ask the loose question. If that also fails, the pair is different even after conversion. Each `if` returns early, so later lines run only when the earlier tests failed.

**Dry run:**

| Step | Call | `left === right`? | `left == right`? | Handed back |
|---|---|---|---|---|
| 1 | `compareEqualities(5, 5)` | yes | (not asked) | `'strict'` |
| 2 | `compareEqualities(5, '5')` | no | yes (`'5'` becomes 5) | `'loose only'` |
| 3 | `compareEqualities(5, 6)` | no | no | `'different'` |

**Time complexity:** O(1) for numbers and short texts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `NaN` against `NaN` is `'different'` under both operators. `null` against `undefined` is `'loose only'`: rule 2 makes them loosely equal, but they are different types.

**Additional test:** `compareEqualities(null, undefined)` returns `'loose only'` (also asserted in the code above).

### Solution 25: Compare as Numbers

```js
const assert = require('node:assert/strict');

function isLessAsNumbers(firstText, secondText) {
  const first = Number(firstText);
  const second = Number(secondText);
  return first < second;
}

assert.equal(isLessAsNumbers('9', '10'), true);
assert.equal(isLessAsNumbers('10', '9'), false);
assert.equal(isLessAsNumbers('5', '5'), false); // edge case: equal numbers are not less
assert.equal('9' < '10', false); // additional test: the text comparison gives the opposite answer
console.log('Solution 25: all tests passed');
```

**Approach:** Convert both texts, then compare the numbers. `<` on two numbers is numeric, while `<` on two texts is dictionary order (Problem 19). The conversion decides which kind of comparison happens.

**Dry run (inputs '9' and '10'):**

| Step | Line | `first` | `second` | Handed back |
|---|---|---|---|---|
| 1 | call `isLessAsNumbers('9', '10')` | (none) | (none) | |
| 2 | `const first = Number(firstText);` | 9 | (none) | |
| 3 | `const second = Number(secondText);` | 9 | 10 | |
| 4 | `return first < second;` (9 < 10) | 9 | 10 | `true` |

**Time complexity:** O(n), where n is the total number of characters in both texts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal numbers give `false`. Negative numbers compare correctly as numbers (`'-2'` is less than `'1'`), whereas as texts the minus sign would be compared as a character.

**Additional test:** `'9' < '10'` evaluates to `false`, while `isLessAsNumbers('9', '10')` is `true` (both asserted above).

### Solution 26: Pair Key

```js
const assert = require('node:assert/strict');

function pairKey(row, column) {
  return row + ',' + column;
}

assert.equal(pairKey(3, 4), '3,4');
assert.equal(pairKey(0, 0), '0,0');
assert.equal(pairKey(12, 3), '12,3');
assert.equal(pairKey(1, 23), '1,23');
assert.equal(pairKey(12, 3) === pairKey(1, 23), false); // additional test: the comma keeps the pairs apart
assert.equal(typeof pairKey(5, 6), 'string');
console.log('Solution 26: all tests passed');
```

**Approach:** `+` works left to right. The first pair is `row + ','`: a number and a text, so `row` is turned into text and joined. The second pair is that text plus `column`, so `column` is also turned into text. The comma separates the two numbers so different pairs never produce the same key. Such keys are used later as the labels of visited cells and graph edges.

**Dry run (inputs 12 and 3):**

| Step | Expression part | Types | Result |
|---|---|---|---|
| 1 | `row + ','` | number and text: join | `'12,'` |
| 2 | `'12,' + column` | text and number: join | `'12,3'` |
| 3 | `return` | | `'12,3'` is handed back |

**Time complexity:** O(1) for ordinary numbers: each number has a bounded number of digits.

**Space complexity:** O(1) auxiliary; the returned key has a bounded length.

**Edge cases:** `(0, 0)` gives `'0,0'`: zero is turned into the text `'0'`. Without the comma, `(12, 3)` and `(1, 23)` would both give `'123'`.

**Additional test:** `pairKey(12, 3) === pairKey(1, 23)` is `false` (also asserted in the code above).

### Solution 27: Nothing Check

```js
const assert = require('node:assert/strict');

function isNothing(value) {
  if (value === null) {
    return true;
  }
  if (value === undefined) {
    return true;
  }
  return false;
}

assert.equal(isNothing(null), true);
assert.equal(isNothing(undefined), true);
assert.equal(isNothing(0), false); // edge case: zero is a real value
assert.equal(isNothing(''), false);
assert.equal(isNothing(NaN), false);
assert.equal(isNothing(false), false); // additional test: false is a real answer
console.log('Solution 27: all tests passed');
```

**Approach:** Ask for the two exact values with `===`. A truthiness test cannot work, because `0`, `''`, `false` and `NaN` are falsy yet are real values that must give `false`. Each exact check returns early; if neither matches, the value is something, so the function returns `false`.

**Dry run:**

| Step | Call | `value === null`? | `value === undefined`? | Handed back |
|---|---|---|---|---|
| 1 | `isNothing(null)` | yes | (not asked) | `true` |
| 2 | `isNothing(undefined)` | no | yes | `true` |
| 3 | `isNothing(0)` | no | no | `false` |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0`, `''`, `false` and `NaN` are all "something". Only `null` and `undefined` mean "nothing".

**Additional test:** `isNothing(false)` returns `false` (also asserted in the code above).

#### Improved approach: the one safe use of `==`

```js
const assert = require('node:assert/strict');

function isNothing(value) {
  return value == null;
}

assert.equal(isNothing(null), true);
assert.equal(isNothing(undefined), true);
assert.equal(isNothing(0), false);
assert.equal(isNothing(''), false);
console.log('Solution 27 (improved): all tests passed');
```

**Trade-offs:** Rule 2 of `==` says `null` and `undefined` are equal to each other and to nothing else, so `value == null` is `true` for exactly those two. It is one line and is the single pattern where programmers commonly accept `==`. The two-check version is longer, but every reader understands it without knowing rule 2.

### Solution 28: Binary Text to Number

```js
const assert = require('node:assert/strict');

function binaryTextToNumber(text) {
  return parseInt(text, 2);
}

assert.equal(binaryTextToNumber('1010'), 10);
assert.equal(binaryTextToNumber('1'), 1);
assert.equal(binaryTextToNumber('11111111'), 255);
assert.equal(binaryTextToNumber('0'), 0); // edge case: zero
assert.equal(binaryTextToNumber('0001'), 1); // additional test: leading zeros do not change the value
console.log('Solution 28: all tests passed');
```

**Approach:** The radix `2` tells `parseInt` to read the digits in base 2. Each position is worth twice the position to its right, so the value is the sum of the place values where the digit is `1`.

**Dry run (input '1010'):**

| Step | Digit | Place value | Contribution | Running total |
|---|---|---|---|---|
| 1 | `1` | 8 | 8 | 8 |
| 2 | `0` | 4 | 0 | 8 |
| 3 | `1` | 2 | 2 | 10 |
| 4 | `0` | 1 | 0 | 10 |

`parseInt` hands back 10.

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Leading zeros are allowed. If the text contained another digit, such as `'102'`, `parseInt(text, 2)` would stop at the `2` and return `2`, so it is not a validator.

**Additional test:** `binaryTextToNumber('0001')` returns `1` (also asserted in the code above).

### Solution 29: Whole Number Text

```js
const assert = require('node:assert/strict');

function isWholeNumberText(text) {
  const converted = Number(text);
  return Number.isInteger(converted);
}

assert.equal(isWholeNumberText('42'), true);
assert.equal(isWholeNumberText('3.5'), false);
assert.equal(isWholeNumberText('4.0'), true); // additional test: the value is whole even though the spelling has a point
assert.equal(isWholeNumberText('abc'), false); // edge case: NaN is not a whole number
assert.equal(isWholeNumberText('-7'), true);
console.log('Solution 29: all tests passed');
```

**Approach:** Convert the text, then ask whether the number is whole. `Number.isInteger` returns `true` only for whole numbers and does no conversion, which is why the explicit `Number(text)` comes first. `NaN` and `Infinity` are not whole numbers, so failed conversions give `false` with no extra check.

**Dry run:**

| Step | Call | `converted` | `Number.isInteger(converted)` | Handed back |
|---|---|---|---|---|
| 1 | `isWholeNumberText('4.0')` | 4 | `true` | `true` |
| 2 | `isWholeNumberText('3.5')` | 3.5 | `false` | `false` |
| 3 | `isWholeNumberText('abc')` | `NaN` | `false` | `false` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Blank text would convert to `0`, a whole number, so the constraints exclude it. `'1e3'` converts to `1000` and counts as whole.

**Additional test:** `isWholeNumberText('4.0')` returns `true` (also asserted in the code above).

### Solution 30: Refuse to Guess

```js
const assert = require('node:assert/strict');

function doubleIfNumber(value) {
  if (typeof value === 'number') {
    return value * 2;
  }
  return null;
}

assert.equal(doubleIfNumber(4), 8);
assert.equal(doubleIfNumber('4'), null);
assert.equal(doubleIfNumber(true), null);
assert.equal(doubleIfNumber(undefined), null); // additional test: undefined is not a number
assert.equal(doubleIfNumber(0), 0); // edge case: zero is a number and is doubled
assert.equal('4' * 2, 8); // what implicit coercion would have done
console.log('Solution 30: all tests passed');
```

**Approach:** `typeof value` names the type as text, so `typeof value === 'number'` is a precise question that never converts. Only genuine numbers are doubled; everything else gets `null`, the "no answer" value. Compare the last assertion: without the check, `'4' * 2` would silently succeed.

**Dry run:**

| Step | Call | `typeof value` | `=== 'number'`? | Handed back |
|---|---|---|---|---|
| 1 | `doubleIfNumber(4)` | `'number'` | yes, `4 * 2` | 8 |
| 2 | `doubleIfNumber('4')` | `'string'` | no | `null` |
| 3 | `doubleIfNumber(true)` | `'boolean'` | no | `null` |

**Time complexity:** O(1). One type check and at most one multiplication.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero is a number, so `0` doubles to `0` (it would be missed by a truthiness test). `NaN` also has the type `'number'`, which is why the constraints exclude it.

**Additional test:** `doubleIfNumber(undefined)` returns `null` (also asserted in the code above).

### Solution 31: First Truthy of Three

```js
const assert = require('node:assert/strict');

function firstTruthyOfThree(first, second, third) {
  if (first) {
    return first;
  }
  if (second) {
    return second;
  }
  return third;
}

assert.equal(firstTruthyOfThree(0, '', 'hi'), 'hi');
assert.equal(firstTruthyOfThree('a', 'b', 'c'), 'a');
assert.equal(firstTruthyOfThree(0, 5, 'x'), 5); // additional test: the search stops at the first truthy value
assert.equal(firstTruthyOfThree(0, null, undefined), undefined); // edge case: nothing is truthy
assert.equal(firstTruthyOfThree('', 0, false), false);
console.log('Solution 31: all tests passed');
```

**Approach:** Check the values in priority order and stop at the first success. Each `if` converts its value to a boolean; a truthy value is returned at once, and `return` ends the function so later values are never examined. After the two checks, `third` is returned whether it is truthy or not, which covers both "third is the last chance" and "nothing was truthy".

**Dry run (inputs 0, null, undefined):**

| Step | Line | Value tested | Truthy? | Handed back |
|---|---|---|---|---|
| 1 | `if (first)` | `0` | no, skip | |
| 2 | `if (second)` | `null` | no, skip | |
| 3 | `return third;` | `undefined` | not tested | `undefined` |

**Time complexity:** O(1). At most two checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A truthy `second` hides everything after it. When all three are falsy, `third` is returned unchanged (`undefined`, `false`, `0`, whatever it is).

**Additional test:** `firstTruthyOfThree(0, 5, 'x')` returns `5` (also asserted in the code above).

### Solution 32: Name That Falsy

```js
const assert = require('node:assert/strict');

function nameTheFalsy(value) {
  if (value === false) {
    return 'false';
  }
  if (value === 0) {
    return 'zero';
  }
  if (value === '') {
    return 'empty text';
  }
  if (value === null) {
    return 'null';
  }
  if (value === undefined) {
    return 'undefined';
  }
  if (Number.isNaN(value)) {
    return 'NaN';
  }
  return 'truthy';
}

assert.equal(nameTheFalsy(0), 'zero');
assert.equal(nameTheFalsy(''), 'empty text');
assert.equal(nameTheFalsy(NaN), 'NaN');
assert.equal(nameTheFalsy('0'), 'truthy');
assert.equal(nameTheFalsy(false), 'false');
assert.equal(nameTheFalsy(null), 'null');
assert.equal(nameTheFalsy(undefined), 'undefined');
assert.equal(nameTheFalsy(-0), 'zero'); // edge case: negative zero equals zero with ===
assert.equal(nameTheFalsy('false'), 'truthy'); // additional test: text that spells a falsy word
console.log('Solution 32: all tests passed');
```

**Approach:** Each falsy value gets one exact check, and each check returns early. Strict equality works for `false`, `0`, `''`, `null` and `undefined` because those values equal only themselves. `NaN` is the exception: `NaN === NaN` is `false`, so it needs `Number.isNaN`. When all six checks fail the value cannot be falsy, so it must be truthy.

**Dry run (input NaN):**

| Step | Check | Result |
|---|---|---|
| 1 | `NaN === false` | no |
| 2 | `NaN === 0` | no |
| 3 | `NaN === ''` | no |
| 4 | `NaN === null`, `NaN === undefined` | no, no |
| 5 | `Number.isNaN(NaN)` | yes, `return 'NaN'` |

**Time complexity:** O(1). At most seven checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `-0 === 0` is `true`, so negative zero is named `'zero'`. Text that spells a falsy word (`'false'`) is truthy. Bigint zero is excluded by the constraints.

**Additional test:** `nameTheFalsy('false')` returns `'truthy'` (also asserted in the code above).

### Solution 33: NaN Never Equals Itself

```js
const assert = require('node:assert/strict');

function sameNumber(first, second) {
  if (first === second) {
    return true;
  }
  if (Number.isNaN(first)) {
    if (Number.isNaN(second)) {
      return true;
    }
  }
  return false;
}

assert.equal(sameNumber(5, 5), true);
assert.equal(sameNumber(5, 6), false);
assert.equal(sameNumber(NaN, NaN), true);
assert.equal(sameNumber(NaN, 5), false); // edge case: only one NaN
assert.equal(sameNumber(5, NaN), false);
assert.equal(sameNumber(0, -0), true); // additional test: zero equals negative zero
console.log('Solution 33: all tests passed');
```

**Approach:** The ordinary strict comparison handles every pair except two `NaN`s, because `NaN` is not equal to itself. A second test catches that case: first ask whether `first` is `NaN`, and only then whether `second` is also `NaN`. Two nested `if` statements express "both" without `&&`.

**Dry run:**

| Step | Call | `first === second` | `first` is NaN? | `second` is NaN? | Handed back |
|---|---|---|---|---|---|
| 1 | `sameNumber(5, 6)` | no | no | (not asked) | `false` |
| 2 | `sameNumber(NaN, NaN)` | no | yes | yes | `true` |
| 3 | `sameNumber(NaN, 5)` | no | yes | no | `false` |

**Time complexity:** O(1). At most three checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` and `-0` are equal under `===`, so the first check accepts them. The result is `false` whenever only one side is `NaN`.

**Additional test:** `sameNumber(0, -0)` returns `true` (also asserted in the code above).

### Solution 34: Empty Text Is Not Zero

```js
const assert = require('node:assert/strict');

function readQuantity(text) {
  if (text === '') {
    return NaN;
  }
  return Number(text);
}

assert.equal(readQuantity('3'), 3);
assert.equal(Number.isNaN(readQuantity('')), true);
assert.equal(readQuantity('0'), 0); // edge case: a real zero is still a valid quantity
assert.equal(Number.isNaN(readQuantity('abc')), true); // additional test: junk is still NaN
console.log('Solution 34: all tests passed');
```

**Approach:** `Number('')` is `0`, which hides the fact that the user typed nothing. An exact check for empty text before the conversion catches it: `text === ''` is true only for the text with no characters, so the text `'0'` is not affected. Everything else goes through `Number` as before.

**Dry run:**

| Step | Call | `text === ''`? | Handed back |
|---|---|---|---|
| 1 | `readQuantity('')` | yes, `return NaN;` | `NaN` |
| 2 | `readQuantity('0')` | no, the text `'0'` has one character | `Number('0')`, which is 0 |
| 3 | `readQuantity('abc')` | no | `Number('abc')`, which is `NaN` |

**Time complexity:** O(n), where n is the number of characters in `text` (the conversion reads each one).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Text made only of spaces is still converted to `0` by this version; Problem 41 builds a detector for that case.

**Additional test:** `readQuantity('abc')` returns `NaN` (also asserted in the code above).

### Solution 35: Three Kinds of Number

```js
const assert = require('node:assert/strict');

function describeNumberKind(value) {
  if (Number.isNaN(value)) {
    return 'not a number';
  }
  if (Number.isFinite(value)) {
    return 'finite';
  }
  return 'infinite';
}

assert.equal(describeNumberKind(42), 'finite');
assert.equal(describeNumberKind(1 / 0), 'infinite');
assert.equal(describeNumberKind(0 / 0), 'not a number');
assert.equal(describeNumberKind(-1 / 0), 'infinite'); // additional test: negative infinity
assert.equal(describeNumberKind(0), 'finite'); // edge case: zero is an ordinary number
console.log('Solution 35: all tests passed');
```

**Approach:** `Number.isFinite` is `false` for `NaN`, `Infinity` and `-Infinity`, so on its own it cannot name the kind. Removing `NaN` first leaves two cases: ordinary numbers (`isFinite` is `true`) and infinities (everything else). The order of the checks does the sorting.

**Dry run:**

| Step | Call | `Number.isNaN(value)` | `Number.isFinite(value)` | Handed back |
|---|---|---|---|---|
| 1 | `describeNumberKind(42)` | `false` | `true` | `'finite'` |
| 2 | `describeNumberKind(1 / 0)` | `false` (`Infinity`) | `false` | `'infinite'` |
| 3 | `describeNumberKind(0 / 0)` | `true` | (not asked) | `'not a number'` |

**Time complexity:** O(1). Two checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero is finite. `-Infinity` is infinite. Any `NaN`, however it was produced, is `'not a number'`.

**Additional test:** `describeNumberKind(-1 / 0)` returns `'infinite'` (also asserted in the code above).

### Solution 36: Skip the Junk

```js
const assert = require('node:assert/strict');

function sumValidTexts(firstText, secondText, thirdText) {
  let total = 0;
  const first = Number(firstText);
  if (Number.isNaN(first) === false) {
    total = total + first;
  }
  const second = Number(secondText);
  if (Number.isNaN(second) === false) {
    total = total + second;
  }
  const third = Number(thirdText);
  if (Number.isNaN(third) === false) {
    total = total + third;
  }
  return total;
}

assert.equal(sumValidTexts('1', '2', '3'), 6);
assert.equal(sumValidTexts('1', 'abc', '3'), 4);
assert.equal(sumValidTexts('x', 'y', 'z'), 0); // edge case: nothing is valid
assert.equal(sumValidTexts('2.5', '', '1.5'), 4); // additional test: blank text converts to 0 and adds nothing
assert.equal(Number.isNaN(1 + Number('abc') + 3), true); // why skipping is needed: NaN spreads
console.log('Solution 36: all tests passed');
```

**Approach:** The running total starts at `0`. For each text, convert it into its own box, and add it to the total only when the converted value is not `NaN`. One bad text cannot ruin the sum, because it is never added. The last assertion shows what would happen without the checks.

**Dry run (inputs '1', 'abc', '3'):**

| Step | Line | Converted value | Valid? | `total` |
|---|---|---|---|---|
| 1 | `let total = 0;` | | | 0 |
| 2 | first text `'1'` | 1 | yes, add | 1 |
| 3 | second text `'abc'` | `NaN` | no, skip | 1 |
| 4 | third text `'3'` | 3 | yes, add | 4 |
| 5 | `return total;` | | | 4 is handed back |

**Time complexity:** O(n), where n is the total number of characters in the three texts.

**Space complexity:** O(1) auxiliary. A counter and three number boxes.

**Edge cases:** All-invalid input gives `0`, the starting value. Blank text converts to `0`, so it adds nothing; no special case is needed.

**Additional test:** `sumValidTexts('2.5', '', '1.5')` returns `4` (also asserted in the code above).

### Solution 37: Default Only When Missing

```js
const assert = require('node:assert/strict');

function valueOrDefault(value, fallback) {
  if (value === null) {
    return fallback;
  }
  if (value === undefined) {
    return fallback;
  }
  if (Number.isNaN(value)) {
    return fallback;
  }
  return value;
}

assert.equal(valueOrDefault(5, 9), 5);
assert.equal(valueOrDefault(0, 9), 0); // edge case: zero is a real value
assert.equal(valueOrDefault('', 9), ''); // empty text is a real value
assert.equal(valueOrDefault(false, 9), false); // additional test: false is a real answer
assert.equal(valueOrDefault(null, 9), 9);
assert.equal(valueOrDefault(undefined, 9), 9);
assert.equal(valueOrDefault(NaN, 9), 9);
console.log('Solution 37: all tests passed');
```

**Approach:** "Missing" is a precise idea with exactly three members: `null`, `undefined` and `NaN`. Each gets its own exact check (strict equality for the first two, `Number.isNaN` for the third), and each check returns the fallback. Everything that survives the checks, including `0`, `''` and `false`, is a real value and is returned unchanged. A plain truthiness test would have thrown those away.

**Dry run:**

| Step | Call | `=== null`? | `=== undefined`? | `Number.isNaN`? | Handed back |
|---|---|---|---|---|---|
| 1 | `valueOrDefault(0, 9)` | no | no | no | `0` |
| 2 | `valueOrDefault(undefined, 9)` | no | yes | (not asked) | `9` |
| 3 | `valueOrDefault(NaN, 9)` | no | no | yes | `9` |

**Time complexity:** O(1). Three checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `Number.isNaN` does no conversion, so for a text such as `'abc'` it answers `false` and the text is returned unchanged.

**Additional test:** `valueOrDefault(false, 9)` returns `false` (also asserted in the code above).

### Solution 38: Glue Two Numbers

```js
const assert = require('node:assert/strict');

function glueNumbers(first, second) {
  const firstText = String(first);
  const secondText = String(second);
  const joined = firstText + secondText;
  return Number(joined);
}

assert.equal(glueNumbers(12, 34), 1234);
assert.equal(glueNumbers(9, 34), 934);
assert.equal(glueNumbers(5, 0), 50); // additional test: a zero second part adds a trailing zero
assert.equal(glueNumbers(0, 5), 5); // edge case: leading zeros vanish in the conversion back
assert.equal(glueNumbers(0, 0), 0);
console.log('Solution 38: all tests passed');
```

**Approach:** Two numbers joined with `+` would be added, so convert them to text first: then `+` joins characters. The joined text holds all the digits in order, and `Number(...)` turns it back into a number. Each stage has its own box, so the type changes are visible: number, text, text, number.

**Dry run (inputs 9 and 34):**

| Step | Line | `firstText` | `secondText` | `joined` | Handed back |
|---|---|---|---|---|---|
| 1 | call `glueNumbers(9, 34)` | (none) | (none) | (none) | |
| 2 | `const firstText = String(first);` | `'9'` | (none) | (none) | |
| 3 | `const secondText = String(second);` | `'9'` | `'34'` | (none) | |
| 4 | `const joined = firstText + secondText;` | `'9'` | `'34'` | `'934'` | |
| 5 | `return Number(joined);` | `'9'` | `'34'` | `'934'` | 934 |

**Time complexity:** O(d), where d is the total number of digits. A number has a bounded number of digits, so for ordinary numbers this is effectively constant.

**Space complexity:** O(d) auxiliary for the texts, effectively constant for ordinary numbers.

**Edge cases:** `(0, 5)` joins to `'05'`, which converts to `5`. The constraint on size matters: above 9007199254740991 numbers lose exactness (see the previous lesson).

**Additional test:** `glueNumbers(5, 0)` returns `50` (also asserted in the code above).

### Solution 39: Three Digits to a Number

```js
const assert = require('node:assert/strict');

function digitsToNumber(hundreds, tens, ones) {
  const hundredsValue = Number(hundreds);
  const tensValue = Number(tens);
  const onesValue = Number(ones);
  return hundredsValue * 100 + tensValue * 10 + onesValue;
}

assert.equal(digitsToNumber('1', '2', '3'), 123);
assert.equal(digitsToNumber('0', '0', '7'), 7);
assert.equal(digitsToNumber('0', '4', '0'), 40); // additional test: a zero in the middle
assert.equal(digitsToNumber('9', '9', '9'), 999); // edge case: the largest value
console.log('Solution 39: all tests passed');
```

**Approach:** Each digit character is converted to a number, then multiplied by its place value: hundreds count 100 each, tens count 10 each, ones count 1 each. Adding the three contributions gives the number. This place-value idea is how any program reads a number one digit at a time.

**Dry run (inputs '1', '2', '3'):**

| Step | Line | `hundredsValue` | `tensValue` | `onesValue` | Handed back |
|---|---|---|---|---|---|
| 1 | call `digitsToNumber('1', '2', '3')` | (none) | (none) | (none) | |
| 2 | `const hundredsValue = Number(hundreds);` | 1 | (none) | (none) | |
| 3 | `const tensValue = Number(tens);` | 1 | 2 | (none) | |
| 4 | `const onesValue = Number(ones);` | 1 | 2 | 3 | |
| 5 | `return` 1 * 100 + 2 * 10 + 3 | 1 | 2 | 3 | 123 |

**Time complexity:** O(1). Three one-character conversions and a fixed number of operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Leading zeros contribute zero, so `'0','0','7'` gives `7`. Without converting, `'1' + '2' + '3'` would give the text `'123'` and `'0' + '4' + '0'` the text `'040'`.

**Additional test:** `digitsToNumber('0', '4', '0')` returns `40` (also asserted in the code above).

#### Improved approach: join, then convert once

```js
const assert = require('node:assert/strict');

function digitsToNumber(hundreds, tens, ones) {
  const joined = hundreds + tens + ones;
  return Number(joined);
}

assert.equal(digitsToNumber('1', '2', '3'), 123);
assert.equal(digitsToNumber('0', '0', '7'), 7);
assert.equal(digitsToNumber('0', '4', '0'), 40);
console.log('Solution 39 (improved): all tests passed');
```

**Trade-offs:** All three inputs are texts, so `+` joins them into `'123'`, and one `Number(...)` converts the result. It is shorter and works for any number of digits. The place-value version is longer, but it shows the arithmetic that a parser really performs, and it generalises to other bases, where joining and converting are not enough.

### Solution 40: Safe Average

```js
const assert = require('node:assert/strict');

function averageOfThreeTexts(firstText, secondText, thirdText) {
  const first = Number(firstText);
  const second = Number(secondText);
  const third = Number(thirdText);
  if (Number.isNaN(first)) {
    return null;
  }
  if (Number.isNaN(second)) {
    return null;
  }
  if (Number.isNaN(third)) {
    return null;
  }
  return (first + second + third) / 3;
}

assert.equal(averageOfThreeTexts('10', '20', '30'), 20);
assert.equal(averageOfThreeTexts('1.5', '2.5', '2'), 2);
assert.equal(averageOfThreeTexts('1', 'x', '3'), null);
assert.equal(averageOfThreeTexts('abc', 'abc', 'abc'), null); // edge case: all invalid
assert.equal(averageOfThreeTexts('0', '0', '0'), 0); // additional test: a real zero average is not null
console.log('Solution 40: all tests passed');
```

**Approach:** Validate first, calculate second. Each text is converted into a box, and any `NaN` returns `null` immediately, so no average is ever computed from bad data. Only when all three checks pass does the division run. The `null` result means "no answer", which is different from the real answer `0`.

**Dry run (inputs '1', 'x', '3'):**

| Step | Line | `first` | `second` | `third` | Handed back |
|---|---|---|---|---|---|
| 1 | three conversions | 1 | `NaN` | 3 | |
| 2 | `if (Number.isNaN(first))` | 1 | `NaN` | 3 | no, continue |
| 3 | `if (Number.isNaN(second))` | 1 | `NaN` | 3 | yes, `return null;` |

**Time complexity:** O(n), where n is the total number of characters in the three texts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An average of exactly `0` is a real answer and differs from `null`. Blank texts convert to `0` and would be accepted; the constraints exclude them.

**Additional test:** `averageOfThreeTexts('0', '0', '0')` returns `0` (also asserted in the code above).

#### Improved approach: let NaN spread

```js
const assert = require('node:assert/strict');

function averageOfThreeTexts(firstText, secondText, thirdText) {
  const sum = Number(firstText) + Number(secondText) + Number(thirdText);
  if (Number.isNaN(sum)) {
    return null;
  }
  return sum / 3;
}

assert.equal(averageOfThreeTexts('10', '20', '30'), 20);
assert.equal(averageOfThreeTexts('1', 'x', '3'), null);
assert.equal(averageOfThreeTexts('0', '0', '0'), 0);
console.log('Solution 40 (improved): all tests passed');
```

**Trade-offs:** `NaN` spreads through addition, so if any one of the three conversions is `NaN`, the whole sum is `NaN`, and a single check is enough. That makes the code half as long and turns a weakness of `NaN` into a feature. The cost is that it relies on a property a reader must remember; the three explicit checks are easier to follow and to extend when each text needs its own error message.

### Solution 41: Blank Detector

```js
const assert = require('node:assert/strict');

function isBlankText(text) {
  if (Number(text) === 0) {
    if (Number.isNaN(parseFloat(text))) {
      return true;
    }
  }
  return false;
}

assert.equal(isBlankText(''), true);
assert.equal(isBlankText('   '), true);
assert.equal(isBlankText(' 0 '), false); // additional test: a real zero is not blank
assert.equal(isBlankText('abc'), false);
assert.equal(isBlankText('0'), false); // edge case: the text '0' has a character
assert.equal(isBlankText(' x '), false);
console.log('Solution 41: all tests passed');
```

**Approach:** Blank text is the only kind of text for which the two readers disagree in one particular way. `Number` accepts it as `0`; `parseFloat` finds no number at the front and gives `NaN`. For a real zero both agree (`0`), and for junk `Number` gives `NaN`. So "`Number` says `0`, and `parseFloat` says `NaN`" identifies blank text exactly. Two nested `if` statements express "and".

**Dry run:**

| Step | Call | `Number(text)` | `parseFloat(text)` | Handed back |
|---|---|---|---|---|
| 1 | `isBlankText('   ')` | 0, so go deeper | `NaN` | `true` |
| 2 | `isBlankText(' 0 ')` | 0, so go deeper | 0, not `NaN` | `false` |
| 3 | `isBlankText('abc')` | `NaN`, not 0 | (not asked) | `false` |

**Time complexity:** O(n), where n is the number of characters in `text`: each reader scans the text at most once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Text with tabs or line breaks would also be recognised, because both readers treat those as whitespace, but the constraints keep the examples to spaces. A text such as `'0x0'` is not blank (`parseFloat` reads the leading `0`).

**Additional test:** `isBlankText(' 0 ')` returns `false` (also asserted in the code above).

### Solution 42: Canonical Number Text

```js
const assert = require('node:assert/strict');

function isCanonicalNumberText(text) {
  const converted = Number(text);
  if (Number.isFinite(converted) === false) {
    return false;
  }
  return String(converted) === text;
}

assert.equal(isCanonicalNumberText('42'), true);
assert.equal(isCanonicalNumberText('-7'), true);
assert.equal(isCanonicalNumberText('4.5'), true);
assert.equal(isCanonicalNumberText('042'), false);
assert.equal(isCanonicalNumberText('4.50'), false);
assert.equal(isCanonicalNumberText(' 42'), false); // additional test: the space is part of the spelling
assert.equal(isCanonicalNumberText('abc'), false);
assert.equal(isCanonicalNumberText('NaN'), false); // edge case: excluded by the rules
assert.equal(isCanonicalNumberText(''), false); // blank converts to 0, whose text is '0'
console.log('Solution 42: all tests passed');
```

**Approach:** A canonical text is a fixed point of "convert to number, convert back to text". The first check removes `NaN` and the infinities, because their texts (`'NaN'`, `'Infinity'`) round-trip but are not numbers we accept. Then `String(Number(text))` writes the number the way JavaScript does, and strict equality tells whether that matches the original text character for character.

**Dry run:**

| Step | Call | `converted` | Finite? | `String(converted)` | Handed back |
|---|---|---|---|---|---|
| 1 | `isCanonicalNumberText('42')` | 42 | yes | `'42'` equals `'42'` | `true` |
| 2 | `isCanonicalNumberText('4.50')` | 4.5 | yes | `'4.5'` is not `'4.50'` | `false` |
| 3 | `isCanonicalNumberText('NaN')` | `NaN` | no, `return false;` | (not reached) | `false` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty text converts to `0`, and `'0'` differs from `''`, so the answer is `false`. `'-0'` converts to negative zero, whose text is `'0'`, so it is also `false`. Exponent spellings such as `'1e3'` are not standard (`String(1000)` is `'1000'`).

**Additional test:** `isCanonicalNumberText(' 42')` returns `false` (also asserted in the code above).

### Solution 43: Change the Base

```js
const assert = require('node:assert/strict');

function changeBase(text, fromBase, toBase) {
  const value = parseInt(text, fromBase);
  return value.toString(toBase);
}

assert.equal(changeBase('1010', 2, 10), '10');
assert.equal(changeBase('ff', 16, 2), '11111111');
assert.equal(changeBase('255', 10, 16), 'ff');
assert.equal(changeBase('0', 2, 8), '0'); // edge case: zero is zero in every base
assert.equal(changeBase('777', 8, 10), '511'); // additional test: octal to decimal
console.log('Solution 43: all tests passed');
```

**Approach:** Every base conversion goes through an ordinary number. `parseInt(text, fromBase)` reads the digits in the starting base and produces a plain number (which has no base). `value.toString(toBase)` then asks that number to write itself in the target base, using letters `a` to `z` for digits above 9.

**Dry run (inputs 'ff', 16, 2):**

| Step | Line | `text` | `value` | Handed back |
|---|---|---|---|---|
| 1 | call | `'ff'` | (none) | |
| 2 | `const value = parseInt(text, fromBase);` (15 * 16 + 15) | `'ff'` | 255 | |
| 3 | `return value.toString(toBase);` (255 written in base 2) | `'ff'` | 255 | `'11111111'` |

**Time complexity:** O(n + d), where n is the number of characters in `text` and d is the number of digits written in the target base. For the small numbers here both are tiny.

**Space complexity:** O(d) auxiliary for the returned text.

**Edge cases:** Zero stays `'0'`. Uppercase input such as `'FF'` is read correctly, and the output is always lowercase. Numbers beyond 9007199254740991 lose exactness, as the previous lesson explained.

**Additional test:** `changeBase('777', 8, 10)` returns `'511'` (also asserted in the code above).

### Solution 44: Age Validator

```js
const assert = require('node:assert/strict');

function parseAge(text) {
  if (Number.isNaN(parseFloat(text))) {
    return -1; // blank text, or no number at the front
  }
  const age = Number(text);
  if (Number.isInteger(age) === false) {
    return -1; // junk after the number, decimals, infinity
  }
  if (age < 0) {
    return -1;
  }
  if (age > 120) {
    return -1;
  }
  return age;
}

assert.equal(parseAge('25'), 25);
assert.equal(parseAge('  30  '), 30);
assert.equal(parseAge('0'), 0); // edge case: zero is a valid age
assert.equal(parseAge('120'), 120); // edge case: the upper limit
assert.equal(parseAge(''), -1);
assert.equal(parseAge('   '), -1); // additional test: spaces only
assert.equal(parseAge('12.5'), -1);
assert.equal(parseAge('12px'), -1);
assert.equal(parseAge('121'), -1);
assert.equal(parseAge('-5'), -1);
console.log('Solution 44: all tests passed');
```

**Approach:** Each check removes one kind of bad input, in an order that matters. `parseFloat` first, because blank text would otherwise convert to `0` and pass as a valid age. Then `Number.isInteger(Number(text))` rejects junk (`NaN`), decimals and `Infinity` in one test. Finally two range checks. Whatever survives is a whole number from 0 to 120 and is returned.

**Dry run (input '12.5'):**

| Step | Check | Value | Outcome |
|---|---|---|---|
| 1 | `Number.isNaN(parseFloat('12.5'))` | 12.5 | no, continue |
| 2 | `const age = Number('12.5');` | 12.5 | |
| 3 | `Number.isInteger(age) === false` | 12.5 is not whole | yes, `return -1;` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Both limits (`'0'` and `'120'`) are valid. Outer spaces are ignored by the conversion. The constraints exclude hexadecimal prefixes such as `'0x10'`, which `Number` would accept as 16.

**Additional test:** `parseAge('   ')` returns `-1` (also asserted in the code above).

### Solution 45: Safe Division of Texts

```js
const assert = require('node:assert/strict');

function divideTexts(numeratorText, denominatorText) {
  const numerator = Number(numeratorText);
  const denominator = Number(denominatorText);
  const quotient = numerator / denominator;
  if (Number.isFinite(quotient)) {
    return quotient;
  }
  return null;
}

assert.equal(divideTexts('10', '4'), 2.5);
assert.equal(divideTexts('9', '3'), 3);
assert.equal(divideTexts('1', '0'), null); // edge case: Infinity
assert.equal(divideTexts('0', '0'), null); // edge case: NaN
assert.equal(divideTexts('x', '2'), null); // additional test: NaN spreads into the quotient
assert.equal(divideTexts('-8', '2'), -4);
console.log('Solution 45: all tests passed');
```

**Approach:** Instead of checking each input and then each special case, look at the **result**. The three failures give exactly the three non-finite values: a bad text gives `NaN` (which spreads through the division), `x / 0` gives `Infinity` or `-Infinity`, and `0 / 0` gives `NaN`. `Number.isFinite` is `false` for all of them and `true` for every usable number, so one check covers every failure.

**Dry run:**

| Step | Call | `numerator` | `denominator` | `quotient` | Finite? | Handed back |
|---|---|---|---|---|---|---|
| 1 | `divideTexts('10', '4')` | 10 | 4 | 2.5 | yes | 2.5 |
| 2 | `divideTexts('1', '0')` | 1 | 0 | `Infinity` | no | `null` |
| 3 | `divideTexts('x', '2')` | `NaN` | 2 | `NaN` | no | `null` |

**Time complexity:** O(n), where n is the total number of characters in the two texts; the division is constant work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0 / 5` is a finite `0` and is returned (not `null`). Blank texts would convert to `0` and are excluded by the constraints.

**Additional test:** `divideTexts('x', '2')` returns `null` (also asserted in the code above).

### Solution 46: Classify the Input

```js
const assert = require('node:assert/strict');

function classifyInput(text) {
  const wholeReading = Number(text);
  const frontReading = parseFloat(text);
  if (wholeReading === 0) {
    if (Number.isNaN(frontReading)) {
      return 'blank';
    }
  }
  if (Number.isNaN(wholeReading)) {
    if (Number.isNaN(frontReading)) {
      return 'not a number';
    }
    return 'number with junk';
  }
  if (Number.isInteger(wholeReading)) {
    return 'integer';
  }
  return 'decimal';
}

assert.equal(classifyInput(''), 'blank');
assert.equal(classifyInput('   '), 'blank');
assert.equal(classifyInput('42'), 'integer');
assert.equal(classifyInput('-7'), 'integer');
assert.equal(classifyInput('3.5'), 'decimal');
assert.equal(classifyInput('4.0'), 'integer'); // additional test: the value is whole
assert.equal(classifyInput('12px'), 'number with junk');
assert.equal(classifyInput('3.5kg'), 'number with junk');
assert.equal(classifyInput('abc'), 'not a number');
assert.equal(classifyInput('0'), 'integer'); // edge case: a real zero is not blank
console.log('Solution 46: all tests passed');
```

**Approach:** Two readers give a fingerprint for each category. Blank text: `Number` says `0`, `parseFloat` says `NaN`. Not a number: both say `NaN`. Number with junk: `Number` says `NaN`, but `parseFloat` finds a number. A clean number: `Number` gives a number, and `Number.isInteger` splits integer from decimal. Blank is tested first because its `Number` value, `0`, would otherwise look like a clean integer.

**Dry run:**

| Step | Input | `Number(text)` | `parseFloat(text)` | Branch taken | Handed back |
|---|---|---|---|---|---|
| 1 | `'   '` | 0 | `NaN` | 0 and `NaN`: blank | `'blank'` |
| 2 | `'12px'` | `NaN` | 12 | `NaN`, but front is a number | `'number with junk'` |
| 3 | `'abc'` | `NaN` | `NaN` | both `NaN` | `'not a number'` |
| 4 | `'3.5'` | 3.5 | 3.5 | not whole | `'decimal'` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `'0'` has the same `Number` value as blank text, but `parseFloat('0')` is `0`, not `NaN`, so it is an integer. The constraints exclude hexadecimal prefixes and `'Infinity'`.

**Additional test:** `classifyInput('4.0')` returns `'integer'` (also asserted in the code above).

### Solution 47: Largest Joined Number

```js
const assert = require('node:assert/strict');

function largestJoinedNumber(first, second) {
  const firstThenSecond = Number(String(first) + String(second));
  const secondThenFirst = Number(String(second) + String(first));
  if (firstThenSecond > secondThenFirst) {
    return firstThenSecond;
  }
  return secondThenFirst;
}

assert.equal(largestJoinedNumber(9, 34), 934);
assert.equal(largestJoinedNumber(3, 30), 330);
assert.equal(largestJoinedNumber(10, 2), 210);
assert.equal(largestJoinedNumber(5, 5), 55); // edge case: both orders give the same number
assert.equal(largestJoinedNumber(34, 9), 934); // additional test: the order of the inputs does not matter
assert.equal(largestJoinedNumber(0, 0), 0);
console.log('Solution 47: all tests passed');
```

**Approach:** Build both candidates by the glue technique of Problem 38: convert each input with `String`, join, and convert back with `Number`. Then compare the two **numbers** with `>` and return the larger. Comparing the joined texts instead would use dictionary order (Problem 19), which happens to agree here only because both candidates have the same number of digits; converting back keeps the comparison numeric whatever the lengths. In interview problems, this exact comparison decides how a list of numbers must be ordered to form the biggest result.

**Dry run (inputs 3 and 30):**

| Step | Line | `firstThenSecond` | `secondThenFirst` | Handed back |
|---|---|---|---|---|
| 1 | call `largestJoinedNumber(3, 30)` | (none) | (none) | |
| 2 | `Number(String(3) + String(30))`, from `'330'` | 330 | (none) | |
| 3 | `Number(String(30) + String(3))`, from `'303'` | 330 | 303 | |
| 4 | `if (firstThenSecond > secondThenFirst)`: 330 > 303 | 330 | 303 | 330 |

**Time complexity:** O(d), where d is the total number of digits in the two inputs. For ordinary numbers this is effectively constant.

**Space complexity:** O(d) auxiliary for the joined texts, effectively constant for ordinary numbers.

**Edge cases:** When both orders give the same number (`5` and `5`), the final `return` handles it. `(0, 0)` joins to `'00'`, which converts to `0`.

**Additional test:** `largestJoinedNumber(34, 9)` returns `934` (also asserted in the code above).

### Solution 48: Break the Chain

```js
const assert = require('node:assert/strict');

function isChainBroken(first, second, third) {
  if (first == second) {
    if (second == third) {
      if (first == third) {
        return false;
      }
      return true;
    }
  }
  return false;
}

assert.equal(isChainBroken('', 0, '0'), true);
assert.equal(isChainBroken(1, '1', true), false);
assert.equal(isChainBroken(1, 2, 3), false);
assert.equal(isChainBroken(null, undefined, 0), false);
assert.equal(isChainBroken('0', 0, ''), true); // additional test: another broken chain
assert.equal(isChainBroken(false, 0, ''), false); // edge case: three loosely equal values
console.log('Solution 48: all tests passed');
```

**Approach:** The chain is broken only when the two links hold (`first == second` and `second == third`) but the conclusion fails (`first == third` is `false`). Three nested `if` statements express this: the outer two check the links, and the innermost one checks the conclusion. Any failure of a link returns `false`, because then there is no chain to break.

**Dry run (inputs '', 0, '0'):**

| Step | Comparison | Rule | Result |
|---|---|---|---|
| 1 | `'' == 0` | rule 3: `''` becomes 0 | `true`, go deeper |
| 2 | `0 == '0'` | rule 3: `'0'` becomes 0 | `true`, go deeper |
| 3 | `'' == '0'` | rule 1: both are text, different characters | `false`, so skip the `return false;` |
| 4 | `return true;` | | `true` is handed back |

**Time complexity:** O(1). At most three loose comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `(false, 0, '')` is consistent: `false == 0`, `0 == ''` and `false == ''` are all `true`, so nothing breaks. If either link fails (`null, undefined, 0`), the function returns `false` straight away.

**Additional test:** `isChainBroken('0', 0, '')` returns `true` (also asserted in the code above).

### Solution 49: Receipt Line

```js
const assert = require('node:assert/strict');

// Returns the number when the whole text is one clean number, otherwise NaN.
function readCleanNumber(text) {
  const converted = Number(text);
  if (Number.isNaN(converted)) {
    return NaN;
  }
  if (Number.isNaN(parseFloat(text))) {
    return NaN; // blank text converts to 0, so reject it here
  }
  return converted;
}

function receiptLine(itemName, quantityText, priceText) {
  const quantity = readCleanNumber(quantityText);
  if (Number.isInteger(quantity) === false) {
    return 'Invalid quantity';
  }
  if (quantity < 1) {
    return 'Invalid quantity';
  }
  const price = readCleanNumber(priceText);
  if (Number.isFinite(price) === false) {
    return 'Invalid price';
  }
  if (price < 0) {
    return 'Invalid price';
  }
  const total = quantity * price;
  return itemName + ' x' + quantity + ' = ' + total;
}

assert.equal(receiptLine('Muffin', '3', '4'), 'Muffin x3 = 12');
assert.equal(receiptLine('Tea', '2', '1.5'), 'Tea x2 = 3');
assert.equal(receiptLine('Tea', 'two', '1.5'), 'Invalid quantity');
assert.equal(receiptLine('Tea', '2', ''), 'Invalid price'); // edge case: blank price
assert.equal(receiptLine('Tea', '2.5', '1'), 'Invalid quantity');
assert.equal(receiptLine('Tea', '0', '1'), 'Invalid quantity'); // additional test: quantity must be at least 1
assert.equal(receiptLine('Tea', '2', '-1'), 'Invalid price');
console.log('Solution 49: all tests passed');
```

**Approach:** Validate each field with the clean-number helper from Example 4, then apply the field's own rules: a whole number of at least 1 for the quantity, a finite non-negative number for the price. The quantity is checked first, so a bad quantity wins when both are bad. Only after both checks does the multiplication run, and joining a text with numbers turns the numbers into text, producing the line.

**Dry run (inputs 'Tea', '2', '1.5'):**

| Step | Line | `quantity` | `price` | Handed back |
|---|---|---|---|---|
| 1 | `const quantity = readCleanNumber('2');` | 2 | (none) | |
| 2 | whole and at least 1: both checks pass | 2 | (none) | |
| 3 | `const price = readCleanNumber('1.5');` | 2 | 1.5 | |
| 4 | finite and not negative: both checks pass | 2 | 1.5 | |
| 5 | `const total = quantity * price;` (3) and the join | 2 | 1.5 | `'Tea x2 = 3'` |

**Time complexity:** O(n), where n is the total number of characters in the two number texts; the final join is O(m) for an item name of m characters.

**Space complexity:** O(m) auxiliary for the returned line (the helper itself uses O(1)).

**Edge cases:** Blank price text would convert to `0` and look free; the helper rejects it. `'Infinity'` as a price is rejected by `Number.isFinite`. A quantity of `'0'` is whole but below 1, so it is rejected.

**Additional test:** `receiptLine('Tea', '0', '1')` returns `'Invalid quantity'` (also asserted in the code above).

### Solution 50: Strict Number Parser

```js
const assert = require('node:assert/strict');

function parseStrictNumber(text) {
  const wholeReading = Number(text);
  const frontReading = parseFloat(text);
  if (wholeReading === frontReading) {
    if (Number.isFinite(wholeReading)) {
      return wholeReading;
    }
  }
  return NaN;
}

assert.equal(parseStrictNumber('42'), 42);
assert.equal(parseStrictNumber('  3.5  '), 3.5);
assert.equal(parseStrictNumber('1e3'), 1000);
assert.equal(parseStrictNumber('-2'), -2);
assert.equal(parseStrictNumber('.5'), 0.5); // additional test: a leading decimal point is fine
assert.equal(Number.isNaN(parseStrictNumber('0x1F')), true); // edge case: hexadecimal is rejected
assert.equal(Number.isNaN(parseStrictNumber('')), true);
assert.equal(Number.isNaN(parseStrictNumber('   ')), true);
assert.equal(Number.isNaN(parseStrictNumber('12px')), true);
assert.equal(Number.isNaN(parseStrictNumber('Infinity')), true);
assert.equal(Number.isNaN(parseStrictNumber('abc')), true);
console.log('Solution 50: all tests passed');
```

**Approach:** On a clean number, `Number` and `parseFloat` give the same value. Every bad input makes them differ: blank text gives `0` against `NaN`; leftovers give `NaN` against a number; `'0x1F'` gives `31` against `0`; and `'abc'` gives `NaN` twice, which fails `===` because `NaN` equals nothing. The only bad input where both agree is `'Infinity'`, so `Number.isFinite` removes it. Accepting only when the readers agree and the value is finite leaves exactly the clean numbers.

**Dry run:**

| Step | Input | `Number(text)` | `parseFloat(text)` | Equal? | Finite? | Handed back |
|---|---|---|---|---|---|---|
| 1 | `'  3.5  '` | 3.5 | 3.5 | yes | yes | 3.5 |
| 2 | `'0x1F'` | 31 | 0 | no | (not asked) | `NaN` |
| 3 | `''` | 0 | `NaN` | no | (not asked) | `NaN` |
| 4 | `'Infinity'` | `Infinity` | `Infinity` | yes | no | `NaN` |

**Time complexity:** O(n), where n is the number of characters in `text`: each reader scans the text at most once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exponent text such as `'1e3'` is accepted because both readers give `1000`. `'-0'` is excluded by the constraints because `-0` and `0` are different values for `assert.equal`. Prefix forms such as `'0b101'` are rejected for the same reason as `'0x1F'`.

**Additional test:** `parseStrictNumber('.5')` returns `0.5` (also asserted in the code above).
