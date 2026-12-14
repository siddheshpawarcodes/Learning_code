"""
BUILD IT 3: Bank accounts (classes, validation, custom errors, a statement)

Run it:   python3 03_bank_accounts.py
It prints which checks pass. The last line says OK only when ALL of them pass.

YOUR JOB: model money safely. A class bundles DATA (an owner, a balance, a history) with the RULES for
changing it (you may not withdraw more than you have). Good classes make invalid states impossible:
nobody can set a negative balance by accident, because the only way in is through deposit() and withdraw().

You write: Account (deposit, withdraw, a read-only balance, a statement), transfer() between two accounts,
and a small Bank that keeps accounts by owner. InsufficientFunds (a custom error) is given to you.

Useful tools: raise ValueError("..."), @property, self._history.append(...), f"{x:+.2f}", str.ljust, max(..., key=...)
"""


class InsufficientFunds(Exception):
    """Raised when an account does not have enough money for a withdrawal or transfer."""


class Account:
    def __init__(self, owner, balance=0):
        """owner must be a non-empty string and balance must not be negative, otherwise ValueError.
        Start with an empty history (a list of (kind, signed_amount, balance_after) tuples)."""
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("owner must be a non-empty string")
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self.owner = owner
        self._balance = balance
        self._history = []

    @property
    def balance(self):
        """Read-only: `account.balance = 5` must raise AttributeError (a property with no setter)."""
        return self._balance

    def _record(self, kind, signed_amount):
        self._balance += signed_amount
        self._history.append((kind, signed_amount, self._balance))

    def deposit(self, amount, kind="deposit"):
        """Add money (amount must be > 0, else ValueError). Record it in the history. Return the new balance."""
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._record(kind, amount)
        return self._balance

    def withdraw(self, amount, kind="withdraw"):
        """Take money out (amount must be > 0, else ValueError; more than the balance raises InsufficientFunds
        and changes NOTHING). Record it in the history as a negative amount. Return the new balance."""
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self._balance:
            raise InsufficientFunds(self.owner + " has " + format(self._balance, ".2f") + ", needs " + format(amount, ".2f"))
        self._record(kind, -amount)
        return self._balance

    def statement(self):
        """One line per history entry: the kind padded to 14 characters, the signed amount with 2 decimals
        (f"{x:+.2f}"), two spaces, 'balance ', and the balance after, e.g.
        'deposit       +50.00  balance 150.00'. Return the list of lines (empty list for a new account)."""
        return [
            kind.ljust(14) + format(amount, "+.2f") + "  balance " + format(after, ".2f")
            for kind, amount, after in self._history
        ]


def transfer(source, target, amount):
    """Move money from one account to another. It must be ALL or NOTHING: if the source cannot afford it,
    InsufficientFunds is raised and neither account changes. Record 'transfer out' on the source and
    'transfer in' on the target (the withdraw and deposit methods accept a kind for this)."""
    source.withdraw(amount, "transfer out")
    target.deposit(amount, "transfer in")


class Bank:
    def __init__(self):
        self._accounts = {}

    def open_account(self, owner, deposit=0):
        """Create and store an Account. An owner who already has one raises ValueError. Return the account."""
        if owner in self._accounts:
            raise ValueError(owner + " already has an account")
        account = Account(owner, deposit)
        self._accounts[owner] = account
        return account

    def get(self, owner):
        """The owner's account; an unknown owner raises KeyError."""
        return self._accounts[owner]

    def total_deposits(self):
        """The sum of every balance in the bank."""
        return sum(account.balance for account in self._accounts.values())

    def richest(self):
        """The owner with the highest balance (ties: the name that comes first alphabetically). None if the bank is empty."""
        if not self._accounts:
            return None
        return min(self._accounts, key=lambda name: (-self._accounts[name].balance, name))


def check_create_and_validate():
    account = Account("Asha", 100)
    assert account.owner == "Asha" and account.balance == 100 and Account("Ben").balance == 0
    for owner, balance in [("", 0), ("  ", 0), (None, 0), ("Cy", -1)]:
        try:
            Account(owner, balance)
        except ValueError:
            continue
        raise AssertionError("Account(" + repr(owner) + ", " + repr(balance) + ") should raise ValueError")


def check_deposit_and_withdraw():
    account = Account("Asha", 100)
    assert account.deposit(50) == 150 and account.balance == 150
    assert account.withdraw(30) == 120 and account.balance == 120


def check_insufficient_funds():
    account = Account("Asha", 100)
    try:
        account.withdraw(100.01)
    except InsufficientFunds:
        pass
    else:
        raise AssertionError("withdrawing more than the balance should raise InsufficientFunds")
    assert account.balance == 100 and account.statement() == [], "a refused withdrawal changes and records nothing"
    assert account.withdraw(100) == 0, "withdrawing exactly the balance is allowed"


def check_invalid_amounts():
    account = Account("Asha", 100)
    for method in (account.deposit, account.withdraw):
        for amount in (0, -5):
            try:
                method(amount)
            except ValueError:
                continue
            raise AssertionError(method.__name__ + "(" + str(amount) + ") should raise ValueError")
    assert account.balance == 100


def check_balance_is_read_only():
    account = Account("Asha", 100)
    try:
        account.balance = 1000000
    except AttributeError:
        assert account.balance == 100
    else:
        raise AssertionError("balance must be read-only (a property with no setter)")


def check_statement():
    account = Account("Asha", 100)
    account.deposit(50)
    account.withdraw(20.5)
    assert account.statement() == [
        "deposit       +50.00  balance 150.00",
        "withdraw      -20.50  balance 129.50",
    ], "got: " + repr(account.statement())


def check_transfer():
    a, b = Account("Asha", 100), Account("Ben", 10)
    transfer(a, b, 40)
    assert (a.balance, b.balance) == (60, 50)
    assert a.statement() == ["transfer out  -40.00  balance 60.00"]
    assert b.statement() == ["transfer in   +40.00  balance 50.00"]


def check_transfer_is_all_or_nothing():
    a, b = Account("Asha", 30), Account("Ben", 10)
    try:
        transfer(a, b, 31)
    except InsufficientFunds:
        pass
    else:
        raise AssertionError("transfer should raise InsufficientFunds")
    assert (a.balance, b.balance) == (30, 10) and a.statement() == [] and b.statement() == []


def check_bank():
    bank = Bank()
    assert bank.richest() is None and bank.total_deposits() == 0
    asha = bank.open_account("Asha", 100)
    bank.open_account("Cy", 250)  # opened BEFORE Ben on purpose: the tie must not depend on insertion order
    bank.open_account("Ben", 250)
    assert bank.get("Asha") is asha and bank.total_deposits() == 600
    assert bank.richest() == "Ben", "a tie goes to the name that comes first alphabetically"
    for failing in (lambda: bank.open_account("Asha"), lambda: bank.get("Nobody")):
        try:
            failing()
        except (ValueError, KeyError):
            continue
        raise AssertionError("a duplicate account should raise ValueError and an unknown owner KeyError")


CHECKS = [
    ("Account: create and validate", check_create_and_validate),
    ("Account: deposit and withdraw", check_deposit_and_withdraw),
    ("Account: insufficient funds", check_insufficient_funds),
    ("Account: invalid amounts", check_invalid_amounts),
    ("Account: balance is read-only", check_balance_is_read_only),
    ("Account: statement", check_statement),
    ("transfer", check_transfer),
    ("transfer: all or nothing", check_transfer_is_all_or_nothing),
    ("Bank", check_bank),
]

def run_checks(checks):
    passed = 0
    for name, check in checks:
        try:
            check()
            passed += 1
            print("  ok    " + name)
        except NotImplementedError as todo:
            print("  todo  " + name + "   -> " + str(todo))
        except AssertionError as failure:
            print("  FAIL  " + name + "   -> " + (str(failure) or "an assert failed"))
        except Exception as error:  # a bug in your code: show it, keep checking the rest
            print("  ERROR " + name + "   -> " + type(error).__name__ + ": " + str(error))
    print(str(passed) + " of " + str(len(checks)) + " checks pass")
    if passed == len(checks):
        print("OK")


if __name__ == "__main__":
    run_checks(CHECKS)
