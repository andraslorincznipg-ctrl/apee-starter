---
id: datasets/szeged-columbia-en-hu-mci-cohort
type: dataset
title: Szeged–Columbia English/Hungarian MCI cohort
label: public
sources:
  - path: wiki/public/sources/2022-kalman-sgap-mci-english-hungarian.md
  - path: wiki/public/sources/2021-gosztolya-cross-lingual-mci.md
evidence_level: n/a
version: 1
updated: 2026-11-26
validity_range: "As described in the listed sources"
status: draft
reviewed_by:
---

# Szeged–Columbia English/Hungarian MCI cohort

## Properties as stated
- 88 recruited, 66 included: English (NYSPI / Columbia, New York) 19 HC / 14 MCI; Hungarian (Szeged) 20 HC / 13 MCI.
- Age ≥ 60, ≥ 8 years of education, native English/Hungarian; MMSE ≥ 24; depression screened with GDS-30 (EN) or GDS-15 (HU).
- One previous-day monologue over a mobile phone call, recorded by a call-recorder app, 8 kHz.
- Ethics: NYSPI–Columbia IRB protocol 7611; Szeged 231/2017-SZTE.

## Used by
- [Kálmán 2022](../sources/2022-kalman-sgap-mci-english-hungarian.md) (univariate statistics, ROC)
- [Gosztolya 2021](../sources/2021-gosztolya-cross-lingual-mci.md) (SVM, cross-lingual ASR)

## Contradictions / context differences
- Hungarian HC MMSE: 28.85 ± 0.813 (Kálmán 2022) vs 28.28 ± 0.813 (Gosztolya 2021) `[check]`.
- MMSE as objective criterion: both languages (Kálmán 2022) vs Hungarian sample only (Gosztolya 2021) `[check]`.
- The two papers reach different conclusions on silent vs filled pauses for the Hungarian sample; see [silent and filled pauses](../concepts/silent-and-filled-pauses.md).
