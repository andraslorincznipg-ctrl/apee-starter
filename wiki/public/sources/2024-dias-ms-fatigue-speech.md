---
id: sources/2024-dias-ms-fatigue-speech
type: source
title: "Detecting fatigue in multiple sclerosis through automatic speech analysis"
label: public
authors: Dias M, Dörr F, Garthof S, Schäfer S, Elmers J, Schwed L, Linz N, Overell J, Hayward-Koennecke H, Tröger J, König A, Dillenseger A, Tackenberg B, Ziemssen T
year: 2024
venue: Frontiers in Human Neuroscience 18:1449388
link: https://doi.org/10.3389/fnhum.2024.1449388
pdf_licence: "CC BY (Creative Commons Attribution License; version not printed [check])"
evidence_level: E3
version: 2
updated: 2026-11-26
validity_range: "Native German-speaking adults (≥18), MS Center Dresden; pwMS mostly RRMS (119/142), mean EDSS ≈3; tablet internal microphone, quiet room, supervised; picture description + positive/negative storytelling; cross-sectional, single session"
status: draft
reviewed_by:
---

# Dias et al. 2024 — fatigue in MS from free speech (German)

## Question
Can automated analysis of free speech detect fatigue in people with MS (pwMS)?

## Data
- 297 participants after pre-processing: 142 pwMS (RRMS 119, PPMS 11, SPMS 10, other/unknown 2) and 155 healthy controls (HC), all native German speakers, recruited at the MS Center Dresden. 25 participants were excluded for incomplete tasks or any audio file < 5 s.
- pwMS ≈4 years older than HC (43.97 vs 39.7 y, p < .001); mostly female in both groups.
- Fatigue: FSMC (total, motor, cognitive). Fatigued = FSMC total ≥ 43. FSMC and HADS scores higher in pwMS (p < .001); FSMC total 57.13 vs 32.03.
- **Data availability:** not readily available "because of commercial conflict" (requests to ki:elements).

## Methods
- Nine-task speech protocol on the tablet app *Mili* (ki:elements); only three free-speech tasks analysed: picture description, positive and negative personal story.
- Acoustic features from audio; linguistic features from **Google speech-to-text** ASR transcripts (spot-checked by listening); feature extraction with ki:elements **SIGMA 14.0.0**. A speech biomarker for cognition (**SB-C**, described by the authors as proprietary) from verbal fluency and CVLT.
- 362 features ranked by mutual information; SVM on pwMS and HC together; k = 10–250 features; "10-fold cross validation on a 10% left-out test set", metrics averaged over the 10 iterations. k chosen by visual inspection of the performance curve.
- Spearman correlations of the 27 features selected in all 10 folds with FSMC; partial correlations controlling for EDSS; multiplicity-adjusted p-values reported.

## Claims (evidence)
- All free-speech tasks + SB-C, 150 features: **AUC 0.74**, balanced accuracy 0.67.
- Picture description only, 70 features: **AUC 0.68**, balanced accuracy 0.62; more features improved performance only marginally.
- Selected features are mostly speech structure (pause duration, speech rate) and voice quality (pitch-related).
- Picture-description correlations with FSMC total (adjusted p < .05): mean pause duration ρ = 0.263, pause-duration SD 0.234, pause rate 0.149, F1 relative energy SD 0.188; negative: speech ratio −0.237, adjective rate −0.184, Brunet's index −0.161.
- **Controlling for EDSS**, only speech ratio remained significant: cognitive fatigue ρ = −0.283 (p = .001, adj. p = .019), total fatigue ρ = −0.264 (adj. p = .044).
- FSMC total correlated (EDSS partialled) with HADS depression ρ = 0.555, anxiety 0.542, lower/upper extremity function −0.395/−0.478, Neuro-QoL cognition −0.663; not with SDMT processing speed or memory.

## Hypotheses / authors' interpretations
- Speech ratio may be a specific marker of (cognitive) fatigue independent of disability.
- A single picture-description task may suffice, lowering patient burden; could be run in video calls.
- Longitudinal follow-up is proposed to capture fatigue fluctuation.

## Limitations (stated by the authors)
- German only; mostly female sample.
- Cross-sectional; fatigue fluctuates within and between days.
- Correlations are moderate.

## Funding and conflicts (as printed)
Partly funded by BMBF (MSPEECH, 16SV9232) and F. Hoffmann-La Roche; several authors are ki:elements employees/shareholders or Roche employees.

## Contradictions / context differences
- "Speech ratio", "pause rate" and "mean pause duration" are SIGMA features; the main text gives no formulas or pause threshold, so they cannot be equated with S-GAP parameters `[check supplementary material]`. See [temporal speech parameters](../concepts/temporal-speech-parameters.md).

## Links
- Condition: [multiple sclerosis](../conditions/multiple-sclerosis.md)
- Concepts: [temporal speech parameters](../concepts/temporal-speech-parameters.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md)

## [check] items
1. Table 1 reports identical values, 23.48 (6.92), for 9-HPT dominant and non-dominant hand.
2. Exact cross-validation protocol, including whether feature selection was nested within folds.
3. Definitions of speech ratio, pause rate and pause threshold (supplementary material).
4. Version of the CC BY licence.
