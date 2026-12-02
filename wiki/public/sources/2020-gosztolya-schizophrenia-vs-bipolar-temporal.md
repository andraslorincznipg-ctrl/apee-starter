---
id: sources/2020-gosztolya-schizophrenia-vs-bipolar-temporal
type: source
title: "Making a distinction between schizophrenia and bipolar disorder based on temporal parameters in spontaneous speech"
label: public
authors: Gosztolya G, Bagi A, Szalóki S, Szendi I, Hoffmann I
year: 2020
venue: "Interspeech 2020, Shanghai, pp. 4566–4570 (pages as printed)"
link: https://doi.org/10.21437/Interspeech.2020-49
pdf_licence: "Copyright © 2020 ISCA"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "Native Hungarian; 26 schizophrenia (S cluster 10, Z cluster 16) and 14 bipolar (BD-I 7, BD-II 7) patients, Szeged 2016–2019; no healthy controls; previous-day monologue; 30-s overlapping segments; cross-sectional"
status: draft
reviewed_by:
---

# Gosztolya et al. 2020 — schizophrenia vs bipolar disorder from S-GAP temporal parameters (Hungarian)

## Question
How similar are schizophrenia (SCH), bipolar disorder (BD) and their subgroups in temporal speech parameters, using classifiability as a similarity measure?

## Data
- 40 patients with DSM-5/ICD diagnoses, randomly selected from a clinical research database: SCH 26 (S 10, Z 16; clusters defined by Szendi et al. from executive tests and MRI), BD 14 (BD-I 7, BD-II 7).
- Previous-day monologue (~5 min), Roland R-05 recorder.

## Methods
- 15 parameters: articulation rate, speech tempo, duration, and pause occurrence rate, duration rate, frequency and average duration (silent, filled, all). Silent pause ≥ 30 ms. Only length-normalised attributes.
- ASR: BEA ≈7 h, DNN 3 × 1000 ReLU, phone bigram.
- 30-s segments with 5-s overlap (222 segments). nu-SVM, leave-one-speaker-out, upsampling. Accuracy, UAR, AUC. A 2-D map from pairwise UAR-based distances.

## Claims (evidence)
- SCH vs BD: accuracy 81.1%, UAR 82.9%, AUC 0.870.
- SCH-S vs SCH-Z: UAR 61.9%, AUC 0.634. BD-I vs BD-II: UAR 58.2%, AUC 0.488.
- SCH-S vs BD: UAR 75.9%, AUC 0.832. SCH-Z vs BD: UAR 58.2%, AUC 0.625.
- SCH-Z vs BD-I: UAR 50.0%, AUC 0.462 (indistinguishable). SCH-Z vs BD-II: UAR 90.6%, AUC 1.000.

## Hypotheses / authors' interpretations
- Results support the S/Z two-subgroup theory of schizophrenia; SCH-Z speaks similarly to BD-I.
- Classification performance is used as a measure of group similarity, not for screening.

## Limitations (stated by the authors)
- Low number of speakers; subgroups as small as 7.

## Contradictions / context differences
- **No healthy controls**, so differences cannot be attributed to illness versus normal variation.
- The text says there was "no significant difference" between BD subtypes yet "high UAR and AUC values for both cases" in Table 4. These statements are hard to reconcile `[check]`.
- Mood state of BD patients at recording (depressed, manic, euthymic) is not reported. Speech rate is expected to differ with mood state (as noted in the paper's introduction).

## Links
- Conditions: [schizophrenia](../conditions/schizophrenia.md), [bipolar disorder](../conditions/bipolar-disorder.md)
- Method: [S-GAP Test](../methods/s-gap-test.md)
- Concept: [temporal speech parameters](../concepts/temporal-speech-parameters.md)

## [check] items
1. Wording of the Table 4 interpretation for BD subtypes.
2. Whether reported metrics are segment-level or speaker-level.
3. Overlap of SCH speakers with [Gosztolya 2018](2018-gosztolya-schizophrenia-temporal-parameters.md).
