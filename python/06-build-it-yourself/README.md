# Track 6: Build it yourself

Reading code teaches you a little. **Writing it teaches you the rest.** Each project here is a file with the functions already named, documented and tested, and the bodies left for you. The checks are a to-do list that turns green as you work.

All seven run in your browser on this site (standard library only). Your edits are saved in your browser, so you can come back tomorrow.

| # | Project | You practise |
|---|---|---|
| 1 | [Hangman engine](01_hangman.py) | Dictionaries, lists, `if`/`elif`, small pure functions, returning status values. About 45 minutes. |
| 2 | [Expense tracker](02_expense_tracker.py) | Parsing CSV text, cleaning data, `try`/`except`, grouping and summing with dictionaries, `sorted(key=...)`, formatting a table. About 1 hour. |
| 3 | [Bank accounts](03_bank_accounts.py) | Classes, validation, custom exceptions, `@property`, all-or-nothing operations, a statement. About 1 hour. |
| 4 | [Log analyzer](04_log_analyzer.py) | Regular expressions, counting, averages, grouping, parsing messy real-world lines. About 1 hour. |
| 5 | [Todo manager](05_todo_manager.py) | A list of records, validation, filtering and sorting, formatting lines, saving and loading JSON and rejecting bad data. About 1 hour. |
| 6 | [Text adventure engine](06_text_adventure.py) | State in a dictionary, a command parser with aliases, a locked door, copying data so the original is safe, a small game loop. About 1.5 hours. |
| 7 | [URL shortener](07_url_shortener.py) | Base-62 encoding, cleaning and validating links with `urllib.parse`, a service class with aliases, click counts and a top list. About 1.5 hours. |

## How to work (the loop that makes you a programmer)

1. **Read the whole file** once. The docstring at the top explains the task. The functions at the bottom of the file (`check_...`) show exactly what each function must do.
2. **Run it.** Every check says `todo`. That is your starting position.
3. **Pick ONE function** (top to bottom works well). Read its docstring and its check. Replace `raise NotImplementedError(...)` with your code. Run again.
4. A check says `FAIL` with a message, or `ERROR` with the exception your code raised. **Read the message**, fix, run again. Small steps, many runs.
5. When the last line says `OK`, all the checks pass.

**Stuck for 15 minutes?** Read the hint in the `NotImplementedError` message. Still stuck after another 15? Open the solution in the `solutions/` folder, understand it, then **close it and write your own from memory**. Copying without that last step teaches nothing.

## After it passes: make it yours

The checks prove your functions are right, not that the project is finished. Each one has natural next steps, and doing them is what turns an exercise into something you can show:

- **Hangman:** add a `main()` that uses `input()` and `print()` around your engine, with a word list and `random.choice`. (Run it on your computer: browsers cannot wait for typing.)
- **Expense tracker:** read a real CSV file with `open()`, accept the file name as a command-line argument with `argparse`, and write a monthly chart with text bars.
- **Bank accounts:** save and load the bank as JSON, and add interest. Then write your own tests with `pytest` (see the testing project in [Industry skills](../04-industry-skills/README.md)).
- **Log analyzer:** point it at a real log (your own app's, or generate one), add a `--level ERROR` filter, and find the busiest minute.
- **Todo manager:** wrap it in a command-line program (`add`, `done`, `list`) that loads and saves a `todo.json` file between runs.
- **Text adventure engine:** add a `main()` with `input()` and a world of your own with at least eight rooms and two locked doors. Run it on your computer.
- **URL shortener:** put it behind the FastAPI skills from the [backend track](../03-python-for-backend/README.md): a `POST /shorten` route and a `GET /{code}` redirect.

Put the finished versions in a Git repository with a README that says what it does and how to run it. That repository is a portfolio piece, and the habit of finishing small things is what employers look for.

## For teachers and study groups

Each starter fails every check on purpose (`python3 python/run_all.py` verifies that, and also that the reference solution passes). The checks are the specification: change them to change the exercise.

**Next:** [Python for backend](../03-python-for-backend/README.md), where you build an API like the ones real companies run.
