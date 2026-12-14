"""A small shopping cart to practise testing on. The lesson is test_cart.py: read that next."""
import json
import os
from pathlib import Path


class Cart:
    def __init__(self):
        self.items = {}  # name -> {"price": float, "qty": int}

    def add(self, name, price, qty=1):
        if price < 0:
            raise ValueError("price cannot be negative")
        if qty < 1:
            raise ValueError("quantity must be at least 1")
        if name in self.items:
            self.items[name]["qty"] += qty
        else:
            self.items[name] = {"price": price, "qty": qty}

    def remove(self, name):
        if name not in self.items:
            raise KeyError(name)
        del self.items[name]

    def subtotal(self):
        return sum(item["price"] * item["qty"] for item in self.items.values())

    def total(self, code=None):
        amount = self.subtotal()
        if code is not None:
            if code not in DISCOUNT_CODES:
                raise ValueError(f"unknown discount code: {code}")
            amount *= 1 - DISCOUNT_CODES[code]
        tax_rate = float(os.environ.get("TAX_RATE", "0"))  # configuration from the environment
        return round(amount * (1 + tax_rate), 2)

    def save(self, path):
        Path(path).write_text(json.dumps(self.items), encoding="utf-8")

    @classmethod
    def load(cls, path):
        cart = cls()
        cart.items = json.loads(Path(path).read_text(encoding="utf-8"))
        return cart


DISCOUNT_CODES = {"SAVE10": 0.10, "HALF": 0.50}


def checkout(cart, email_sender, address):
    """Send a receipt through `email_sender` (a function passed in) and return the total.

    Passing the sender in, instead of importing a real email library here, is called
    dependency injection. It is what lets a test hand in a fake and never send a real email.
    """
    if not cart.items:
        raise ValueError("cannot check out an empty cart")
    total = cart.total()
    email_sender(address, f"Thanks! You paid {total}")
    return total
