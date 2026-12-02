---
id: concepts/narrative-coherence
type: concept
title: Narrative coherence (local and global)
label: public
sources:
  - path: wiki/public/sources/2025-felletar-bpd-coherence-temporal.md
  - path: wiki/public/sources/2018-corcoran-psychosis-prediction-language.md
  - path: wiki/public/sources/2025-tang-longitudinal-psychosis-speech-markers.md
evidence_level: n/a
version: 3
updated: 2026-12-02
validity_range: "Coherence measures as defined in the listed sources (Hungarian sentence embeddings; English LSA and embedding distances)"
status: draft
reviewed_by:
---

# Narrative coherence

## Definitions
- **Local coherence:** meaningful linkage between consecutive text units.
- **Global coherence:** meaningful linkage between each unit and the text as a whole.
  (Both as cited in [Felletár 2025](../sources/2025-felletar-bpd-coherence-temporal.md), after Glosser & Deser 1991.)
- Operationalised automatically with sentence embeddings in [Felletár 2025](../sources/2025-felletar-bpd-coherence-temporal.md).
- Earlier BPD studies used manual scales (Life Story Coherence, High-Point Analysis, Narrative Coherence Coding Scheme) with partly overlapping criteria (as reported by Felletár 2025; not ingested).
- **Semantic coherence (LSA):** cosine similarity of latent-semantic-analysis vectors of successive words or k-word windows (k = 5–8); used when responses are too short for sentence-level coherence ([Corcoran 2018](../sources/2018-corcoran-psychosis-prediction-language.md)).
- **Utterance semantic distance** (Google/fastText embeddings) in the Winterlight pipeline ([Tang 2025](../sources/2025-tang-longitudinal-psychosis-speech-markers.md)).

## Findings
- BPD: lower global, not local, coherence; effect only in picture-sequence tasks; within BPD, faster speech goes with lower global coherence (Felletár 2025, E4).
- CHR conversion: lower and more variable semantic coherence predicts psychosis onset (Corcoran 2018, E4).
- Psychosis over time: thought disorder relates to *lower* minimum semantic distance between utterances; hallucinations to *greater* semantic distance (Tang 2025, E2).

## Contradictions / context differences
- Coherence measures differ (LSA word windows, sentence embeddings, utterance distances). Their values and directions are not directly comparable.
- In Tang 2025, more thought disorder goes with *smaller* minimum distance between utterances. In Corcoran 2018, lower coherence (larger distance) predicts psychosis. Different constructs: state severity vs risk of conversion.

## Related
[temporal speech parameters](temporal-speech-parameters.md) · [borderline personality disorder](../conditions/borderline-personality-disorder.md)
