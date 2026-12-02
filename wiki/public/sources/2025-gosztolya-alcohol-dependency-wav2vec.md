---
id: sources/2025-gosztolya-alcohol-dependency-wav2vec
type: source
title: "Automatic assessment of signs of alcohol dependency syndrome from spontaneous speech"
label: public
authors: Gosztolya G, Lázár AB, Hoffmann I, Bagi O, Farkas FF, Gajdics J, Tóth L, Kálmán J
year: 2025
venue: "SPECOM 2024, LNAI 15300, pp. 18–29 (Springer, 2025)"
link: https://doi.org/10.1007/978-3-031-78014-1_2
pdf_licence: "© The Author(s), under exclusive license to Springer Nature Switzerland AG 2025"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "Hungarian inpatients with alcohol dependency syndrome (F10.20, MMSE ≥ 28, 8th day of abstinence, Szeged, Jul 2022 – Jun 2023) vs 35 matched controls; previous-day and alcohol-related monologues; dictaphone, 16 kHz; cross-sectional"
status: draft
reviewed_by:
---

# Gosztolya et al. 2025 — alcohol dependency syndrome from wav2vec 2.0 and pause features (Hungarian)

## Question
Can alcohol dependency syndrome (ADS) be detected from spontaneous speech, using self-supervised embeddings and simple pause features?

## Data
- 35 ADS inpatients and 35 demographically matched healthy controls (HC). Excluded: withdrawal (CIWA > 7), MMSE < 28.
- Two tasks: previous day (neutral) and an alcohol-related narrative. Mean duration ≈ 77–86 s; HC slightly longer, ADS more variable.

## Methods
- **Features:** wav2vec2-large-xlsr53-hungarian (XLSR-53 fine-tuned on 8 h Hungarian Common Voice 6.1). Mean and SD of the last convolutional layer (1024 features) or the last transformer layer (2048).
- **Pauses:** phone-level HMM/DNN ASR trained on 240 h of noise-augmented Hungarian speech. Silent (≥ 30 ms) and filled pauses; **breath intakes, sighs and gasps were merged with silent pauses**. Three features: silent, filled and total pause duration ÷ utterance duration.
- nu-SVM linear, 35 folds (one ADS + one HC each), nested CV for C, 5 repetitions. EER and AUC.

## Claims (evidence)
- ADS vs HC with embeddings: EER 9.1–20.0%, AUC 0.885–0.982 (best: fine-tuned layer on the alcohol-related task, AUC 0.982).
- Task vs task: hard to separate in ADS (AUC 0.58–0.61), easy in HC (AUC 0.89).
- ADS produced more pauses than HC for both types and tasks; the filled-pause difference was small.
- Three pause features alone: AUC 0.826 (previous day), 0.730 (alcohol-related); they could not separate the two tasks (AUC < 0.5).

## Hypotheses / authors' interpretations
- ADS changes speech in general ways (tone, pronunciation, pausing, rate) rather than task-specific ones.
- Embeddings capture properties beyond pause amount.

## Limitations (stated by the authors)
- The Hungarian wav2vec model was fine-tuned on only 8 h; only the last layer was used; embeddings are not interpretable.

## Contradictions / context differences
- **Pause categories:** breath, sigh and gasp are merged into *silent* pauses here. [Felletár 2025](2025-felletar-bpd-coherence-temporal.md) uses the same 240-h ASR, but its recogniser labels breath intakes and sighs as their own classes.
- **Filled pauses in ADS:** "quite small" difference here vs significantly higher filled-pause occurrence and duration rates in [Farkas 2024](2024-farkas-alcohol-dependence-sgap-abstract.md) (same department; possibly overlapping patients `[check]`).

## Links
- Condition: [alcohol use disorder](../conditions/alcohol-use-disorder.md)
- Concepts: [silent and filled pauses](../concepts/silent-and-filled-pauses.md), [self-supervised speech embeddings](../concepts/self-supervised-speech-embeddings.md)
- Method: [S-GAP Test](../methods/s-gap-test.md)

## [check] items
1. Overlap of participants with Farkas 2024.
