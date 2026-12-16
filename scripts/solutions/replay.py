"""Usage: python3 replay.py <python solutions file> <calls.json> [-v]
Replays every call the JavaScript reference solutions made (recorded by diff_run.js) against the Python solutions."""
import copy, importlib.util, io, contextlib, json, keyword, re, sys, math

path, calls_path = sys.argv[1], sys.argv[2]
verbose = "-v" in sys.argv
aliases = {}  # "50:DynamicArray=ShrinkingDynamicArray": solution 50 replays its class DynamicArray on the Python class ShrinkingDynamicArray
ignored = set()  # "43:RingBuffer.add": do not compare the result of that call in that solution (a known, harmless difference)
for argument in sys.argv[3:]:
    if argument.startswith("--alias="):
        number, rest = argument[8:].split(":")
        js_name, py_name = rest.split("=")
        aliases[(number, js_name)] = py_name
    elif argument.startswith("--ignore="):
        number, rest = argument[9:].split(":")
        ignored.add((number, rest))
KEYWORDS = set(keyword.kwlist)


def snake(name):
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s).lower()
    return s + "_" if s in KEYWORDS else s


spec = importlib.util.spec_from_file_location("sol", path)
mod = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)
data = json.load(open(calls_path))


instances = {}


def known(v):
    if isinstance(v, dict) and set(v) == {"$inst"}:
        return v["$inst"] in instances
    if isinstance(v, list):
        return all(known(x) for x in v)
    if isinstance(v, dict):
        return all(known(x) for x in v.values())
    return True


def decode(v):
    if isinstance(v, dict) and set(v) == {"$inst"}:
        return instances[v["$inst"]]
    if isinstance(v, dict) and set(v) == {"$node", "f"}:
        cls = getattr(mod, v["$node"])
        node = cls.__new__(cls)
        for key, value in v["f"].items():
            setattr(node, key, decode(value))
        return node
    if isinstance(v, dict) and set(v) == {"$n"}:
        return {"NaN": float("nan"), "Infinity": float("inf"), "-Infinity": float("-inf")}[v["$n"]]
    if isinstance(v, list):
        return [decode(x) for x in v]
    if isinstance(v, dict):
        return {k: decode(x) for k, x in v.items()}
    return v


def same(e, a):
    e = decode(e) if isinstance(e, dict) and set(e) == {"$n"} else e
    if isinstance(e, dict) and set(e) == {"$inst"}:
        mapped = instances.get(e["$inst"])
        if mapped is None:  # an object seen for the first time (nested inside another): remember it
            if a is None or isinstance(a, (int, float, str, bool, list, dict, tuple)):
                return False
            instances[e["$inst"]] = a
            return True
        return mapped is a
    if isinstance(e, dict) and set(e) == {"$node", "f"}:
        return a is not None and type(a).__name__ == e["$node"] and all(same(value, getattr(a, key, "<missing>")) for key, value in e["f"].items())
    if e is None:
        return a is None
    if isinstance(e, bool):
        return a is e
    if isinstance(e, (int, float)):
        return isinstance(a, (int, float)) and not isinstance(a, bool) and (a == e or (e != e and a != a))
    if isinstance(e, str):
        return isinstance(a, str) and a == e
    if isinstance(e, list):
        return isinstance(a, (list, tuple)) and len(a) == len(e) and all(same(x, y) for x, y in zip(e, a))
    if isinstance(e, dict):
        return isinstance(a, dict) and set(a) == set(e) and all(same(e[k], a[k]) for k in e)
    return False


summary = {}
problems = []


def check_state(number, label, obj, state, inst):
    """Compare the public fields the JavaScript object had after the call with the Python object (camelCase -> snake_case)."""
    if not state:
        return
    for key, value in state.items():
        name = snake(key)
        if not hasattr(obj, name) or callable(getattr(obj, name)):
            continue
        actual = getattr(obj, name)
        if not same(value, actual):
            summary_state[number] = summary_state.get(number, 0) + 1
            problems.append((number, label + "." + key, [], "state after the call: JS %r, Python %r" % (value, actual)))
            return


summary_state = {}
for number in sorted(data, key=int):
    entry = data[number]
    stats = {"checked": 0, "mismatch": 0, "skipped_unserializable": 0, "skipped_missing": 0}
    instances.clear()
    tainted = set()
    missing = set()
    for rec in entry.get("records", []):
        kind = rec["kind"]
        if kind == "new":
            cls = getattr(mod, aliases.get((number, rec["cls"]), rec["cls"]), None)
            if cls is None:
                tainted.add(rec["inst"]); stats["skipped_missing"] += 1; missing.add(rec["cls"]); continue
            if not all(a["ok"] for a in rec["before"]):
                tainted.add(rec["inst"]); stats["skipped_unserializable"] += 1; continue
            try:
                instances[rec["inst"]] = cls(*[decode(a["v"]) for a in rec["before"]])
                check_state(number, rec["cls"], instances[rec["inst"]], rec.get("state"), rec["inst"])
            except Exception as error:
                tainted.add(rec["inst"]); stats["mismatch"] += 1
                problems.append((number, "constructor " + rec["cls"], rec["before"], "raised " + repr(error)))
            continue
        if kind == "fn":
            target = getattr(mod, snake(rec["name"]), None)
            label = rec["name"]
            owner = None
        else:
            owner = instances.get(rec["inst"])
            if owner is None:
                if rec["inst"] not in tainted:
                    tainted.add(rec["inst"])
                stats["skipped_missing"] += 1
                continue
            target = getattr(owner, snake(rec["name"]), None)
            label = rec["cls"] + "." + rec["name"]
        if target is None:
            stats["skipped_missing"] += 1
            missing.add(label)
            if owner is not None:
                tainted.add(rec["inst"]); instances.pop(rec["inst"], None)
            continue
        if not all(a["ok"] and known(a["v"]) for a in rec["before"]) or (not rec["threw"] and not rec["result"]["ok"]):
            stats["skipped_unserializable"] += 1
            if owner is not None:  # the instance's state can no longer be followed
                tainted.add(rec["inst"]); instances.pop(rec["inst"], None)
            continue
        args = [decode(a["v"]) for a in rec["before"]]
        try:
            actual = target(*args)
            raised = None
        except Exception as error:  # noqa
            actual = None
            raised = error
        stats["checked"] += 1
        bad = None
        if (number, label) in ignored:
            stats["mismatch"] += 0
        elif rec["threw"]:
            if raised is None:
                bad = "JS threw %s, Python returned %r" % (rec["threw"], actual)
        elif raised is not None:
            bad = "Python raised %r, JS returned %r" % (raised, rec["result"]["v"])
        elif isinstance(rec["result"]["v"], dict) and set(rec["result"]["v"]) == {"$inst"} and rec["result"]["v"]["$inst"] not in instances:
            if actual is None or isinstance(actual, (int, float, str, bool, list, dict)):
                bad = "JS returned an object, Python returned %r" % (actual,)
            else:
                instances[rec["result"]["v"]["$inst"]] = actual
                check_state(number, label + " (returned object)", actual, rec.get("res_state"), rec["result"]["v"]["$inst"])
        elif not same(rec["result"]["v"], actual):
            bad = "result: JS %r, Python %r" % (rec["result"]["v"], actual)
        elif rec["after"] and all(a["ok"] for a in rec["after"]):
            for index, (expected_after, got) in enumerate(zip(rec["after"], args)):
                if not same(expected_after["v"], got):
                    bad = "argument %d after the call: JS %r, Python %r" % (index, expected_after["v"], got)
                    break
        if not bad and kind == "fn" and not raised and isinstance(rec["result"]["v"], dict) and set(rec["result"]["v"]) == {"$inst"}:
            pass  # handled below, after the generic result comparison (which cannot compare a fresh instance)
        if bad:
            stats["mismatch"] += 1
            problems.append((number, label, [a.get("v") for a in rec["before"]], bad))
        elif owner is not None and rec.get("state"):
            before_count = len(problems)
            check_state(number, rec["cls"] + "." + rec["name"], owner, rec["state"], rec["inst"])
            if len(problems) > before_count:
                stats["mismatch"] += 1
    stats["missing"] = sorted(missing)
    if entry.get("error"):
        stats["js_error"] = entry["error"]
    summary[number] = stats

checked = sum(s["checked"] for s in summary.values())
mismatch = sum(s["mismatch"] for s in summary.values())
unser = sum(s["skipped_unserializable"] for s in summary.values())
miss = sum(s["skipped_missing"] for s in summary.values())
with_checks = sum(1 for s in summary.values() if s["checked"])
print("%s: %d calls replayed in %d of %d solutions, %d mismatches (skipped: %d unserializable, %d without a Python name)"
      % (path.split("/")[-1], checked, with_checks, len(summary), mismatch, unser, miss))
for number, label, args, bad in problems[:25]:
    print("  MISMATCH %s %s %s -> %s" % (number, label, json.dumps(args)[:200], bad[:300]))
if verbose:
    for number, s in summary.items():
        print("  %s: %s" % (number, {k: v for k, v in s.items() if v}))
