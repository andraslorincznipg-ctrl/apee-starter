#!/usr/bin/env python3
# Rebuild directory index.md files for wiki/public and wiki/elte-private from front matter.
import os, re, glob
root=os.path.join(os.environ.get("WIKI_ROOT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))), "wiki")
def fm(s,k):
    m=re.search(rf"^{k}: (.*)$",s,re.M); return m.group(1).strip().strip('"') if m else ""
subs=["sources","concepts","methods","datasets","conditions"]
for coll,label,ttl in [("public","public","Public wiki"),("elte-private","elte-private","ELTE-private wiki")]:
    counts={}
    for d in subs:
        dp=f"{root}/{coll}/{d}"
        files=sorted(f for f in glob.glob(dp+"/*.md") if not f.endswith("index.md"))
        if not files: continue
        lines=[]
        for f in files:
            s=open(f).read(); t=fm(s,"title") or re.search(r"^# (.*)$",s,re.M).group(1)
            typ=fm(s,"type"); ev=fm(s,"evidence_level") or "n/a"
            if typ=="source":
                hook=fm(s,"validity_range")[:110]+("…" if len(fm(s,"validity_range"))>110 else "")
                lines.append(f"- [{t}]({os.path.basename(f)}) — {typ} · {ev} · {hook}")
            elif typ=="source-record":
                lines.append(f"- [{re.search(r'^# (.*)$',s,re.M).group(1)}]({os.path.basename(f)}) — source-record · raw path, PDF notes, reviewer notes, project relevance")
            else:
                n=len(re.findall(r"^  - path: wiki/public/sources/",s,re.M))
                if coll=="elte-private": lines.append(f"- [{t}]({os.path.basename(f)}) — {typ} · private notes"); continue
                lines.append(f"- [{t}]({os.path.basename(f)}) — {typ} · {n} source pages")
        counts[d]=len(files)
        open(dp+"/index.md","w").write(f"---\nlabel: {label}\nupdated: {__import__("datetime").date.today()}\n---\n\n# {d.capitalize()} ({label})\n\n"+"\n".join(lines)+"\n")
    if coll=="public":
        head="Collection label: `public`. Inputs: published papers only, cited by DOI/publisher link. No PDFs are part of this collection.\n"
    else:
        head="Collection label: `elte-private`. Rules: [SCHEMA.md](../../SCHEMA.md). Links point only to this collection or to [public](../public/index.md); nothing in `public/` links here.\n"
    tab="| Directory | Pages |\n|---|---|\n"+"".join(f"| [{d}/]({d}/index.md) | {n} |\n" for d,n in counts.items())
    regs=sorted(os.path.basename(x) for x in glob.glob(f"{root}/{coll}/DECISIONS*.md"))
    if regs: tab+="\n**Registers:** "+" · ".join(f"[{r}]({r})" for r in regs)+"\n"
    open(f"{root}/{coll}/index.md","w").write(f"---\nlabel: {label}\nupdated: {__import__("datetime").date.today()}\n---\n\n# {ttl} — index\n\n{head}\n{tab}")
print("ok")
