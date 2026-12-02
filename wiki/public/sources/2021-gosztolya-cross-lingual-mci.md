---
id: sources/2021-gosztolya-cross-lingual-mci
type: source
title: "Cross-lingual detection of mild cognitive impairment based on temporal parameters of spontaneous speech"
label: public
authors: Gosztolya G, Balogh R, Imre N, Egas-López JV, Hoffmann I, Vincze V, Tóth L, Devanand DP, Pákáski M, Kálmán J
year: 2021
venue: Computer Speech & Language 69 (2021) 101215
link: https://doi.org/10.1016/j.csl.2021.101215
pdf_licence: "© 2021 Published by Elsevier Ltd."
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "English (New York) and Hungarian (Szeged) speakers ≥60 y; 19 HC / 14 MCI and 20 HC / 13 MCI; previous-day monologue over a phone call, 8 kHz; English (TED-LIUM) and Hungarian (BEA) phone ASR; cross-sectional"
status: draft
reviewed_by:
---

# Gosztolya et al. 2021 — cross-lingual MCI detection with S-GAP temporal parameters

## Question
Can the temporal parameters be extracted with an ASR trained on a *different* language without losing MCI-detection performance?

## Data
- Same 66 participants and phone-call protocol as [Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md) ([Szeged–Columbia EN/HU MCI cohort](../datasets/szeged-columbia-en-hu-mci-cohort.md)): English 19 HC / 14 MCI, Hungarian 20 HC / 13 MCI.
- 8 kHz call recordings, edited to the subject's speech only.

## Methods
- **15 parameters:** articulation rate, speech tempo, utterance duration, and pause occurrence rate, duration rate, frequency and average duration for silent, filled and all pauses (Table 2 of the paper).
- **ASR:** HTK, DNN 5 × 1024 ReLU, 40 FBANK + energy + Δ + ΔΔ, 15-frame window; English model on TED-LIUM (100 speakers, ≈15 h), Hungarian on BEA (116 speakers, 44 h); annotation of filled pauses, breathing, laughter, coughs and gasps made consistent; phone bigram LM per language.
- **Classification:** SVM (linear and RBF), speaker-wise leave-one-out with nested CV maximising AUC; minority-class upsampling; sensitivity/specificity at equal error rate; AUC, Cllr, minCllr.
- Monolingual (EN→EN ASR, HU→HU ASR) and cross-lingual (EN→HU ASR, HU→EN ASR) runs; Pearson correlation of parameters from the two ASRs on the English recordings.

## Claims (evidence)
| Setting | All 15 features AUC | Silence-related AUC | Filler-related AUC |
|---|---|---|---|
| English, English ASR | 0.932 | 0.756 | 0.816 |
| English, Hungarian ASR | 0.835 | 0.808 | 0.744 |
| Hungarian, Hungarian ASR | 0.727 | 0.519 | **0.912** |
| Hungarian, English ASR | 0.819 | 0.665 | **0.923** |

- On English recordings, parameters from the two ASRs correlated highly for articulation rate (0.959) and speech tempo (0.962), well for silent-pause parameters (0.801–0.945), and less for filled-pause parameters (0.476–0.731).
- The training corpora differ: the TED-LIUM subset has ≈2.5× more annotated silent pauses than BEA, and fewer filled pauses (0.6% vs 1.7% of phones; 0.5% vs 5.0% of duration). Each ASR's output follows its training corpus.

## Hypotheses / authors' interpretations
- The ASR's language is of secondary importance; differences come from the type and annotation of the training corpus (planned TED talks vs spontaneous BEA).
- Silent pauses can be located language-independently; filled pauses depend on annotation.

## Limitations (stated by the authors)
- Fewer than 100 subjects; recall can take only a few discrete values.
- Decision thresholds were not set reliably (Cllr often > minCllr, sometimes > 1).
- Few corpora annotate filled pauses properly.

## Contradictions / context differences
- **Silent vs filled pauses in the Hungarian sample.** Here, multivariate silence-related features are near chance (AUC 0.519) and filler-related features are best (0.912). In [Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md), on the same participants, the best single Hungarian parameter was silent pause duration rate (AUC 0.746), and filled-pause parameters were not significant (AUC 0.51–0.57). Univariate and multivariate analyses differ; both results are recorded.
- **Articulation rate definition** is printed as "phones per second during speech (excluding hesitations)", while Kálmán 2022 Table 1 prints ÷ total utterance length for the same pipeline and data; see [temporal speech parameters](../concepts/temporal-speech-parameters.md#contradictions--context-differences).
- **MMSE criterion:** here MMSE served as the objective measure "in the Hungarian-speaking sample"; Kálmán 2022 states it for both languages.
- **Hungarian HC MMSE** is 28.28 ± 0.813 here vs 28.85 ± 0.813 in Kálmán 2022.

## Links
- Method: [S-GAP Test](../methods/s-gap-test.md)
- Concepts: [temporal speech parameters](../concepts/temporal-speech-parameters.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md)
- Condition: [mild cognitive impairment](../conditions/mild-cognitive-impairment.md)
- Datasets: [Szeged–Columbia EN/HU MCI cohort](../datasets/szeged-columbia-en-hu-mci-cohort.md), [BEA](../datasets/bea.md), [TED-LIUM](../datasets/ted-lium.md)

## [check] items
1. Text vs Table 3/4 mismatches: Hungarian filler-related minCllr given as 0.200 in the text, 0.306 in Table 3 (0.200 appears in Table 4); English filler-related minCllr 0.579 in the text vs 0.597 in Table 3; English all-pause AUC 0.797 in the text vs 0.748 in Table 3 (0.797 is "tempo + all pause").
2. Hungarian HC MMSE value differs from Kálmán 2022.
3. MMSE criterion applied to one or both languages.
