# Track 4: Industry skills

Knowing the language gets you through an exercise. These skills are what teams hire for: tested code, typed code, observable code and a clean Git history. Do the first two lessons of [Python fundamentals](../01-python-fundamentals/) first.

| # | Lesson | You learn |
|---|---|---|
| 1 | [01_testing_with_pytest/](01_testing_with_pytest/) (read [test_cart.py](01_testing_with_pytest/test_cart.py)) | pytest, fixtures, parametrize, `raises`, `tmp_path`, `monkeypatch`, mocks, TDD, coverage |
| 2 | [02_typing_and_dataclasses.py](02_typing_and_dataclasses.py) | Type hints, `Optional`, `@dataclass`, `Enum`, `Protocol`, `TypedDict`, mypy |
| 3 | [03_logging_config_and_cli.py](03_logging_config_and_cli.py) | `logging`, settings from environment variables, a real `argparse` command-line tool with exit codes |
| 4 | [04_git_and_team_workflow.md](04_git_and_team_workflow.md) | Git daily loop, branches, pull requests, commit messages, secrets, conflicts, code review |

Lessons 1 to 3 are tested by `python3 python/run_all.py`.

## The professional project checklist

Use this on every project you plan to show an employer.

- [ ] **README** that says what it does, how to install it and how to run the tests.
- [ ] **Virtual environment** and a `requirements.txt` (or `pyproject.toml`) with the versions it needs.
- [ ] **Tests** that run with one command, and **CI** that runs them on every push. This repository does that in [`.github/workflows/python-check.yml`](../../.github/workflows/python-check.yml).
- [ ] **Type hints** on public functions, checked with `mypy`.
- [ ] **A formatter and linter** (`ruff` or `black` + `flake8`) so style is never an argument.
- [ ] **Configuration from environment variables**; no secrets in the repository; `.env` is git-ignored.
- [ ] **Logging** instead of `print()` in anything that is not a script.
- [ ] **Small commits** with meaningful messages, and work done on branches.
- [ ] **Clear errors**: validate input at the edge and fail with a message a human can act on.

## Next steps

`pre-commit` hooks that run the formatter and tests before every commit, `pyproject.toml` packaging with a console script, `pytest` plugins (`pytest-cov`, `pytest-mock`), and reading other people's well-tested code on GitHub. Then apply all of it in the capstone project in the backend track.
