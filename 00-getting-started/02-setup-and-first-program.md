# Setup and Your First Program

> **Phase 0 · Lesson 2 of 3 · Estimated time: about 2 hours**
> **Previous:** [What is programming?](01-what-is-programming.md) · **Next:** [Debugging and problem-solving habits](03-debugging-and-problem-solving-habits.md)
> **Files used:** [hello.js](hello.js) · [first-program.js](first-program.js)

By the end of this lesson you will have the two tools you need, you will have run a real JavaScript program, and you will have seen (on purpose) the error messages you are going to meet all the time.

## 1. What you need to install

You need exactly two things, and both are free.

| Tool | What it is | Why you need it |
|---|---|---|
| **Node.js** | The program that reads and runs JavaScript files outside a web browser | It is the "computer" that follows your instructions |
| **A code editor** | A text editor made for code (colours, hints, a built-in terminal) | It is where you write your instructions |

Recommended editor: **Visual Studio Code** (usually called VS Code). Any editor works, but the instructions below use VS Code.

### Install Node.js

1. Open [nodejs.org](https://nodejs.org/) in a browser.
2. Download the version labelled **LTS**. LTS means *long-term support*: it is the stable version meant for everyday use. This course needs version 22 or newer.
3. **macOS and Windows:** run the downloaded installer and accept the default options. **Linux:** follow the instructions on the Node.js download page for your distribution, or use your package manager.
4. **Close and reopen any terminal window that was already open.** A terminal that was open before the install does not know about the new program yet. This is the most common reason people think the install failed.

### Install VS Code

1. Open [code.visualstudio.com](https://code.visualstudio.com/) and download the installer for your system.
2. Install it with the default options and open it.

## 2. The terminal: a text window for talking to your computer

Instead of clicking icons, a **terminal** lets you type commands. It looks old-fashioned, but it is quick, and it is how you will run your programs. You only need a few commands.

**How to open a terminal**

- **In VS Code (recommended):** choose *Terminal* then *New Terminal* from the menu, or press `Ctrl` + `` ` `` (the backtick key, usually above Tab). It opens at the bottom of the editor, already inside your folder.
- **macOS:** open the *Terminal* app (use Spotlight search).
- **Windows:** open *PowerShell* from the Start menu.
- **Linux:** press `Ctrl` + `Alt` + `T`, or open *Terminal* from your applications.

**The commands you need**

These work on macOS, Linux and Windows PowerShell. (The older Windows Command Prompt uses `dir` instead of `ls` and `cls` instead of `clear`.)

| Command | What it does | Example |
|---|---|---|
| `pwd` | Shows which folder you are in right now | `pwd` |
| `ls` | Lists the files and folders here (`dir` on Windows also works) | `ls` |
| `cd folder` | Moves into a folder | `cd 00-getting-started` |
| `cd ..` | Moves up one folder | `cd ..` |
| `mkdir name` | Makes a new folder | `mkdir practice` |
| `clear` | Clears the screen (does not delete anything) | `clear` |

Two helpful tricks: press the **Tab** key to auto-complete a file or folder name, and press the **Up arrow** to bring back the previous command. If a folder name contains a space, wrap it in quotes: `cd "My Folder"`.

### Check that Node.js works

Open a **new** terminal and type this, then press Enter:

```bash
node --version
```

You should see something like `v22.14.0` (the numbers will differ, but the first number should be 22 or higher). If you see "command not found" or "not recognized", close every terminal, reopen one, and try again. If it still fails, reinstall Node.js.

## 3. Your project folder

1. In VS Code, choose *File* then *Open Folder* and open the `javascript-dsa-mastery` folder.
2. In the left panel (the *Explorer*) you will see the course files. Open `00-getting-started/hello.js`.
3. Open the built-in terminal. Type `pwd` and check that the path ends with `javascript-dsa-mastery`. All the commands in this course are run from this folder.

## 4. Your first program

Open [hello.js](hello.js). It contains just one instruction:

```js
console.log('Hello, world!');
```

```output
Hello, world!
```

Run it by typing this in the terminal and pressing Enter:

```bash
node 00-getting-started/hello.js
```

You should see `Hello, world!`. That is your first program running.

### Reading the instruction character by character

`console.log('Hello, world!');`

| Piece | What it is |
|---|---|
| `console` | A built-in name that stands for "the screen of the terminal" |
| `.` | A dot means "use something that belongs to the thing on the left" |
| `log` | The action to perform: log, which means *write a line of output* |
| `(` and `)` | Round brackets hold the **argument**: the thing the action should work on |
| `'Hello, world!'` | The text to print. Quotation marks tell JavaScript "this is plain text, not a command". Text in quotes is called a **string** |
| `;` | A semicolon marks the end of the instruction, like a full stop at the end of a sentence |

Together: "Console, log this text."

### Several lines, numbers and calculations

Instructions run from top to bottom. You can print numbers and let JavaScript calculate:

```js
console.log('First line');
console.log(2 + 3);
console.log('2 + 3 =', 2 + 3);
```

```output
First line
5
2 + 3 = 5
```

Line by line:

1. `console.log('First line');` prints the text between the quotes.
2. `console.log(2 + 3);` has no quotes, so JavaScript treats `2 + 3` as a calculation, works out the answer 5, and prints that.
3. `console.log('2 + 3 =', 2 + 3);` gives `console.log` two things separated by a comma. It prints them on one line with a space between.

The quotes make all the difference: `'2 + 3'` is text and is printed exactly as written, while `2 + 3` without quotes is calculated first.

### A slightly bigger program

Open [first-program.js](first-program.js) and run it:

```bash
node 00-getting-started/first-program.js
```

Its instructions, and what they print:

```js
console.log('Welcome to JavaScript & DSA Mastery!');
console.log('2 + 3 =', 2 + 3);
console.log('Ten divided by four is', 10 / 4);
console.log('Text can be joined: ' + 'Java' + 'Script');
```

```output
Welcome to JavaScript & DSA Mastery!
2 + 3 = 5
Ten divided by four is 2.5
Text can be joined: JavaScript
```

The last line shows `+` joining two pieces of text into one longer text. With numbers, `+` adds; with text, `+` joins. You will study this carefully in the next phase.

### The edit, save, run cycle

Programming is a loop of three actions, repeated all day:

1. **Edit** the file in your editor.
2. **Save** it (`Ctrl` + `S`, or `Cmd` + `S` on macOS). VS Code shows a white dot next to the file name until you save.
3. **Run** it again with `node ...` and read the output.

Forgetting step 2 is the most common beginner surprise: you changed the code, ran it, and saw the old output, because the change was never saved.

### Trying things quickly: the Node prompt

If you type just `node` (with no file name), Node starts an interactive prompt where you can type one instruction at a time and see the result immediately. Type `2 + 3` and press Enter; it shows `5`. Leave it with `Ctrl` + `D` (or press `Ctrl` + `C` twice). The prompt is handy for quick experiments, but real programs live in files.

## 5. Reading error messages (on purpose)

You will see error messages thousands of times. They are not scolding; they are the computer telling you the line where it got stuck. Let us create three on purpose so they are not frightening later.

Make a file called `oops.js` inside a `my-practice` folder (or anywhere you like) and put this single line in it, with the typo on purpose:

```text
consol.log('Hello');
```

Run it. You will see something like this (the folder path and version numbers will differ on your computer):

```text
/Users/sam/js-course/oops.js:1
consol.log('Hello');
^

ReferenceError: consol is not defined
    at Object.<anonymous> (/Users/sam/js-course/oops.js:1:1)
    at Module._compile (node:internal/modules/cjs/loader:1554:14)
    ...

Node.js v22.14.0
```

How to read it, from top to bottom:

1. **The first line: `oops.js:1`** names the file and the line number (line 1). This tells you where to look.
2. **The next lines show that line of code** with a `^` pointing at the place where the problem begins.
3. **`ReferenceError: consol is not defined`** is the heart of the message. The part before the colon is the *kind* of error (`ReferenceError`: you used a name JavaScript does not know). The part after is the explanation (`consol` is not defined; there is no such thing as `consol`; you meant `console`).
4. **The `at ...` lines** are the *stack trace*: the chain of steps that led here. For now, only the first `at` line matters, because it repeats the file name and position.

Fix the typo to `console`, save, run again, and it works.

A second error. Change the line to a missing closing quote:

```text
console.log('Hello);
```

```text
/Users/sam/js-course/oops.js:1
console.log('Hello);
            ^^^^^^^^

SyntaxError: Invalid or unexpected token
```

A **SyntaxError** means the text breaks the grammar of the language so JavaScript cannot even start. The `^^^^^^^^` marks the text it could not understand: the quote was opened but never closed.

A third error, from a wrong file name:

```bash
node 00-getting-started/helo.js
```

```text
Error: Cannot find module '/Users/sam/js-course/00-getting-started/helo.js'
    ...
  code: 'MODULE_NOT_FOUND'
```

"Cannot find module" almost always means one of three things: you are in the wrong folder (check with `pwd`), you misspelled the file name (use Tab to auto-complete), or the file is not saved where you think it is.

The exact wording and extra lines differ between Node.js versions, but the shape is the same: file and line, the offending code, the error kind and a short explanation. **Always read the first line of the explanation first.**

## 6. Common mistakes in this lesson

| What you see | Likely cause | Fix |
|---|---|---|
| `node: command not found` or "not recognized" | Node.js is not installed, or this terminal was open before the install | Close all terminals, open a new one, run `node --version`. Reinstall if needed |
| `Cannot find module ...` | Wrong folder or misspelled file name | `pwd` to check the folder, `ls` to see the files, use Tab to complete names |
| You changed the code but the output is the same | The file was not saved | Save with `Ctrl`/`Cmd` + `S`, then run again |
| `SyntaxError: Invalid or unexpected token` | A quote or bracket was opened and not closed | Look at the line shown; check that every `'` and `(` has a partner |
| `ReferenceError: x is not defined` | A typo in a name, or the name was never created | Compare the spelling with what you meant |
| The terminal seems "stuck" showing `>` | You started `node` alone and are inside the prompt, or a bracket was left open | Press `Ctrl` + `C` twice, or `Ctrl` + `D` |

## Guided exercises

### Guided exercise 1: Check your tools

Run `node --version`, then `pwd`, then `ls`. Write down what each prints. Is the Node.js version 22 or higher? Does `pwd` end with `javascript-dsa-mastery`? Do you see the course folders in the `ls` list?

<details>
<summary>Check your answer</summary>

`node --version` prints a version such as `v22.14.0` (22 or higher). `pwd` prints the full path to your project folder, ending in `javascript-dsa-mastery`. `ls` shows items like `00-getting-started`, `01-javascript-fundamentals`, `README.md`, `scripts`. If any of these is wrong, fix it before going further: the whole course depends on them.

</details>

### Guided exercise 2: Make it say your name

Copy `hello.js` to a new file named `mine.js`, change it to print `Hello, ` followed by your own name, and print a second line with the result of `6 * 7`. Run it.

<details>
<summary>Check your answer</summary>

```js
console.log('Hello, Sam!');
console.log(6 * 7);
```

```output
Hello, Sam!
42
```

Using your own name in place of `Sam` is correct. `6 * 7` is calculated by JavaScript because it is not inside quotes, so it prints 42.

</details>

### Guided exercise 3: Break it on purpose

Predict what each of these will do, then run them to check. (a) `console.log('Hi')` (no semicolon). (b) `console.log(Hi);` (no quotes). (c) `Console.log('Hi');` (capital C).

<details>
<summary>Check your answer</summary>

(a) It works and prints `Hi`. JavaScript can often work out where an instruction ends, but this course always writes the semicolon so the end is explicit. (b) `ReferenceError: Hi is not defined`: without quotes, `Hi` is read as a name, and no such name exists. (c) `ReferenceError: Console is not defined`: JavaScript is **case-sensitive**, so `Console` and `console` are different names.

</details>

### Guided exercise 4: Read the error

Here is an error message. Say the file, the line number, the kind of error, and what to check.

```text
/home/ana/practice/total.js:3
console.log(totl);
            ^

ReferenceError: totl is not defined
```

<details>
<summary>Check your answer</summary>

File `total.js`, line 3, a `ReferenceError`. JavaScript does not know the name `totl`. Look at line 3: the name is probably misspelled (perhaps `total`), or it was never created.

</details>

## Mastery checklist

- [ ] `node --version` prints version 22 or higher on my computer.
- [ ] I can open a terminal and use `pwd`, `ls`, `cd` and `cd ..` correctly.
- [ ] I can run a JavaScript file with `node` from the project folder.
- [ ] I can explain what each part of `console.log('Hello');` does.
- [ ] I know the difference between `'2 + 3'` and `2 + 3` inside `console.log`.
- [ ] I can follow the edit, save, run cycle without forgetting to save.
- [ ] Given an error message, I can name the file, line number, error kind and likely cause.

## Recap

Node.js runs your JavaScript; an editor is where you write it; the terminal is where you run it. `console.log(...)` prints values, text goes in quotes, and calculations do not. Programs run top to bottom. Error messages name the file and line, show the offending code, and give a kind and an explanation: read them from the top.

**Previous:** [What is programming?](01-what-is-programming.md) · **Next:** [Debugging and problem-solving habits](03-debugging-and-problem-solving-habits.md)
