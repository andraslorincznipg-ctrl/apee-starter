---
id: concepts/non-verbal-vocalisations
type: concept
title: Non-verbal vocalisations (breath, sigh, laughter, cough, fillers)
label: public
sources:
  - path: wiki/public/sources/2020-werner-nonverbal-vocalisation-annotations.md
  - path: wiki/public/sources/2022-gong-vocalsound-dataset.md
  - path: wiki/public/sources/2023-zhu-transcription-free-filler-detection.md
  - path: wiki/public/sources/2025-felletar-bpd-coherence-temporal.md
  - path: wiki/public/sources/2025-gosztolya-alcohol-dependency-wav2vec.md
  - path: wiki/public/sources/2018-toth-asr-mci-detection.md
evidence_level: n/a
version: 1
updated: 2026-11-26
validity_range: "As reported in the listed sources"
status: draft
reviewed_by:
---

# Non-verbal vocalisations (NVVs)

## Annotation practice
- Of 11 English/German corpora, only one annotates all of laugh, speech-laugh, breath, cough, throat clearing and clicks/lip smacks. Laughter is the only NVV annotated in every spontaneous corpus ([Werner & Trouvain 2020](../sources/2020-werner-nonverbal-vocalisation-annotations.md)).
- Most "silent" pauses contain breath noise (cited in Werner & Trouvain 2020). Only Buckeye separates pause from silence.

## In clinical speech pipelines
- S-GAP ASR training annotation includes filled pauses, breath intakes/exhales, laughter, coughs and gasps ([Tóth 2018](../sources/2018-toth-asr-mci-detection.md)).
- Breath intake and sigh as recognised classes ([Felletár 2025](../sources/2025-felletar-bpd-coherence-temporal.md)) vs breath/sigh/gasp **merged into silent pauses** ([Gosztolya 2025](../sources/2025-gosztolya-alcohol-dependency-wav2vec.md)).

## Detection resources
- **VocalSound:** > 21k acted laughs, sighs, coughs, throat clears, sneezes and sniffs; adding it improved recognition of real vocal sounds by 41.9% ([Gong 2022](../sources/2022-gong-vocalsound-dataset.md)).
- **Transcription-free filler detection** (S4 + semi-CRF) on English podcasts ([Zhu 2023](../sources/2023-zhu-transcription-free-filler-detection.md)).

## Contradictions / context differences
- Whether breath and sighs count as part of a "silent pause" differs between pipelines. This changes silent-pause duration measures and must be stated with every result.

## Related
[silent and filled pauses](silent-and-filled-pauses.md) · [temporal speech parameters](temporal-speech-parameters.md)
