"""
PYTHON FUNDAMENTALS 1: values, types, operators, control flow and functions

Run it:   python3 01_basics_types_and_flow.py
Every section below is a function that proves its own claims with `assert`.
If the file ends by printing "OK", everything you read here is true on your machine.

WHAT YOU LEARN
  1. Values, variables and dynamic typing
  2. Numbers and strings
  3. Truthiness and comparison (== vs is)
  4. if / elif / else, for, while, range, enumerate, zip, break, continue, loop-else
  5. Functions: defaults, *args, **kwargs, keyword-only arguments, multiple returns

HOW TO STUDY: read a function, predict what each assert checks, then change a value
and watch the assert fail. A failing assert is the fastest teacher.
"""


def values_and_variables():
    # A variable is a NAME pointing at a value. The type belongs to the value, not the name.
    x = 10
    assert type(x) is int
    x = "ten"  # rebinding the name to a value of another type is allowed
    assert type(x) is str

    a, b = 1, 2  # tuple unpacking
    a, b = b, a  # swap with no temporary variable
    assert (a, b) == (2, 1)

    name, age = "Asha", 30
    assert f"{name} is {age}" == "Asha is 30"  # f-string
    assert f"{3.14159:.2f}" == "3.14"  # format spec: 2 decimals
    assert f"{1234567:,}" == "1,234,567"  # thousands separator


def numbers_and_strings():
    assert 7 // 2 == 3 and -7 // 2 == -4  # floor division rounds DOWN, not toward zero
    assert 7 % 3 == 1 and -7 % 3 == 2  # % takes the sign of the divisor
    assert 2 ** 10 == 1024
    assert divmod(17, 5) == (3, 2)
    assert 0.1 + 0.2 != 0.3  # binary floating point cannot store 0.1 exactly
    assert abs((0.1 + 0.2) - 0.3) < 1e-9  # so compare floats with a tolerance
    assert 10 ** 30 + 1 > 10 ** 30  # ints never overflow in Python

    s = "Hello, World"
    assert s[0] == "H" and s[-1] == "d"  # negative index counts from the end
    assert s[7:] == "World" and s[:5] == "Hello"  # slice [start:stop], stop excluded
    assert s[::-1] == "dlroW ,olleH"  # step -1 reverses
    assert s.lower().count("o") == 2
    assert s.split(", ") == ["Hello", "World"]
    assert "-".join(["a", "b", "c"]) == "a-b-c"
    assert "  pad ".strip() == "pad"
    assert "ABC".startswith("AB") and "abc".upper() == "ABC"
    try:
        s[0] = "J"  # strings are immutable
    except TypeError:
        pass
    else:
        raise AssertionError("strings should be immutable")


def truthiness_and_comparison():
    falsy = [0, 0.0, "", [], {}, set(), (), None, False]
    assert not any(falsy)  # all of these count as False in an `if`
    assert all(bool(v) for v in ([1], "x", -1, {"a": 1}))
    assert 1 < 2 < 3  # chained comparison reads like maths

    a = [1, 2]
    b = a
    c = [1, 2]
    assert a == c  # == compares VALUES
    assert a is b and a is not c  # `is` compares IDENTITY (the very same object)
    x = None
    assert x is None  # always test None with `is`
    assert (0 or "default") == "default"  # `or` returns the first truthy operand
    assert (1 and "yes") == "yes"  # `and` returns the last operand if all are truthy


def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    return "F"


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            break
    else:  # runs only when the loop finished WITHOUT break
        return True
    return False


def loops_and_decisions():
    assert [grade(s) for s in (95, 85, 70, 10)] == ["A", "B", "C", "F"]

    total = 0
    for i in range(1, 6):  # range(start, stop) excludes stop
        total += i
    assert total == 15
    assert list(range(10, 0, -3)) == [10, 7, 4, 1]

    letters = ["a", "b", "c"]
    assert list(enumerate(letters, start=1)) == [(1, "a"), (2, "b"), (3, "c")]
    assert list(zip(letters, [1, 2, 3])) == [("a", 1), ("b", 2), ("c", 3)]

    n, found = 0, None
    while True:
        n += 1
        if n % 2 == 0:
            continue  # skip even numbers
        if n * n > 50:
            found = n
            break  # leave the loop completely
    assert found == 9  # 7*7 = 49 is not > 50, 9*9 = 81 is

    assert [p for p in range(20) if is_prime(p)] == [2, 3, 5, 7, 11, 13, 17, 19]


def greet(name, greeting="Hello", *, punctuation="!"):
    return f"{greeting}, {name}{punctuation}"  # punctuation is keyword-only


def total_of(*numbers, **options):
    return sum(numbers) * options.get("scale", 1)  # *numbers is a tuple, **options a dict


def min_max(values):
    return min(values), max(values)  # really returns ONE tuple


def append_bad(item, bucket=[]):  # BUG: the default list is created once and then shared
    bucket.append(item)
    return bucket


def append_good(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


def functions():
    assert greet("Asha") == "Hello, Asha!"
    assert greet("Asha", "Hi", punctuation="?") == "Hi, Asha?"
    assert total_of(1, 2, 3) == 6 and total_of(1, 2, 3, scale=10) == 60
    lo, hi = min_max([4, 9, 1])
    assert (lo, hi) == (1, 9)
    assert total_of(*[3, 1, 2]) == 6  # * unpacks a list into separate arguments

    append_bad(1)
    assert append_bad(2) == [1, 2]  # surprise: the SAME default list was reused
    assert append_good(1) == [1] and append_good(2) == [2]  # the None-sentinel fix


EXERCISES = """
1. FizzBuzz: write fizzbuzz(n) returning the list for 1..n (multiples of 3 -> "Fizz",
   of 5 -> "Buzz", of both -> "FizzBuzz", otherwise the number as a string).
2. Write collatz_steps(n): how many steps until n reaches 1 (even -> n/2, odd -> 3n+1)?
3. Write is_palindrome(text) that ignores case, spaces and punctuation.
4. Write digit_sum(n) without converting to a string (use % and //).
5. Write a function with a keyword-only argument and call it wrongly to read the TypeError.
"""


def main():
    for section in (values_and_variables, numbers_and_strings, truthiness_and_comparison,
                    loops_and_decisions, functions):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":
    main()
