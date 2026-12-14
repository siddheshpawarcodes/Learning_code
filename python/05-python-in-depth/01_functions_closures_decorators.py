"""
PYTHON IN DEPTH 1: functions as values, closures, decorators

Run it:   python3 01_functions_closures_decorators.py

Decorators look like magic until you see the one idea underneath them: in Python a function is
just a VALUE. You can store it in a variable, pass it to another function, return it from a
function, and build new functions at run time. Everything below grows from that.

    @shout                      is exactly the same as            greet = shout(greet)
    def greet(): ...

Frameworks use this everywhere: Flask and FastAPI routes (@app.get), pytest fixtures, caching
(@lru_cache), retries, permission checks, logging, timing.
"""
import functools


# ---- 1. functions are values --------------------------------------------------------------
def double(x):
    return x * 2


def apply_twice(func, value):  # takes a function as an argument
    return func(func(value))


def make_multiplier(factor):  # returns a function it just created
    def multiply(x):
        return x * factor  # `factor` is remembered: that memory is called a CLOSURE

    return multiply


# ---- 2. closures keep state between calls -------------------------------------------------
def make_counter():
    count = 0

    def tick():
        nonlocal count  # without this line, `count += 1` would make a NEW local variable and crash
        count += 1
        return count

    return tick


# ---- 3. the simplest decorator ------------------------------------------------------------
def shout(func):
    def wrapper(*args, **kwargs):  # accept ANY arguments and pass them straight on
        return func(*args, **kwargs).upper() + "!"

    return wrapper


@shout
def greet(name):
    return "hello " + name


# ---- 4. a decorator done properly: functools.wraps ----------------------------------------
def count_calls(func):
    @functools.wraps(func)  # copies the original's name and docstring onto the wrapper
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0  # functions are objects: you can attach attributes to them
    return wrapper


@count_calls
def add(a, b):
    """Add two numbers."""
    return a + b


# ---- 5. a decorator that takes arguments = a function that RETURNS a decorator ------------
def retry(times, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:  # out of attempts: let the real error out
                        raise

        return wrapper

    return decorator


FLAKY_CALLS = []


@retry(times=3, exceptions=(ConnectionError,))
def flaky_download():
    FLAKY_CALLS.append(1)
    if len(FLAKY_CALLS) < 3:  # fails twice, then works
        raise ConnectionError("network down")
    return "data"


# ---- 6. a decorator that checks a rule (the shape of @login_required) ---------------------
def require_role(role):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user, *args, **kwargs):
            if role not in user.get("roles", []):
                raise PermissionError(user["name"] + " needs the " + role + " role")
            return func(user, *args, **kwargs)

        return wrapper

    return decorator


@require_role("admin")
def delete_account(user, account_id):
    return "deleted " + str(account_id)


# ---- 7. memoize by hand, then the built-in way --------------------------------------------
def memoize(func):
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    return wrapper


SLOW_CALLS = []


@memoize
def slow_square(n):
    SLOW_CALLS.append(n)
    return n * n


@functools.lru_cache(maxsize=None)  # the standard-library version: use this in real code
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


# ---- 8. functools.partial: pre-fill some arguments ----------------------------------------
def power(base, exponent):
    return base ** exponent


square = functools.partial(power, exponent=2)
cube = functools.partial(power, exponent=3)


# ---- 9. stacking decorators: the one nearest the function applies first -------------------
def tag(name):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return "<" + name + ">" + func(*args, **kwargs) + "</" + name + ">"

        return wrapper

    return decorator


@tag("div")
@tag("b")
def label(text):
    return text


def test_all():
    assert apply_twice(double, 3) == 12
    triple = make_multiplier(3)
    assert triple(5) == 15 and make_multiplier(10)(5) == 50  # each closure keeps its own factor

    a, b = make_counter(), make_counter()
    assert (a(), a(), a(), b()) == (1, 2, 3, 1)  # two counters, two separate memories

    assert greet("sam") == "HELLO SAM!"
    assert greet.__name__ == "wrapper"  # the problem wraps() solves: the real name was lost

    assert add(2, 3) == 5 and add(10, 20) == 30 and add.calls == 2
    assert add.__name__ == "add" and add.__doc__ == "Add two numbers."  # kept, thanks to wraps

    assert flaky_download() == "data" and len(FLAKY_CALLS) == 3

    @retry(times=2, exceptions=(ValueError,))
    def always_fails():
        raise ValueError("nope")

    try:
        always_fails()
        raise AssertionError("expected the ValueError to come out after the last attempt")
    except ValueError:
        pass

    @retry(times=5, exceptions=(ValueError,))
    def wrong_kind():
        raise KeyError("not retried")

    try:
        wrong_kind()
        raise AssertionError("a KeyError is not in the retry list, so it should escape at once")
    except KeyError:
        pass

    admin, guest = {"name": "ana", "roles": ["admin"]}, {"name": "bo", "roles": []}
    assert delete_account(admin, 7) == "deleted 7"
    try:
        delete_account(guest, 7)
        raise AssertionError("a guest must not be allowed")
    except PermissionError as error:
        assert "needs the admin role" in str(error)

    assert slow_square(4) == 16 and slow_square(4) == 16 and SLOW_CALLS == [4]  # computed once
    assert fib(80) == 23416728348467685 and fib.cache_info().hits > 0

    assert square(7) == 49 and cube(2) == 8 and square.func is power

    assert label("hi") == "<div><b>hi</b></div>"  # @tag("b") wrapped first, @tag("div") second


EXERCISES = """
1. Write @timer that prints how long a function took (time.perf_counter) and still returns its result.
2. Write @log_calls that prints the function name, arguments and return value.
3. Write @cache_for(seconds): like memoize, but entries expire. Hint: store (value, time) pairs.
4. Write @validate_types(int, int) that raises TypeError when an argument has the wrong type.
5. Make @retry wait between attempts (time.sleep with the delay doubling each time: 'exponential backoff').
6. Write a class-based decorator (a class with __init__(self, func) and __call__) and compare it with the function version.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
