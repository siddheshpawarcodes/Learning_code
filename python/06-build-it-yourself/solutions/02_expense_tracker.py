"""
BUILD IT 2: Expense tracker (parse text data, then summarise it)

Run it:   python3 02_expense_tracker.py
It prints which checks pass. The last line says OK only when ALL of them pass.

YOUR JOB: turn CSV text (what you get from a spreadsheet export or a bank) into Python data, then answer
questions about it: where does the money go, month by month, and what were the biggest purchases?
Real programs spend most of their time on exactly this: read messy text, clean it, summarise it.

Each expense becomes a dict:  {"date": "2025-01-03", "category": "food", "description": "Lunch", "amount": 12.5}

Useful tools: csv.DictReader(io.StringIO(text)), float(), round(x, 2), dict.get(), sorted(..., key=...), str.ljust/rjust.
"""
import csv
import io


def parse_expenses(csv_text):
    """CSV text -> list of expense dicts, in file order. The first line is the header. Strip spaces around
    the text fields, turn amount into a float, skip blank lines. A bad amount raises
    ValueError("line N: ...") naming the line of the file (the header is line 1)."""
    expenses = []
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        try:
            amount = float(row["amount"])
        except (TypeError, ValueError):
            raise ValueError("line " + str(reader.line_num) + ": bad amount " + repr(row["amount"]))
        expenses.append(
            {
                "date": row["date"].strip(),
                "category": row["category"].strip(),
                "description": row["description"].strip(),
                "amount": amount,
            }
        )
    return expenses


def total_by_category(expenses):
    """{'food': 61.5, 'travel': 30.0, ...}: the sum per category, each rounded to 2 decimals."""
    totals = {}
    for expense in expenses:
        totals[expense["category"]] = totals.get(expense["category"], 0) + expense["amount"]
    return {category: round(total, 2) for category, total in totals.items()}


def monthly_totals(expenses):
    """{'2025-01': 87.75, '2025-02': 18.75}: the sum per month (the first 7 characters of the date),
    rounded to 2 decimals, with the months in ascending order."""
    totals = {}
    for expense in expenses:
        month = expense["date"][:7]
        totals[month] = totals.get(month, 0) + expense["amount"]
    return {month: round(totals[month], 2) for month in sorted(totals)}


def top_expenses(expenses, n):
    """The n biggest expenses, largest first (ties: the earlier date first). Fewer than n if there are fewer."""
    return sorted(expenses, key=lambda e: (-e["amount"], e["date"]))[:n]


def format_report(totals):
    """One line per category, biggest first, then a TOTAL line. Names are left-aligned in a column as wide
    as the longest name (TOTAL counts as a name), amounts are right-aligned with 2 decimals, and the two
    columns are separated by two spaces. An empty dict gives just 'TOTAL  0.00'."""
    rows = [(name, format(amount, ".2f")) for name, amount in sorted(totals.items(), key=lambda item: (-item[1], item[0]))]
    rows.append(("TOTAL", format(sum(totals.values()), ".2f")))
    width = max(len(name) for name, _ in rows)
    amount_width = max(len(text) for _, text in rows)
    return "\n".join(name.ljust(width) + "  " + text.rjust(amount_width) for name, text in rows)


CSV = "\n".join(
    [
        "date,category,description,amount",
        "2025-01-03,food,Lunch,12.50",
        "2025-01-15,travel,Train ticket,30.00",
        "2025-01-20,food,Groceries,45.25",
        "2025-02-02,fun,Cinema,15.00",
        "2025-02-10,food, Coffee ,3.75",
    ]
)


def check_parse():
    rows = parse_expenses(CSV)
    assert len(rows) == 5, "five expenses expected, got " + str(len(rows))
    assert rows[0] == {"date": "2025-01-03", "category": "food", "description": "Lunch", "amount": 12.5}
    assert rows[4]["description"] == "Coffee", "spaces around text fields must be stripped"
    assert isinstance(rows[1]["amount"], float)


def check_parse_edge_cases():
    assert parse_expenses("date,category,description,amount\n") == []
    assert parse_expenses("") == []
    with_blank = "date,category,description,amount\n\n2025-01-03,food,Lunch,12.50\n\n"
    assert len(parse_expenses(with_blank)) == 1, "blank lines are skipped"


def check_parse_bad_amount():
    bad = "date,category,description,amount\n2025-01-03,food,Lunch,12.50\n2025-01-04,food,Oops,abc\n"
    try:
        parse_expenses(bad)
    except ValueError as error:
        assert "line 3" in str(error), "the message should name the file line: " + str(error)
    else:
        raise AssertionError("a non-numeric amount should raise ValueError")


def check_total_by_category():
    assert total_by_category(parse_expenses(CSV)) == {"food": 61.5, "travel": 30.0, "fun": 15.0}
    assert total_by_category([]) == {}
    assert total_by_category([{"category": "x", "amount": 0.1}, {"category": "x", "amount": 0.2}]) == {"x": 0.3}


def check_monthly_totals():
    months = monthly_totals(parse_expenses(CSV))
    assert months == {"2025-01": 87.75, "2025-02": 18.75}
    assert list(months) == ["2025-01", "2025-02"], "months must come out in ascending order"
    assert monthly_totals([]) == {}


def check_top_expenses():
    rows = parse_expenses(CSV)
    assert [e["description"] for e in top_expenses(rows, 2)] == ["Groceries", "Train ticket"]
    assert len(top_expenses(rows, 99)) == 5 and top_expenses(rows, 0) == []
    tie = [{"date": "2025-02-01", "amount": 5}, {"date": "2025-01-01", "amount": 5}]
    assert [e["date"] for e in top_expenses(tie, 2)] == ["2025-01-01", "2025-02-01"], "ties: earlier date first"
    assert rows[0]["description"] == "Lunch", "do not reorder the caller's list"


def check_format_report():
    report = format_report(total_by_category(parse_expenses(CSV)))
    expected = "\n".join(["food     61.50", "travel   30.00", "fun      15.00", "TOTAL   106.50"])
    assert report == expected, "got:\n" + report
    assert format_report({}) == "TOTAL  0.00"


CHECKS = [
    ("parse_expenses", check_parse),
    ("parse_expenses: edge cases", check_parse_edge_cases),
    ("parse_expenses: bad amount", check_parse_bad_amount),
    ("total_by_category", check_total_by_category),
    ("monthly_totals", check_monthly_totals),
    ("top_expenses", check_top_expenses),
    ("format_report", check_format_report),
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
