---
id: sources/2018-gosztolya-schizophrenia-temporal-parameters
type: source
title: "Identifying schizophrenia based on temporal parameters in spontaneous speech"
label: public
authors: Gosztolya G, Bagi A, Szalóki S, Szendi I, Hoffmann I
year: 2018
venue: "Interspeech 2018, Hyderabad, pp. 3408–3412 (pages as printed)"
link: https://doi.org/10.21437/Interspeech.2018-1079
pdf_licence: "[check] (no licence or copyright line printed)"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "Native Hungarian; 10 schizophrenia patients vs 8 age/sex-matched controls (Szeged, 2016–2017); previous-day monologue (~5 min), Roland R-05 recorder; 30-s overlapping segments; cross-sectional pilot"
status: draft
reviewed_by:
---

# Gosztolya et al. 2018 — S-GAP temporal parameters in schizophrenia (Hungarian pilot)

## Question
Can the S-GAP temporal parameter set, developed for MCI, separate schizophrenia (SCH) from healthy controls (HC)?

## Data
- 10 SCH randomly selected from a clinical research database; 8 HC matched on age and sex (both 50% male). Mean age 39.9 (SCH) vs 40.2 (HC).
- Education and age did not differ; MMSE differed (p = 0.028), SCH losing points mainly on word recall.

## Methods
- Previous-day monologue (~5 min). Eight parameters (Table 1 of the paper), with pause parameters for silent, filled and all pauses → 18.
- ASR: BEA ≈7 h, DNN 3 × 1000 ReLU, phone bigram, non-verbal labels (filled pauses, breath, laughter, cough, gasp).
- Recordings split into 30-s segments with 10-s overlap (96 segments: 68 SCH, 28 HC). nu-SVM, leave-one-speaker-out with nested CV for C. Segment-level metrics plus speaker-normalised confusion matrices.

## Claims (evidence)
- Segment level, all 18 parameters: accuracy 70.8%, F1 81.3, **AUC 0.514**. Best subsets: all-pause-related (accuracy 79.2%, AUC 0.726) and tempo + silence (80.2%, AUC 0.641).
- Speaker level: all parameters 60.8% accuracy; all-pause-related 77.2%; tempo + all pauses 76.5%.
- Silence-related subsets beat filler-related subsets; subsets combining both pause types were the most useful.
- SCH recordings were longer than HC recordings.

## Hypotheses / authors' interpretations
- Longer recordings may reflect circumstantiality or thought rush; more silent pauses may reflect disorganised thought.

## Limitations (stated by the authors)
- Very small sample (18 speakers); described as a pilot.

## Contradictions / context differences
- **Silent vs filled pauses:** silence-related features were more useful than filler-related ones here, unlike Hungarian MCI in [Gosztolya 2021](2021-gosztolya-cross-lingual-mci.md). Conditions differ.
- The full 18-parameter set gives segment-level AUC near chance (0.514) while accuracy and F1 look high. With 68 vs 28 segments, accuracy and F1 partly reflect class imbalance.

## Links
- Condition: [schizophrenia](../conditions/schizophrenia.md)
- Method: [S-GAP Test](../methods/s-gap-test.md)
- Concepts: [temporal speech parameters](../concepts/temporal-speech-parameters.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md)
- Dataset: [BEA](../datasets/bea.md)

## [check] items
1. Group comparison reported as t-tests with df = 18 for 18 speakers.
2. Licence/copyright line (not printed).
3. Overlap with the 26 SCH speakers of [Gosztolya 2020](2020-gosztolya-schizophrenia-vs-bipolar-temporal.md) (overlapping recording periods).
