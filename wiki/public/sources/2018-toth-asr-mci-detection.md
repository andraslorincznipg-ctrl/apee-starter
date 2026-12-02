---
id: sources/2018-toth-asr-mci-detection
type: source
title: "A speech recognition-based solution for the automatic detection of mild cognitive impairment from spontaneous speech"
label: public
authors: Tóth L, Hoffmann I, Gosztolya G, Vincze V, Szatlóczki G, Bánréti Z, Pákáski M, Kálmán J
year: 2018
venue: "Current Alzheimer Research 15 (issue/pages [check])"
link: https://doi.org/10.2174/1567205014666171121114930
pdf_licence: "© 2018 Bentham Science Publishers"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "Native Hungarian, Szeged; MCI vs healthy controls; film immediate recall, previous day, film delayed recall; digital voice recorder + tie-clip mic, 16 kHz; cross-sectional"
status: draft
reviewed_by:
---

# Tóth et al. 2018 — ASR-based MCI detection from spontaneous speech (Hungarian)

## Question
Can temporal speech features, first measured manually and then extracted by a dedicated
phone-level ASR, separate MCI patients from healthy controls?

## Data
- Body text: 84 participants, 48 MCI and 36 healthy controls (NC); abstract: 38 controls and 48 MCI `[check]`.
- Groups did not differ in sex or education; **MCI older** (73.1 vs 64.1 y, t-test p = 0.0322).
- MMSE MCI 26.97 (25–28), NC 29.17 (28–30); ADAS-Cog and Clock Drawing also given. Depression assessed with GDS.
- Tasks: (1) immediate recall of a one-minute animated film, (2) previous day, (3) delayed recall of a second film after a one-minute distraction.
- Recording: Olympus WS-750M recorder, tie-clip mic, wma → 16-bit PCM 16 kHz.

## Methods
- **Manual:** Praat segmentation and labelling; hesitation = absence of speech > 30 ms. Eight parameters (duration, speech rate, articulation rate, five pause parameters); the five computed for silent, filled and all pauses → 18 per task, 54 per subject.
- **ASR:** phone recogniser trained on ≈7 h of BEA (mostly elderly speakers), annotation extended with filled pauses, breath intakes/exhales, laughter, gasps, coughs; convolutional DNN acoustic model; phone bigram LM including non-verbal labels.
- **Statistics:** one-tailed unequal-variance t-tests per feature and task, no correction.
- **Classification:** Weka Naive Bayes, linear SVM, Random Forest; leave-one-out; meta-parameters chosen for the highest F-measure. Second run with only the 26 features significant in the t-tests.

## Claims (evidence)
- Duration, total length of silent pauses and total length of pauses differed in all three tasks.
- Speech rate, articulation rate and pause/duration ratio differed in tasks 1 and 3 but **not in task 2 (previous day)**.
- Number of filled pauses and filled pause/duration differed only in task 2.
- All features: best accuracy 71.4% for both manual (SVM) and automatic (Random Forest) features; F1 75.0 vs 76.0; best AUC 0.708 (manual) vs 0.699 (automatic).
- Significant features only: best F1 **78.8** (automatic, Random Forest; accuracy 75.0%, sensitivity 81.3%, specificity 66.7%).

## Hypotheses / authors' interpretations
- Temporal features can be regarded as acoustic biomarkers of MCI.
- Fully automatic extraction is viable for an internet-based or self-test screening application.

## Limitations (stated by the authors)
- Very small dataset for machine learning; no separate test set.

## Contradictions / context differences
- Speech and articulation rate did not separate MCI from NC in the previous-day task here, matching the Hungarian trend-only result of [Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md) on a different (phone-call) cohort.
- ASR differs from later S-GAP versions (7 h BEA, CNN, 16 kHz); see [S-GAP Test](../methods/s-gap-test.md).
- Overlap of participants with the [Szeged MCI–mAD database](../datasets/szeged-mci-mad-database.md) is not stated `[check]`.

## Links
- Method: [S-GAP Test](../methods/s-gap-test.md)
- Concepts: [temporal speech parameters](../concepts/temporal-speech-parameters.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md), [speech elicitation tasks](../concepts/speech-elicitation-tasks.md)
- Condition: [mild cognitive impairment](../conditions/mild-cognitive-impairment.md)
- Dataset: [BEA](../datasets/bea.md)

## [check] items
1. Number of controls: 38 (abstract) vs 36 (body, 84 total).
2. Specificity is defined in the text as "false positives per true positives plus false negatives".
3. The text refers to AUC values "in Table 1"; AUCs appear in Table 4.
4. Issue and pages of the published version ([Imre 2019](2019-imre-t2dm-mci-temporal-speech.md) cites it as 15(2):130–138; secondary citation).
5. Overlap of participants with later Szeged cohorts.
