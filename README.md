# apee-starter

A starter package for a federated LLM-Wiki (Karpathy pattern), with the public collection of APEE
(https://andraslorincznipg-ctrl.github.io/APEE/) as a worked example.

Topic: S-GAP (temporal and pause parameters of speech) and PerPerE (perceived personality estimation)
for within-person monitoring in psychiatric and neurocognitive conditions. Pages summarise published
papers only; they are not clinical advice.

## Contents

| Path | What it is |
|---|---|
| `SCHEMA.md` | Wiki rules: collections and access labels (taint rule), page types, front matter, evidence levels E1–E5, linking, indexes, withdrawal |
| `wiki/public/` | The public collection (Markdown + YAML front matter), as published on APEE |
| `tools/wiki/` | Helper scripts: index rebuild, leak and link check, PDF text extraction, page updates |

Not included: raw sources (PDFs), private collections, the licence register and partner status.
The wiki cites papers only by DOI or publisher link; no PDF is ever part of the public collection.

## Set up your own instance

```bash
git clone https://github.com/andraslorincznipg-ctrl/apee-starter.git my-wiki
cd my-wiki
mkdir -p raw/papers wiki/elte-private/sources   # rename the private collection for your site
python3 tools/wiki/index.py                     # rebuild directory indexes from front matter
python3 tools/wiki/check.py                     # leak and link check; must report "problems: 0"
```

Run both scripts after every edit. Put PDFs in `raw/` (keep it out of git) and never edit them
after ingest. Add your own private patterns to `INTERNAL_PATTERNS` and `PRIVATE_ONLY_SLUGS` in
`tools/wiki/check.py` so facts and pages that must stay private fail the check if they leak.

`SCHEMA.md` refers to a project `CLAUDE.md` (privacy, labels, layout); write your own for your site.
Requirements: Python 3; `pdftotext`/`pdfinfo` (poppler) for `ex.sh`.

## Status

Draft. Many pages carry `[check]` items: facts that could not be verified from the source.
Treat them as open, not as findings.

## License
Scripts (tools/): MIT License, see LICENSE.
Wiki content (wiki/, SCHEMA.md): Creative Commons Attribution 4.0 (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/
