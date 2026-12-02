---
id: sources/2022-vincze-linguistic-parameters-mci-ad
type: source
title: "Linguistic parameters of spontaneous speech for identifying mild cognitive impairment and Alzheimer disease"
label: public
authors: Vincze V, Szabó MK, Hoffmann I, Tóth L, Pákáski M, Kálmán J, Gosztolya G
year: 2022
venue: "Computational Linguistics 48(1) (pages [check])"
link: https://doi.org/10.1162/coli_a_00428
pdf_licence: "CC BY-NC-ND 4.0 (© 2022 Association for Computational Linguistics)"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "Native Hungarian, Szeged; 25 HC / 25 MCI / 25 mild AD; film immediate recall, previous day, film delayed recall; manual transcripts analysed with magyarlanc; cross-sectional"
status: draft
reviewed_by:
---

# Vincze et al. 2022 — linguistic (transcript) features for MCI and mild AD (Hungarian)

## Question
Which morphological, syntactic, semantic and pragmatic features of transcripts separate HC, MCI and mild AD, and in which task?

## Data
- [Szeged MCI–mAD database](../datasets/szeged-mci-mad-database.md), as in [Gosztolya 2019](2019-gosztolya-mci-mad-asr-linguistic.md): 75 speakers, 225 recordings. Diagnosis by consensus of a psychiatrist, neurologist and psychologist; disputed cases excluded.
- The recordings may not be shared under the ethics agreement.
- Pairwise t-tests (Table 3 of the paper): education differs HC vs MCI (p = 0.0115); age (p = 0.0202) and education (p = 0.0083) differ HC vs MCI+mAD.

## Methods
- Transcripts processed with magyarlanc. 109 features per transcript × 3 tasks + 3 demographic = 330: statistical (7), speech-based (6: filled and silent pauses, hesitations, pauses after articles, lengthened sounds), part-of-speech (17), deep morphological (18), syntactic (10), semantic (47: uncertainty, sentiment, emotion, memory activity, others), pragmatic (speech acts, discourse markers).
- Pairwise t-tests per feature, task and group pair.
- Linear SVM (libSVM), 5-fold stratified CV. Second run with only the features significant at p < .05 for any group pair.

## Claims (evidence)
- All features: 3-class accuracy 68–70%; 2-class (HC vs MCI+mAD) accuracy 77.3–80%, F1 84–86; AUC for HC 0.845–0.847, mean AUC 0.822–0.823.
- Significant features only: mean AUC 0.847; HC AUC 0.889–0.891.
- Almost all features differ HC vs MCI+mAD (only 9 of 109 never significant).
- Speech-based features (pauses, hesitations) separated HC from MCI but showed **no MCI–mAD differences**. Statistical and syntactic features mostly separated MCI from mAD.
- Uncertainty words and discourse markers increase with disease; sentiment/emotion features were mostly not effective.
- The previous-day task best separated HC from MCI; delayed recall best separated MCI from mAD.

## Hypotheses / authors' interpretations
- Speech-based features are affected early, which makes them candidates for early detection.
- MCI patients use more memory-activity phrases and function words, reflecting word-finding difficulty.
- Combining transcript and ASR features should improve accuracy.

## Limitations (stated by the authors)
- The day of the visit may influence semantic content in the previous-day task.
- Dataset to be extended with new transcripts.

## Contradictions / context differences
- **"Matched" groups:** the text says groups were matched for age, sex and education, but Table 3 shows significant education and age differences for some group pairs.
- **MCI vs mAD:** speech-based features show no MCI–mAD difference here; temporal parameters on the same cohort did in [Vincze 2020](2020-vincze-telltale-silence-mci-mad.md).
- **Best task:** consistent with Vincze 2020 (previous day best for HC vs MCI).

## Links
- Concepts: [linguistic features of spontaneous speech](../concepts/linguistic-features-of-spontaneous-speech.md), [speech elicitation tasks](../concepts/speech-elicitation-tasks.md)
- Conditions: [mild cognitive impairment](../conditions/mild-cognitive-impairment.md), [Alzheimer's disease](../conditions/alzheimers-disease.md)
- Dataset: [Szeged MCI–mAD database](../datasets/szeged-mci-mad-database.md)

## [check] items
1. Page range (the PDF's printed page numbers, 44–70, differ from the article path ".../48/1/119/...").
2. The DOI suffix is printed with spaces in the extracted text ("COLI a 00428"); the download path shows `coli_a_00428`.
3. Whether the significance-based feature selection used all data or only training folds.
