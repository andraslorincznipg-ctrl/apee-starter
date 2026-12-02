---
id: datasets/bea
type: dataset
title: BEA Hungarian spontaneous speech database
label: public
sources:
  - path: wiki/public/sources/2022-kalman-sgap-mci-english-hungarian.md
  - path: wiki/public/sources/2025-felletar-bpd-coherence-temporal.md
  - path: wiki/public/sources/2018-toth-asr-mci-detection.md
  - path: wiki/public/sources/2019-gosztolya-mci-mad-asr-linguistic.md
  - path: wiki/public/sources/2021-gosztolya-cross-lingual-mci.md
  - path: wiki/public/sources/nd-hun-ren-bea-project-page.md
evidence_level: n/a
version: 4
updated: 2026-11-27
validity_range: "Usage as reported in the listed sources"
status: draft
reviewed_by:
---

# BEA (Hungarian spontaneous speech)

Properties below are only those stated in ingested sources. The BEA database paper (arXiv:2511.13529) is not yet ingested; the project web page is.
Access and licence: `licences/REGISTER.md` `[check]`.

## Use as ASR training data
- Tóth 2018 and Gosztolya 2019: ≈7 h, mostly elderly speakers; annotation extended with filled pauses, breath intakes/exhales, laughter, coughs, gasps.
- Gosztolya 2021: 116 speakers, 44 h. Filled pauses are 1.7% of phones and 5.0% of duration; silence is 22% of duration in this subset.
- Kálmán 2022: subset of 116 speakers, ≈ 44 h, downsampled to 8 kHz; hold-out of 10 speakers (3 h 23 min) for accuracy.
- Felletár 2025: 60 h subset, augmented to 240 h.

Links: [S-GAP Test](../methods/s-gap-test.md)

## Project description (HUN-REN page)
- Three corpora, > 500 h of spontaneous Hungarian monologue and dialogue, to be segmented and annotated at phoneme, word and prosodic-phrase level and made available for research; ASR, aligner and prosodic-annotation models planned ([HUN-REN page](../sources/nd-hun-ren-bea-project-page.md), E5).
- The clinical papers above used 7–60 h subsets; which corpus/release they came from is not stated `[check]`.
