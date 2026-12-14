# What Is Programming?

> **Phase 0 · Lesson 1 of 3 · Estimated time: about 1 hour**
> **Next:** [Setup and your first program](02-setup-and-first-program.md)

Before you type a single line of code, it helps to know what you are doing and who you are talking to. This lesson builds that picture from nothing.

## 1. A computer is a very fast, very literal helper

Imagine an assistant who:

- can do millions of small tasks every second without getting tired,
- never makes a mistake in carrying out an instruction,
- **but understands nothing beyond the exact words you give**, and does exactly what those words say, even when you meant something else.

That is a computer. It has no common sense and no way to guess what you meant. If you tell it "make me a sandwich", it has no idea what a sandwich is. If you tell it, step by precise step, "take two slices of bread, put cheese on one slice, put the other slice on top", and it has been taught what each of those words means, it will do it perfectly, a million times.

**Programming is the skill of writing instructions precise enough for a computer to follow.**

The most important consequence is this: when a program does something wrong, the computer is almost never "broken". It did exactly what the instructions said. The instructions were different from what you meant. Finding that difference is most of what programmers do, and it is a learnable skill.

## 2. Recipes, algorithms and programs

Three words you will hear constantly:

- An **algorithm** is a precise list of steps that solves a problem. A recipe is an algorithm for a meal. "To find the largest number in a list: remember the first number; look at each other number in turn; whenever you see a bigger one, remember that one instead; at the end, the number you remember is the largest" is an algorithm.
- A **program** is an algorithm written in a language the computer can run.
- A **programming language** is a strict, small, formal language for writing programs. It has far fewer words than English, and far stricter grammar. A missing bracket can stop a whole program, the way a missing ingredient can ruin a recipe.

You will learn to think in algorithms first and to translate them into JavaScript second. That order is deliberate: the thinking is the hard and valuable part, and the translation gets quicker with practice.

## 3. What is inside a computer, in one minute

You do not need to be a hardware expert, but three parts explain a lot:

| Part | Job | Real-life picture |
|---|---|---|
| **The processor (CPU)** | Carries out instructions, one tiny step at a time, extremely fast | The cook doing the work |
| **Memory (RAM)** | Holds the data the program is using right now. It is fast but is wiped when the computer is switched off | The kitchen counter: everything you are working with sits here |
| **Storage (disk or SSD)** | Keeps files permanently, including your programs | The pantry and the fridge |

When you run a program, the computer copies it from storage into memory, and the processor works through its instructions. When the program creates a number or a piece of text, it keeps it in memory. Later you will meet **variables**, which are named places in memory. The "labelled box" picture you will meet in the very next phase comes straight from this.

## 4. What is JavaScript, and where does it run?

**JavaScript** is a programming language created in the 1990s to make web pages interactive. Today it is one of the most widely used languages in the world, and it runs in two main places:

1. **In a web browser** (Chrome, Safari, Firefox, Edge), where it makes web pages react to clicks and typing.
2. **On a computer directly, using Node.js**, where it can run scripts, build tools and servers.

This course uses **Node.js**. Why?

- It lets you run a JavaScript file with a single command, so you can focus on the language itself.
- It has no web page to distract you. You write code, run it, and read the text it prints.
- The same language skills carry over to browsers later.

The part of the system that reads your JavaScript text and carries out its instructions is called the **JavaScript engine**. Chrome and Node.js use an engine named V8. You never have to touch it; just know that when you "run a file", the engine reads your text, translates it into something the processor can follow, and runs it.

## 5. How a program runs: top to bottom, one line at a time

By default, a JavaScript program is read **from the first line to the last, one instruction after another**, like following a recipe. Later you will learn ways to jump, to repeat, and to choose, but the starting picture is a list read from the top.

Here is a tiny program. You will learn what `console.log` does in the next lesson; for now just read it as "print this text on the screen".

```js
console.log('Step 1: wake up');
console.log('Step 2: eat breakfast');
console.log('Step 3: go to school');
```

```output
Step 1: wake up
Step 2: eat breakfast
Step 3: go to school
```

Notice that the output appears in exactly the order of the lines. If you swapped lines 1 and 3 in the program, the output would swap too. **Order matters**, because the computer does precisely what you said, in precisely the order you said it.

## 6. "Be the computer": the most useful habit you will build

One of the most valuable skills in this course is **tracing**: reading a program and playing the part of the computer, doing each step by hand and writing down what happens. You will do this with pen and paper constantly, and the course calls it a *dry run*.

Try it on this made-up instruction list. Imagine a notepad with a single number written on it.

1. Write the number 5 on the notepad.
2. Add 3 to the number on the notepad (cross out the old number, write the new one).
3. Double the number on the notepad.
4. Say the number out loud.

Doing it as the computer would:

| After step | Number on the notepad |
|---|---|
| 1 | 5 |
| 2 | 8 |
| 3 | 16 |
| 4 | 16 (you say "16") |

If someone asked "what number is said?", you would not guess. You would trace the steps and read the answer off the table. A table like this is called a **trace table**, and you will use hundreds of them.

## 7. Why precision matters: the sandwich test

Here is a classic exercise. Try writing instructions for making a jam sandwich. Then read them literally, like a computer.

- "Put jam on the bread." Which bread? Which side? How much? With what? The computer would have no idea.
- A more precise version: "Place one slice of bread flat on the plate. Open the jam jar. Using the knife, spread one spoonful of jam over the top face of the slice, to within one centimetre of the edge."

Every programmer meets this. A line like "add the numbers" must become "start a total at 0; for each number in the list, add it to the total". The more clearly you can say what you want in plain steps, the easier the code becomes. The course trains this skill from the first lesson: you will write plain-English steps (called **pseudocode**) before you write code.

## 8. Three kinds of mistakes

Everyone makes mistakes when programming, and it helps to name them:

| Kind | What happens | Example |
|---|---|---|
| **Syntax error** | The computer cannot even read the instruction, because it breaks the grammar rules | A missing closing quote |
| **Runtime error** | The instruction is readable but impossible to carry out | Asking to use a name that does not exist |
| **Logic error** | The program runs without complaint but does the wrong thing | Instructions in the wrong order, or the wrong formula |

The first two produce messages that point to the problem. The third is silent, which is why testing and tracing matter so much. Lesson 3 teaches how to hunt all three.

## Guided exercises

Do these on paper. Answers are below each one.

### Guided exercise 1: Precise instructions

Write instructions that would let a robot make a cup of tea, using at least six numbered steps. Then read each step as a literal robot and underline any word where the robot would have to guess.

<details>
<summary>Check your answer</summary>

Many answers are correct. A good one might be: 1. Fill the kettle with water to the line marked MAX. 2. Switch the kettle on and wait until it clicks off. 3. Place one tea bag in a cup. 4. Pour the hot water into the cup until it is 2 cm below the rim. 5. Wait 3 minutes. 6. Remove the tea bag with a spoon. Words that need guessing: "line marked MAX" (which line?), "wait until it clicks off" (the robot needs to detect the click). Spotting these is exactly the point.

</details>

### Guided exercise 2: Be the computer

A notepad starts with the number 10. Do these steps in order: subtract 4; multiply by 3; add 2; say the number. What does the computer say? Draw the trace table.

<details>
<summary>Check your answer</summary>

| After step | Number |
|---|---|
| start | 10 |
| subtract 4 | 6 |
| multiply by 3 | 18 |
| add 2 | 20 |
| say | 20 |

The computer says 20. If you swapped "multiply by 3" and "add 2", you would get (6 + 2) x 3 = 24, which shows that order matters.

</details>

### Guided exercise 3: Name the mistake

Classify each as a syntax error, runtime error or logic error: (a) a recipe that says "bake for 20 minuts" in a language the oven cannot parse; (b) an instruction to "open the fridge" when there is no fridge; (c) a program meant to add two numbers that subtracts them instead.

<details>
<summary>Check your answer</summary>

(a) Syntax error: the instruction breaks the rules of the language and cannot be read. (b) Runtime error: the instruction can be read but cannot be carried out. (c) Logic error: it runs happily and gives the wrong answer.

</details>

## Mastery checklist

- [ ] I can explain in my own words why a computer "does exactly what it is told, not what I meant".
- [ ] I can define algorithm, program and programming language in one sentence each.
- [ ] I can name the three computer parts (processor, memory, storage) and say what each does.
- [ ] I can say where JavaScript runs, and why this course uses Node.js.
- [ ] I can trace a short list of instructions in a table.
- [ ] I can tell a syntax error, a runtime error and a logic error apart.

## Recap

A computer follows instructions literally, quickly and without guessing. A program is an algorithm written in a language the computer can run. JavaScript runs in browsers and in Node.js; we use Node.js. Programs run from top to bottom, and the order of the instructions matters. The core skills are planning in plain steps, tracing by hand, and noticing the gap between what you meant and what you wrote.

**Next:** [Setup and your first program](02-setup-and-first-program.md)
