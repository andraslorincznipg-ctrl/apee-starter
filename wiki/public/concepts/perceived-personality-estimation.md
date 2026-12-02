---
id: concepts/perceived-personality-estimation
type: concept
title: Perceived personality estimation (personality perception)
label: public
sources:
  - path: wiki/public/sources/2022-fenech-perceived-personality-state-groups.md
  - path: wiki/public/sources/2022-fodor-multimodal-sentiment-personality-transformers.md
  - path: wiki/public/sources/2023-fodor-blinklinmult-eye-blink-detection.md
  - path: wiki/public/sources/nd-chalearn-first-impressions-v2-page.md
evidence_level: n/a
version: 2
updated: 2026-11-27
validity_range: "As reported in the listed sources (English benchmarks and interaction corpora; non-clinical)"
status: draft
reviewed_by:
---

# Perceived personality estimation

## Definitions
- **Personality recognition** estimates *self-reported* traits. **Personality perception** estimates *other-reported* (observer) traits, e.g. big-five first impressions ([Fenech 2022](../sources/2022-fenech-perceived-personality-state-groups.md)).
- **Perceived personality state:** perception from thin slices of behaviour, which can vary with task and group.

## Methods
- Multimodal transformers (MulT, linear-attention Lin-MulT, SSE-FT) on audio, visual (facial action units) and text ([Fodor 2022](../sources/2022-fodor-multimodal-sentiment-personality-transformers.md)). Lin-MulT also underlies [BlinkLinMulT](../sources/2023-fodor-blinklinmult-eye-blink-detection.md).

## Evidence
- Human raters agree moderately (ICC(2,k) 0.43–0.81 by trait). The model's error is equivalent to at least half of the individual raters for big-five traits (Fenech 2022, MULTISIMO).
- Perceived personality clusters within collaborating groups (ELEA, AMI; one UDIVA task), not for self-report (ELEA). Group-average perceived traits predict group performance better than self-report (Fenech 2022).
- On ChaLearn First Impressions, labels are tightly centred: a mean predictor gives ≈ 0.88 (1−MAE), so model gains are small in absolute terms (Fodor 2022).
- First Impressions V2 labels are AMT *apparent* traits (plus a job-interview variable) on 10,000 English vlog clips; V2 adds transcripts and demographic labels ([dataset](../datasets/first-impressions-v2.md), E5).

## Open questions
- Validity in clinical populations and other languages is not addressed in the ingested sources.

## Related
[self-supervised speech embeddings](self-supervised-speech-embeddings.md) · [dialogue and turn-taking features](dialogue-and-turn-taking-features.md)
