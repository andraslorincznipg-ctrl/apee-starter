#!/usr/bin/env python3
# Leak and link checks: no raw/ paths, hashes, reviewer notes, or private links in public; all links resolve; every public source has a private record.
import re, os, glob
root=os.path.join(os.environ.get("WIKI_ROOT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))), "wiki"); os.chdir(root); bad=0
INTERNAL_PATTERNS=[]  # regexes of private facts
PRIVATE_ONLY_SLUGS=[]  # add a slug here to keep a page out of wiki/public
for f in glob.glob("public/**/*.md",recursive=True):
    s=open(f).read()
    for pat in [r"raw/",r"sha256",r"reviewer note",r"elte-private",r"CLAUDE\.md",r"SCHEMA",r"\.pdf\b"]:
        if re.search(pat,s,re.I): print("LEAK",f,pat); bad+=1
    # Add patterns for facts from your private notes that must never reach public pages.
    for pat in INTERNAL_PATTERNS:
        if re.search(pat,s,re.I): print("LEAK(internal note)",f,pat); bad+=1
    # Pages made private: their slugs must never be linked or republished in public (APEE).
    for pat in PRIVATE_ONLY_SLUGS:
        if re.search(re.escape(pat.split("/")[-1]),s,re.I): print("LEAK(private-only page)",f,pat); bad+=1
for pat in PRIVATE_ONLY_SLUGS:
    for f in glob.glob("public/**/"+pat.split("/")[-1]+".md",recursive=True): print("LEAK(private-only page republished)",f); bad+=1
for f in glob.glob("**/*.md",recursive=True):
    for m in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)",open(f).read()):
        if m.startswith("http"): continue
        t=os.path.normpath(os.path.join(os.path.dirname(f),m))
        if not os.path.exists(t): print("BROKEN",f,"->",m); bad+=1
        if f.startswith("public") and not t.startswith("public"): print("PUB->PRIV",f,m); bad+=1
for f in glob.glob("public/sources/*.md"):
    if f.endswith("index.md"): continue
    if os.path.isdir("elte-private") and not os.path.exists(f.replace("public/","elte-private/",1)): print("NO PRIVATE RECORD",f); bad+=1
    s=open(f).read()
    for k in ["link:","pdf_licence:","evidence_level:","validity_range:"]:
        if k not in s: print("MISSING",k,f); bad+=1
print("problems:",bad)
