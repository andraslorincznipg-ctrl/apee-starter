---
id: sources/2025-nylander-ms-fatigue-speech-tasks
type: source
title: "From \"invisible\" to \"audible\": features extracted during simple speech tasks classify patient-reported fatigue in multiple sclerosis"
label: public
authors: Nylander A, Sisodia N, Henderson K, Wijangco J, Koshal K, Poole S, Dias M, Linz N, Tröger J, König A, Hayward-Koennecke H, Pedotti R, Brown E, Halabi C, Staffaroni A, Bove R
year: 2025
venue: Multiple Sclerosis Journal 31(2):231–241
link: https://doi.org/10.1177/13524585241303855
pdf_licence: "© The Author(s), 2024 (SAGE; reuse per publisher guidelines)"
evidence_level: E3
version: 1
updated: 2026-11-26
validity_range: "English-speaking PwMS at UCSF (mean age 49.8, 71% female, 85% relapsing onset, median EDSS 2.5); Grandfather Passage reading, image description, 'morning routine' narrative; MFIS fatigue; training n = 84, later-enrolled test n = 30; cross-sectional"
status: draft
reviewed_by:
---

# Nylander et al. 2025 — speech features classify patient-reported fatigue in MS (English)

## Question
Do automatically extracted speech features capture fatigue (MFIS) in people with MS?

## Data
- Training set 84 PwMS; test set 30 subsequently enrolled PwMS with similar characteristics. Mean MFIS 27.6 (SD 19.4); 29.8% above 38 ("fatigued").

## Methods
- Tasks: scripted Grandfather Passage, image description, spontaneous "morning routine". ki:elements SIGMA pipeline (transcription and features).
- Correlations with MFIS; LASSO with leave-one-out CV for feature selection; logistic regression for MFIS > 38; sensitivity analyses adjusting for EDSS, processing speed (SDMT) and depression (HADS-D).

## Claims (evidence)
- MFIS correlated moderately with pitch features (R 0.26–0.32 across tasks), mean pause duration (R 0.30–0.33), pause-duration SD (R 0.30–0.32) and utterance duration (R 0.23–0.31). Articulation (MFCC, Hammarberg index) and loudness features also correlated.
- Multi-task model: AUC 0.95 (training), **AUC 0.93 (test set)**; R² 0.59 / 0.54.
- Adjusting for EDSS, processing speed and depression did not change model accuracy.
- Many fatigue-correlated features also correlated with HADS-D and EDSS, and inversely with SDMT.

## Hypotheses / authors' interpretations
- Fatigue can be assessed with simple, low-burden speech tasks.

## Limitations (stated by the authors)
- Single quaternary site; low disability and fatigue overall; task order not counterbalanced (fatigability may build up); no brainstem/cerebellar subscores; cross-sectional.

## Contradictions / context differences
- **EDSS adjustment:** here adjustment did not affect accuracy. In [Dias 2024](2024-dias-ms-fatigue-speech.md) (same SIGMA pipeline, German), only speech ratio survived EDSS control and pause-duration correlations did not. Different fatigue scales (MFIS vs FSMC), languages and samples (PwMS only here vs PwMS + HC there).
- **Accuracy:** AUC 0.93–0.95 here vs 0.68–0.74 in Dias 2024.

## Links
- Condition: [multiple sclerosis](../conditions/multiple-sclerosis.md)
- Concepts: [silent and filled pauses](../concepts/silent-and-filled-pauses.md), [temporal speech parameters](../concepts/temporal-speech-parameters.md)
