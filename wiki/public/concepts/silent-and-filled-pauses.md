---
id: concepts/silent-and-filled-pauses
type: concept
title: Silent and filled pauses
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
  - path: wiki/public/sources/2019-imre-t2dm-mci-temporal-speech.md
  - path: wiki/public/sources/2022-balogh-silence-verbal-fluency-mci.md
  - path: wiki/public/sources/2018-gosztolya-schizophrenia-temporal-parameters.md
  - path: wiki/public/sources/2025-gosztolya-alcohol-dependency-wav2vec.md
  - path: wiki/public/sources/2024-farkas-alcohol-dependence-sgap-abstract.md
  - path: wiki/public/sources/2020-agurto-acoustic-prosodic-psychosis-chr.md
  - path: wiki/public/sources/2025-nylander-ms-fatigue-speech-tasks.md
  - path: wiki/public/sources/2020-werner-nonverbal-vocalisation-annotations.md
  - path: wiki/public/sources/2023-zhu-transcription-free-filler-detection.md
  - path: wiki/public/sources/2010-torreira-nijmegen-corpus-casual-french.md
  - path: wiki/public/sources/2010-hoffmann-temporal-parameters-spontaneous-speech-ad.md
  - path: wiki/public/sources/nd-osu-buckeye-corpus-page.md
  - path: wiki/public/sources/nd-tugraz-grass-corpus-page.md
evidence_level: n/a
version: 7
updated: 2026-11-27
validity_range: "Definitions and detection accuracy as reported in the listed sources"
status: draft
reviewed_by:
---

# Silent and filled pauses

## Definitions
- **Silent pause:** absence of speech not attributable to articulation. **Filled pause:** vocalisation such as "uhm", "er". Threshold > 30 ms ([Kálmán 2022](../sources/2022-kalman-sgap-mci-english-hungarian.md); [Tóth 2018](../sources/2018-toth-asr-mci-detection.md); [Vincze 2020](../sources/2020-vincze-telltale-silence-mci-mad.md), "between words").
- Other non-verbal classes in S-GAP ASR training annotation: breath intakes/exhales, laughter, coughs, gasps ([Tóth 2018](../sources/2018-toth-asr-mci-detection.md), [Gosztolya 2019](../sources/2019-gosztolya-mci-mad-asr-linguistic.md), [Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md)); breath intakes and sighs ([Felletár 2025](../sources/2025-felletar-bpd-coherence-temporal.md)). How these enter the parameters is not stated `[check]`.
- **Lengthened sounds** were treated as a form of hesitation in transcript features ([Vincze 2022](../sources/2022-vincze-linguistic-parameters-mci-ad.md)).
- [Dias 2024](../sources/2024-dias-ms-fatigue-speech.md) reports pause features without distinguishing types.
- Pause thresholds vary: > 30 ms (S-GAP papers) vs ≥ 100 ms at −25 dB in Praat ([Agurto 2020](../sources/2020-agurto-acoustic-prosodic-psychosis-chr.md)).
- In [Gosztolya 2025](../sources/2025-gosztolya-alcohol-dependency-wav2vec.md), breath intakes, sighs and gasps are **merged into silent pauses**.
- Most "silent" pauses contain audible breath noise; few corpora annotate it ([Werner & Trouvain 2020](../sources/2020-werner-nonverbal-vocalisation-annotations.md)). See [non-verbal vocalisations](non-verbal-vocalisations.md).

## Automatic detection accuracy (reported)
| Source | Data | Silent P / R / F | Filled P / R / F |
|---|---|---|---|
| Kálmán 2022 | BEA hold-out, 10 speakers, 3 h 23 min, Hungarian, 8 kHz | 96.1 / 94.9 / 95.5 | 83.2 / 69.6 / 75.8 |
| [Zhu 2023](../sources/2023-zhu-transcription-free-filler-detection.md) | PodcastFillers (English podcasts), transcription-free | — | +6.4 segment F1 / +3.1 event F1 over a transcription-free baseline |

- Filled pauses are mostly confused with prolonged [m], [n], [a] (Kálmán 2022) or with schwa-like [ø] and [m] (Gosztolya 2019).
- English vs Hungarian ASR on the same English recordings: silent-pause parameters correlate 0.80–0.95, filled-pause parameters 0.48–0.73 ([Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md)).
- Filled-pause density differs strongly between ASR training corpora (TED-LIUM 0.5% vs BEA 5.0% of duration; Gosztolya 2021).

## Findings by source
- **MCI vs HC:**
  - silent pause duration rate and average duration are higher in MCI in English and Hungarian, and filled-pause measures mostly do not differ (Kálmán 2022, E4);
  - in Hungarian, multivariate filler features outperform silence features on the same cohort (Gosztolya 2021, E4);
  - filled-pause count differs only in the previous-day task (Tóth 2018; Vincze 2020).
- **MCI vs mild AD:** silent pauses separate groups in all tasks (Vincze 2020, E4); transcript pause features show no MCI–mAD difference (Vincze 2022, E4).
- **BPD:** more silent and filled pauses; filled-pause effects did not depend on task (Felletár 2025, E4).
- **MS fatigue:** mean pause duration and its SD correlate with fatigue, but not after controlling for EDSS (Dias 2024, E3).
- **Treatment (mild AD, donepezil):** filled pause duration ratio, count ratio and frequency fall over 24 weeks; silent-pause measures do not (Hegedűs 2024, E4, uncontrolled).
- **MCI in T2DM:** only filled-pause parameters differ (Imre 2019, abstract, E4).
- **Verbal fluency (MCI):** longer average silent pauses and word transition time; **fewer** silent pauses, because pauses follow each produced word (Balogh 2022, E4).
- **Schizophrenia:** silence-related features more useful than filler-related ones; both together best (Gosztolya 2018, E4, n = 18).
- **Alcohol dependency:** more pauses in ADS; filled-pause difference small (Gosztolya 2025) vs significant (Farkas 2024, abstract). Silent pause frequency is *lower* but duration *higher* in ADS (Farkas 2024).
- **MS fatigue (English):** mean pause duration and its SD correlate with MFIS (R ≈ 0.30–0.33) in reading and narrative tasks (Nylander 2025, E3).

## Contradictions / context differences
- **Which pause type matters in Hungarian MCI** depends on the analysis, on the same cohort: silent pauses univariately (Kálmán 2022), filled pauses multivariately (Gosztolya 2021).
- Filled pauses discriminated BPD vs HC (Felletár 2025) and changed under donepezil (Hegedűs 2024), but mostly not MCI vs HC in univariate tests (Kálmán 2022). Conditions, tasks and ASR versions differ.
- **Hesitation = filled only (early) vs all pauses (later):** [Hoffmann 2010](../sources/2010-hoffmann-temporal-parameters-spontaneous-speech-ad.md) reports a higher hesitation ratio in mild AD; per Vincze 2020 its "hesitation" meant filled pauses only `[check against full text]`.
- **Direction depends on task:** silent-pause *count* is higher in MCI in narratives (Vincze 2020) but lower in semantic fluency (Balogh 2022).
- Disfluency and filler rates differ by register (casual French conversation vs journalistic speech; [Torreira 2010](../sources/2010-torreira-nijmegen-corpus-casual-french.md)). Norms must match task and register. Candidate conversational references with phone-level alignment: [Buckeye](../datasets/buckeye-corpus.md) (EN), [GRASS](../datasets/grass.md) (Austrian DE).

## Hypotheses (authors')
- Silent pauses signal lexical search; filled pauses signal grammatical and content planning (cited in Felletár 2025).
- Pauses reflect retrieval difficulty and cognitive load (Kálmán 2022).
- Filled-pause features depend more on ASR training annotation than on ASR language (Gosztolya 2021).

## Related
[temporal speech parameters](temporal-speech-parameters.md) · [S-GAP Test](../methods/s-gap-test.md)
