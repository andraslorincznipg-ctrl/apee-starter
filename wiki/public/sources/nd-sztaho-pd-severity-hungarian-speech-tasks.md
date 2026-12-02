---
id: sources/nd-sztaho-pd-severity-hungarian-speech-tasks
type: source
title: "Parkinson's disease severity estimation on Hungarian speech using various speech tasks"
label: public
authors: Sztahó D, Valálik I, Vicsi K
year: 2019
venue: "2019 International Conference on Speech Technology and Human-Computer Dialogue (SpeD), pp. 1–6"
link: https://doi.org/10.1109/SPED.2019.8906277
pdf_licence: "[check] (none printed)"
evidence_level: E4
version: 2
updated: 2026-11-27
validity_range: "Hungarian PD patients before DBS surgery (55: 28 M, 27 F; mean H-Y ≈ 2.7–2.9; age ≈ 64) and 33 healthy controls; sustained vowel, syllable repetition, words, sentences, read text, monologue; cross-sectional"
status: draft
reviewed_by:
---

# Sztahó et al. (n.d.) — PD classification and Hoehn–Yahr estimation across Hungarian speech tasks

## Question
How well do different speech tasks support PD vs HC classification and Hoehn–Yahr (H-Y) severity regression, and does a joint per-speaker decision help?

## Data
- 55 PD patients (pre-DBS-surgery recordings only) and 33 HC. Medication, smoking and speech-affecting illnesses recorded.

## Methods
- Acoustic features per task; SVM (c-SVC, SVR), k-NN, neural networks. Leave-one-subject-out CV. Joint decision by fusing task-level predictions per speaker. Age tested as an extra feature.

## Claims (evidence)
- Best binary accuracy (RBF c-SVC): sustained vowel 77.0%, syllables 78.2%, words 78.8%, sentences 72.6%, read text 83.5%, **monologue 89.3%**, joint decision 88.6%.
- Performance increased with sample duration. Males were classified more accurately than females.
- H-Y regression: Spearman ρ up to 0.787.
- Age did not help binary classification; joint decisions were equal or higher with age.

## Hypotheses / authors' interpretations
- The features are relevant for automatic diagnosis and severity estimation.

## Limitations
- Small, unbalanced (55 vs 33) sample.

## Contradictions / context differences
- **Best task:** monologue here vs read text in [Jenei 2024](2024-jenei-pd-multimodal-phd-booklet.md) (different features: acoustic set vs speaker embeddings; different datasets).
- The "Conclusions" section describes speech fluency measured with an "FBDS algorithm", which is not the method described in the body of the paper `[check]`.

## Links
- Condition: [Parkinson's disease](../conditions/parkinsons-disease.md)
- Concepts: [speech elicitation tasks](../concepts/speech-elicitation-tasks.md)
- Dataset: [Hungarian Parkinson's speech datasets](../datasets/hungarian-parkinsons-speech-datasets.md)

## [check] items
1. Conclusions text (FBDS) inconsistent with the methods.
