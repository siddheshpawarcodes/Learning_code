"""
BUILD IT 7: URL shortener (encoding, validation and a small service class)

Run it:   python3 07_url_shortener.py
It prints which checks pass. The last line says OK only when ALL of them pass.

YOUR JOB: build the heart of a link shortener like bit.ly. You write three layers, each one using the
last: a base-62 encoder (turn a number into a short code like "g8"), a URL validator that cleans up what
people paste, and a Shortener class that stores links, counts clicks and reports the most popular ones.
This is a real system-design exercise in miniature: ids, normalisation, uniqueness and statistics.

Useful tools: divmod, str.join, a dict from character to value, urllib.parse.urlsplit / urlunsplit,
str.isalnum, sorted(..., key=...), dict.get.
"""
from urllib.parse import urlsplit, urlunsplit

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encode_base62(number):
    """A non-negative int as base-62 text using ALPHABET (0 is '0', 61 is 'Z', 62 is '10'). A negative or
    non-int input raises ValueError."""
    raise NotImplementedError("if number == 0 return \"0\"; loop: number, digit = divmod(number, 62); collect ALPHABET[digit]; reverse at the end")


def decode_base62(text):
    """The inverse of encode_base62. Empty text or a character outside ALPHABET raises ValueError."""
    raise NotImplementedError("total = total * 62 + ALPHABET.index(char) for each char (catch the ValueError index() raises and re-raise your own)")


def clean_url(url):
    """Tidy a pasted link. Strip spaces around it, require http or https and a host (ValueError otherwise,
    and no spaces inside), lowercase the scheme and host but NOT the path, and turn a bare path '/' into ''
    ('HTTP://Example.COM/' becomes 'http://example.com'). Keep the path, query and fragment exactly."""
    raise NotImplementedError("parts = urlsplit(url.strip()); check parts.scheme in (\"http\", \"https\") and parts.netloc and \" \" not in url.strip(); rebuild with urlunsplit")


class Shortener:
    FIRST_ID = 1000  # codes start at 1000 so even the first one is 2 characters long ("g8")

    def __init__(self):
        self._by_code = {}  # code -> {"url": ..., "hits": 0}
        self._by_url = {}  # url -> code (so the same link always gets the same code)
        self._next_id = self.FIRST_ID

    def shorten(self, url, alias=None):
        """Store a link and return its code. The url is cleaned first. The same url always gets the same
        code (and an alias for a url that already has a code raises ValueError). With an alias, use it as
        the code: 3 to 20 letters, digits or dashes, not already taken, else ValueError. Without one, the
        code is encode_base62 of the next id (and the id goes up by 1)."""
        raise NotImplementedError("url = clean_url(url); return the existing code if url in self._by_url; validate alias (len, characters, taken); otherwise encode_base62(self._next_id)")

    def resolve(self, code):
        """The url for a code, and count the click. An unknown code raises KeyError."""
        raise NotImplementedError("entry = self._by_code[code] already raises KeyError; entry[\"hits\"] += 1")

    def stats(self, code):
        """{'url': ..., 'hits': ...} for a code, WITHOUT counting a click. KeyError for an unknown code."""
        raise NotImplementedError("copy the entry into a new dict so callers cannot change your data")

    def top(self, n):
        """The n most clicked links as [(code, hits), ...], most clicks first, ties by code, links that were
        never clicked left out."""
        raise NotImplementedError("build (code, hits) pairs with hits > 0, then sorted(key=lambda pair: (-pair[1], pair[0]))[:n]")

    def delete(self, code):
        """Remove a link so its url can be shortened again later (KeyError for an unknown code)."""
        raise NotImplementedError("pop the entry from _by_code and its url from _by_url")


def check_encode():
    assert encode_base62(0) == "0" and encode_base62(9) == "9" and encode_base62(10) == "a" and encode_base62(35) == "z"
    assert encode_base62(36) == "A" and encode_base62(61) == "Z" and encode_base62(62) == "10" and encode_base62(1000) == "g8"
    for bad in (-1, 1.5, "7", None, True):
        try:
            encode_base62(bad)
        except ValueError:
            continue
        raise AssertionError("encode_base62(" + repr(bad) + ") should raise ValueError")


def check_decode():
    assert decode_base62("0") == 0 and decode_base62("Z") == 61 and decode_base62("10") == 62 and decode_base62("g8") == 1000
    for bad in ("", "a b", "é", "a-b"):
        try:
            decode_base62(bad)
        except ValueError:
            continue
        raise AssertionError("decode_base62(" + repr(bad) + ") should raise ValueError")


def check_round_trip():
    for n in list(range(0, 5000)) + [10**6, 62**5 - 1, 62**5, 2**64]:
        assert decode_base62(encode_base62(n)) == n, "round trip failed for " + str(n)
    assert len({encode_base62(n) for n in range(5000)}) == 5000, "two numbers shared a code"


def check_clean_url():
    assert clean_url("  HTTP://Example.COM/  ") == "http://example.com"
    assert clean_url("https://Example.com/Path/Page?Q=1#Top") == "https://example.com/Path/Page?Q=1#Top", "only the scheme and host are lowercased"
    assert clean_url("http://localhost:8000/a") == "http://localhost:8000/a" and clean_url("https://example.com") == "https://example.com"


def check_clean_url_rejects():
    for bad in ["", "example.com", "ftp://example.com", "http://", "https:///path", "http://exa mple.com", "javascript:alert(1)", "//example.com"]:
        try:
            clean_url(bad)
        except ValueError:
            continue
        raise AssertionError("clean_url(" + repr(bad) + ") should raise ValueError")


def check_shorten():
    s = Shortener()
    first = s.shorten("https://example.com/a")
    assert first == "g8", "the first code is encode_base62(1000): " + first
    assert s.shorten("https://example.com/b") == "g9" and s.shorten("https://example.com/a") == "g8", "same link, same code"
    assert s.shorten("  HTTPS://EXAMPLE.com/a ") == "g8", "cleaning happens before the lookup"
    assert s.shorten("https://example.com/c") == "ga", "a repeated link must not use up an id"


def check_alias():
    s = Shortener()
    assert s.shorten("https://example.com/docs", alias="my-docs") == "my-docs"
    assert s.resolve("my-docs") == "https://example.com/docs"
    assert s.shorten("https://example.com/docs") == "my-docs", "the link already has a code"
    assert s.shorten("https://example.com/x") == "g8", "aliases do not use ids"
    for url, alias in [("https://a.com", "my-docs"), ("https://b.com", "ab"), ("https://c.com", "x" * 21), ("https://d.com", "has space"), ("https://e.com", "bad!"), ("https://example.com/docs", "other")]:
        try:
            s.shorten(url, alias=alias)
        except ValueError:
            continue
        raise AssertionError("shorten(" + repr(url) + ", alias=" + repr(alias) + ") should raise ValueError")


def check_resolve_and_stats():
    s = Shortener()
    code = s.shorten("https://example.com/a")
    assert s.stats(code) == {"url": "https://example.com/a", "hits": 0}
    assert s.resolve(code) == "https://example.com/a" and s.resolve(code) == "https://example.com/a"
    assert s.stats(code)["hits"] == 2 and s.stats(code)["hits"] == 2, "stats must not count a click"
    s.stats(code)["hits"] = 999
    assert s.stats(code)["hits"] == 2, "stats returns a copy"
    for method in (s.resolve, s.stats, s.delete):
        try:
            method("nope")
        except KeyError:
            continue
        raise AssertionError(method.__name__ + " with an unknown code should raise KeyError")


def check_top():
    s = Shortener()
    a, b, c, d = (s.shorten("https://example.com/" + name) for name in "abcd")
    z = s.shorten("https://example.com/e", alias="zzz")
    for code, clicks in [(a, 1), (b, 3), (c, 3), (z, 1)]:
        for _ in range(clicks):
            s.resolve(code)
    assert s.top(10) == [(b, 3), (c, 3), (a, 1), (z, 1)], "most clicks first, ties by code (alphabetical), unclicked links left out: " + repr(s.top(10))
    assert s.top(2) == [(b, 3), (c, 3)] and s.top(0) == [] and Shortener().top(5) == []


def check_delete():
    s = Shortener()
    code = s.shorten("https://example.com/a")
    s.delete(code)
    try:
        s.resolve(code)
    except KeyError:
        pass
    else:
        raise AssertionError("a deleted code should be unknown")
    assert s.shorten("https://example.com/a") == "g9", "after a delete the link gets a new code (ids are not reused)"


CHECKS = [
    ("encode_base62", check_encode),
    ("decode_base62", check_decode),
    ("encode and decode round trip", check_round_trip),
    ("clean_url", check_clean_url),
    ("clean_url: rejects bad links", check_clean_url_rejects),
    ("shorten", check_shorten),
    ("shorten: aliases", check_alias),
    ("resolve and stats", check_resolve_and_stats),
    ("top", check_top),
    ("delete", check_delete),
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
