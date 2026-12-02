---
id: concepts/recording-quality-and-channel-effects
type: concept
title: Recording quality, channel and codec effects
label: public
sources:
  - path: wiki/public/sources/2022-sztaho-pd-fragmentation-encodings.md
  - path: wiki/public/sources/2024-kouba-smartphone-calls-irbd-parkinsonism.md
  - path: wiki/public/sources/2023-robin-longitudinal-speech-composite-ad.md
  - path: wiki/public/sources/2025-hidalgo-julia-depression-vocal-facial-remote.md
  - path: wiki/public/sources/2025-wiseman-depression-speech-executive-function.md
  - path: wiki/public/sources/2021-gosztolya-cross-lingual-mci.md
evidence_level: n/a
version: 1
updated: 2026-11-26
validity_range: "As reported in the listed sources"
status: draft
reviewed_by:
---

# Recording quality, channel and codec effects

## Reported effects
- **Telephone codecs (simulated, 8 kHz):** GSM-FR and G.723.1 reduced PD recognition by only 2–3% at best ([Sztahó 2022](../sources/2022-sztaho-pd-fragmentation-encodings.md)).
- **Everyday calls vs laboratory microphone:** passive smartphone calls + reading reached AUC 0.85 (iRBD vs HC), comparable to or better than laboratory recordings (≤ 0.83) ([Kouba 2024](../sources/2024-kouba-smartphone-calls-irbd-parkinsonism.md)).
- **Unusable recordings in a trial:** 16% of 1100 audio samples (poor audio 10%, missing speech 5%, non-English, other) ([Robin 2023](../sources/2023-robin-longitudinal-speech-composite-ad.md)).
- **Quality gates in remote video:** recordings with < 10% speech (VAD) excluded; face-tracking confidence, luminance and head-scale thresholds ([Hidalgo Julia 2025](../sources/2025-hidalgo-julia-depression-vocal-facial-remote.md)).
- **Feature choice for uncontrolled environments:** jitter, shimmer, HNR and MFCCs deliberately excluded for spontaneous speech in variable environments ([Wiseman 2025](../sources/2025-wiseman-depression-speech-executive-function.md)).
- **ASR training corpus effects:** filled-pause features depend on the annotation density of the ASR training corpus ([Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md)).

## Open questions
- Codec effects on *pause* (S-GAP) features specifically are not reported in the ingested sources.

## Related
[silent and filled pauses](silent-and-filled-pauses.md) · [speech elicitation tasks](speech-elicitation-tasks.md)
