---
id: concepts/temporal-speech-parameters
type: concept
title: Temporal speech parameters
label: public
sources:
  - path: wiki/public/sources/2018-toth-asr-mci-detection.md
  - path: wiki/public/sources/2019-gosztolya-mci-mad-asr-linguistic.md
  - path: wiki/public/sources/2020-vincze-telltale-silence-mci-mad.md
  - path: wiki/public/sources/2021-gosztolya-cross-lingual-mci.md
  - path: wiki/public/sources/2022-kalman-sgap-mci-english-hungarian.md
  - path: wiki/public/sources/2024-dias-ms-fatigue-speech.md
  - path: wiki/public/sources/2024-hegedus-donepezil-sgap.md
  - path: wiki/public/sources/2025-felletar-bpd-coherence-temporal.md
  - path: wiki/public/sources/2018-gosztolya-schizophrenia-temporal-parameters.md
  - path: wiki/public/sources/2019-imre-t2dm-mci-temporal-speech.md
  - path: wiki/public/sources/2020-gosztolya-schizophrenia-vs-bipolar-temporal.md
  - path: wiki/public/sources/2022-balogh-silence-verbal-fluency-mci.md
  - path: wiki/public/sources/2023-robin-longitudinal-speech-composite-ad.md
  - path: wiki/public/sources/2024-farkas-alcohol-dependence-sgap-abstract.md
  - path: wiki/public/sources/2025-gosztolya-alcohol-dependency-wav2vec.md
  - path: wiki/public/sources/2020-agurto-acoustic-prosodic-psychosis-chr.md
  - path: wiki/public/sources/2025-hidalgo-julia-depression-vocal-facial-remote.md
  - path: wiki/public/sources/2025-wiseman-depression-speech-executive-function.md
  - path: wiki/public/sources/2022-aldeneh-bipolar-mood-dialogue-features.md
  - path: wiki/public/sources/2025-nylander-ms-fatigue-speech-tasks.md
  - path: wiki/public/sources/2010-hoffmann-temporal-parameters-spontaneous-speech-ad.md
evidence_level: n/a
version: 8
updated: 2026-11-27
validity_range: "Definitions as reported in the listed sources only"
status: draft
reviewed_by:
---

# Temporal speech parameters

Time-based measures of speech: tempo, pauses and utterance length, computed from a time-aligned
phone (or word) sequence. They do not require understanding of content.

## Definitions by source

| Parameter | Kálmán 2022, Hegedűs 2024 (S-GAP Table 1) | Tóth 2018, Gosztolya 2019/2021, Vincze 2020 | Felletár 2025 | Dias 2024 (SIGMA) |
|---|---|---|---|---|
| Speech tempo / rate | phonemes incl. hesitations ÷ total length | phones ÷ total utterance duration | phones ÷ whole utterance | named, no formula |
| Articulation tempo / rate | phonemes **without hesitations ÷ total length** | phones per second "during speech (excluding hesitations)" | phones ÷ duration **excluding pauses** | — |
| Pause occurrence / count ratio | pauses × 100 ÷ phonemes | pauses ÷ phones (Gosztolya 2021); raw counts (Tóth 2018, Vincze 2020) | pauses ÷ speech sounds | "pause rate", "number of pauses" |
| Pause duration rate | pause time × 100 ÷ total length | pause time ÷ utterance length | pause time ÷ narrative | "speech ratio" (likely related) `[check]` |
| Hesitation rate | — | utterance length **÷** pause time (Gosztolya 2019 Table 5) | — | — |
| Pause frequency | pauses ÷ s | pauses ÷ s | pauses ÷ s | — |
| Average pause duration | pause time ÷ pause count | pause time ÷ pause count | pause time ÷ pause count | "mean pause duration" |
| Pause threshold | > 30 ms | > 30 ms | not stated `[check]` | not stated `[check]` |

## Contradictions / context differences
- **Articulation tempo is defined in two incompatible ways.**
  - Kálmán 2022 and Hegedűs 2024 print ÷ *total* utterance length. Their values lie *below* speech tempo: HC ≈ 8.9 vs 10.1 /s in Kálmán 2022; mild AD 7.70 vs 8.50 /s in Hegedűs 2024.
  - Tóth 2018, Gosztolya 2019/2021, Vincze 2020 and Felletár 2025 describe phones per second *during speech, excluding hesitations*. Felletár's values lie *above* speech rate (HC ≈ 15.2 vs 10.2 /s).
  - Gosztolya 2021 and Kálmán 2022 analyse the **same participants with the same pipeline** but print different definitions.
  - Values must not be pooled across these groups of papers.
- **Hesitation** means filled pauses only in earlier Szeged papers, as noted by Vincze 2020. In Gosztolya 2019/2021 and Kálmán 2022 it means silent + filled pauses.
- **Hesitation rate** (Gosztolya 2019) is the inverse of pause duration rate.
- **Absolute vs ratio measures:** in Vincze 2020, absolute pause number and length peak in MCI, while pause ratios rise steadily from controls to MCI to mild AD.
- **Language:** absolute values differ between English and Hungarian (8–9 of 15 parameters within the same diagnostic group in Kálmán 2022). Thresholds need language-specific norms.
- **Task:** speech and articulation rate separate groups in film-recall tasks but not in the previous-day task (Tóth 2018, Vincze 2020), and show only a trend in Hungarian previous-day phone calls (Kálmán 2022). See [speech elicitation tasks](speech-elicitation-tasks.md).
- **Longitudinal sensitivity:** in an 18-month AD trial cohort, no pause feature met the selection criterion for consistent change, while lexical, syntactic and MFCC features did (Robin 2023).
- **Units differ:** phones/s (S-GAP) vs syllables/s (Agurto 2020; Farkas 2024 also reports a syllable-level tempo).
- **Hesitation (filled only vs all pauses):** Hoffmann 2010 reportedly counted filled pauses only as hesitations (per Vincze 2020; definition not visible in the ingested abstract `[check]`). S-GAP-era papers count silent + filled.

## Evidence by source
| Source | Condition | Language | Level | Main temporal finding |
|---|---|---|---|---|
| [Tóth 2018](../sources/2018-toth-asr-mci-detection.md) | MCI | HU | E4 | pause lengths differ in all tasks; rates only in film tasks; best F1 78.8 (automatic) |
| [Gosztolya 2019](../sources/2019-gosztolya-mci-mad-asr-linguistic.md) | MCI, mild AD | HU | E4 | automatic extended features 2-class 74.7–82%; fusion with linguistic 3-class 69.3% |
| [Vincze 2020](../sources/2020-vincze-telltale-silence-mci-mad.md) | MCI, mild AD | HU | E4 | silent pauses separate groups in all tasks; MCI pause peak |
| [Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md) | MCI | EN, HU | E4 | cross-lingual ASR keeps AUC 0.82–0.84; HU filler features best |
| [Kálmán 2022](../sources/2022-kalman-sgap-mci-english-hungarian.md) | MCI | EN, HU | E4 | longer/more pauses in MCI in both languages; tempo lower in EN only |
| [Dias 2024](../sources/2024-dias-ms-fatigue-speech.md) | MS fatigue | DE | E3 | lower speech ratio with more fatigue, independent of EDSS |
| [Hegedűs 2024](../sources/2024-hegedus-donepezil-sgap.md) | mild AD, donepezil | HU | E4 | only filled-pause measures fall over 24 weeks |
| [Felletár 2025](../sources/2025-felletar-bpd-coherence-temporal.md) | BPD | HU | E4 | slower speech and articulation, more silent/filled pauses |
| [Gosztolya 2018](../sources/2018-gosztolya-schizophrenia-temporal-parameters.md) | schizophrenia | HU | E4 | all-pause features best; full-set segment AUC 0.514 |
| [Imre 2019](../sources/2019-imre-t2dm-mci-temporal-speech.md) | MCI in T2DM | HU | E4 | only filled-pause parameters differ |
| [Gosztolya 2020](../sources/2020-gosztolya-schizophrenia-vs-bipolar-temporal.md) | schizophrenia vs bipolar | HU | E4 | SCH vs BD AUC 0.870; subgroups overlap |
| [Balogh 2022](../sources/2022-balogh-silence-verbal-fluency-mci.md) | MCI (fluency tasks) | HU | E4 | longer silent pauses, longer word transition time |
| [Robin 2023](../sources/2023-robin-longitudinal-speech-composite-ad.md) | early AD, longitudinal | EN | E2 | no pause feature among the 9 progressing features |
| [Farkas 2024](../sources/2024-farkas-alcohol-dependence-sgap-abstract.md) | alcohol dependency | HU | E4 | slower tempo; more/longer pauses (abstract) |
| [Gosztolya 2025](../sources/2025-gosztolya-alcohol-dependency-wav2vec.md) | alcohol dependency | HU | E4 | 3 pause-ratio features AUC 0.73–0.83 |
| [Agurto 2020](../sources/2020-agurto-acoustic-prosodic-psychosis-chr.md) | CHR psychosis | EN | E4 | rhythm/pause fluctuation among features inferring negative symptoms |
| [Aldeneh 2022](../sources/2022-aldeneh-bipolar-mood-dialogue-features.md) | bipolar mood episodes | EN | E3 | rhythm features AUROC 0.72–0.74 (depression); dialogue timing adds a little |
| [Hidalgo Julia 2025](../sources/2025-hidalgo-julia-depression-vocal-facial-remote.md) | depression, longitudinal | EN | E2 | speaking rate tracks PHQ-8 within persons |
| [Wiseman 2025](../sources/2025-wiseman-depression-speech-executive-function.md) | treatment-resistant MDD | EN | E3 | slower speech, more time pausing vs controls; not related to HAMD-17 |
| [Nylander 2025](../sources/2025-nylander-ms-fatigue-speech-tasks.md) | MS fatigue | EN | E3 | pause and utterance duration correlate with MFIS; multi-task model test AUC 0.93 |
| [Hoffmann 2010](../sources/2010-hoffmann-temporal-parameters-spontaneous-speech-ad.md) | AD stages | HU | E4 | hesitation ratio clearest HC vs mild AD (abstract only) |

## Related
[silent and filled pauses](silent-and-filled-pauses.md) · [speech elicitation tasks](speech-elicitation-tasks.md) ·
[S-GAP Test](../methods/s-gap-test.md) · [narrative coherence](narrative-coherence.md)
