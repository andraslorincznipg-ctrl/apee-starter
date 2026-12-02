---
id: conditions/mild-cognitive-impairment
type: condition
title: Mild cognitive impairment (MCI)
label: public
sources:
  - path: wiki/public/sources/2018-toth-asr-mci-detection.md
  - path: wiki/public/sources/2019-gosztolya-mci-mad-asr-linguistic.md
  - path: wiki/public/sources/2020-vincze-telltale-silence-mci-mad.md
  - path: wiki/public/sources/2021-gosztolya-cross-lingual-mci.md
  - path: wiki/public/sources/2022-kalman-sgap-mci-english-hungarian.md
  - path: wiki/public/sources/2022-vincze-linguistic-parameters-mci-ad.md
  - path: wiki/public/sources/2019-imre-t2dm-mci-temporal-speech.md
  - path: wiki/public/sources/2022-balogh-silence-verbal-fluency-mci.md
  - path: wiki/public/sources/2023-yu-iconect-social-engagement-abstract.md
evidence_level: n/a
version: 4
updated: 2026-11-26
validity_range: "Findings as reported in the listed sources"
status: draft
reviewed_by:
---

# Mild cognitive impairment (MCI)

## Speech findings by source
| Source | Lang | n (MCI/HC) | Level | Finding |
|---|---|---|---|---|
| [Tóth 2018](../sources/2018-toth-asr-mci-detection.md) | HU | 48/36 | E4 | pause lengths differ in all 3 tasks; best automatic F1 78.8 |
| [Gosztolya 2019](../sources/2019-gosztolya-mci-mad-asr-linguistic.md) | HU | 25/25 (+25 mAD) | E4 | HC vs MCI 78% (acoustic), 80% (fusion) |
| [Vincze 2020](../sources/2020-vincze-telltale-silence-mci-mad.md) | HU | same cohort | E4 | previous day: 6/11 parameters separate C vs MCI |
| [Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md) | EN | 14/19 | E4 | AUC 0.932 (EN ASR), 0.835 (HU ASR) |
| [Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md) | HU | 13/20 | E4 | AUC 0.727 (HU ASR), 0.819 (EN ASR); filler features best |
| [Kálmán 2022](../sources/2022-kalman-sgap-mci-english-hungarian.md) | EN | 14/19 | E4 | lower tempo; more/longer silent pauses; best AUC 0.891 (speech tempo) |
| [Kálmán 2022](../sources/2022-kalman-sgap-mci-english-hungarian.md) | HU | 13/20 | E4 | longer/more silent pauses, shorter utterances; tempo trend only; best AUC 0.746 |
| [Vincze 2022](../sources/2022-vincze-linguistic-parameters-mci-ad.md) | HU | 25/25 (+25 mAD) | E4 | transcript features, 2-class 77–80% |
| [Imre 2019](../sources/2019-imre-t2dm-mci-temporal-speech.md) | HU | 26/23 (all T2DM) | E4 | only filled-pause parameters differ (abstract) |
| [Balogh 2022](../sources/2022-balogh-silence-verbal-fluency-mci.md) | HU | 25/25 (MMSE-defined) | E4 | semantic fluency: longer silent pauses and word transition time; fewer silent pauses |

Definitions used: Petersen's criteria with MMSE bands (Kálmán 2022, Gosztolya 2021); clinical diagnosis with CT/MRI and cognitive tests (Szeged MCI–mAD database).

## Context differences
- **Shared cohorts:** most Hungarian findings come from two cohorts ([Szeged MCI–mAD database](../datasets/szeged-mci-mad-database.md); [Szeged–Columbia EN/HU cohort](../datasets/szeged-columbia-en-hu-mci-cohort.md)). Papers using the same cohort are not independent replications. Tóth 2018, Imre 2019 and Balogh 2022 report other samples, whose overlap with these cohorts is not stated `[check]`.
- **Task:** the tempo effect appears in film-recall tasks and in English phone calls, but not, or only as a trend, in Hungarian previous-day speech. See [speech elicitation tasks](../concepts/speech-elicitation-tasks.md).
- **Pause type:** silent vs filled pause importance in the Hungarian phone cohort depends on the analysis (Kálmán 2022 vs Gosztolya 2021).
- **MCI definition varies:** clinical panel with imaging (Szeged MCI–mAD database), Petersen criteria with MMSE bands (Kálmán 2022), MMSE band alone (Balogh 2022).
- Conversational engagement (I-CONECT video chats) increased contact with friends in MCI ([Yu 2023](../sources/2023-yu-iconect-social-engagement-abstract.md), abstract; not a speech-analysis study).

## Related
[temporal speech parameters](../concepts/temporal-speech-parameters.md) · [S-GAP Test](../methods/s-gap-test.md) · [Alzheimer's disease](alzheimers-disease.md)
