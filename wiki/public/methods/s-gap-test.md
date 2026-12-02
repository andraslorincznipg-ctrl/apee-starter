---
id: methods/s-gap-test
type: method
title: Speech-Gap Test® (S-GAP)
label: public
sources:
  - path: wiki/public/sources/2018-toth-asr-mci-detection.md
  - path: wiki/public/sources/2019-gosztolya-mci-mad-asr-linguistic.md
  - path: wiki/public/sources/2021-gosztolya-cross-lingual-mci.md
  - path: wiki/public/sources/2022-kalman-sgap-mci-english-hungarian.md
  - path: wiki/public/sources/2024-hegedus-donepezil-sgap.md
  - path: wiki/public/sources/2025-felletar-bpd-coherence-temporal.md
  - path: wiki/public/sources/2018-gosztolya-schizophrenia-temporal-parameters.md
  - path: wiki/public/sources/2019-imre-t2dm-mci-temporal-speech.md
  - path: wiki/public/sources/2020-gosztolya-schizophrenia-vs-bipolar-temporal.md
  - path: wiki/public/sources/2024-farkas-alcohol-dependence-sgap-abstract.md
  - path: wiki/public/sources/2025-gosztolya-alcohol-dependency-wav2vec.md
evidence_level: n/a
version: 5
updated: 2026-11-27
validity_range: "Pipeline versions as reported in the listed sources"
status: draft
reviewed_by:
---

# Speech-Gap Test® (S-GAP)

ASR-based extraction of temporal speech parameters from a monologue, developed at the University
of Szeged. A dedicated phone-level ASR (not a word recogniser) produces a time-aligned phone
sequence with filled pauses as a special "phone". Parameters follow by counting and dividing.
Licence status of code and models is tracked in an internal register (not published) `[check]`.

## Pipeline versions as reported

| | Tóth 2018 | Gosztolya 2019 | Gosztolya 2021 / Kálmán 2022 | Felletár 2025 |
|---|---|---|---|---|
| Toolkit | phone ASR, details in a conference paper | HTK | modified HTK, HMM/DNN hybrid | modified HTK, HMM/DNN hybrid |
| Acoustic model | convolutional DNN | DNN 3 × 1000 ReLU | DNN 5 × 1024 ReLU | not detailed |
| Features | not detailed | 39 MFCC + Δ + ΔΔ, 15 frames | 40 FBANK + log-E + Δ + ΔΔ, 15 frames | 40 FBANK + log-E + Δ + ΔΔ |
| Training data HU | BEA ≈7 h, mostly elderly | BEA ≈7 h, mainly elderly | BEA 116 speakers, ≈44 h, 8 kHz | BEA 60 h → 240 h augmented |
| Training data EN | — | — | TED-LIUM 100 speakers, ≈15 h | — |
| Non-verbal labels | filled pause, breath in/out, laughter, gasp, cough | same | filled pause, breathing, laughter, cough, gasp | silent, filled, breath intake, sigh |
| Parameters | 8 (×3 pause types) = 18 per task | 8 basic / 81 extended | 15 | 11 |
| Recording | recorder + tie-clip, 16 kHz | recorder | phone call, 8 kHz | dictaphone + lavalier |

[Hegedűs 2024](../sources/2024-hegedus-donepezil-sgap.md) uses the phone-call protocol and 15 parameters of Kálmán 2022; the ASR version is not described.

**Context difference:** the "articulation tempo" formula differs between papers; see
[temporal speech parameters](../concepts/temporal-speech-parameters.md#contradictions--context-differences).

## Reported accuracy
- Hungarian (Kálmán 2022): tempo r ≈ 0.86 vs transcripts (≈ 0.91–0.92 for segments ≥ 2 s); silent pause F 95.5, filled pause F 75.8.
- Manual vs automatic features give similar MCI classification (Tóth 2018: best accuracy 71.4% each; Gosztolya 2019: manual 61.3% vs automatic extended 58.7% 3-class).
- Cross-lingual: an ASR trained on the other language gives similar AUCs (Gosztolya 2021).

## Uses so far (ingested)
- MCI vs HC, Hungarian ([Tóth 2018](../sources/2018-toth-asr-mci-detection.md))
- HC / MCI / mild AD, Hungarian ([Gosztolya 2019](../sources/2019-gosztolya-mci-mad-asr-linguistic.md))
- MCI vs HC, English and Hungarian ([Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md), [Kálmán 2022](../sources/2022-kalman-sgap-mci-english-hungarian.md))
- Donepezil response in mild AD ([Hegedűs 2024](../sources/2024-hegedus-donepezil-sgap.md))
- BPD vs HC, Hungarian ([Felletár 2025](../sources/2025-felletar-bpd-coherence-temporal.md))
- Schizophrenia vs HC ([Gosztolya 2018](../sources/2018-gosztolya-schizophrenia-temporal-parameters.md)) and vs bipolar disorder ([Gosztolya 2020](../sources/2020-gosztolya-schizophrenia-vs-bipolar-temporal.md)), Hungarian; ASR as in Gosztolya 2019 (BEA ≈7 h, DNN 3 × 1000)
- MCI in type 2 diabetes ([Imre 2019](../sources/2019-imre-t2dm-mci-temporal-speech.md))
- Alcohol dependency syndrome ([Farkas 2024](../sources/2024-farkas-alcohol-dependence-sgap-abstract.md), abstract; [Gosztolya 2025](../sources/2025-gosztolya-alcohol-dependency-wav2vec.md), 240-h augmented ASR with breath/sigh/gasp merged into silence)

## Related
[temporal speech parameters](../concepts/temporal-speech-parameters.md) · [silent and filled pauses](../concepts/silent-and-filled-pauses.md) · [BEA](../datasets/bea.md) · [TED-LIUM](../datasets/ted-lium.md)
