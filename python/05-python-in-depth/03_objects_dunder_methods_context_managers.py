"""
PYTHON IN DEPTH 3: the object model: dunder methods, properties, abstract classes, context managers

Run it:   python3 03_objects_dunder_methods_context_managers.py

THE BIG IDEA: Python's syntax is a set of polite requests to your objects.
    a + b        asks a:  a.__add__(b)
    len(x)       asks x:  x.__len__()
    x[3]         asks x:  x.__getitem__(3)
    with x:      asks x:  x.__enter__() ... and later x.__exit__(...)
    print(x)     asks x:  x.__str__()
Methods named __like_this__ ("dunder", short for double underscore) are how your own classes
join in. Implement the right ones and your class feels like a built-in.
"""
import abc
import contextlib
import functools
import sys
from dataclasses import dataclass, field


# ---- 1. a value object: arithmetic, equality, hashing, printing ---------------------------
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):  # for programmers: ideally something you could paste back in to rebuild it
        return "Vector(" + repr(self.x) + ", " + repr(self.y) + ")"

    def __str__(self):  # for users: what print() shows (falls back to __repr__ if missing)
        return "(" + str(self.x) + ", " + str(self.y) + ")"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented  # "I don't know": lets Python try the other side
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):  # define __eq__ and you MUST define __hash__ for dict keys and sets
        return hash((self.x, self.y))

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, k):  # vector * 3
        return Vector(self.x * k, self.y * k)

    __rmul__ = __mul__  # 3 * vector (Python tries the right-hand operand's __rmul__)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __bool__(self):  # `if vector:` is False only for the zero vector
        return bool(self.x or self.y)

    def __iter__(self):  # lets you unpack:  x, y = vector
        yield self.x
        yield self.y


# ---- 2. a container: len(), indexing, slicing, `in`, looping ------------------------------
class Playlist:
    def __init__(self, songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):  # handles p[0], p[-1] AND slices p[1:3] because it forwards to a list
        return self._songs[index]

    def __contains__(self, song):
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)


# ---- 3. properties, class methods, static methods -----------------------------------------
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius  # goes through the setter below, so the check always runs

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):  # computed on demand, looks like a plain attribute
        return self._celsius * 9 / 5 + 32

    @classmethod
    def from_fahrenheit(cls, f):  # an alternative constructor: gets the CLASS, not an instance
        return cls((f - 32) * 5 / 9)

    @staticmethod
    def is_freezing(celsius):  # lives in the class's namespace but needs neither the class nor an instance
        return celsius <= 0


# ---- 4. abstract classes and polymorphism -------------------------------------------------
class Shape(abc.ABC):
    @abc.abstractmethod
    def area(self):
        """Every concrete shape must say how to compute its area."""

    def describe(self):  # shared behaviour, written once, works for every subclass
        return type(self).__name__ + " with area " + format(self.area(), ".2f")


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)  # reuse the parent's setup instead of copying it


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14159265 * self.r ** 2


# ---- 5. __slots__: a fixed set of attributes, less memory ---------------------------------
class PointWithDict:
    def __init__(self, x, y):
        self.x, self.y = x, y


class PointWithSlots:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y


# ---- 6. context managers: guaranteed cleanup ----------------------------------------------
class Transaction:
    """The shape of every database transaction: begin, then commit if the block worked, else roll back."""

    def __init__(self, log):
        self.log = log

    def __enter__(self):
        self.log.append("begin")
        return self  # this is what `as t` receives

    def __exit__(self, exc_type, exc, traceback):
        self.log.append("rollback" if exc_type else "commit")
        return False  # False: do not swallow the exception, let it continue upward


@contextlib.contextmanager
def transaction(log):  # the same thing as a generator: code before `yield` = enter, after = exit
    log.append("begin")
    try:
        yield
    except Exception:
        log.append("rollback")
        raise
    else:
        log.append("commit")


# ---- 7. dataclasses: the boilerplate-free way to make value objects -----------------------
@dataclass(frozen=True, order=True)  # frozen: immutable and hashable. order: <, > by field order
class Version:
    major: int
    minor: int = 0
    tags: tuple = field(default=(), compare=False)  # compare=False: ignored by == and <

    def __post_init__(self):  # runs right after __init__: the place for validation
        if self.major < 0 or self.minor < 0:
            raise ValueError("versions cannot be negative")


# ---- 8. __call__ and total_ordering -------------------------------------------------------
class Adder:
    def __init__(self, amount):
        self.amount = amount

    def __call__(self, x):  # makes the INSTANCE callable like a function (with memory)
        return x + self.amount


@functools.total_ordering  # write __eq__ and ONE ordering method; the other three are filled in
class Grade:
    def __init__(self, points):
        self.points = points

    def __eq__(self, other):
        return self.points == other.points

    def __lt__(self, other):
        return self.points < other.points


def test_all():
    v, w = Vector(1, 2), Vector(3, 4)
    assert v + w == Vector(4, 6) and v * 3 == 3 * v == Vector(3, 6)
    assert repr(v) == "Vector(1, 2)" and str(v) == "(1, 2)" and abs(w) == 5.0
    assert {v, Vector(1, 2)} == {v} and {v: "a"}[Vector(1, 2)] == "a"  # equal objects hash alike
    assert v != "not a vector" and bool(Vector(0, 0)) is False and bool(v) is True
    x, y = w
    assert (x, y) == (3, 4)

    songs = Playlist(["a", "b", "c", "d"])
    assert len(songs) == 4 and songs[0] == "a" and songs[-1] == "d" and songs[1:3] == ["b", "c"]
    assert "c" in songs and "z" not in songs and list(songs) == ["a", "b", "c", "d"]
    assert sorted(songs, reverse=True)[0] == "d"  # sorted(), max(), etc. work on anything iterable

    t = Temperature(100)
    assert t.fahrenheit == 212 and Temperature.from_fahrenheit(32).celsius == 0
    assert Temperature.is_freezing(-1) and not Temperature.is_freezing(5)
    t.celsius = 20  # assignment runs the validating setter
    try:
        t.celsius = -300
        raise AssertionError("the setter should have refused a temperature below absolute zero")
    except ValueError:
        pass
    assert t.celsius == 20  # the bad value was never stored

    try:
        Shape()
        raise AssertionError("an abstract class cannot be instantiated")
    except TypeError:
        pass
    shapes = [Rectangle(2, 3), Square(2), Circle(1)]
    assert [s.describe() for s in shapes] == ["Rectangle with area 6.00", "Square with area 4.00", "Circle with area 3.14"]
    assert isinstance(Square(2), Rectangle) and issubclass(Square, Shape)
    assert [c.__name__ for c in Square.__mro__] == ["Square", "Rectangle", "Shape", "ABC", "object"]  # lookup order

    assert not hasattr(PointWithSlots(1, 2), "__dict__") and hasattr(PointWithDict(1, 2), "__dict__")
    try:
        PointWithSlots(1, 2).z = 3
        raise AssertionError("slots forbid new attributes")
    except AttributeError:
        pass
    assert sys.getsizeof(PointWithSlots(1, 2)) < sys.getsizeof(PointWithDict(1, 2)) + sys.getsizeof(PointWithDict(1, 2).__dict__)

    log = []
    with Transaction(log) as t1:
        assert t1.log is log
    try:
        with Transaction(log):
            raise RuntimeError("boom")
    except RuntimeError:
        log.append("error seen by caller")  # __exit__ returned False, so the error still arrived
    with transaction(log):
        pass
    try:
        with transaction(log):
            raise ValueError("again")
    except ValueError:
        pass
    assert log == ["begin", "commit", "begin", "rollback", "error seen by caller", "begin", "commit", "begin", "rollback"]
    with contextlib.suppress(KeyError):  # run the block; ignore this one kind of error
        {}["missing"]

    assert Version(1, 2) < Version(1, 10) < Version(2) and Version(1, 2, ("beta",)) == Version(1, 2)
    try:
        Version(1).major = 5
        raise AssertionError("frozen dataclasses cannot be changed")
    except AttributeError:
        pass
    try:
        Version(-1)
        raise AssertionError("__post_init__ should have rejected this")
    except ValueError:
        pass

    add5 = Adder(5)
    assert add5(10) == 15 and callable(add5) and list(map(add5, [1, 2])) == [6, 7]
    assert Grade(90) > Grade(70) and Grade(70) <= Grade(70) and max(Grade(1), Grade(9)).points == 9


EXERCISES = """
1. Add __sub__, __neg__ and __truediv__ to Vector. What should Vector(1, 2) + 5 do? Raise a clear TypeError.
2. Make Playlist support append() and __setitem__, then add __repr__ so print(p) shows its songs.
3. Write a context manager Timer that records elapsed time in self.seconds (time.perf_counter).
4. Write @contextmanager change_directory(path) that restores the old directory even after an error.
5. Make a Money dataclass (amount in cents, currency). Refuse to add two different currencies.
6. Explain why Square(Rectangle) is a famous design trap, then rewrite the pair with composition.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
