---
id: sources/2022-fodor-multimodal-sentiment-personality-transformers
type: source
title: "Multimodal sentiment and personality perception under speech: a comparison of transformer-based architectures"
label: public
authors: Fodor Á, Saboundji RR, Jacques Junior JCS, Escalera S, Gallardo D, Lőrincz A
year: 2022
venue: "PMLR 173:218–241 (Understanding Social Behavior in Dyadic and Small Group Interactions), 2022"
link: https://proceedings.mlr.press/v173/fodor22a.html
pdf_licence: "© 2022 Fodor, Saboundji, Jacques Junior, Escalera, Gallardo & Lőrincz"
evidence_level: E3
version: 2
updated: 2026-11-27
validity_range: "Public benchmarks: CMU-MOSI, CMU-MOSEI (sentiment) and ChaLearn First Impressions (perceived big-five from short YouTube clips); English; audio, visual (action units, appearance-invariant), text"
status: draft
reviewed_by:
---

# Fodor et al. 2022 — transformer architectures for multimodal sentiment and perceived personality

## Question
How do quadratic vs linear-attention multimodal transformers and self-supervised embedding fusion compare for sentiment estimation and perceived personality?

## Data
- CMU-MOSI and CMU-MOSEI (sentiment); ChaLearn First Impressions (FI) (perceived big-five).

## Methods
- Multimodal Transformer (MulT), linear-attention MulT (Lin-MulT), Self-Supervised Embedding Fusion Transformer (SSE-FT).
- Feature sets: out-of-the-box (OOB), WFR, and their fusion. Visual input encoded as facial action units to avoid appearance cues (background, skin tone, hair). Multi-task vs trait-wise training; cross-modal ablations; runtime and memory measurements.

## Claims (evidence)
- Architectures rank differently for sentiment and for personality perception.
- FI scores are tightly centred: a mean-prior baseline reaches ≈ 0.88 accuracy (1−MAE), so differences in the third digit matter. Reported models are ≈ 0.894–0.902 (1−MAE), with R² 0.14–0.25 in the ablation table.
- Fusing preprocessing methods gave the best results; this is feasible only with linear attention.
- Runtime on an RTX Titan: a 100-s sample took 61 ms (linear) vs 1400 ms (quadratic).

## Hypotheses / authors' interpretations
- Linear transformers enable real-time quantification of small changes in sentiment and perceived personality.

## Limitations
- Action units reduce but do not remove demographic bias.

## Contradictions / context differences
- On FI, accuracy-style metrics are close to the mean baseline; R² is more informative.

## Links
- Concepts: [perceived personality estimation](../concepts/perceived-personality-estimation.md)
- Related: [Fenech 2022](2022-fenech-perceived-personality-state-groups.md)

## [check] items
- None open.
