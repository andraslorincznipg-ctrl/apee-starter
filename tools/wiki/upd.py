#!/usr/bin/env python3
"""upd.py <file> <json-ops>   ops: {"sources":[slug,...], "sections":{"## Heading":[lines...]}}
Bumps version once, adds wiki/public/sources/<slug>.md to sources:, appends lines to sections
(after the last table row if the section has a table, else at section end). Creates missing sections before '## Related' / end."""
import sys, json, re
f, ops = sys.argv[1], json.loads(sys.argv[2])
s = open(f).read()
m = re.search(r"^version: (\d+)$", s, re.M); s = s[:m.start()] + f"version: {int(m.group(1))+1}" + s[m.end():]
s = re.sub(r"^updated: .*$", "updated: "+__import__("datetime").date.today().isoformat(), s, count=1, flags=re.M)
for slug in ops.get("sources", []):
    line = f"  - path: wiki/public/sources/{slug}.md"
    if line in s: continue
    i = s.index("\nevidence_level:"); s = s[:i] + "\n" + line + s[i:]
for head, lines in ops.get("sections", {}).items():
    L = s.split("\n")
    try: h = next(i for i, l in enumerate(L) if l.strip() == head)
    except StopIteration:
        r = next((i for i, l in enumerate(L) if l.startswith("## Related")), len(L))
        L[r:r] = [head] + lines + [""]; s = "\n".join(L); continue
    e = next((i for i in range(h+1, len(L)) if L[i].startswith("## ")), len(L))
    tab = [i for i in range(h+1, e) if L[i].startswith("|")]
    pos = tab[-1] + 1 if tab else e
    if not tab:
        while pos > h+1 and L[pos-1].strip() == "": pos -= 1
    L[pos:pos] = lines; s = "\n".join(L)
open(f, "w").write(s); print("updated", f)
