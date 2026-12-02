---
id: sources/2023-zhu-transcription-free-filler-detection
type: source
title: "Transcription free filler word detection with neural semi-CRFs"
label: public
authors: Zhu G, Yan Y, Caceres J-P, Duan Z
year: 2023
venue: "arXiv:2303.06475v1 [eess.AS], 11 Mar 2023 (peer-reviewed venue not printed [check])"
link: https://arxiv.org/abs/2303.06475
pdf_licence: "[check] (none printed; arXiv)"
evidence_level: E3
version: 1
updated: 2026-11-26
validity_range: "English podcast speech (PodcastFillers dataset); non-clinical; filler words 'uh'/'um'; transcription-free audio models"
status: draft
reviewed_by:
---

# Zhu et al. 2023 — transcription-free filler word detection (S4 + neural semi-CRF)

## Question
Can filler words ("uh", "um") be detected from audio without depending on an ASR system?

## Methods
- Structured state-space sequence model (S4) encoder plus a neural semi-Markov CRF that outputs filler intervals directly, with no post-processing or threshold calibration. Code released (GitHub).

## Claims (evidence)
- On PodcastFillers: absolute F1 improvement of **6.4% (segment level)** and **3.1% (event level)** over the compared transcription-free baseline (as stated in the abstract). A qualitative error analysis is reported.

## Hypotheses / authors' interpretations
- Transcription-free detection matters where commercial ASR is unavailable (budget, language, compute). A gap to transcription-based systems remains.

## Limitations (stated by the authors)
- A gap to transcription-based systems; extension to other disfluencies is future work.

## Contradictions / context differences
- Language-independent in principle, but trained and tested on English podcasts only. [Gosztolya 2021](2021-gosztolya-cross-lingual-mci.md) shows filled-pause detection depends on training annotation.
- The paper mentions (citing others) that people with AD use more "uh" but less "um", i.e. filler *types* may matter `[check original]`.

## Links
- Concepts: [silent and filled pauses](../concepts/silent-and-filled-pauses.md), [non-verbal vocalisations](../concepts/non-verbal-vocalisations.md)

## [check] items
1. Peer-reviewed venue and licence.
2. The cited AD "uh"/"um" finding (secondary).
