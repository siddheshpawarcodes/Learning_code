"""
INDUSTRY SKILLS 1: automated testing with pytest

Setup:  pip install pytest        (inside a virtual environment: see ../../00-getting-started)
Run:    pytest -q                 from this folder

WHY PROFESSIONALS WRITE TESTS
A test is a small program that runs your code and checks the answer, so you find out in two seconds
(not from an angry customer) when a change broke something. Teams will not merge code without them.
Tests are also the most honest documentation of what the code is supposed to do.

THE SHAPE OF A GOOD TEST  (Arrange, Act, Assert)
  Arrange: build the situation        cart = a cart holding a pen and a book
  Act:     do the one thing           total = cart.total("SAVE10")
  Assert:  check the result           assert total == 22.5
One behaviour per test, and a name that reads as a sentence, so a failure explains itself.

PYTEST FEATURES YOU WILL USE EVERY DAY (all demonstrated below)
  plain assert        pytest shows both sides of a failed comparison
  fixtures            reusable setup (@pytest.fixture); a test asks for one by naming it as a parameter
  parametrize         one test body, many input/expected pairs
  pytest.raises       "this must fail with this error"
  tmp_path            a fresh temporary folder per test, so tests never touch real files
  monkeypatch         temporarily change environment variables or attributes
  Mock                a fake collaborator (an email sender) that records how it was called
  approx              compare floats safely (0.1 + 0.2 is not exactly 0.3)
  skip / xfail        park a test deliberately, with a reason

USEFUL COMMANDS
  pytest -v                 one line per test       pytest -x          stop at the first failure
  pytest -k discount        only tests whose name contains "discount"
  pytest --lf               re-run only the tests that failed last time
  pytest --cov=cart --cov-report=term-missing     coverage (needs: pip install pytest-cov)

THE TDD LOOP: write a failing test (red), write just enough code to pass (green), tidy up
(refactor), repeat. Try it on the exercises at the bottom.

COVERAGE IS A SMOKE DETECTOR, NOT A GOAL: 100% coverage with weak asserts proves nothing; a
missing line of coverage points at code nobody has ever checked.
"""
from unittest.mock import Mock

import pytest

from cart import Cart, checkout


@pytest.fixture
def cart():
    c = Cart()
    c.add("pen", 2.50, qty=4)  # 10.00
    c.add("book", 15.00)  # 15.00
    return c  # subtotal: 25.00


def test_subtotal_adds_price_times_quantity(cart):
    assert cart.subtotal() == 25.0


def test_adding_the_same_item_twice_increases_the_quantity(cart):
    cart.add("pen", 2.50, qty=2)
    assert cart.items["pen"]["qty"] == 6


def test_removing_an_item_takes_it_out_of_the_total(cart):
    cart.remove("book")
    assert cart.subtotal() == 10.0


def test_removing_a_missing_item_raises_keyerror(cart):
    with pytest.raises(KeyError):
        cart.remove("unicorn")


@pytest.mark.parametrize(
    "code, expected",
    [(None, 25.0), ("SAVE10", 22.5), ("HALF", 12.5)],
    ids=["no code", "10 percent off", "half price"],
)
def test_total_with_discount_codes(cart, code, expected):
    assert cart.total(code) == expected


def test_unknown_discount_code_is_rejected(cart):
    with pytest.raises(ValueError, match="unknown discount code"):
        cart.total("FREE")


@pytest.mark.parametrize("price, qty", [(-1, 1), (5, 0), (5, -3)])
def test_invalid_items_are_rejected(price, qty):
    with pytest.raises(ValueError):
        Cart().add("thing", price, qty)


def test_tax_rate_comes_from_the_environment(cart, monkeypatch):
    monkeypatch.setenv("TAX_RATE", "0.2")  # undone automatically when the test ends
    assert cart.total() == 30.0


def test_save_and_load_round_trip(cart, tmp_path):
    file = tmp_path / "cart.json"  # a real file, in a folder pytest deletes later
    cart.save(file)
    assert Cart.load(file).items == cart.items


def test_checkout_sends_a_receipt(cart):
    sender = Mock()  # a fake email sender that remembers how it was called
    total = checkout(cart, sender, "asha@example.com")
    assert total == 25.0
    sender.assert_called_once_with("asha@example.com", "Thanks! You paid 25.0")


def test_checkout_refuses_an_empty_cart_and_sends_nothing():
    sender = Mock()
    with pytest.raises(ValueError, match="empty cart"):
        checkout(Cart(), sender, "asha@example.com")
    sender.assert_not_called()


def test_float_arithmetic_needs_approx():
    assert 0.1 + 0.2 != 0.3  # surprising, but true for binary floating point
    assert 0.1 + 0.2 == pytest.approx(0.3)


@pytest.mark.skip(reason="example: a test you have parked on purpose, with the reason written down")
def test_skipped_example():
    raise AssertionError("never runs")


@pytest.mark.xfail(strict=True, reason="example: a KNOWN bug. strict=True fails loudly once it is fixed")
def test_known_bug_example():
    assert Cart().subtotal() == 1


EXERCISES = """
1. TDD: write test_total_never_goes_below_zero first (watch it fail), then add a rule to Cart.
2. Add a "BUY2GET1" discount: write the parametrized test cases FIRST.
3. Add Cart.item_count() and test it with an empty cart, one item and a multi-quantity item.
4. Make a test fail on purpose and read pytest's output. Then fix it.
5. Run: pytest --cov=cart --cov-report=term-missing and add a test for any line it reports.
"""
