---
id: sources/2023-fodor-blinklinmult-eye-blink-detection
type: source
title: "BlinkLinMulT: transformer-based eye blink detection"
label: public
authors: Fodor Á, Fenech K, Lőrincz A
year: 2023
venue: J. Imaging 2023, 9, 196
link: https://doi.org/10.3390/jimaging9100196
pdf_licence: "CC BY 4.0"
evidence_level: E3
version: 1
updated: 2026-11-26
validity_range: "Public eye/blink benchmarks (CEW, ZJU, MRL Eye, RT-BENE, EyeBlink8, Researcher's Night, TalkingFace); non-clinical; video"
status: draft
reviewed_by:
---

# Fodor et al. 2023 — BlinkLinMulT: transformer-based blink detection

## Question
Can a linear-attention multimodal transformer detect blinks and eye states more robustly than frame-wise classifiers?

## Methods
- LinMulT fusing RGB eye-patch texture, iris and eye landmarks, and head-pose angles over time. Trained on a union of datasets; cross-dataset evaluation; feature ablations. Class-weighted loss.

## Claims (evidence)
- State-of-the-art performance and generalisation across seven public datasets (as reported). Training on the union of datasets improved results on each.
- Image-level eye-state backbones on one benchmark reached F1 ≈ 0.990–0.996. Using motion dynamics outperformed frame-wise evaluation.

## Limitations
- Not evaluated on clinical populations.

## Contradictions / context differences
- Non-clinical method paper. Used as the blink component in the ADOS-2 framework of [Dos Santos Melício 2025](2025-melicio-ados2-multimodal-behavior-analysis.md).

## Links
- Concept: [perceived personality estimation](../concepts/perceived-personality-estimation.md) (shared LinMulT architecture)
