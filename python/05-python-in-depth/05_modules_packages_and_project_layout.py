"""
PYTHON IN DEPTH 5: modules, packages and how a real project is laid out

Run it:   python3 05_modules_packages_and_project_layout.py

A MODULE is one .py file. A PACKAGE is a folder of modules with an __init__.py. Splitting code into
modules is how a program stays understandable at 10,000 lines. This lesson BUILDS a small package in a
temporary folder, imports it, and shows the rules and the classic traps, so you see them work.

THE LAYOUT PROFESSIONALS USE (the "src layout")
    myproject/
      pyproject.toml          name, version, dependencies, tool settings (the modern standard)
      README.md
      src/
        shop/                 <- the PACKAGE (what you `import`)
          __init__.py         runs on import; decides what the package exposes
          cart.py
          pricing.py
      tests/
        test_cart.py          tests import the package exactly as a user would
      .gitignore              .venv/  __pycache__/  *.pyc

WHY src/? Without it, `import shop` can accidentally work from your current folder even when the
package is not installed. With it, you must install it (pip install -e .), so tests exercise the real thing.
"""
import importlib
import os
import sys
import tempfile
import textwrap

FILES = {
    "shop/__init__.py": '''
        """The public face of the package: import the names users should use."""
        from .cart import Cart
        from .pricing import apply_discount

        __all__ = ["Cart", "apply_discount"]   # what `from shop import *` exposes
        __version__ = "1.0.0"
    ''',
    "shop/pricing.py": '''
        def apply_discount(amount, percent):
            return round(amount * (100 - percent) / 100, 2)
    ''',
    "shop/cart.py": '''
        from .pricing import apply_discount      # RELATIVE import: "from my own package"

        class Cart:
            def __init__(self):
                self.items = []

            def add(self, price):
                self.items.append(price)

            def total(self, percent_off=0):
                return apply_discount(sum(self.items), percent_off)
    ''',
    "shop/cli.py": '''
        from . import Cart

        def main():
            cart = Cart()
            cart.add(10)
            return "total=" + str(cart.total())

        if __name__ == "__main__":      # True only when run directly, False when imported
            print(main())
    ''',
    "tools/a.py": '''
        import tools.b          # a imports b ...
        def from_a():
            return "a"
    ''',
    "tools/b.py": '''
        import tools.a          # ... and b imports a: a CIRCULAR import
        def from_b():
            return tools.a.from_a()
    ''',
    "tools/__init__.py": "",
}


def write_project(root):
    for relative, source in FILES.items():
        path = os.path.join(root, *relative.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(textwrap.dedent(source).lstrip("\n"))


def test_all():
    with tempfile.TemporaryDirectory() as root:
        write_project(root)
        sys.path.insert(0, root)  # sys.path is the list of folders Python searches when you `import`
        try:
            importlib.invalidate_caches()
            import shop

            # the package's __init__ decided what is exposed at the top level
            assert shop.__version__ == "1.0.0" and shop.__all__ == ["Cart", "apply_discount"]
            cart = shop.Cart()
            cart.add(40)
            cart.add(60)
            assert cart.total() == 100 and cart.total(percent_off=25) == 75.0

            # a module is an ordinary object with a name, a file and its own namespace
            import shop.pricing

            assert shop.pricing.__name__ == "shop.pricing" and shop.pricing.__file__.endswith("pricing.py")
            assert shop.pricing.apply_discount(80, 10) == 72.0
            assert callable(getattr(shop.pricing, "apply_discount"))

            # imports run a module ONCE and cache it in sys.modules: later imports are lookups
            assert sys.modules["shop"] is shop
            import shop as again

            assert again is shop

            # the __name__ == "__main__" guard: importing cli does NOT run its script part
            import shop.cli

            assert shop.cli.__name__ == "shop.cli" and shop.cli.main() == "total=10.0"

            # three ways to import, and what each puts in YOUR namespace
            from shop.pricing import apply_discount as discount  # one name, renamed
            import shop.pricing as pricing  # the module, under a short name
            assert discount(50, 50) == pricing.apply_discount(50, 50) == 25.0

            # a missing module or name is an ImportError subclass you can handle
            try:
                import shop.nonexistent  # noqa: F401
                raise AssertionError("expected ModuleNotFoundError")
            except ModuleNotFoundError as error:
                assert "nonexistent" in str(error)
            try:
                from shop import nothing_here  # noqa: F401
                raise AssertionError("expected ImportError")
            except ImportError:
                pass

            # trap 1: circular imports. Module-level `import tools.a` / `import tools.b` is fine
            # here because each only USES the other inside a function (after both finished loading).
            import tools.b

            assert tools.b.from_b() == "a"
            # Cure for the harmful kind: move the shared code to a third module, or import inside the function.

            # trap 2: your own file shadows a standard module. A file named random.py or json.py in your
            # folder wins over the real one. The standard-library names are all listed here:
            if hasattr(sys, "stdlib_module_names"):  # Python 3.10 and newer
                assert "json" in sys.stdlib_module_names
            assert shop.__file__.startswith(root)  # which file did we REALLY import? always check __file__
        finally:
            sys.path.remove(root)
            for name in [m for m in sys.modules if m == "shop" or m.startswith("shop.") or m == "tools" or m.startswith("tools.")]:
                del sys.modules[name]


EXERCISES = """
1. Create a real folder with the src layout above and a pyproject.toml (search: "pyproject.toml minimal example"),
   then run  pip install -e .  inside a virtual environment and import your package from anywhere.
2. Add a console script: in pyproject.toml, [project.scripts] shop = "shop.cli:main" gives you a shop command.
3. Write tests/test_cart.py that does `from shop import Cart` and run pytest from the project root.
4. Make a circular import fail on purpose, read the error, then fix it by moving code to a third module.
5. Print sys.path and sys.modules in a script. Which folders come first? What does `python -m` change?
6. Pin dependencies: pip freeze > requirements.txt, and explain why teams also keep a lock file.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
