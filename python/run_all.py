#!/usr/bin/env python3
"""Run every Python lesson, plus the FastAPI tests when FastAPI is installed.

Usage:
    python3 python/run_all.py                 # skips the API tests if fastapi/pytest are missing
    python3 python/run_all.py --require-api   # fails instead (used in CI)

Exit code is 0 only when everything that ran passed.
"""
import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
API_DIR = ROOT / "03-python-for-backend" / "03_fastapi_todo_api"


def run_lesson(path):
    # -I (isolated mode) so a stray file next to the lesson can never shadow a standard module
    result = subprocess.run([sys.executable, "-I", str(path)], capture_output=True, text=True, cwd=path.parent)
    ok = result.returncode == 0 and result.stdout.rstrip().endswith("OK")
    print(f"{'PASS' if ok else 'FAIL'}  {path.relative_to(ROOT)}")
    if not ok:
        print(result.stdout[-800:] + result.stderr[-1600:])
    return ok


def run_api_tests(require):
    if not (importlib.util.find_spec("fastapi") and importlib.util.find_spec("pytest")):
        print(f"{'FAIL' if require else 'SKIP'}  FastAPI tests (pip install -r {API_DIR.relative_to(ROOT)}/requirements.txt)")
        return not require
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                            capture_output=True, text=True, cwd=API_DIR)
    ok = result.returncode == 0
    print(f"{'PASS' if ok else 'FAIL'}  {API_DIR.relative_to(ROOT)} ({result.stdout.strip().splitlines()[-1]})")
    if not ok:
        print(result.stdout[-1600:] + result.stderr[-800:])
    return ok


def main():
    lessons = sorted(ROOT.glob("0*-*/0*_*.py"))  # only the numbered lesson files, not the API project
    results = [run_lesson(p) for p in lessons]
    results.append(run_api_tests(require="--require-api" in sys.argv))
    failed = results.count(False)
    print(f"\n{len(results) - failed} of {len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
