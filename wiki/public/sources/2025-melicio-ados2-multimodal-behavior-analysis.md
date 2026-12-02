---
id: sources/2025-melicio-ados2-multimodal-behavior-analysis
type: source
title: "Multimodal framework for automatic behavior analysis of children with autism during ADOS-2"
label: public
authors: Dos Santos Melício BC, Karaköse K, Fodor Á, Xiang L, Varga V, Soorya L, Dillon E, Kun P, Sárkány A, Chetouani M, Fenech K, Lőrincz A
year: 2025
venue: Cognitive Computation (2025) 17:137
link: https://doi.org/10.1007/s12559-025-10481-7
pdf_licence: "CC BY 4.0 (© The Author(s) 2025)"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "English ADOS-2 Module 3 Construction Task recordings from Rush University Medical Center (proprietary dataset; ~29 participant IDs in the verbal-request evaluation); verbally fluent children/adolescents 5–14; rule-based + deep-learning event detection; added smart-glass gaze/blink analysis"
status: draft
reviewed_by:
---

# Dos Santos Melício et al. 2025 — composite-AI detection of requests during ADOS-2 (English)

## Question
Can a composite AI framework (deep-learning modules + rules) detect verbal and non-verbal requests and eye contact during the ADOS-2 Construction Task?

## Data
- Proprietary ADOS-2 recordings (Rush University Medical Center IRB). Module 3, Construction Task. Evaluation figures show 29 participant IDs for verbal requests.

## Methods
- Body/hand pose, object detection, segmentation and tracking, hand–object manipulation (reach/grab rules).
- Speech: Whisper large-v3 ASR and TitaNet-L diarisation; NLU for requests.
- Smart glasses (Tobii) for gaze and blinking to detect eye contact; text- and audio-based synchronisation between cameras.
- Rule-based episode detection. A detection is valid if the 2–6 s detected window contains the ~2 s annotated request. Rules were applied to all videos (no training split).

## Claims (evidence)
- Request detection F1: **94% verbal**, **73% non-verbal**. False negatives for verbal requests were attributed to Whisper transcription errors. Non-verbal (gesture) requests: 4 TP, 3 FN, 0 FP, 23 TN (as extracted).

## Hypotheses / authors' interpretations
- The framework can save clinician time by pointing to key moments and can capture cues hard to track while administering ADOS-2.

## Limitations
- Small proprietary dataset; rules designed and evaluated on the same videos.

## Contradictions / context differences
- Behaviour detection supports, but does not replace, clinician scoring. No diagnostic accuracy is reported.

## Links
- Condition: [autism spectrum disorder](../conditions/autism-spectrum-disorder.md)
- Concepts: [dialogue and turn-taking features](../concepts/dialogue-and-turn-taking-features.md)
- Related method: [BlinkLinMulT](2023-fodor-blinklinmult-eye-blink-detection.md)
