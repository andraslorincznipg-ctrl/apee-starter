---
id: sources/2025-hidalgo-julia-depression-vocal-facial-remote
type: source
title: "Identifying vocal and facial biomarkers of depression in large-scale remote recordings: a multimodal study using mixed-effects modeling"
label: public
authors: Hidalgo Julia N, Lewis R, Ferguson C, Goldberg S, Lau W, Swords C, Valdivia G, Wilson-Mendenhall C, Tartar R, Picard R, Davidson R
year: 2025
venue: "Interspeech 2025, Rotterdam, pp. 5263–5267 (as printed)"
link: https://doi.org/10.21437/Interspeech.2025-2560
pdf_licence: "[check] (none printed)"
evidence_level: E2
version: 1
updated: 2026-11-26
validity_range: "US adults with depressive symptoms (PHQ-9 > 5) in the BeWell RCT (NCT05183867; meditation, psychoeducation, usual care), 75.7% female, 77% white; smartphone app with animated character; 90-s video of 'an emotional experience in the last 24 hours'; 6 time points over 4 weeks + 3-month follow-up"
status: draft
reviewed_by:
---

# Hidalgo Julia et al. 2025 — vocal, linguistic and facial markers of depression in remote smartphone recordings (English)

## Question
Which acoustic, linguistic and facial features track depression severity within and between people, in large remote longitudinal recordings?

## Data
- 954 participants with ≥ 3 sessions; 4,875 audio-video sessions (acoustic/linguistic) and 4,307 (facial). PHQ-8 at each of 6 time points.
- Quality exclusions: no interpretable speech; speech < 10% of recording (VAD); low face-tracking confidence, darkness, head scale. Facial exclusion retention was reported per racial group (98–100%).

## Methods
- Transcripts by WhisperX; LIWC-22; RoBERTa fine-tuned on GoEmotions for sentiment. Acoustic features via Parselmouth (timing, prosody, voice quality, spectral). Facial action units via Affdex 2.0 (proprietary).
- 30 features; linear mixed models separating within-person deviation from person mean, AR(1) residuals, cluster-robust errors, Benjamini–Hochberg FDR.
- Mixed-effects ML (ME-LASSO, ME-RF, ME-SVR), 5-fold nested CV, compared against a personalised baseline (the person's own mean PHQ-8).

## Claims (evidence)
- **Within-person:** on less-depressed days, participants spoke faster and louder.
- **Between-person:** speaking rate and articulation rate were associated with depression; also CPP and spectral slope (voice quality). Pitch variability was *positively* associated with severity.
- **Linguistic:** negative sentiment (RoBERTa) had the strongest effect, within and between persons. Self-referential pronouns and emotional tone were significant.
- **Facial:** smile-related action units.
- **Prediction:** ME-RF R² 0.533 (MSE 10.50) vs personalised mean baseline R² 0.492 (MSE 11.40) vs non-mixed RF R² 0.070. Each single modality ≈ R² 0.53.

## Hypotheses / authors' interpretations
- Slower speech reflects psychomotor retardation and possibly cognitive impairment. The pitch-variability direction may reflect gender imbalance.

## Limitations
- Gender and racial imbalance; app-based self-selected sample.

## Contradictions / context differences
- **Pitch variability:** higher variability with more severe depression here, opposite to the "monotonous speech" expectation. The authors note it agrees with a recent meta-analysis. In [Wiseman 2025](2025-wiseman-depression-speech-executive-function.md), pitch variance did not differ between MDD and controls.
- **Within-person gain is modest:** most predictive power comes from knowing the person's own mean (R² 0.49). Features add ≈ 0.04.

## Links
- Condition: [depression](../conditions/depression.md)
- Concepts: [test–retest reliability and longitudinal change](../concepts/test-retest-reliability-and-longitudinal-change.md), [temporal speech parameters](../concepts/temporal-speech-parameters.md)

## [check] items
1. Licence.
