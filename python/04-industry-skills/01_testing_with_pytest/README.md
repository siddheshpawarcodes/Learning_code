# Testing with pytest (project)

The skill most teams check first: can you prove your code works, and keep proving it after every change? This folder is a tiny shopping-cart module and its tests.

pytest is a tool you run in a terminal, so this project does not run in the browser.

## Files

| File | What it is |
|---|---|
| [cart.py](cart.py) | The code under test: a `Cart` (add, remove, totals, a discount code, save and load) and a `checkout` function that takes an email sender. |
| [test_cart.py](test_cart.py) | The lesson. Read it top to bottom: Arrange, Act, Assert, fixtures, parametrized tests, testing errors with `pytest.raises`, skip and expected-failure markers. |

## Run it

```bash
cd python/04-industry-skills/01_testing_with_pytest
python3 -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install pytest
pytest -q                                              # 16 passed, 1 skipped, 1 xfailed
pytest -v                                              # one line per test
pytest -k discount                                     # only tests with "discount" in the name
```

## Do this next

1. Break `cart.py` on purpose (change a number) and read what pytest shows. A good failure message tells you what to fix.
2. Write one new test for a behaviour you can think of, **before** you change the code to support it. That is test-driven development.
3. Add a test for a bug you imagine a user hitting. Teams call this a regression test.

**Next:** [typing and dataclasses](../02_typing_and_dataclasses.py).
