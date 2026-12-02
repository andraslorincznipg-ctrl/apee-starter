---
id: sources/2022-sztaho-pd-fragmentation-encodings
type: source
title: "The effect of speech fragmentation and audio encodings on automatic Parkinson's disease recognition"
label: public
authors: Sztahó D, Jenei AZ, Valálik I, Vicsi K
year: 2022
venue: J. Biomedical Science and Engineering 15(1):6–25
link: https://doi.org/10.4236/jbise.2022.151002
pdf_licence: "CC BY 4.0 (Copyright © 2022 by author(s) and Scientific Research Publishing Inc.)"
evidence_level: E3
version: 1
updated: 2026-11-26
validity_range: "Hungarian Parkinson's Speech Dataset (HPSD): 85 PD (Semmelweis Univ., Virányos Clinic) + 85 healthy controls reading 'The North Wind and the Sun'; clip-on mic, 16 kHz, quiet office; telephone codecs simulated; cross-sectional"
status: draft
reviewed_by:
---

# Sztahó et al. 2022 — recording length and telephone codecs in automatic PD recognition (Hungarian)

## Question
How do recording fragmentation (paragraph, sentence, 3-s chunks) and telephone codecs (PCM, GSM-FR, G.723.1 at 8 kHz) affect PD recognition with different classifiers?

## Data
- HPSD: 85 PD and 85 HC recordings of a read tale; 86 male (mean age 57.5), 84 female (58.2); PD mean Hoehn–Yahr ≈ 2.6–2.7. HC self-reported no known disease.

## Methods
- Fragments: whole paragraph, three-sentence fragments, 3-s chunks. Encodings: PCM, GSM-FR, G.723.1 (8 kHz); 16 kHz PCM baseline.
- Classifiers: SVM (linear, RBF), LSTM, i-vector (100-dim), x-vector. Speaker-wise CV splits; default hyperparameters (no tuning, no development set). Majority voting over segments.

## Claims (evidence)
- 16 kHz baseline, linear SVM: accuracy 85.3%, F1 85.4 (paragraph).
- 8 kHz: best accuracy 89.4% (RBF-SVM, paragraph train/test); 90.0% (i-vector, sentence train / paragraph test).
- Codecs decreased performance, but only by 2–3% at best. i-vectors gave the highest accuracy and F1 overall.
- Fragmentation gave no clear winner; LSTM degraded by up to 15% on shorter test segments, i-vector by 1–2%. Majority voting gave slight gains.

## Hypotheses / authors' interpretations
- Telephone-quality recordings are usable for PD detection; shorter recordings may suffice for some models.

## Limitations
- None stated beyond the sample size; HC health was self-reported.

## Contradictions / context differences
- Read speech, not spontaneous monologue: not directly comparable with S-GAP temporal parameters.
- The reported robustness to 8 kHz codecs is in line with the 8 kHz phone-call S-GAP protocol ([Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md)), for different features and conditions.

## Links
- Condition: [Parkinson's disease](../conditions/parkinsons-disease.md)
- Concepts: [recording quality and channel effects](../concepts/recording-quality-and-channel-effects.md)
- Dataset: [Hungarian Parkinson's speech datasets](../datasets/hungarian-parkinsons-speech-datasets.md)
