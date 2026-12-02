---
id: sources/2024-jenei-pd-multimodal-phd-booklet
type: source
title: "Multimodal approach of Parkinson's disease recognition using speech, drawing, and movement data (Ph.D. booklet)"
label: public
authors: "Jenei AZ (supervisor: Sztahó D)"
year: 2024
venue: "Ph.D. thesis booklet, Doctoral School of Informatics, Budapest University of Technology and Economics, 2024"
link: https://repozitorium.omikk.bme.hu/items/60e9e745-8001-437d-a1f9-95c73148c918
pdf_licence: "[check] (none printed)"
evidence_level: E4
version: 2
updated: 2026-11-27
validity_range: "Hungarian datasets HunParkSpeech(-2) (e.g. 39 PD / 39 HC, median age 68) and HunParkMulti (speech, spiral/line drawing, UPDRS motion tasks); cross-sectional; summary of thesis statements"
status: draft
reviewed_by:
---

# Jenei 2024 — multimodal PD recognition: speech, drawing and movement (Hungarian PhD booklet)

**Type:** thesis booklet summarising thesis statements and their underlying publications. It is not itself a peer-reviewed article.

## Question
Which speech tasks and representations, and which fusion of speech, drawing and movement data, best classify Parkinson's disease?

## Data
- HunParkSpeech-2: 39 PD / 39 HC (18 M, 21 F each; median age 68; PD Hoehn–Yahr 2.6 ± 1.2).
- HunParkMulti: speech, Archimedean spiral and line drawings (tablet), and accelerometry during UPDRS motor tasks (sizes in the thesis).

## Methods
- Speaker embeddings (x-vector, ECAPA) with linear SVM, leave-one-out CV across speech tasks. Codec and length analyses (as in [Sztahó 2022](2022-sztaho-pd-fragmentation-encodings.md)).
- Drawing: images (MobileNet features) and time series. Motion: recurrence-plot images vs time-series features. Top-100 feature selection, SVM/RF/k-NN in nested CV. Post-model (soft, hard, classifier-based) fusion.

## Claims (evidence)
- Read scripted text gave the best speech-based PD classification; short tasks (sustained vowel) were near chance (≈ 50% balanced accuracy, ECAPA) or modest (61.5%, x-vector).
- Motion: time-series features beat image representations by ≈ 6.1% balanced accuracy (67.5–69.8% vs 60.7–63.9%).
- Fusing spiral drawing with motion improved over either alone. **Scripted speech alone performed as well as** (not significantly different from) the drawing + motion fusion.

## Hypotheses / authors' interpretations
- A multimodal decision-support tool could help detect slight motor symptoms.

## Limitations
- Not stated in the booklet beyond dataset size.

## Contradictions / context differences
- Task length matters for embeddings: short tasks underperform, consistent with LSTM degradation on short segments in Sztahó 2022.

## Links
- Condition: [Parkinson's disease](../conditions/parkinsons-disease.md)
- Concepts: [wearable and movement sensing](../concepts/wearable-and-movement-sensing.md), [self-supervised speech embeddings](../concepts/self-supervised-speech-embeddings.md)
- Dataset: [Hungarian Parkinson's speech datasets](../datasets/hungarian-parkinsons-speech-datasets.md)

## [check] items
1. Relationship between HPSD, HunParkSpeech, HunParkSpeech-2 and HunParkMulti (overlapping speakers?).
