---
id: sources/2025-felletar-bpd-coherence-temporal
type: source
title: "Associations between coherence and temporal parameters of narrative speech production in borderline personality disorder"
label: public
authors: Felletár F, Gosztolya G, Yang ZG, Hoffmann I, Babarczy A, Unoka ZS
year: 2025
venue: Journal of Psychiatric Research 188:218–228
link: https://doi.org/10.1016/j.jpsychires.2025.05.063
pdf_licence: "CC BY-NC-ND 4.0"
evidence_level: E4
version: 3
updated: 2026-12-02
validity_range: "Native Hungarian adults (mean age ≈27, mostly female), BPD with clinical documentation (F60.3) incl. comorbidities vs self-reported healthy controls; lavalier mic, dictaphone, quiet room; five narrative tasks; cross-sectional"
status: draft
reviewed_by:
---

# Felletár et al. 2025 — coherence and temporal parameters in BPD narratives (Hungarian)

## Question
Do people with BPD differ from healthy controls (HC) in narrative coherence and temporal speech
parameters, and do coherence and timing relate differently in BPD?

## Data
- BPD n = 33 (28 F / 5 M), HC n = 31 (26 F / 5 M); matched on sex, age (≈27 y) and education (≈15 y).
- Recruitment: convenience (social media) and snowball sampling. BPD required clinical documentation of F60.3; comorbidities allowed (23/33, incl. bipolar 8, depressive 7, anxiety 6, substance use 4). HC self-reported health; no psychiatric prescreening.
- Five recordings per person, collected in the listed sequence of steps: previous day, read-story recall ("origin of dishwashing"), three three-picture sequences (family, peers, romance) that participants first ordered.

## Methods
- **Temporal parameters:** S-GAP-type pipeline (cites [Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md)). Modified HTK HMM/DNN, FBANK + Δ + ΔΔ; DNN trained on 60 h of BEA, augmented to 240 h with noise, background speech and reverberation. Phone-level recognition including silent and filled pauses, **breath intakes and sighs**. 11 parameters (utterance length, articulation rate, speech rate, and duration/number/average length/frequency of silent and of filled pauses).
- **Coherence:** transcripts from Alrite ASR, manually corrected, disfluencies removed; Hungarian BERT-based Sentence Transformer; cosine similarity. Local = mean similarity of consecutive clauses; global = mean similarity of each clause to the whole document; recall = similarity of recalled vs read story. See [narrative coherence](../concepts/narrative-coherence.md).
- **Statistics:** linear mixed-effects models, Group (2) × Task (5), random intercept per participant; Bonferroni-corrected simple effects; χ² on picture orders; Spearman correlations within each group, controlled for task, only for variables that differed between groups.

## Claims (evidence)
- Group main effects (BPD vs HC): **lower global coherence** (F = 6.79, p = .011), lower articulation rate (p = .006) and speech rate (p = .002), more silent pauses (p = .047) and filled pauses (p < .001), higher frequency (p = .003) and duration (p = .040) of filled pauses.
- No group difference in local coherence (p = .160), utterance length, silent pause frequency/duration or average pause lengths.
- Group × Task: global coherence and articulation rate differed only in the three picture tasks; number of silent pauses only in "peers" (Bonferroni-corrected).
- Picture ordering differed for the romance sequence (χ²(4) = 19.3, p < .001, V = 0.55); the typical BPD order had lower global coherence.
- No group difference in story-recall similarity (p = .124); no correlation of recall with other narrative variables.
- Within BPD, global coherence correlated **negatively with speech rate** (r = −0.30, p < .001) and positively with the number of silent (0.20) and filled pauses (0.20). In HC the speech-rate and silent-pause relations showed the opposite, non-significant tendency; only filled-pause frequency correlated (0.18, p = .024).

## Hypotheses / authors' interpretations
- Lower global coherence may reflect mentalization deficits and/or poor inhibition (semantic control) in BPD.
- More filled pauses may reflect conceptualisation and sentence-planning difficulty.
- Progressive articulation-rate gap across tasks may indicate cognitive fatigue from task accumulation.
- People with BPD "might benefit from speaking at a slower pace" to improve coherence. The study is correlational; this was not tested as an intervention.

## Limitations (stated by the authors)
- Cross-sectional; small sample.
- No neuropsychological testing; HC not prescreened; no medication data.
- A larger follow-up study is announced.

## Contradictions / context differences
- **Articulation rate definition** differs from [Kálmán 2022](2022-kalman-sgap-mci-english-hungarian.md): here phones per second *excluding pause time* (values ≈14–15/s, above speech rate ≈9–10/s); in Kálmán 2022 Table 1, phonemes without hesitations / *total utterance length* (values ≈7–10/s, below speech tempo). See [temporal speech parameters](../concepts/temporal-speech-parameters.md#contradictions--context-differences).
- **ASR version** differs from Kálmán 2022 (60 h → 240 h augmented BEA vs 44 h BEA at 8 kHz; adds breath and sigh classes).
- **Recording setup** (dictaphone + lavalier) differs from the phone-call setup of Kálmán 2022.

## Links
- Condition: [borderline personality disorder](../conditions/borderline-personality-disorder.md)
- Concepts: [narrative coherence](../concepts/narrative-coherence.md), [temporal speech parameters](../concepts/temporal-speech-parameters.md), [silent and filled pauses](../concepts/silent-and-filled-pauses.md)
- Method: [S-GAP Test](../methods/s-gap-test.md)
- Dataset: [BEA](../datasets/bea.md)

## [check] items
1. Table 1 prints bipolar disorders as "8 (37.78)" while 8/23 = 34.78%.
2. Table 4 prints global coherence SD 0.004 (BPD) vs 0.036 (HC).
3. Pause threshold (ms) is not stated.
4. How breath intakes and sighs enter the 11 parameters is not stated.
