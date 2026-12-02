---
id: sources/2022-aldeneh-bipolar-mood-dialogue-features
type: source
title: "Identifying mood episodes using dialogue features from clinical interviews"
label: public
authors: Aldeneh Z, Jaiswal M, Picheny M, McInnis M, Mower Provost E
year: 2022
venue: "arXiv:1910.05115v2 [eess.AS], 24 Mar 2022 (preprint version; peer-reviewed venue not printed [check])"
link: https://arxiv.org/abs/1910.05115
pdf_licence: "[check] (none printed; arXiv)"
evidence_level: E3
version: 1
updated: 2026-11-26
validity_range: "US adults with bipolar I/II (PRIORI study, Univ. Michigan); weekly clinician assessment phone calls (HAMD, YMRS); patient cellphone and clinician landline channels; 47 patients, 641 calls (euthymic 317, depressed 268, manic 56)"
status: draft
reviewed_by:
---

# Aldeneh et al. 2022 — turn-taking (dialogue) features of mood episodes in bipolar disorder (English)

## Question
Do patient–clinician interaction patterns change with mood episodes, and do they add to prosodic (rhythm) features for detecting episodes?

## Data
- PRIORI: bipolar I/II participants used a study smartphone for up to 13 months. Weekly assessment calls with clinicians (HAMD, YMRS).
- Episodes: euthymic (YMRS ≤ 6 and HAMD ≤ 6), depressed (YMRS ≤ 6 and HAMD ≥ 10), manic (YMRS ≥ 10 and HAMD ≤ 6). Final set 155 h, 641 calls, 47 patients (34 F), 9 clinicians.
- Mixed-model analysis restricted to female clinicians: 525 calls, 46 patients, 5 clinicians.

## Methods
- Channels aligned by cross-correlation. COMBO-SAD voice activity detection; turns merged across silences < 500 ms.
- 20 dialogue features: floor control ratio, turn hold offset (pauses < 500 ms within turns), number of consecutive turns, turn switches per minute, turn switch offset (response latency), turn lengths, each as mean and SD, for patient and clinician.
- 70 rhythm features (Tilsen and Arvaniti algorithm).
- Linear mixed models with random intercepts for patient and clinician; FDR control.
- Classification: logistic regression, SVM, DNN; leave-one-speaker-out with inner 5-fold CV; per-fold feature selection by likelihood ratio test. Call duration excluded as a feature.

## Claims (evidence)
- **Depression:** calls 0.58 min longer; patient floor control +2.7%; more consecutive patient turns (more pauses > 500 ms); more variable response latency. Clinicians showed longer and more variable within-turn pauses and slightly shorter turns.
- **Mania:** patient floor control +8.3%; patient turns longer (+313 ms) and more variable; clinician turns shorter.
- Detection AUROC (average over test speakers):
  - depression: rhythm 0.72–0.74, dialogue 0.62–0.63, both 0.76;
  - mania: rhythm 0.65–0.68, dialogue 0.55–0.62, both 0.63–0.65.

## Hypotheses / authors' interpretations
- Mood changes interaction dynamics (entrainment). Dialogue features are complementary to prosody for depression but not, with this data, for mania (few manic calls).

## Limitations
- Few manic episodes; the analysis was restricted to female clinicians.

## Contradictions / context differences
- **Dialogue vs monologue:** these are two-party measures (response latency, floor control) on phone interviews, unlike the monologue-based S-GAP parameters. A 500 ms threshold separates within-turn pauses from turn boundaries here, vs 30 ms pause detection in S-GAP.
- Total call duration was "highly predictive" and was excluded. Speech quantity is a strong but non-specific signal (compare utterance length in [Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md)).

## Links
- Condition: [bipolar disorder](../conditions/bipolar-disorder.md)
- Concepts: [dialogue and turn-taking features](../concepts/dialogue-and-turn-taking-features.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md)

## [check] items
1. Peer-reviewed venue of the article (the PDF is arXiv v2).
2. Licence.
