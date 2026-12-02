---
id: sources/2023-robin-longitudinal-speech-composite-ad
type: source
title: "Automated detection of progressive speech changes in early Alzheimer's disease"
label: public
authors: Robin J, Xu M, Balagopalan A, Novikova J, Kahn L, Oday A, Hejrati M, Hashemifar S, Negahdar M, Simpson W, Teng E
year: 2023
venue: "Alzheimer's & Dementia: Diagnosis, Assessment & Disease Monitoring 15:e12445"
link: https://doi.org/10.1002/dad2.12445
pdf_licence: "CC BY-NC-ND (Creative Commons Attribution-NonCommercial-NoDerivs; version not printed [check]); © 2023 Winterlight Labs Inc and Genentech, Inc."
evidence_level: E2
version: 1
updated: 2026-11-26
validity_range: "English-speaking US participants aged 50–80 with amyloid-confirmed prodromal-to-mild AD (MMSE ≥ 20, CDR 0.5–1) in the Tauriel phase 2 trial (semorinemab and placebo arms pooled); CDR-interview 'recent experiences' speech on tablets; 18 months; no healthy controls"
status: draft
reviewed_by:
---

# Robin et al. 2023 — a longitudinal speech composite in early AD (English)

## Question
Which automated speech and language measures change over 18 months in early AD, and can they form a composite endpoint?

## Data
- Subset of the Tauriel phase 2 trial (NCT03289143). Training set n = 101 and a held-out test set n = 29 from the same trial, matched on demographics and clinical scores.
- Amyloid confirmed by PET or CSF. Trial arms were pooled because they performed similarly on all clinical outcomes.
- Visits: screening, baseline, 6, 12, 17, 18 months (Oct 2017 – Jul 2020).
- 1100 audio samples; 178 (16%) not analysable: poor audio 113, inaudible/missing speech 53, non-English 6, other 6.
- Data: patient-level data requestable via Vivli.

## Methods
- Speech from the CDR interview (recent week/month experiences; mean ≈ 217 s) recorded on tablets. Human transcriptionists segmented, diarised and transcribed it, including filled and unfilled pauses.
- Winterlight pipeline: > 500 acoustic, lexical, semantic and syntactic features.
- Linear mixed models (time, age, sex, education; random intercept) on the training set only. Nine features with time effects at p < 0.001 were summed as equally weighted z-scores into a composite.
- Test–retest ICC (screening vs baseline; 17 vs 18 months). Composite replicated on the held-out set.

## Claims (evidence)
- Nine features changed over time: shorter and more frequent words, lower syntactic depth, fewer nouns, more particles and pronouns, and three MFCC features.
- Feature ICCs ranged 0.20–0.70; MFCC variance features were the most stable (> 0.65); composite ICC 0.50–0.55 (training), 0.64–0.69 (test).
- Time effect: composite β = 0.29, similar to CDR-SB (0.30) and ADCS-ADL (−0.30), numerically larger than ADAS-Cog (0.22), MMSE (−0.23) and RBANS (−0.15). The slope was significantly steeper than RBANS and the ADAS-Cog language subscales.
- The composite's change correlated with change in ADAS-Cog Word Finding Difficulty (r = 0.49), CDR-SB (0.45) and the ADAS-Cog language composite (0.44).
- Held-out test set: time effect β = 0.26, all features changing in the same direction.

## Hypotheses / authors' interpretations
- A speech composite could serve as a low-burden, remote endpoint for monitoring progression and treatment response.
- Replacing human transcription by ASR could fully automate the composite.

## Limitations (stated by the authors)
- No healthy control group, so ageing cannot be excluded as the cause of change.
- Modest sample; possible phenotype heterogeneity (e.g. logopenic aphasia).
- Mostly white, English-speaking, high-school-educated US participants.
- Structured clinical-interview setting.

## Contradictions / context differences
- **No temporal (pause) features** entered the composite. Pause changes are central in the S-GAP literature ([temporal speech parameters](../concepts/temporal-speech-parameters.md)), but here only lexical, syntactic and MFCC features showed consistent 18-month change.
- Linguistic features had low test–retest reliability (ICC 0.20–0.51), which the authors attribute to open-ended content.

## Links
- Condition: [Alzheimer's disease](../conditions/alzheimers-disease.md)
- Concepts: [test–retest reliability and longitudinal change](../concepts/test-retest-reliability-and-longitudinal-change.md), [linguistic features of spontaneous speech](../concepts/linguistic-features-of-spontaneous-speech.md)

## [check] items
1. Version of the CC BY-NC-ND licence.
