"""
INDUSTRY SKILLS 3: logging, configuration from the environment, and command-line tools

Run the self-test:   python3 03_logging_config_and_cli.py
Use it for real:     TODO_FILE=/tmp/todo.json python3 03_logging_config_and_cli.py add "buy milk" --priority 1
                     TODO_FILE=/tmp/todo.json python3 03_logging_config_and_cli.py list

THREE HABITS THAT SEPARATE HOBBY CODE FROM PRODUCTION CODE

1. LOG, DO NOT PRINT, inside services.
   print() always goes to the screen with no context. logging adds a timestamp, a level and the
   area of the app, and lets whoever runs the program decide where the output goes (screen, file,
   a log service) and how much to show, WITHOUT editing your code.
     DEBUG    details for developers          INFO     normal milestones ("server started")
     WARNING  something odd, still working    ERROR    this request/action failed
   Rules: pass values as arguments (log.info("saved %s", name), not an f-string, so formatting is
   skipped when the level is off); use log.exception() inside `except` to record the traceback;
   NEVER log passwords, tokens or full card numbers.

2. CONFIGURE FROM THE ENVIRONMENT. The same code must run on your laptop, in tests and in production
   with different settings, so settings come from environment variables, are checked ONCE at start
   (fail fast, with a clear message) and are never hard-coded or committed to Git.

3. MAKE TOOLS SCRIPTABLE. A command-line program returns an exit code (0 = success, non-zero =
   failure) so other programs, CI and shell scripts can tell what happened. argparse gives you
   --help, validation and usage errors (exit code 2) for free.

STRUCTURE: main(argv, env) takes its inputs as ARGUMENTS and returns the exit code. That one
choice is what makes the whole tool testable below without launching a subprocess.
"""
import argparse
import contextlib
import io
import json
import logging
import os
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence

log = logging.getLogger("todo")  # one logger per area of the app, named by dotted path


@dataclass(frozen=True)
class Settings:
    data_file: Path
    log_level: str = "INFO"
    max_items: int = 100

    @classmethod
    def from_env(cls, env: Mapping[str, str]) -> "Settings":
        level = env.get("TODO_LOG_LEVEL", "INFO").upper()
        if level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
            raise ValueError(f"TODO_LOG_LEVEL must be DEBUG, INFO, WARNING or ERROR, got {level!r}")
        try:
            max_items = int(env.get("TODO_MAX_ITEMS", "100"))
        except ValueError:
            raise ValueError("TODO_MAX_ITEMS must be a whole number") from None
        return cls(Path(env.get("TODO_FILE", "todo.json")), level, max_items)


def load_items(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        log.debug("no data file at %s yet, starting empty", path)
        return []
    try:
        items: List[Dict[str, Any]] = json.loads(path.read_text(encoding="utf-8"))
        return items
    except json.JSONDecodeError:
        log.exception("data file %s is not valid JSON", path)  # logs the traceback as well
        raise


def save_items(path: Path, items: List[Dict[str, Any]]) -> None:
    path.write_text(json.dumps(items, indent=2), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="A tiny todo list.")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="add a task")
    add.add_argument("title")
    add.add_argument("--priority", type=int, choices=[1, 2, 3], default=2, help="1 is most urgent")
    commands.add_parser("list", help="show all tasks")
    done = commands.add_parser("done", help="mark a task as done")
    done.add_argument("number", type=int)
    return parser


def main(argv: Optional[Sequence[str]] = None, env: Optional[Mapping[str, str]] = None) -> int:
    args = build_parser().parse_args(argv)  # on bad usage argparse prints help and exits with 2
    settings = Settings.from_env(os.environ if env is None else env)
    items = load_items(settings.data_file)

    if args.command == "add":
        if len(items) >= settings.max_items:
            log.error("cannot add: the list already holds the maximum of %d items", settings.max_items)
            return 1
        items.append({"title": args.title, "priority": args.priority, "done": False})
        save_items(settings.data_file, items)
        log.info("added task %r", args.title)
        print(f"Added #{len(items)}: {args.title}")
    elif args.command == "list":
        for number, item in enumerate(items, start=1):
            mark = "x" if item["done"] else " "
            print(f"{number}. [{mark}] {item['title']} (p{item['priority']})")
    elif args.command == "done":
        if not 1 <= args.number <= len(items):
            log.error("no task number %d (there are %d tasks)", args.number, len(items))
            return 1
        items[args.number - 1]["done"] = True
        save_items(settings.data_file, items)
        print(f"Done: {items[args.number - 1]['title']}")
    return 0


class RecordingHandler(logging.Handler):  # collects log records so a test can inspect them
    def __init__(self) -> None:
        super().__init__()
        self.records: List[logging.LogRecord] = []

    def emit(self, record: logging.LogRecord) -> None:
        self.records.append(record)


def run(argv: List[str], env: Mapping[str, str]) -> "tuple[int, str]":
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = main(argv, env)
    return code, out.getvalue()


def test_settings() -> None:
    assert Settings.from_env({}).max_items == 100 and Settings.from_env({}).log_level == "INFO"
    assert Settings.from_env({"TODO_LOG_LEVEL": "debug"}).log_level == "DEBUG"
    for bad in ({"TODO_LOG_LEVEL": "LOUD"}, {"TODO_MAX_ITEMS": "ten"}):
        try:
            Settings.from_env(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"should reject {bad}")


def test_logging_format() -> None:
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
    logger = logging.getLogger("todo.demo")  # a child of "todo": names form a tree
    logger.addHandler(handler)
    logger.propagate = False
    try:
        logger.setLevel(logging.WARNING)
        logger.info("hidden: below the WARNING threshold")
        logger.warning("disk at %d%%", 91)
    finally:
        logger.removeHandler(handler)
    assert stream.getvalue() == "WARNING todo.demo: disk at 91%\n"


def test_cli() -> None:
    handler = RecordingHandler()
    log.addHandler(handler)
    log.setLevel(logging.DEBUG)
    try:
        with tempfile.TemporaryDirectory() as tmp:
            env = {"TODO_FILE": str(Path(tmp) / "todo.json"), "TODO_MAX_ITEMS": "2"}
            assert run(["add", "write tests", "--priority", "1"], env) == (0, "Added #1: write tests\n")
            assert run(["add", "ship it"], env) == (0, "Added #2: ship it\n")
            assert run(["list"], env) == (0, "1. [ ] write tests (p1)\n2. [ ] ship it (p2)\n")
            assert run(["done", "1"], env) == (0, "Done: write tests\n")
            assert "1. [x] write tests (p1)" in run(["list"], env)[1]
            assert run(["add", "third"], env)[0] == 1  # over TODO_MAX_ITEMS=2: exit code 1
            assert run(["done", "9"], env)[0] == 1  # no such task
            bad_json = Path(tmp) / "broken.json"
            bad_json.write_text("{not json", encoding="utf-8")
            try:
                run(["list"], {"TODO_FILE": str(bad_json)})
            except json.JSONDecodeError:
                pass
            else:
                raise AssertionError("a corrupt data file must not be ignored")
            usage_errors = io.StringIO()
            with contextlib.redirect_stderr(usage_errors):
                try:
                    main(["add"], env)  # missing the required title
                except SystemExit as exit_request:
                    assert exit_request.code == 2
                else:
                    raise AssertionError("argparse should exit on bad usage")
            assert "usage: todo add" in usage_errors.getvalue()
        levels = [record.levelname for record in handler.records]
        assert levels.count("ERROR") == 3 and "DEBUG" in levels and "INFO" in levels
        assert any(record.exc_info for record in handler.records)  # log.exception kept the traceback
    finally:
        log.removeHandler(handler)


EXERCISES = """
1. Add a `delete NUMBER` command and an `--all` flag to `list` that hides finished tasks by default.
2. Add a TODO_LOG_FILE setting and write logs to that file with a FileHandler.
3. Log one line per run at INFO: command, how many tasks, and how long it took (time.perf_counter).
4. Make `add` refuse an empty title with a clear message and exit code 1. Test it first.
5. Package it: add a pyproject.toml with a console script so `todo add ...` works anywhere.
"""


def self_test() -> None:
    for section in (test_settings, test_logging_format, test_cli):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":
    if len(sys.argv) > 1:  # used as a real tool: todo add / list / done
        logging.basicConfig(  # the ONE place the application configures logging
            level=Settings.from_env(os.environ).log_level,
            format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        )
        sys.exit(main())
    self_test()
