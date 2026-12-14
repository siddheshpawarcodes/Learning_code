# Track 0: Getting started (begin here if you have never written code)

You need no experience. By the end of this page you will have Python installed, you will have run your own program, and you will know what to do when it breaks.

## 1. What programming is

A program is a list of instructions a computer follows exactly, in order, without ever guessing what you meant. Programming is writing those instructions clearly enough that a very literal helper can follow them. You will make mistakes constantly, and so does every professional. The skill is not "never being wrong"; it is reading what the computer tells you and fixing it calmly.

## 2. Install Python

You need Python 3.9 or newer.

- **Mac:** install from [python.org/downloads](https://www.python.org/downloads/) (or `brew install python` if you use Homebrew).
- **Windows:** install from [python.org/downloads](https://www.python.org/downloads/) and **tick "Add python.exe to PATH"** on the first screen.
- **Linux:** it is usually installed; otherwise `sudo apt install python3 python3-venv`.

Check it worked by opening a terminal (Mac: Terminal; Windows: PowerShell) and running:

```bash
python3 --version
```

On Windows the command is usually `py --version` (or `python --version`). Use whichever works on your machine everywhere you see `python3` in these lessons.

## 3. Get an editor

Install [Visual Studio Code](https://code.visualstudio.com/) and its **Python** extension. It colours your code, underlines mistakes and has a built-in terminal.

## 4. Five terminal commands that are enough for now

| Command | Meaning |
|---|---|
| `pwd` (Windows: `cd`) | Where am I? |
| `ls` (Windows: `dir`) | What is in this folder? |
| `cd folder_name` | Go into a folder (`cd ..` goes back up) |
| `mkdir folder_name` | Make a folder |
| `python3 file.py` | Run a Python file |

## 5. Run your first program

Make a file called `hello.py` containing one line:

```python
print("Hello, world!")
```

Then, in the terminal, in the folder where you saved it:

```bash
python3 hello.py
```

If you see `Hello, world!`, you are a programmer. Now change the text and run it again. **Read, run, change, run** is the whole learning loop.

## 6. The playground (REPL)

Type `python3` on its own to open an interactive prompt (`>>>`). Type `2 + 2` and press Enter. Use it to try one idea quickly. Leave with `exit()`.

## 7. Virtual environments (do this once per project)

Libraries (like FastAPI later) are installed with `pip`. A **virtual environment** is a private folder of libraries for one project, so projects never fight over versions.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest               # installs only into this project
deactivate                       # leave the environment
```

Your prompt shows `(.venv)` while it is active. Never commit the `.venv` folder to Git.

## 8. How the lessons work

| Lesson | What you do |
|---|---|
| [01_your_first_programs.py](01_your_first_programs.py) | Run it, read the output beside the code, do the TRY IT prompts |
| [02_reading_errors_and_debugging.py](02_reading_errors_and_debugging.py) | Learn what every common error means and a repeatable way to fix bugs |

Every lesson file ends by printing `OK` when its own checks pass.

## 9. When you are stuck (you will be)

1. Read the **last line** of the error. It says what went wrong; the lines above say where.
2. Make the problem smaller until it is 3 lines you can post anywhere.
3. Explain it out loud to a rubber duck, or write the question down as if to a friend. Half of all bugs are solved before you finish the sentence.
4. Search the exact error message (leave out your own file paths).
5. Take a 10-minute walk. It really works.

## Done when you can

Create a file, write a program that asks nothing and prints a result computed from variables, run it, deliberately break it, read the error, and fix it.

**Next:** [Python fundamentals](../01-python-fundamentals/).
