---
id: sources/2019-gosztolya-mci-mad-asr-linguistic
type: source
title: "Identifying Mild Cognitive Impairment and mild Alzheimer's disease based on spontaneous speech using ASR and linguistic features"
label: public
authors: Gosztolya G, Vincze V, Tóth L, Pákáski M, Kálmán J, Hoffmann I
year: 2019
venue: Computer Speech & Language 53 (2019) 181–197
link: https://doi.org/10.1016/j.csl.2018.07.007
pdf_licence: "© 2018 Elsevier Ltd. All rights reserved."
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "Native Hungarian, Szeged Memory Clinic; 25 HC / 25 MCI / 25 mild AD matched on age, sex, education; film immediate recall, previous day, film delayed recall; manual transcripts for linguistic features; cross-sectional"
status: draft
reviewed_by:
---

# Gosztolya et al. 2019 — MCI and mild AD from ASR-based acoustic and linguistic features (Hungarian)

## Question
Can automatically extracted temporal features, transcript-based linguistic features, and their
fusion separate healthy controls, MCI and mild AD (mAD)?

## Data
- [Szeged MCI–mAD database](../datasets/szeged-mci-mad-database.md): 75 speakers (25 per group), 225 recordings, three tasks.
- Groups matched for age, sex, education (ANOVA p = .105 / .118); MMSE, CDT, ADAS-Cog differ (p ≤ .001).
- Diagnosis supported by CT, MRI and cognitive tests. Excluded: drug/alcohol use, cognition-affecting medication, head injury, depression, psychosis, visual/auditory deficits.

## Methods
- **Acoustic:** eight Hoffmann et al. (2010) markers (Table 5 of the paper), hesitation > 30 ms, computed manually (Praat) and automatically. The "extended" automatic set adds normalised pause counts, pause-length mean/SD, and four statistics for phones [m], [n], [ø], which the ASR often confuses with filled pauses → 81 features.
- **ASR:** HTK, DNN 3 × 1000 ReLU on 39 MFCC + Δ + ΔΔ, 15-frame window; ≈7 h of BEA (mainly elderly), annotation extended with filled pauses, breath intakes/exhales, laughter, coughs, gasps; phone bigram LM.
- **Linguistic** (manual transcripts, magyarlanc): morphological, spontaneous-speech-based (pauses, hesitations, lengthened sounds), semantic (uncertainty words, memory-activity phrases, negation, film-related words), demographic.
- **Classification:** linear SVM (Weka SMO); 5-fold stratified CV with nested CV for C. Late fusion by weighted mean of posteriors.

## Claims (evidence)
- Demographics alone: 3-class accuracy 40%.
- Acoustic, 3-class accuracy: manual 61.3%; automatic basic 50.7%; automatic extended 58.7%.
- Acoustic extended, 2-class accuracy: HC vs MCI+mAD 74.7%, HC vs MCI 78.0%, HC vs mAD 82.0%, MCI vs mAD 76.0%.
- Linguistic (all), 3-class accuracy 60.0%; 2-class HC vs MCI+mAD 80.0%.
- Fusion (extended acoustic + all linguistic): **3-class accuracy 69.3%**; 2-class HC vs MCI+mAD 81.3% (F1 85.7), HC vs MCI 80.0%, HC vs mAD 86.0%, MCI vs mAD 80.0%.
- Acoustic + semantic features only performed almost as well; morphological features were the least useful.

## Hypotheses / authors' interpretations
- Semantic keyword features (uncertainty, memory-activity phrases) could be detected without full transcription using spoken term detection.
- Prolonged [m], [n] and [ø] in ASR output indicate misrecognised filled pauses.

## Limitations (stated by the authors)
- 75 subjects is an extremely small dataset; no separate test set.
- Linguistic features rely on manual transcripts.

## Contradictions / context differences
- **Hesitation rate** (Table 5) is defined as utterance length ÷ total pause duration, the inverse of the pause-duration ratio used in later S-GAP papers.
- **Articulation rate** is defined as phones per second "during speech (excluding hesitations)", unlike the ÷ total-length formula printed in [Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md); see [temporal speech parameters](../concepts/temporal-speech-parameters.md#contradictions--context-differences).
- Same 75-speaker cohort as [Vincze 2020](2020-vincze-telltale-silence-mci-mad.md) and [Vincze 2022](2022-vincze-linguistic-parameters-mci-ad.md); these papers are not independent samples.

## Links
- Method: [S-GAP Test](../methods/s-gap-test.md)
- Concepts: [temporal speech parameters](../concepts/temporal-speech-parameters.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md), [linguistic features of spontaneous speech](../concepts/linguistic-features-of-spontaneous-speech.md)
- Conditions: [mild cognitive impairment](../conditions/mild-cognitive-impairment.md), [Alzheimer's disease](../conditions/alzheimers-disease.md)
- Datasets: [Szeged MCI–mAD database](../datasets/szeged-mci-mad-database.md), [BEA](../datasets/bea.md)

## [check] items
1. The ANOVA is reported as F(2;74) for 75 subjects (3 groups would give F(2;72)).
2. Hesitation rate formula (utterance length ÷ pause duration).
