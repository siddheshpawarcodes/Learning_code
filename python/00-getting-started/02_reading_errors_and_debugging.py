"""
GETTING STARTED 2: reading error messages and debugging

Run it:   python3 02_reading_errors_and_debugging.py

An error message is not a telling-off. It is the computer telling you, as precisely as it can,
what it could not do and where. This lesson triggers every common error ON PURPOSE, safely,
so you recognise each one the first time you meet it by accident.

THE DEBUGGING ROUTINE (use it every time, in this order)
  1. READ the last line of the error: the type (TypeError...) and the message.
  2. LOCATE: the lines above it are the path the program took. The last "File ..., line N"
     before the error line is usually the place to look.
  3. REPRODUCE with the smallest input that still fails.
  4. LOOK at the real values: print(f"{x=}") (3.8+) or breakpoint() to pause and inspect.
  5. CHANGE ONE THING, run again. If you change three things you will not know which one worked.
  6. Write a test (even one assert) so this bug can never return unnoticed.
"""
import traceback


# ---- every common error, triggered on purpose ---------------------------------------------
def name_error():
    return total_price + 1  # total_price was never created


def type_error():
    return "5" + 5  # you cannot add text and a number


def value_error():
    return int("abc")  # right type (text), but the value is not a number


def index_error():
    return [1, 2, 3][3]  # a list of 3 items has positions 0, 1, 2


def key_error():
    return {"a": 1}["b"]  # that key does not exist in the dictionary


def zero_division_error():
    return 10 / 0  # maths does not allow this


def attribute_error():
    return None.upper()  # None is "nothing": it has no .upper()


def syntax_error():
    compile("print('hello'", "<lesson>", "exec")  # the closing ) is missing


MEANINGS = [
    (name_error, "NameError", "You used a name Python has not seen. Typo? Defined later? Wrong scope?"),
    (type_error, "TypeError", "The operation does not fit that type. Convert with int() or str()."),
    (value_error, "ValueError", "Right type, unusable value. Validate input before converting."),
    (index_error, "IndexError", "Position out of range. Valid positions are 0 to len(x) - 1."),
    (key_error, "KeyError", "Missing dictionary key. Use d.get(key) or check `key in d` first."),
    (zero_division_error, "ZeroDivisionError", "Dividing by zero. Check the divisor first."),
    (attribute_error, "AttributeError", "That object has no such method. Often a variable is None."),
    (syntax_error, "SyntaxError", "Python cannot even read the code: look for a missing ) : or quote."),
]


def every_error_and_what_it_means():
    for function, expected_name, advice in MEANINGS:
        try:
            function()
        except Exception as error:
            assert type(error).__name__ == expected_name, (function.__name__, error)
            print(f"  {expected_name:18} {error}")
            print(f"  {'':18} -> {advice}")
        else:
            raise AssertionError(f"{function.__name__} should have failed")


# ---- reading a traceback: BOTTOM UP --------------------------------------------------------
def level_three(x):
    return 10 / x  # the crash happens here


def level_two(x):
    return level_three(x) + 1


def level_one(x):
    return level_two(x) + 1


def read_a_traceback():
    try:
        level_one(0)
    except ZeroDivisionError:
        text = traceback.format_exc()
    lines = text.strip().splitlines()
    assert lines[-1].startswith("ZeroDivisionError")  # LAST line: what went wrong
    # The "File ..." lines above are the call stack. The crash site is the LAST "File" line.
    calls = [line.split(", in ")[-1] for line in lines if line.strip().startswith("File")]
    assert calls == ["read_a_traceback", "level_one", "level_two", "level_three"]
    print("  " + " -> ".join(calls) + " -> crash")


# ---- debugging a real bug -------------------------------------------------------------------
def average_of_last_three_buggy(scores):
    last_three = scores[-4:-1]  # BUG: the slice stops BEFORE the final score
    return sum(last_three) / len(last_three)


def average_of_last_three(scores):
    if not scores:
        return 0.0  # the weirdest input: no scores at all
    last_three = scores[-3:]
    return sum(last_three) / len(last_three)


def find_the_bug():
    scores = [1, 2, 3, 4, 5]
    # Step 1: expected (3 + 4 + 5) / 3 = 4.0. Step 2: look at the real values:
    print("  buggy slice:", scores[-4:-1], "<- the 5 is missing, so the average is wrong")
    assert average_of_last_three_buggy(scores) == 3.0  # proof of the bug
    assert average_of_last_three(scores) == 4.0  # the fix
    assert average_of_last_three([10]) == 10.0  # one item: fewer than three is still fine
    assert average_of_last_three([]) == 0.0  # empty: the edge case we nearly forgot


EXERCISES = """
1. Delete one quote from a print() line in your own file and read the SyntaxError carefully.
2. Call int("12.5"). Which error is it, and how would you convert "12.5" correctly?
3. Write a function that crashes three calls deep. Read its traceback bottom-up out loud.
4. Add breakpoint() inside average_of_last_three, run it, and type: scores  then  n  then  c.
   (n = next line, c = continue, q = quit, p expr = print a value.)
5. Fix this: for i in range(1, len(items)): print(items[i])   (it never prints the first item).
"""


def main():
    print("Every common error:")
    every_error_and_what_it_means()
    print("Reading a traceback bottom-up:")
    read_a_traceback()
    print("Finding a real bug:")
    find_the_bug()
    print("OK")


if __name__ == "__main__":
    main()
