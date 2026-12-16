#!/usr/bin/env python3
"""Run every Python lesson, plus the pytest projects when their libraries are installed.

Usage:
    python3 python/run_all.py                 # skips anything whose libraries are missing
    python3 python/run_all.py --require-api   # fails instead of skipping (used in CI)

Exit code is 0 only when everything that ran passed.
"""
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Lessons that need a pip-installed library (everything else uses only the standard library).
LESSON_NEEDS = {
    "03-python-for-backend/06_sqlalchemy_orm.py": ("sqlalchemy",),
}

# Build-it-yourself projects: a starter file (every check fails until the learner writes the code) and a
# reference solution in solutions/. The starter's checks must be the same as the solution's.
BUILD_DIR = "06-build-it-yourself"

# (folder, libraries it needs). Each folder is a small project run with pytest.
PYTEST_PROJECTS = [
    ("04-industry-skills/01_testing_with_pytest", ("pytest",)),
    ("03-python-for-backend/03_fastapi_todo_api", ("pytest", "fastapi", "httpx", "pydantic")),
    ("03-python-for-backend/07_capstone_reading_list_api",
     ("pytest", "fastapi", "httpx", "pydantic", "sqlalchemy", "jwt")),
]


def missing_libraries(names):
    return [name for name in names if importlib.util.find_spec(name) is None]


def run_lesson(path, require):
    label = path.relative_to(ROOT).as_posix()
    missing = missing_libraries(LESSON_NEEDS.get(label, ()))
    if missing:
        print(f"{'FAIL' if require else 'SKIP'}  {label} (not installed: {', '.join(missing)})")
        return not require
    # -I (isolated mode) so a stray file next to the lesson can never shadow a standard module
    result = subprocess.run([sys.executable, "-I", str(path)], capture_output=True, text=True,
                            cwd=path.parent, stdin=subprocess.DEVNULL)
    ok = result.returncode == 0 and result.stdout.rstrip().endswith("OK")
    print(f"{'PASS' if ok else 'FAIL'}  {label}")
    if not ok:
        print(result.stdout[-800:] + result.stderr[-1600:])
    return ok


def run_pytest_project(folder_name, needs, require):
    missing = missing_libraries(needs)
    if missing:
        print(f"{'FAIL' if require else 'SKIP'}  {folder_name} (not installed: {', '.join(missing)})")
        return not require
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                            capture_output=True, text=True, cwd=ROOT / folder_name, stdin=subprocess.DEVNULL)
    ok = result.returncode == 0
    print(f"{'PASS' if ok else 'FAIL'}  {folder_name} ({result.stdout.strip().splitlines()[-1]})")
    if not ok:
        print(result.stdout[-1600:] + result.stderr[-800:])
    return ok


def run_project_pair(starter):
    """The solution must pass every check; the untouched starter must fail every check (so the checks are
    not vacuous), and both files must contain the same checks."""
    label = starter.relative_to(ROOT).as_posix()
    solution = starter.parent / "solutions" / starter.name

    def run(path):
        done = subprocess.run([sys.executable, "-I", str(path)], capture_output=True, text=True,
                              cwd=path.parent, stdin=subprocess.DEVNULL)
        return done.returncode, done.stdout.rstrip(), done.stderr

    def checks_part(path):
        text = path.read_text()
        return text[text.index("\ndef check_"):]

    problems = []
    if not solution.exists():
        problems.append("missing solutions/" + starter.name)
    else:
        code, out, err = run(solution)
        if code != 0 or not out.endswith("OK"):
            problems.append("the solution does not pass its checks\n" + out[-600:] + err[-600:])
        code, out, err = run(starter)
        last = out.splitlines()[-1] if out else ""
        if code != 0 or not re.fullmatch(r"0 of \d+ checks pass", last):
            problems.append("the untouched starter should fail every check, but it printed: " + repr(last) + err[-400:])
        if checks_part(starter) != checks_part(solution):
            problems.append("the starter and the solution contain different checks")
    print(f"{'FAIL' if problems else 'PASS'}  {label} (solution passes, starter fails every check)")
    for problem in problems:
        print("      " + problem)
    return not problems


def main():
    require = "--require-api" in sys.argv
    # only the numbered lesson files (not the projects), and not the build-it-yourself starters
    lessons = sorted(p for p in ROOT.glob("[0-9][0-9]-*/[0-9][0-9]_*.py") if p.parent.name != BUILD_DIR)
    results = [run_lesson(path, require) for path in lessons]
    results += [run_project_pair(path) for path in sorted((ROOT / BUILD_DIR).glob("0*_*.py"))]
    results += [run_pytest_project(folder, needs, require) for folder, needs in PYTEST_PROJECTS]
    failed = results.count(False)
    print(f"\n{len(results) - failed} of {len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
