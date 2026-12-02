---
label: public
version: 0.2-draft
updated: 2026-11-26
status: draft — awaiting PI review (evidence scale §5 under separate review)
---

# SCHEMA.md — rules for the compiled LLM-Wiki

This file governs everything under `wiki/`. Read it with `CLAUDE.md` (§7 privacy and
labels, §8 layout). If the two disagree, `CLAUDE.md` wins; ask the PI.

## 1. Layers

| Layer | Path | Label | Rule |
|---|---|---|---|
| Raw sources | `raw/` | never exported | **Immutable** once ingested. Never edit, rename, move or delete. PDFs are not in git. |
| Compiled wiki | `wiki/<collection>/` | per collection | Written by the agent, reviewed by humans. |
| Log | `wiki/log.md` | `elte-private` | Append-only record of every ingest and edit batch (names raw files). |
| Schema | `SCHEMA.md` | `public` | This file. Changes need PI approval. |

## 2. Collections and access labels

Four collections, one directory each:

| Label | Directory | Readers |
|---|---|---|
| `public` | `wiki/public/` | anyone |
| `elte-private` | `wiki/elte-private/` | ELTE project members |
| `clinical-<partner>` | `wiki/clinical-<partner>/` | that partner (and named co-owners) |
| `joint` | `wiki/joint/` | jointly approved; label lists every consenting owner |

**Taint rule.**
- A page's label is the combination of the labels of **all** its inputs (sources, other
  wiki pages, notes, prompts containing private context). One private input makes the page private.
- A label names the owners whose consent is needed, e.g. `clinical-<partner>+elte-private`.
- A page lives in the directory of its label. A public page must not mention, even by
  existence, content from a more restricted collection ("revealing that something exists" is a leak).
- Only an explicit human review, logged in `wiki/log.md`, can lower a label.
- The **content** of published papers is `public`; their summary pages go under `wiki/public/`.
  Project plans, notes, `CLAUDE.md` and this file are **not** public inputs.

**Papers: links are public, PDFs are not** (rule in force until the PI changes it).
- For every paper, the link (DOI as `https://doi.org/...`, or the publisher URL) is public.
- The PDF itself is **not** public, even when its licence is open. `pdf_licence` is recorded
  only; it never makes the PDF public.
- No PDF is copied, attached, linked as a file, or exported with the public collection.
- Public pages cite papers only through `link:`. Public pages contain **no `raw/` paths and no
  file hashes**, and say nothing about the PDF file (version, annotations, extraction problems).
  Those go in the paper's private record (§3).

**Links** point only toward the same or a less restricted collection
(`clinical-x → elte-private → public` is allowed; never the reverse).

**Patient-level information never goes into compiled pages**, in any collection.
Group-level statistics as published are allowed; individual examples quoted in a paper
(e.g. one participant's narrative) are summarised, not copied.

## 3. Page types and directories

```
wiki/<collection>/
  index.md            # directory index (required in every directory)
  sources/            # one page per raw source
  concepts/           # constructs and measures
  methods/            # tools, pipelines, algorithms
  datasets/           # corpora and cohorts (properties only as stated in a cited source)
  conditions/         # disorders / dimensions
```

`wiki/public/` and `wiki/elte-private/` use the **same slugs**. For every public source page
there is a **private record** `wiki/elte-private/sources/<same-slug>.md` holding:
raw path and sha256, notes about the PDF file, reviewer notes, and project relevance
(S-GAP 2.0, PerPerE, PPE). Private pages for concepts/methods/conditions exist only when
there is private content; each links to its public counterpart.

| Type | Must contain (public) |
|---|---|
| `source` | bibliographic block, claims, methods, data, authors' limitations, evidence level, hypotheses kept apart, contradictions/context differences, links out, `[check]` items stated neutrally |
| `concept` | definition(s) **with the source of each definition**, competing definitions side by side, evidence table by source, open questions |
| `method` | what it does, inputs/outputs, versions as reported per source, known accuracy, licence pointer (`licences/REGISTER.md`) |
| `dataset` | only properties stated in a source or the licence register; access status lives in `licences/REGISTER.md`, not here |
| `condition` | findings per source, grouped by measure |

## 4. Front matter (YAML, required on every page)

Public source page:

```yaml
---
id: sources/<slug>                    # equals path under the collection without .md
type: source
title: <paper title>
label: public
authors: <as printed>
year: <YYYY>
venue: <journal, volume:pages as printed, else [check]>
link: https://doi.org/<doi>           # copied from the PDF only; else publisher URL from the PDF; else [check]
pdf_licence: <as printed on the PDF, e.g. "CC BY 4.0", "© Bentham Science Publishers"; else [check]>
evidence_level: E1 | E2 | E3 | E4 | E5
version: 1                            # integer, +1 on every content change
updated: YYYY-MM-DD
validity_range: <population, language, task, setting, time span where the claims hold>
status: draft | reviewed
reviewed_by: <name or empty>
---
```

Other public pages: same fields minus `authors/year/venue/link/pdf_licence`, plus
`sources:` listing the **public wiki pages** used (never `raw/` paths); `evidence_level: n/a`.

Private record (`wiki/elte-private/sources/<slug>.md`):

```yaml
---
id: sources/<slug>
type: source-record
label: elte-private
public_page: wiki/public/sources/<slug>.md
link: <same as public page>
pdf_licence: <same as public page>
raw:
  - path: raw/papers/<file>.pdf
    sha256: <hash of the raw file at ingest>
version: 1
updated: YYYY-MM-DD
---
```

## 5. Evidence levels

Assigned per source page by the rules below; concept/condition pages report the levels of
their sources and never average them. *(Scale under separate PI review.)*

| Level | Criteria |
|---|---|
| **E1** | Systematic review / meta-analysis, or replicated finding across ≥2 independent cohorts with pre-specified analysis |
| **E2** | Prospective or longitudinal study, or validation on an external held-out test set (speaker-disjoint), adequate sample |
| **E3** | Cross-sectional case–control or correlational, n ≥ 50 per group, internal cross-validation or corrected statistics |
| **E4** | Pilot / small sample (< 50 per group), or no multiplicity correction, or thresholds tuned on the evaluation data |
| **E5** | Case report, protocol, position paper, expert opinion, or authors' hypothesis |

Evidence (what the data showed) and hypotheses (authors' interpretations) go in separate sections.
The agent's own critical remarks are marked **[reviewer note]** and appear **only in
`wiki/elte-private/`**, never on public pages.

## 6. File naming

- lowercase, ASCII, hyphen-separated; no spaces or accents (`kalman`, not `kálmán`).
- Source pages: `sources/<year>-<first-author-surname>-<3-5-word-slug>.md`. Unknown year → `nd`.
- Other pages: `<type-dir>/<noun-phrase>.md`, singular, e.g. `concepts/silent-and-filled-pauses.md`.
- Private pages reuse the public slug.

## 7. Linking

- Relative Markdown links, e.g. `[S-GAP Test](../methods/s-gap-test.md)`.
- Every public source page links to ≥1 concept, method or condition page; those pages link back.
- Papers are cited externally only by `link:`; never link to a file in `raw/`.
- Private → public links: `../../public/<type-dir>/<slug>.md`. Never public → private.

## 8. Indexes (directory level)

- Every directory under `wiki/` has an `index.md` listing every page in it, one line each:
  `- [Title](file.md) — type · evidence level · one-line hook`.
- `wiki/<collection>/index.md` links to the sub-directory indexes and lists counts.
- Indexes carry the label of their directory and contain no claims beyond the hook.

## 9. Contradictions, context differences, uncertainty

- When sources disagree, record both, each with its source, in a **Contradictions / context
  differences** section. Never average, never pick a winner silently.
- Differences in definition (same name, different formula), task, language, recording
  setup or tool version are recorded as **context differences**.
- Anything that cannot be read from the PDF, or looks inconsistent, is marked `[check]`.
  Public pages state the fact neutrally; interpretations (e.g. "probable typo") go in the private record.
- Never invent citations, DOIs, numbers, dataset properties or licence terms.

## 10. Withdrawal and recompilation

- If a raw source is withdrawn or its licence changes, search `wiki/elte-private/sources/` for
  its path or sha256, then mark the matching public page and every page that lists it under
  `sources:` as `status: needs-recompile` in the same batch.
- A changed sha256 for an existing raw path is an integrity error: stop and ask.

## 11. Log format (`wiki/log.md`, label `elte-private`)

Append-only. One entry per batch:

```
## YYYY-MM-DD — <batch name>
- operator: <agent/model + human>
- added: <pages>
- updated: <pages (old→new version)>
- [check] items opened: <n>
- notes: <contradictions found, skipped files, reasons>
```

## 12. Reproducibility at partner sites

The wiki is plain Markdown + YAML; no build step is required to read it. A partner rebuilds a
collection from its own `raw/` with this schema. Exporting `wiki/public/` exports Markdown only, never PDFs.
