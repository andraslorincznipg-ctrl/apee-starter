#!/usr/bin/env python3
# usage: priv.py <slug> <raw filename in raw/papers> < body.md
# Reads link/pdf_licence from the public page; writes wiki/elte-private/sources/<slug>.md
import sys, hashlib, re, os
root = os.environ.get("WIKI_ROOT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
slug, raw = sys.argv[1], sys.argv[2]
pub = open(f"{root}/wiki/public/sources/{slug}.md").read()
def fm(k):
    m = re.search(rf"^{k}: (.*)$", pub, re.M); return m.group(1) if m else "[check]"
rp = f"raw/papers/{raw}"
h = hashlib.sha256(open(f"{root}/{rp}", "rb").read()).hexdigest()
body = sys.stdin.read(); ts = os.environ.get("TEXT_SOURCE","pdf text layer (pdftotext)")
title = re.search(r"^# (.*)$", pub, re.M).group(1).split(" — ")[0]
out = f"""---
id: sources/{slug}
type: source-record
label: elte-private
public_page: wiki/public/sources/{slug}.md
link: {fm('link')}
pdf_licence: {fm('pdf_licence')}
raw:
  - path: {rp}
    sha256: {h}
version: 1
text_source: {ts}
updated: {__import__("datetime").date.today()}
---

# Private record — {title}

Public page: [{title}](../../public/sources/{slug}.md)

{body.strip()}
"""
p = f"{root}/wiki/elte-private/sources/{slug}.md"
if os.path.exists(p): sys.exit(f"exists: {p}")
open(p, "w").write(out); print("wrote", p, h[:12])
