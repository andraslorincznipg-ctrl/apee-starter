---
id: sources/2022-kalman-sgap-mci-english-hungarian
type: source
title: "Temporal speech parameters detect MCI in different languages: validation and comparison of the Speech-GAP Test® in English and Hungarian"
label: public
authors: Kálmán J, Devanand DP, Gosztolya G, Balogh R, Imre N, Tóth L, Hoffmann I, Kovács I, Vincze V, Pákáski M
year: 2022
venue: "Current Alzheimer Research, volume/issue/pages [check]"
link: https://doi.org/10.2174/1567205019666220418155130
pdf_licence: "© Bentham Science Publishers"
evidence_level: E4
version: 2
updated: 2026-11-26
validity_range: "Native English (New York, USA) and native Hungarian (Szeged) speakers aged ≥60, ≥8 y education, MMSE ≥24, depression screened out; one 'tell me about your previous day' monologue over a mobile phone call, 8 kHz; cross-sectional; MCI vs HC only"
status: draft
reviewed_by:
---

# Kálmán et al. 2022 — S-GAP Test® in English and Hungarian (MCI vs HC)

## Question
Does the Hungarian-developed S-GAP Test® recognise MCI in another language (English) as well as in Hungarian?

## Data
- Recruited 88, included 66: English n = 33 (HC 19, MCI 14; Columbia/NYSPI) and Hungarian n = 33 (HC 20, MCI 13; Univ. Szeged).
- MCI vs HC by Petersen's criteria, MMSE as objective measure (30–28 HC; 27–24 MCI).
- Exclusions: GDS-30 > 10 or GDS-15 > 5, MMSE < 24, hearing/speech/articulation problems, substance use history, relevant CT/MRI findings.
- Groups did not differ in sex, age, education or Clock Drawing Test within either language; MCI groups had lower MMSE and higher GDS scores in both languages.
- English sample ethnically mixed (69.7% Caucasian, 24.2% African-American, 6.1% Hispanic); Hungarian sample all Caucasian.

## Methods
- **Task:** spontaneous monologue on "your previous day", elicited by a phone call from a second investigator who then stayed silent; recorded by a call-recorder app, converted to 16-bit PCM mono, 8 kHz. Quality checked by an expert linguist.
- **ASR:** modified HTK, HMM/DNN hybrid; DNN of 5 × 1024 ReLU layers on 40 FBANK + log-energy + Δ + ΔΔ (123 features), 15-frame window. Phone-level recognition, filled pause treated as a special "phoneme", phone-bigram language model.
- **ASR training data:** English — TED-LIUM subset (100 speakers, ≈15 h); Hungarian — BEA subset (116 speakers, ≈44 h); both downsampled to 8 kHz.
- **Pause definition:** speech disruption > 30 ms (silent or filled).
- **ASR accuracy (BEA hold-out, 10 speakers, 3 h 23 min):** Pearson r vs transcript 0.857 (speech tempo) and 0.866 (articulation tempo); 0.920 / 0.914 for segments ≥ 2 s. Silent pauses P 96.1% / R 94.9% / F 95.5; filled pauses P 83.2% / R 69.6% / F 75.8. Filled pauses mostly confused with prolonged phonemes (m / n / a). Accuracy is reported for Hungarian only.
- **15 parameters** (Table 1 of the paper) — see [temporal speech parameters](../concepts/temporal-speech-parameters.md).
- **Statistics:** t / Welch / Mann-Whitney per parameter; ROC with threshold chosen for **maximum sensitivity while specificity > 50%**; MedCalc comparison of AUCs between languages. No correction for multiple testing (stated by authors).

## Claims (evidence)
| Finding | English | Hungarian |
|---|---|---|
| Parameters differing MCI vs HC (p < .05) | 7 of 15 | 5 of 15 |
| Articulation tempo, speech tempo lower in MCI | yes (p < .001) | trend only (p = .070 / .068) |
| Silent & total pause duration rate higher in MCI | yes | yes |
| Silent & total pause average duration higher in MCI | yes | yes |
| Utterance length shorter in MCI | no (p = .065) | yes (p = .018) |
| Best AUC | speech tempo 0.891 (95% CI 0.784–0.998), sens 100%, spec 63.2% | silent pause duration rate 0.746 (0.579–0.914), sens 92.3%, spec 60.0% |
| AUCs differ between languages | none of the 15 (all p > .05) | |

- Four parameters differed in **both** languages: silent pause duration rate, total pause duration rate, silent pause average duration, total pause average duration.
- Between-language differences in absolute values: 8 of 15 parameters differed between English and Hungarian HC, 9 of 15 between English and Hungarian MCI. English speakers spoke longer, slower and with more pauses.

## Hypotheses / authors' interpretations (not tested here)
- Pause features reflect word-retrieval and planning difficulty, linked in cited work to hippocampal and frontopolar changes.
- The weaker tempo effect in Hungarian may be due to the task: earlier Hungarian studies used a one-minute silhouette film-retelling task instead of "previous day".
- S-GAP may serve for remote screening and as an objective measure of pharmacotherapy effects.
- Language-specific norms are needed before international use.

## Limitations (stated by the authors)
- Small sample, few MCI cases.
- No multiple-comparison correction.
- Thresholds chosen to maximise sensitivity, lowering specificity.

## Contradictions / context differences
- **Tempo effect differs by language/task** within S-GAP literature: significant in English here, only a trend in Hungarian here, significant in earlier Hungarian film-retelling studies (as stated by the authors; those studies not yet ingested) `[check when ingested]`.
- **Definition of "articulation tempo"** differs from [Felletár 2025](2025-felletar-bpd-coherence-temporal.md): see [temporal speech parameters](../concepts/temporal-speech-parameters.md#contradictions--context-differences).

## Links
- Method: [S-GAP Test](../methods/s-gap-test.md)
- Concepts: [temporal speech parameters](../concepts/temporal-speech-parameters.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md)
- Condition: [mild cognitive impairment](../conditions/mild-cognitive-impairment.md)
- Datasets: [BEA](../datasets/bea.md), [TED-LIUM](../datasets/ted-lium.md)

## [check] items
1. Volume, issue and pages of the published version.
