"""Dev-only: print a compact digest of one topic's problems.md (statement essentials, example, starter) for writing solutions."""
import re, sys, pathlib
path = pathlib.Path(sys.argv[1])
only = None
if len(sys.argv) > 2:
    a, _, b = sys.argv[2].partition("-"); only = (int(a), int(b or a))
text = path.read_text()
kit = text[text.index("## How to use this file"):text.index("## Problem map")] if "## Problem map" in text else ""
if only is None or only[0] == 1:
    print("=== KIT / HOW TO USE (code blocks only) ===")
    for m in re.finditer(r"```js\n(.*?)```", kit, re.S):
        print(m.group(1).rstrip()); print("-----")
body = text[text.index("\n## Problems"):]
parts = re.split(r"\n### Problem (\d+): ", body)[1:]
for i in range(0, len(parts), 2):
    num, chunk = int(parts[i]), parts[i + 1]
    if only and not (only[0] <= num <= only[1]): continue
    title = chunk.split("\n", 1)[0]
    def field(name, limit=260):
        m = re.search(r"- \*\*" + name + r":\*\* (.*)", chunk)
        return (m.group(1)[:limit] + ("..." if m and len(m.group(1)) > limit else "")) if m else ""
    ex = re.search(r"- \*\*Example:\*\*\n\n\s*```text\n(.*?)```", chunk, re.S)
    st = re.search(r"- \*\*Starter code:\*\*\n\n\s*```js\n(.*?)```", chunk, re.S)
    ded = lambda s: "\n".join(l[2:] if l.startswith("  ") else l for l in s.rstrip().split("\n"))
    print("\n### %02d %s [%s]" % (num, title, field("Difficulty", 20)))
    print("DESC:", field("Problem description", 330))
    print("IN:", field("Input", 110), "| OUT:", field("Output", 110))
    c = field("Constraints", 130)
    if c: print("CONS:", c)
    if ex: print("EX:\n" + ded(ex.group(1))[:520])
    if st:
        keep = [l for l in ded(st.group(1)).split("\n") if re.search(r"function |class |TODO|Uses |^\s+(static |get |set )?\w+\(.*\) \{$|=>", l)]
        print("START:\n" + "\n".join(keep)[:420])
