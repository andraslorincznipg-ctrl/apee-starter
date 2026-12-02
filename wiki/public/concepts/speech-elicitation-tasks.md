---
id: concepts/speech-elicitation-tasks
type: concept
title: Speech elicitation tasks
label: public
sources:
  - path: wiki/public/sources/2018-toth-asr-mci-detection.md
  - path: wiki/public/sources/2020-vincze-telltale-silence-mci-mad.md
  - path: wiki/public/sources/2022-kalman-sgap-mci-english-hungarian.md
  - path: wiki/public/sources/2022-vincze-linguistic-parameters-mci-ad.md
  - path: wiki/public/sources/2024-dias-ms-fatigue-speech.md
  - path: wiki/public/sources/2025-felletar-bpd-coherence-temporal.md
  - path: wiki/public/sources/2022-balogh-silence-verbal-fluency-mci.md
  - path: wiki/public/sources/2023-robin-longitudinal-speech-composite-ad.md
  - path: wiki/public/sources/2018-gosztolya-schizophrenia-temporal-parameters.md
  - path: wiki/public/sources/2025-gosztolya-alcohol-dependency-wav2vec.md
  - path: wiki/public/sources/2025-bilgrami-amp-scz-language-collection.md
  - path: wiki/public/sources/2025-tang-longitudinal-psychosis-speech-markers.md
  - path: wiki/public/sources/2022-matcham-radar-mdd-remote-measurement.md
  - path: wiki/public/sources/2025-hidalgo-julia-depression-vocal-facial-remote.md
  - path: wiki/public/sources/2025-wiseman-depression-speech-executive-function.md
  - path: wiki/public/sources/nd-sztaho-pd-severity-hungarian-speech-tasks.md
  - path: wiki/public/sources/2024-jenei-pd-multimodal-phd-booklet.md
  - path: wiki/public/sources/2024-kouba-smartphone-calls-irbd-parkinsonism.md
  - path: wiki/public/sources/2025-nylander-ms-fatigue-speech-tasks.md
  - path: wiki/public/sources/2026-lemkau-mspeech-living-lab-protocol.md
evidence_level: n/a
version: 6
updated: 2026-11-26
validity_range: "Tasks as used in the listed sources"
status: draft
reviewed_by:
---

# Speech elicitation tasks

## Tasks used in ingested sources
| Task | Used by | Notes |
|---|---|---|
| Immediate recall of a 1-minute silhouette film | Tóth 2018, Gosztolya 2019, Vincze 2020, Vincze 2022 (HU) | targets working memory (Vincze 2020) |
| Previous day ("tell me about your previous day") | all S-GAP papers; phone-call version in Kálmán 2022, Gosztolya 2021, Hegedűs 2024 | episodic memory; open-ended |
| Delayed recall of a second film after a 1-minute break/distraction | Tóth 2018, Gosztolya 2019, Vincze 2020, Vincze 2022 | higher working-memory load |
| Picture description; positive/negative personal story | Dias 2024 (DE) | picture description alone gave AUC 0.68 for fatigue |
| Read-story recall; three-picture sequences | Felletár 2025 (HU) | group differences in BPD only in picture tasks |
| Phonemic and semantic verbal fluency (1 min) | Balogh 2022 (HU) | semantic fluency carries the MCI effects; phonemic mostly not |
| Clinical-interview segment (CDR "recent experiences") | Robin 2023 (EN) | passive collection within a trial visit; human transcription |
| Previous day (~5 min, recorder) | Gosztolya 2018, 2020 (HU, psychiatry) | segmented into 30-s windows |
| Topic-specific narrative ("your relationship to alcohol") vs previous day | Gosztolya 2025 (HU) | the two tasks differ clearly for controls, barely for ADS |
| Structured clinical interview (PSYCHS), open-ended interview, daily audio diary | Bilgrami 2025 (multi-language) | structured interviews inflate CHR word counts; effects partly task-specific |
| Reading, fluency, picture description, journaling (Winterlight iPad) | Tang 2025 (EN), Robin 2023 (EN, CDR interview) | multi-task session of 10–15 min |
| Read passage ("The North Wind and the Sun") + free answer about next week, every 2 weeks | Matcham 2022 (EN/NL/ES) | phonetically balanced across languages |
| 90-s "emotional experience in the last 24 hours" (app character) | Hidalgo Julia 2025 (EN) | smartphone video + audio |
| "How are you feeling today?" | Wiseman 2025 (EN) | open length |
| Sustained vowel, syllables, words, sentences, read text, monologue | Sztahó 2019 (HU, PD) | accuracy rises with sample duration; monologue best |
| Scripted read text vs short tasks | Jenei 2024 (HU, PD) | read text best with speaker embeddings; vowels near chance |
| Passive everyday phone calls + active reading | Kouba 2024 (CS, iRBD/PD) | ~18 min of calls or 3 readings sufficient |
| Grandfather Passage reading, image description, "morning routine" | Nylander 2025 (EN, MS) | multi-task model best; order not counterbalanced |
| Fluency, reading, Pa-Ta-Ka, sustained phonation, dual task (touch tracking + speech) | Lemkau 2026 (DE, MS protocol) | home use in 12-week cycles |

## Task effects reported
- **Rates (speech/articulation) separate groups in film-recall tasks but not in the previous-day task** ([Tóth 2018](../sources/2018-toth-asr-mci-detection.md); [Vincze 2020](../sources/2020-vincze-telltale-silence-mci-mad.md)). In Hungarian previous-day phone calls, tempo was only a trend ([Kálmán 2022](../sources/2022-kalman-sgap-mci-english-hungarian.md)). Kálmán 2022 attributes the difference from earlier studies to the task.
- **Pauses** separate HC from MCI best in the previous-day task (Vincze 2020); linguistic features likewise (Vincze 2022).
- **Recall tasks** separate MCI from mild AD better (Vincze 2020, Vincze 2022).
- **Picture-sequence tasks** carried the BPD coherence and articulation-rate effects ([Felletár 2025](../sources/2025-felletar-bpd-coherence-temporal.md)).

## Contradictions / context differences
- Vincze 2020 hypothesised that the previous-day task detects MCI most reliably. Its own results support this for pauses but not for rates.
- Vincze 2022 concludes that film-recall tasks should be used *in addition to* the previous-day task.
- The phone-call S-GAP protocol (Kálmán 2022) uses the previous-day task only.
- Pause-count direction reverses between fluency and narrative tasks (Balogh 2022 vs Vincze 2020).
- PD: monologue best (Sztahó 2019) vs read text best (Jenei 2024). Feature sets differ.

## Related
[temporal speech parameters](temporal-speech-parameters.md) · [S-GAP Test](../methods/s-gap-test.md)
