#!/usr/bin/env python3
"""Run every Python lesson, plus the pytest projects when their libraries are installed.

Usage:
    python3 python/run_all.py                 # skips anything whose libraries are missing
    python3 python/run_all.py --require-api   # fails instead of skipping (used in CI)

Exit code is 0 only when everything that ran passed.
"""
import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Lessons that need a pip-installed library (everything else uses only the standard library).
LESSON_NEEDS = {
    "03-python-for-backend/06_sqlalchemy_orm.py": ("sqlalchemy",),
}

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


def main():
    require = "--require-api" in sys.argv
    lessons = sorted(ROOT.glob("0*-*/0*_*.py"))  # only the numbered lesson files, not the projects
    results = [run_lesson(path, require) for path in lessons]
    results += [run_pytest_project(folder, needs, require) for folder, needs in PYTEST_PROJECTS]
    failed = results.count(False)
    print(f"\n{len(results) - failed} of {len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
