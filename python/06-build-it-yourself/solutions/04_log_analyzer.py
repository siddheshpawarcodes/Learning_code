"""
BUILD IT 4: Web server log analyzer (regular expressions and counting)

Run it:   python3 04_log_analyzer.py
It prints which checks pass. The last line says OK only when ALL of them pass.

YOUR JOB: turn thousands of raw log lines into answers: how many errors, which pages are slowest, when was
the site busiest? Engineers do this constantly during incidents. The lines look like this:

    2025-03-01 10:00:45 ERROR GET /api/orders 500 900ms
    date       time     level method path     status duration

Useful tools: re.match with groups, str.strip, dict.get(key, 0), collections.defaultdict(list), round(x, 1),
sorted(..., key=...), slicing a time like "10:00:45"[:5].
"""
import re

LINE = re.compile(r"^(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (\w+)\s+(GET|POST|PUT|DELETE) (\S+) (\d{3}) (\d+)ms$")


def parse_line(line):
    """One line -> {"date", "time", "level", "method", "path", "status" (int), "ms" (int)}, or None if the
    line does not match the format. Ignore spaces at the ends of the line."""
    match = LINE.match(line.strip())
    if match is None:
        return None
    date, time, level, method, path, status, ms = match.groups()
    return {"date": date, "time": time, "level": level, "method": method, "path": path, "status": int(status), "ms": int(ms)}


def parse_log(text):
    """Whole log text -> (entries, bad_count). entries are the parsed lines in order. Blank lines are ignored
    silently; non-blank lines that do not parse are counted in bad_count."""
    entries, bad = [], 0
    for line in text.splitlines():
        if not line.strip():
            continue
        entry = parse_line(line)
        if entry is None:
            bad += 1
        else:
            entries.append(entry)
    return entries, bad


def count_by_level(entries):
    """{'INFO': 4, 'ERROR': 2, ...}"""
    counts = {}
    for entry in entries:
        counts[entry["level"]] = counts.get(entry["level"], 0) + 1
    return counts


def error_rate(entries):
    """The share of requests whose status is 500 or more, as a fraction rounded to 3 decimals (2 of 7 -> 0.286).
    No entries -> 0.0."""
    if not entries:
        return 0.0
    return round(sum(1 for e in entries if e["status"] >= 500) / len(entries), 3)


def slowest_paths(entries, n):
    """The n paths with the highest AVERAGE duration: a list of (path, average_ms) with the average rounded to 1
    decimal, slowest first (ties: path alphabetically)."""
    durations = {}
    for entry in entries:
        durations.setdefault(entry["path"], []).append(entry["ms"])
    averages = [(path, round(sum(values) / len(values), 1)) for path, values in durations.items()]
    return sorted(averages, key=lambda item: (-item[1], item[0]))[:n]


def requests_per_minute(entries):
    """{'10:00': 3, '10:01': 3}: how many requests fell in each minute (the first 5 characters of the time)."""
    counts = {}
    for entry in entries:
        minute = entry["time"][:5]
        counts[minute] = counts.get(minute, 0) + 1
    return counts


LOG = "\n".join(
    [
        "2025-03-01 10:00:01 INFO  GET /home 200 35ms",
        "2025-03-01 10:00:20 INFO  GET /api/users 200 120ms",
        "2025-03-01 10:00:45 ERROR GET /api/orders 500 900ms",
        "2025-03-01 10:01:10 WARN  GET /api/users 429 5ms",
        "2025-03-01 10:01:30 INFO  POST /api/orders 201 210ms",
        "2025-03-01 10:01:55 ERROR POST /api/orders 503 1500ms",
        "",
        "this line is garbage",
        "2025-03-01 10:02:00 INFO  GET /home 200 25ms",
    ]
)


def check_parse_line():
    entry = parse_line("2025-03-01 10:00:45 ERROR GET /api/orders 500 900ms")
    assert entry == {"date": "2025-03-01", "time": "10:00:45", "level": "ERROR", "method": "GET",
                     "path": "/api/orders", "status": 500, "ms": 900}, "got " + repr(entry)
    assert isinstance(entry["status"], int) and isinstance(entry["ms"], int)
    assert parse_line("  2025-03-01 10:00:01 INFO  GET /home 200 35ms  ")["path"] == "/home", "spaces at the ends are ignored"


def check_parse_line_rejects_bad_lines():
    for bad in ["", "garbage", "2025-03-01 10:00:01 INFO GET /home 200", "2025-03-01 10:00:01 INFO FETCH /home 200 5ms"]:
        assert parse_line(bad) is None, "should be None: " + repr(bad)


def check_parse_log():
    entries, bad = parse_log(LOG)
    assert len(entries) == 7 and bad == 1, "7 good lines and 1 bad line expected, got " + str((len(entries), bad))
    assert entries[0]["path"] == "/home" and entries[-1]["time"] == "10:02:00", "entries keep file order"
    assert parse_log("") == ([], 0) and parse_log("\n\n") == ([], 0)


def check_count_by_level():
    entries, _ = parse_log(LOG)
    assert count_by_level(entries) == {"INFO": 4, "ERROR": 2, "WARN": 1}
    assert count_by_level([]) == {}


def check_error_rate():
    entries, _ = parse_log(LOG)
    assert error_rate(entries) == 0.286, "2 of 7 requests were 5xx: " + str(error_rate(entries))
    assert error_rate([]) == 0.0


def check_slowest_paths():
    entries, _ = parse_log(LOG)
    assert slowest_paths(entries, 2) == [("/api/orders", 870.0), ("/api/users", 62.5)]
    assert slowest_paths(entries, 10)[-1] == ("/home", 30.0) and slowest_paths([], 3) == []


def check_requests_per_minute():
    entries, _ = parse_log(LOG)
    assert requests_per_minute(entries) == {"10:00": 3, "10:01": 3, "10:02": 1}


CHECKS = [
    ("parse_line", check_parse_line),
    ("parse_line: rejects bad lines", check_parse_line_rejects_bad_lines),
    ("parse_log", check_parse_log),
    ("count_by_level", check_count_by_level),
    ("error_rate", check_error_rate),
    ("slowest_paths", check_slowest_paths),
    ("requests_per_minute", check_requests_per_minute),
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
