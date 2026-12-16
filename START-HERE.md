# Start Here

Welcome. This page tells you how to use the course so that you actually learn, not only finish. It takes about ten minutes to read, and it is worth it.

## Who this course is for

You. Even if you have never written code, never studied computer science, and think you are "not a maths person". The course does not assume you know:

- what a variable is,
- what a loop is,
- how to read a maths formula,
- or how to start when you are given a problem.

It teaches each of those, one small step at a time.

## What you need

| You need | Where it is explained |
|---|---|
| A computer (macOS, Windows or Linux) | |
| Node.js 22 or newer | [Phase 0, lesson 2](00-getting-started/02-setup-and-first-program.md) |
| A code editor (VS Code is recommended) | [Phase 0, lesson 2](00-getting-started/02-setup-and-first-program.md) |
| 1-2 hours a day, most days | [STUDY-PLAN.md](STUDY-PLAN.md) (for the Python tracks: [python/STUDY-PLAN.md](python/STUDY-PLAN.md)) |
| Patience with yourself | Everyone is confused at first. That is the normal start, not a sign you are failing |

## Step 1: Do Phase 0

Open [00-getting-started/README.md](00-getting-started/README.md). By the end you will have installed Node.js, written and run your first program, and learned how to read an error message without panicking. Do not skip it, even if you are impatient to get to "real" coding. Everything later depends on being able to run a file and read what the computer says back.

## Step 2: Work through the topics in order

Each practice topic is a folder with three files. Work through them in this order.

1. **Read `lesson.md` slowly.** Type out every example yourself instead of copying and pasting. Typing slows you down just enough to notice details.
2. **Run `examples.js`.** In a terminal, from the topic folder, run `node examples.js`. Change a number, run it again, and see what changes. Breaking the example on purpose is a good way to learn.
3. **Do the guided exercises** (section H of the lesson). They are short and they come with answers you can check.
4. **Attempt the 50 problems in `problems.md`**, in order. See the next section for how.
5. **Tick the mastery checklist** (section J of the lesson). If you cannot honestly tick an item, practise that item again before moving on.
6. **Revise a week later.** Re-solve three problems without hints. This feels harder than re-reading, and that is exactly why it works.

Update [PROGRESS-TRACKER.md](PROGRESS-TRACKER.md) as you go.

## How to attempt a problem (the hint ladder)

For every problem, follow this routine. It is the most important habit in the course.

1. **Read the problem twice.** Then say it back in your own words, out loud or on paper.
2. **Write down what you are given and what you must produce.** Look at the examples. What goes in? What comes out?
3. **Solve one example by hand,** with pen and paper, as if you were the computer. If you cannot solve it by hand, you cannot yet tell the computer how.
4. **Write the steps in plain English** (this is called pseudocode). For example: "Start the total at 0. For each number, add it to the total. At the end, give back the total."
5. **Turn the steps into code,** using the starter code as the frame.
6. **Test it.** Run the examples from the problem, then try a few of your own, especially the odd ones: zero, one item, an empty string, a negative number.
7. **If it does not work,** do not guess. Print the values (`console.log`) at each step, or trace by hand, and find the exact step where reality disagrees with your plan.
8. **Only then use a hint.** Use them in order. Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea. Try again after each one.
9. **Read the solution last.** After reading it, close it and solve the problem again from a blank file. If you can, tick it. If you cannot, come back tomorrow.

A useful rule: give each problem a real attempt (15-25 minutes for early topics, up to 40 minutes for later ones) before using Hint 2 or Hint 3. Being stuck for a while is not wasted time; that effort is what makes the idea stick.

## Making a practice file

From the project folder:

```bash
node scripts/new-practice.js values-and-variables 1
```

This creates `my-practice/01-javascript-fundamentals/01-values-and-variables/problem-01.js`, pre-filled with the starter code. Open it, solve it, and run it with:

```bash
node my-practice/01-javascript-fundamentals/01-values-and-variables/problem-01.js
```

The command never overwrites a file that already exists, so your work is safe.

## When you are stuck

Work through this list in order. Most "stuck" moments end by step 4.

1. Read the error message from top to bottom. Note the file name and line number. Phase 0 teaches how.
2. Check the spelling and the brackets on the line it points to.
3. Print the values (`console.log`) of the variables just before the failing line.
4. Shrink the problem: try the smallest input you can think of.
5. Trace your code by hand on that small input and compare with what the computer printed.
6. Re-read the lesson section on the idea you are using, especially "Common mistakes".
7. Take a short break (a walk is excellent). Many bugs are obvious after ten minutes away.
8. Use the next hint.
9. If you are still stuck after the hints, read the solution, then close it and solve the problem again later from scratch.

## Checkpoints: when to move on

At the end of every phase there is a checkpoint in [assessments/](assessments/phase-assessments.md): a short quiz and a few coding tasks. Pass it before starting the next phase. If you do not pass, that is information, not failure: each checkpoint tells you which topics to revisit.

## Common worries

**"I am slow."** Speed comes from understanding, and understanding comes from slow, careful work now. Do not compare your speed with anyone else.

**"Should I memorise the solutions?"** No. Memorised solutions disappear within days. What stays is the ability to read a problem, plan, trace and test. That is what this course trains.

**"Do I need to be good at maths?"** No. When a maths idea is needed (for example remainders or powers) the lesson teaches it from scratch, using code to explore it.

**"Can I use AI, search engines or Stack Overflow?"** Use them to understand an error message or a concept after you have tried yourself. Do not use them to produce an answer you have not worked on; you would be practising copying, not coding.

**"Do I have to do all 50 problems?"** Aim to, in the order given: they are designed as a ramp. The [study plan](STUDY-PLAN.md) suggests doing problems 1-30 first (Pass 1) and returning for 31-50 (Pass 2) after a short break, which also gives you spaced revision.

## Ready?

Open [Phase 0: Getting Started](00-getting-started/README.md).
