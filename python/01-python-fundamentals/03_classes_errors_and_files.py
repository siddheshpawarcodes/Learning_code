"""
PYTHON FUNDAMENTALS 3: classes, exceptions, context managers, files and JSON

Run it:   python3 03_classes_errors_and_files.py

WHAT YOU LEARN
  1. Classes: __init__, __repr__, @property, @classmethod, inheritance, @dataclass
  2. Exceptions: try / except / else / finally, raising, custom errors
  3. `with` blocks (context managers)
  4. Reading and writing files with pathlib, and JSON (the language of web APIs)
  5. Type hints and the `if __name__ == "__main__"` guard

WHY THIS MATTERS FOR BACKEND WORK: a web request is "parse JSON -> validate -> maybe raise an
error -> talk to a file or database -> return JSON". Every piece appears below.
"""
import json
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional


class Account:
    interest_rate = 0.02  # class attribute, shared by every Account

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self._balance = balance  # leading underscore: "internal, please don't touch"

    @property
    def balance(self) -> float:  # read-only attribute computed through a method
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    @classmethod
    def opening(cls, owner: str) -> "Account":  # alternative constructor
        return cls(owner, 10.0)

    def __repr__(self) -> str:
        return f"Account({self.owner!r}, {self._balance})"


class Savings(Account):  # inheritance
    def deposit(self, amount: float) -> None:
        super().deposit(amount)  # reuse the parent's checks
        self._balance += amount * self.interest_rate  # then add a bonus


@dataclass
class Item:  # @dataclass writes __init__, __repr__ and __eq__ for you
    name: str
    price: float
    tags: List[str] = field(default_factory=list)  # mutable defaults need default_factory


def classes():
    acct = Account("Asha")
    acct.deposit(50)
    assert acct.balance == 50 and repr(acct) == "Account('Asha', 50.0)"
    try:
        acct.balance = 1  # property has no setter
    except AttributeError:
        pass
    else:
        raise AssertionError("balance should be read-only")
    assert Account.opening("Ben").balance == 10.0
    s = Savings("Cy")
    s.deposit(100)
    assert s.balance == 102.0 and isinstance(s, Account)
    assert Item("pen", 1.5) == Item("pen", 1.5) and Item("pen", 1.5).tags == []


class OutOfStock(Exception):  # custom exceptions are just subclasses
    def __init__(self, name):
        super().__init__(f"{name} is out of stock")
        self.name = name


def parse_age(text: str) -> int:
    try:
        age = int(text)
    except ValueError as exc:
        raise ValueError(f"age must be a whole number, got {text!r}") from exc  # keep the cause
    if not 0 <= age <= 150:
        raise ValueError("age out of range")
    return age


def exceptions():
    log = []
    try:
        log.append("try")
        raise OutOfStock("pen")
    except OutOfStock as exc:
        log.append(f"caught {exc.name}")
    except Exception:  # most specific except first, broad ones last
        log.append("never")
    else:
        log.append("else")  # runs only if NO exception happened
    finally:
        log.append("finally")  # ALWAYS runs: close files, release locks
    assert log == ["try", "caught pen", "finally"]
    assert parse_age("42") == 42
    for bad in ("abc", "-5"):
        try:
            parse_age(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("should have failed")
    try:
        1 / 0
    except ZeroDivisionError:
        pass


@contextmanager
def timer_log(events):  # custom `with` block: setup before yield, cleanup after
    events.append("enter")
    try:
        yield
    finally:
        events.append("exit")  # runs even if the body raises


def files_and_json():
    events = []
    with timer_log(events):
        pass
    assert events == ["enter", "exit"]

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "notes.txt"
        path.write_text("line one\nline two\n", encoding="utf-8")
        assert path.read_text(encoding="utf-8").splitlines() == ["line one", "line two"]
        with path.open("a", encoding="utf-8") as fh:  # `with` closes the file for us
            fh.write("line three\n")
        with path.open(encoding="utf-8") as fh:
            assert [line.strip() for line in fh] == ["line one", "line two", "line three"]

        data = {"name": "pen", "price": 1.5, "tags": ["office", "blue"], "stock": None}
        jpath = Path(tmp) / "item.json"
        jpath.write_text(json.dumps(data, indent=2), encoding="utf-8")
        assert json.loads(jpath.read_text(encoding="utf-8")) == data  # None <-> null round-trips
        assert json.dumps({"ok": True}) == '{"ok": true}'  # Python True <-> JSON true
        try:
            (Path(tmp) / "missing.txt").read_text()
        except FileNotFoundError:
            pass


def find_item(items: List[Item], name: str) -> Optional[Item]:  # type hints: documentation + tooling
    for item in items:
        if item.name == name:
            return item
    return None  # hints are NOT enforced at runtime; tools like mypy and FastAPI read them


def type_hints():
    items = [Item("pen", 1.5), Item("ink", 4.0)]
    assert find_item(items, "ink").price == 4.0 and find_item(items, "x") is None


EXERCISES = """
1. Write a Stack class (push, pop, peek, __len__) that raises IndexError("empty") when empty.
2. Write load_config(path, defaults) that merges a JSON file over defaults and survives a
   missing file or invalid JSON (json.JSONDecodeError) by returning the defaults.
3. Make a @dataclass Student(name, grades) with an average property.
4. Write a context manager that prints how long its body took (time.perf_counter).
5. Subclass Exception as InsufficientFunds and use it in a withdraw() method.
"""


def main():
    for section in (classes, exceptions, files_and_json, type_hints):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":  # runs only when executed directly, not when imported
    main()
