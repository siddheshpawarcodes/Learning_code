# Debugging and Problem-Solving Habits

> **Phase 0 · Lesson 3 of 3 · Estimated time: about 1.5 hours**
> **Previous:** [Setup and your first program](02-setup-and-first-program.md) · **Next:** [Phase 0 checkpoint](../assessments/phase-0-checkpoint.md), then [Values, Literals, Expressions and Variables](../01-javascript-fundamentals/01-values-and-variables/lesson.md)

Two things make the difference between people who get stuck and people who keep making progress: a calm method for **finding bugs**, and a routine for **starting a problem**. Both can be learned. This lesson teaches both, using only the little JavaScript you already know.

## 1. Bugs are normal

A **bug** is a place where the instructions say something different from what you meant. Every programmer, from beginners to people who have done this for thirty years, writes bugs every day. The difference is not that experts avoid bugs; it is that they find them quickly using a method.

Remember from lesson 1: the computer does exactly what it is told. So a bug is never "the computer being silly". The facts are:

1. You expected something.
2. The program did something else.
3. Somewhere between your expectation and the instructions, there is a gap.

**Debugging is the work of finding that gap.** It is detective work, and like detective work it goes faster with a method than with guessing.

## 2. The debugging loop

Use these six steps, in this order, every time.

| Step | What you do | Example question to ask |
|---|---|---|
| 1. **Reproduce** | Make the problem happen again, the same way | Can I run the same file and get the same wrong output? |
| 2. **Observe** | Look at exactly what happened, not what you assume happened | What did it print? Was there an error message? Which line? |
| 3. **Hypothesise** | Make one specific guess about the cause | I think line 4 adds before it multiplies. |
| 4. **Test** | Check the guess with a small experiment (print a value, trace by hand) | What does line 4 print by itself? |
| 5. **Fix** | Change **one** thing | Add brackets around the addition. |
| 6. **Re-check** | Run again, and confirm that the original problem is gone and nothing new broke | Does it now print what I expected? |

The most common beginner mistake is skipping steps 2 to 4: changing things at random in the hope that one change works. Random changes can accidentally hide a bug, create new ones, and teach you nothing. A method teaches you something every time.

## 3. Looking inside with `console.log`

Your best debugging tool is the one you already know: `console.log`. A program is like a closed box; printing a value is like opening a small window to see what is inside at that moment.

Here is a program with a bug. The programmer wants to print "The total is 15".

```js
console.log('The total is ' + 10 + 5);
```

```output
The total is 105
```

**Reproduce:** run it; it prints `The total is 105`.
**Observe:** the expected output was 15 but we got 105. It looks like the 10 and the 5 were stuck together as text instead of being added.
**Hypothesise:** the `+` is joining pieces of text from left to right. First it joins `'The total is '` and `10` into the text `'The total is 10'`, and then joins `5` onto the end of that text, giving `'The total is 105'`.
**Test:** print the first piece on its own, and the whole thing, side by side:

```js
console.log('after the first +:', 'The total is ' + 10);
console.log('after the second +:', 'The total is ' + 10 + 5);
```

```output
after the first +: The total is 10
after the second +: The total is 105
```

The test confirms the guess: after the first `+` we already have text, so the second `+` joins instead of adding.
**Fix:** put the addition in round brackets so that JavaScript works it out first, before joining it to the text.

```js
console.log('The total is ' + (10 + 5));
```

```output
The total is 15
```

**Re-check:** the output is `The total is 15`.

Notice how the method turned a confusing result into a clear explanation. You will meet this exact behaviour again, with a proper explanation, in Phase 1.

## 4. Another bug, and what trace tables are for

A different kind of bug: the program runs without complaint but gives a wrong number. We wanted the average of 7 and 12.

```js
console.log(7 + 12 / 2);
```

```output
13
```

The average of 7 and 12 is 9.5, not 13. A **trace by hand** finds the problem. JavaScript does division before addition (as in school maths), so it calculates `12 / 2` first.

| Step | What JavaScript works out | Result so far |
|---|---|---|
| 1 | `12 / 2` (division goes first) | 6 |
| 2 | `7 + 6` | 13 |

To add first, we need round brackets:

```js
console.log((7 + 12) / 2);
```

```output
9.5
```

This was a *logic error*: no error message appeared, so the only way to catch it was to **know what the right answer should be** and compare. That is why this course constantly asks you to solve an example by hand first.

## 5. More debugging habits

- **Read the error message from the top** (lesson 2). It usually names the file and line.
- **Change one thing at a time.** If you change three things and it starts working, you do not know which one fixed it.
- **Shrink the problem.** If a big program fails, cut it down to the smallest program that still shows the bug. Smaller programs have fewer places to hide.
- **Check your assumptions.** "This line definitely runs" is a very common wrong assumption. Print something inside to prove it.
- **Explain it out loud** to a friend, a pet or a rubber duck. Programmers call this *rubber duck debugging*: describing the code line by line often reveals the bug before the duck says a word.
- **Take a break.** Walk away for ten minutes. Your brain keeps working in the background.
- **Keep a bug diary.** One line per bug: what it looked like and what caused it. You will see the same causes again and again, and recognising them is how you get quicker.

## 6. The problem-solving routine

Debugging fixes code that exists. But what do you do when you stare at a new problem and cannot even begin? Use the same routine every time. The whole course follows it.

1. **What exactly is the problem asking?** Say it in your own words.
2. **What information is given?** (the inputs)
3. **What output is expected?** (the result, and its form)
4. **What rules or limits apply?** (for example, "the number is never negative")
5. **How would I solve it by hand?** Use a small example and do it yourself on paper.
6. **What are the steps?** Write them in plain English. This is **pseudocode**.
7. **How do I turn each step into JavaScript?** Translate one step at a time.
8. **How do I test it?** Try the example, then try odd cases: zero, one item, empty, negative.
9. **Can it be improved?** Only after it works.

### Worked example of the routine

> *Problem: Show the average of two test scores, 7 and 12, as a sentence like "The average is 9.5".*

1. **Asking:** print a sentence containing the average of two numbers.
2. **Given:** 7 and 12.
3. **Output:** the text `The average is 9.5`.
4. **Rules:** none special; the numbers are given.
5. **By hand:** 7 + 12 = 19, and 19 divided by 2 is 9.5.
6. **Steps (pseudocode):** add the two scores; divide by 2; print the sentence with the result at the end.
7. **JavaScript:** the add-then-divide step needs brackets around `7 + 12` (we learned that in section 4), and the sentence needs the result joined onto the end of the text. Division is done before the `+` that joins text, so `(7 + 12) / 2` is worked out first and its result is joined afterwards:

```js
console.log('The average is ' + (7 + 12) / 2);
```

```output
The average is 9.5
```

8. **Test:** it printed exactly the sentence we wanted. We also compare with the by-hand answer: 9.5. They match.
9. **Improve:** later you will store the numbers in named places (variables) so you can change 7 and 12 in one spot. That is the topic of the next phase.

Look at what happened: the thinking (steps 1 to 6) came first, and the code (step 7) was a short translation. When people say "I do not know how to code this", they usually mean "I have not finished steps 1 to 6".

## 7. Habits that make everything smoother

- **Work in small steps.** Write two or three lines, run, check. Do not write a whole program before running it for the first time.
- **Run often, save often.**
- **Choose clear names** when you start naming things (soon). Future-you will read this code.
- **Type code yourself.** Copy-and-paste makes you feel as if you have learned something while the understanding never arrives.
- **Be kind to yourself.** Feeling confused at the start of a new idea is the normal first stage of learning it.
- **Ask good questions.** When you ask for help (a teacher, a friend, a forum), say: what you expected, what happened instead, the exact error message, and what you already tried. That alone often solves it.

## Guided exercises

### Guided exercise 1: Trace the output

Without running it, predict what this prints. Then run it to check.

```text
console.log('A');
console.log(1 + 2);
console.log('1 + 2');
console.log('B');
```

<details>
<summary>Check your answer</summary>

```js
console.log('A');
console.log(1 + 2);
console.log('1 + 2');
console.log('B');
```

```output
A
3
1 + 2
B
```

The second line has no quotes, so it is calculated and prints 3. The third line is in quotes, so it prints exactly as written.

</details>

### Guided exercise 2: Fix the bug with the method

This line should print `Total: 30`, but it prints something else. Use the debugging loop: what does it print, why, and what is the fix?

```js
console.log('Total: ' + 10 + 20);
```

<details>
<summary>Check your answer</summary>

It prints `Total: 1020`. Reproduce and observe: the numbers were joined instead of added. Hypothesis: after the first `+` the value is already text, so the second `+` joins. Fix: put the addition in brackets.

```js
console.log('Total: ' + (10 + 20));
```

```output
Total: 30
```

</details>

### Guided exercise 3: Use the routine

Use the nine-step routine, but write only steps 1 to 6 (no code), for this problem: "Print the area of a rectangle that is 8 units wide and 5 units tall, as a sentence."

<details>
<summary>Check your answer</summary>

1. Asking: print a sentence containing the area of a rectangle. 2. Given: width 8, height 5. 3. Output: a sentence such as `The area is 40`. 4. Rules: none beyond the numbers. 5. By hand: area is width times height, 8 x 5 = 40. 6. Steps: multiply 8 by 5; print the text "The area is " followed by the result. Translating into JavaScript is then `console.log('The area is ' + 8 * 5);`, because multiplication happens before joining.

</details>

### Guided exercise 4: Name the error kind

For each situation, say whether it is a syntax error, a runtime error or a logic error: (a) `console.log('Hi);` (b) `console.log(name);` where `name` was never created; (c) a program that prints `105` when you wanted `15`.

<details>
<summary>Check your answer</summary>

(a) Syntax error: the quote is never closed, so the line cannot be read. (b) Runtime error: it can be read, but the name does not exist when the line runs (`ReferenceError`). (c) Logic error: it runs happily and prints the wrong thing.

</details>

## Mastery checklist

- [ ] I can list the six steps of the debugging loop from memory.
- [ ] I can use `console.log` to look at a value while a program runs.
- [ ] I can explain why `'The total is ' + 10 + 5` prints `The total is 105`.
- [ ] I know why changing one thing at a time matters.
- [ ] I can use the nine-step routine to plan a tiny problem before writing code.
- [ ] I can explain the difference between reading an error message and guessing.
- [ ] I know three things to try when I am stuck before asking for help.

## Recap

A bug is a gap between what you meant and what you wrote. Close it with a method: reproduce, observe, hypothesise, test, fix, re-check. `console.log` lets you look inside a running program. For new problems, use the routine: restate, identify inputs and outputs, solve by hand, write steps in plain English, then translate to code, test, and only then improve. Small steps, frequent runs and patience carry you a long way.

**Previous:** [Setup and your first program](02-setup-and-first-program.md) · **Next:** [Phase 0 checkpoint](../assessments/phase-0-checkpoint.md), then [Values, Literals, Expressions and Variables](../01-javascript-fundamentals/01-values-and-variables/lesson.md)
