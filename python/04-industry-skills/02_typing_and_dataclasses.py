"""
INDUSTRY SKILLS 2: type hints, dataclasses, enums and protocols

Run it:    python3 02_typing_and_dataclasses.py
Check it:  pip install mypy   then   mypy 02_typing_and_dataclasses.py

WHAT TYPE HINTS ARE
Python does not enforce hints when the program runs. They are labels for humans and for tools:
your editor autocompletes and underlines mistakes, `mypy` proves whole classes of bugs are
impossible before you run anything, and FastAPI/Pydantic (the backend track) turn hints into
request validation. In a team codebase, unhinted public functions are treated as unfinished.

THE SMALL TOOLBOX
  List[int], Dict[str, int], Tuple[int, str]   containers and what they hold
  Optional[str]                                a str, or None (the source of most crashes)
  Union[int, str]                              either of two types
  Callable[[int], int]                         a function taking an int and returning an int
  TypedDict                                    a dict with known string keys (JSON-shaped data)
  Protocol                                     "anything with a .send() method qualifies" (duck typing)
  Enum                                         a closed set of named choices instead of magic strings
  @dataclass                                   a class that is mostly data: __init__, __repr__, __eq__ free
"""
import dataclasses
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Dict, List, Optional, Protocol, TypedDict, Union


def average(values: List[float]) -> float:
    return sum(values) / len(values)


def find_user(users: Dict[int, str], user_id: int) -> Optional[str]:
    return users.get(user_id)  # may return None: the hint forces callers to handle that


def parse_id(raw: Union[str, int]) -> int:
    return int(raw)


def apply_twice(function: Callable[[int], int], value: int) -> int:
    return function(function(value))


def shout(text: str) -> str:
    return text.upper()


class Status(Enum):
    TODO = "todo"
    DONE = "done"


@dataclass(frozen=True)  # frozen = immutable: safe to share and to use as a dict key
class Money:
    amount_cents: int  # money as whole cents: never use floats for money
    currency: str = "GBP"

    def __post_init__(self) -> None:  # validation runs on every construction
        if self.amount_cents < 0:
            raise ValueError("amount cannot be negative")
        if len(self.currency) != 3:
            raise ValueError("currency must be a 3-letter code")

    def __add__(self, other: "Money") -> "Money":
        if other.currency != self.currency:
            raise ValueError("currency mismatch")
        return Money(self.amount_cents + other.amount_cents, self.currency)

    def __str__(self) -> str:
        return f"{self.amount_cents / 100:.2f} {self.currency}"


@dataclass(order=True)  # order=True: compares by the fields in order (here, only priority counts)
class Task:
    priority: int
    title: str = field(compare=False)
    status: Status = field(default=Status.TODO, compare=False)
    tags: List[str] = field(default_factory=list, compare=False)  # never use tags=[] as a default


class UserRecord(TypedDict):
    id: int
    name: str


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


class InboxNotifier:  # never mentions Notifier, yet qualifies because it has a matching send()
    def __init__(self) -> None:
        self.messages: List[str] = []

    def send(self, message: str) -> None:
        self.messages.append(message)


def alert(notifier: Notifier, text: str) -> None:
    notifier.send(f"ALERT: {text}")


def hints_are_labels_not_rules() -> None:
    assert average([1.0, 2.0, 3.0]) == 2.0
    assert parse_id("42") == 42 and parse_id(7) == 7
    assert apply_twice(lambda n: n + 3, 1) == 7
    try:
        shout(5)  # type: ignore[arg-type]  # mypy would stop you; Python only fails when it runs
    except AttributeError:
        pass
    else:
        raise AssertionError("an int has no .upper()")


def optional_forces_you_to_check() -> None:
    users = {1: "Asha"}
    name = find_user(users, 1)
    assert name is not None  # "narrowing": after this line mypy knows name is a str
    assert name.upper() == "ASHA"
    assert find_user(users, 2) is None


def dataclasses_do_the_boilerplate() -> None:
    total = Money(250) + Money(100)
    assert str(total) == "3.50 GBP" and total == Money(350)  # __eq__ compares the fields
    assert dataclasses.replace(total, amount_cents=999).amount_cents == 999  # copy with a change
    for bad in (lambda: Money(-1), lambda: Money(5, "POUNDS"), lambda: Money(1, "GBP") + Money(1, "EUR")):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError("validation should have failed")
    try:
        setattr(total, "amount_cents", 5)  # frozen: assignment is refused
    except dataclasses.FrozenInstanceError:
        pass
    else:
        raise AssertionError("frozen dataclass must not change")
    tasks = [Task(3, "ship"), Task(1, "plan"), Task(2, "build")]
    assert [t.title for t in sorted(tasks)] == ["plan", "build", "ship"]
    assert dataclasses.asdict(Task(1, "plan"))["status"] == Status.TODO


def enums_beat_magic_strings() -> None:
    assert Status("done") is Status.DONE and Status.DONE.value == "done"
    try:
        Status("finished")  # a typo fails immediately instead of silently doing nothing
    except ValueError:
        pass
    else:
        raise AssertionError("unknown status should fail")


def typeddict_and_protocol() -> None:
    user: UserRecord = {"id": 1, "name": "Asha"}  # mypy checks the keys and value types
    assert user["name"] == "Asha"
    inbox = InboxNotifier()
    alert(inbox, "disk almost full")
    assert inbox.messages == ["ALERT: disk almost full"]


EXERCISES = """
1. Add hints to every function in a script you wrote earlier, then run mypy and fix what it finds.
2. Add a Money.__mul__ for whole-number multiplication, with a test for negative factors.
3. Make a Protocol called Repository with get(id) and add(item), then write two classes that fit it
   (one storing in a dict, one in a JSON file) and a function that accepts either.
4. Replace a function that takes status: str with the Status enum. What mistakes disappear?
5. Try mypy --strict on your code and fix the first five complaints.
"""


def main() -> None:
    for section in (hints_are_labels_not_rules, optional_forces_you_to_check, dataclasses_do_the_boilerplate,
                    enums_beat_magic_strings, typeddict_and_protocol):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":
    main()
