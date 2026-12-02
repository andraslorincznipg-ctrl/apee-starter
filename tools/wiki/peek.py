#!/usr/bin/env python3
# peek.py <txt basename> <head chars> [kw:len ...]  — print head of full text and windows after keywords (first hit each)
import sys,re
import os; base=os.environ.get("TXT_DIR", "/tmp/wiki-txt")+"/"
s=re.sub(r"\s+"," ",open(base+sys.argv[1]+".txt").read())
print(s[:int(sys.argv[2])])
for a in sys.argv[3:]:
    kw,_,n=a.rpartition(":"); n=int(n)
    m=re.search(re.escape(kw),s[int(sys.argv[2]):])
    if m: i=m.start()+int(sys.argv[2]); print(f"\n## {kw}: "+s[i:i+n])
    else: print(f"\n## {kw}: [not found]")
