# Phase 0 Checkpoint: Getting Started

> **Time:** about 45 minutes · **Pass mark:** 24 out of 30 points, and every coding task attempted
> **Covers:** [What is programming?](../00-getting-started/01-what-is-programming.md), [Setup and your first program](../00-getting-started/02-setup-and-first-program.md), [Debugging and problem-solving habits](../00-getting-started/03-debugging-and-problem-solving-habits.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Write each answer in your own words.
2. Do **Part B** in your editor and terminal. Run every program to check it.
3. Only then open the [answer key](#answer-key) at the bottom and mark yourself.
4. Be honest when marking. This is a mirror for you, not an exam for anyone else.

## Part A: Knowledge check (10 points, 1 point each)

1. In your own words, what is an algorithm?
2. Why do you type `node --version` after installing Node.js, and what should you see?
3. Which of these prints the text `2 + 3`, and which prints `5`? (a) `console.log(2 + 3);` (b) `console.log('2 + 3');`
4. What kind of error is `ReferenceError: consol is not defined`, and what is the most likely fix?
5. You edited `hello.js`, ran it, and saw the old output. What is the most likely reason?
6. Name the three kinds of mistakes (syntax, runtime, logic) and give one example of each.
7. List the six steps of the debugging loop in order.
8. What does the terminal command `cd ..` do, and what does `pwd` do?
9. Why does `console.log('Total: ' + 10 + 5);` print `Total: 105` instead of `Total: 15`?
10. What is pseudocode, and why write it before the code?

## Part B: Coding tasks (20 points, 5 points each)

Save each task in its own file, for example `my-practice/phase-0/task-1.js`, and run it with `node`.

### Task 1: Introduce yourself

Write a program that prints exactly three lines: your first name; the sentence `I am learning JavaScript`; and the result of `12 * 12` (as a number, not in quotes).

### Task 2: Fix the average

This program should print `Average: 10` (the average of 8 and 12), but it does not. Run it, say what it prints and why, then fix it.

```js
console.log('Average: ' + 8 + 12 / 2);
```

### Task 3: Predict, then run

Without running it, write down exactly what this program prints. Then run it and compare.

```js
console.log('Go');
console.log(4 * 3);
console.log('4 * 3');
console.log('Done', 1 + 1);
```

### Task 4: Read the error

Here is an error message. State the file name, the line number, the kind of error, and what you would check first.

```text
/home/lee/practice/greeting.js:2
console.log(mesage);
            ^

ReferenceError: mesage is not defined
```

## Scoring and pass criteria

- **Part A:** 1 point per question you answered correctly in substance (the answer key shows what a correct answer contains).
- **Part B:** 5 points per task: 2 for a working result, 2 for being able to explain why it works, and 1 for having checked it by running it.
- **Pass:** 24 or more points out of 30, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Part A questions 1, 6 | [What is programming?](../00-getting-started/01-what-is-programming.md) |
| Part A questions 2, 3, 5, 8; Task 1 | [Setup and your first program](../00-getting-started/02-setup-and-first-program.md) |
| Part A questions 4, 7, 9, 10; Tasks 2, 3, 4 | [Debugging and problem-solving habits](../00-getting-started/03-debugging-and-problem-solving-habits.md) |

Redo the guided exercises of those lessons, wait a day, and retake the questions you missed.

## Answer Key

### Part A answers

1. A precise, finite list of steps that solves a problem (a recipe for the computer). Any answer that says "step-by-step instructions to solve a problem" earns the point.
2. To confirm Node.js is installed and available in this terminal. You should see a version such as `v22.14.0` (the first number should be 22 or higher).
3. (a) prints `5`, because `2 + 3` is calculated. (b) prints `2 + 3`, because quotes make it text.
4. A `ReferenceError`: JavaScript does not know the name `consol`. Fix the spelling to `console`.
5. The file was not saved before running (or you ran a different file or folder).
6. Syntax error (the text breaks the grammar, for example a missing closing quote); runtime error (readable but impossible, for example using a name that does not exist); logic error (runs but gives a wrong answer, for example `+` where you wanted `*`).
7. Reproduce, observe, hypothesise, test, fix, re-check.
8. `cd ..` moves up one folder. `pwd` prints the folder you are in.
9. The `+` works left to right. `'Total: ' + 10` is already text (`Total: 10`), so adding `5` joins it to the end as text. Brackets, `(10 + 5)`, make JavaScript add the numbers first.
10. Pseudocode is the solution's steps written in plain English. Writing it first lets you check the thinking before worrying about JavaScript's grammar.

### Part B solutions

**Task 1.** Any name is fine:

```js
console.log('Sam');
console.log('I am learning JavaScript');
console.log(12 * 12);
```

```output
Sam
I am learning JavaScript
144
```

**Task 2.** The program prints `Average: 86`. The `+` signs work from left to right: `'Average: ' + 8` becomes the text `Average: 8`, then `+ 12 / 2` joins the result of `12 / 2` (which is 6) onto the end, giving `Average: 86`. The fix adds brackets so `8 + 12` is added first, and the division happens before the text is joined:

```js
console.log('Average: ' + (8 + 12) / 2);
```

```output
Average: 10
```

**Task 3.** Prediction (and the real output):

```js
console.log('Go');
console.log(4 * 3);
console.log('4 * 3');
console.log('Done', 1 + 1);
```

```output
Go
12
4 * 3
Done 2
```

The second line is calculated; the third line is text; `console.log` with two things prints them with a space between, and `1 + 1` is calculated to 2.

**Task 4.** File `greeting.js`, line 2, a `ReferenceError`. JavaScript does not know the name `mesage`. Check the spelling on line 2 (it is probably `message`), and check whether the name was created earlier.

### Marking Part B

Task 1 (5 points): three lines, third is `144`. Task 2 (5 points): you found `Average: 86` and fixed it with brackets. Task 3 (5 points): all four lines predicted, including `Done 2`. Task 4 (5 points): file, line, kind and spelling check all named.

**Next:** [Phase 1: JavaScript Fundamentals](../01-javascript-fundamentals/README.md)
