"""Dev-only: register a Python solutions file: reg.py <track dir> <file> <title> <topic dir> <topic number> <topic name>"""
import json, pathlib, sys, collections
track_dir, file, title, topic, num, name = sys.argv[1:7]
root = pathlib.Path(".")
c = root / "curriculum.json"; text = c.read_text()
marker = ',\n  "tracks": '
head, tail = text.split(marker)
tracks = json.loads(tail.rstrip().rstrip("}").rstrip(), object_pairs_hook=collections.OrderedDict)
track = [t for t in tracks if t["dir"] == track_dir][0]
if not any(i["file"] == file for i in track["items"]):
    track["items"].append(collections.OrderedDict([("file", file), ("title", title), ("for", topic)]))
body = json.dumps(tracks, indent=2, ensure_ascii=False)
body = "\n".join(("  " + l if i else l) for i, l in enumerate(body.split("\n")))
c.write_text(head + marker + body + "\n}\n")
readme = root / track_dir / "README.md"; r = readme.read_text()
row = "| %s | %s | [50 problems](../../%s/problems.md) | [%s](%s) |" % (num, name, topic, file, file)
if row not in r:
    lines = r.split("\n"); rows = [i for i, l in enumerate(lines) if l.startswith("| ") and "problems.md" in l]
    last = max(rows) if rows else max(i for i, l in enumerate(lines) if l.startswith("|---"))
    lines.insert(last + 1, row); readme.write_text("\n".join(lines))
print("registered", file)
