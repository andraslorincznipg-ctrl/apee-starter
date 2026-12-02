---
id: sources/2020-agurto-acoustic-prosodic-psychosis-chr
type: source
title: "Analyzing acoustic and prosodic fluctuations in free speech to predict psychosis onset in high-risk youths"
label: public
authors: Agurto C, Pietrowicz M, Norel R, Eyigoz EK, Stanislawski E, Cecchi G, Corcoran C
year: 2020
venue: "2020 42nd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC), pp. 5575–5579"
link: https://doi.org/10.1109/EMBC44109.2020.9176841
pdf_licence: "©2020 IEEE"
evidence_level: E4
version: 2
updated: 2026-11-27
validity_range: "English-speaking CHR youths aged 14–27 (NYSPI COPE, interviews 2007–2012), 32 analysed (5 converters); ~1-h open-ended interviews cut into 2-min clips; baseline only"
status: draft
reviewed_by:
---

# Agurto et al. 2020 — acoustic/prosodic fluctuations and psychosis onset in CHR youths (English)

## Question
Can the variability of acoustic and prosodic features across an interview infer symptom ratings and predict conversion to psychosis?

## Data
- 34 CHR recruited, 2 removed (incomplete audio) → 32 analysed. The text says 5 converted and 29 did not `[check: sums to 34]`.
- Converters 80% male, mean age 22.2; non-converters 59% male, 21.7.

## Methods
- Interviewer speech removed; 2-min clips; per-feature SD across clips (fluctuation).
- Features: pitch (Praat), MFCCs, spectral/chroma, vowel space (formants), jitter/shimmer/HNR, rhythm (automatic syllables; pauses at −25 dB, ≥ 100 ms; speech and articulation rate in syllables/s).
- Experiment 1: LASSO, nested 10-fold CV, Pearson r with SIPS/SOPS scores. Experiment 2: L1 logistic regression and RBF-SVM for conversion, overall, gender-corrected and males only.

## Claims (evidence)
- Negative symptom total (SIPS-B) inferred with r = 0.77 (all subjects); GAF r = 0.56.
- Conversion, all subjects: **chance** (AUC 0.50). Gender-corrected: AUC 0.72–0.75. **Males only:** accuracy 0.95, AUC 0.99 (logistic regression).
- Clinical variables alone predicted conversion at or below chance.

## Hypotheses / authors' interpretations
- Paths to psychosis are gender-specific. Acoustic changes may capture social-functioning deficits.

## Limitations
- Only one female converter, so no female model.

## Contradictions / context differences
- The abstract reports prediction "above 90%" without noting that this holds only for the males-only model. All-subject prediction was at chance.
- **Pause threshold** 100 ms at −25 dB vs 30 ms in S-GAP papers. Speech rate is in syllables, not phones.
- Same NYC CHR cohort as [Corcoran 2018](2018-corcoran-psychosis-prediction-language.md) (34 CHR, 5 converters, COPE interviews) `[check]`.

## Links
- Condition: [schizophrenia and psychosis spectrum](../conditions/schizophrenia.md)
- Concepts: [temporal speech parameters](../concepts/temporal-speech-parameters.md)

## [check] items
1. Converter count (5 + 29 = 34 vs 32 analysed).
2. Cohort identity with Corcoran 2018.
