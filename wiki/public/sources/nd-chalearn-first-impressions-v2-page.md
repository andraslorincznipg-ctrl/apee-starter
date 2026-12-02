---
id: sources/nd-chalearn-first-impressions-v2-page
type: source
title: "First Impressions V2 (CVPR'17) — ChaLearn LAP dataset description page"
label: public
authors: "ChaLearn LAP (contact: Escalera S, CVC and University of Barcelona)"
year: n.d.
venue: "Web page, ChaLearn LAP dataset 24 (footer © 2016–2026)"
link: http://chalearnlap.cvc.uab.es/dataset/24/description/
pdf_licence: "[check] (print of a web page; no licence printed)"
evidence_level: E5
version: 1
updated: 2026-11-27
validity_range: "English YouTube vlog clips; crowd (AMT) apparent-personality labels; dataset description"
status: draft
reviewed_by:
---

# ChaLearn First Impressions V2 (CVPR'17)

## Content
- 10,000 clips (average 15 s) from > 3,000 YouTube HD videos of people speaking English to a camera; train/validation/test 3:1:1.
- Labels from Amazon Mechanical Turk: **apparent** big-five traits (extraversion, agreeableness, conscientiousness, neuroticism, openness), each in [0, 1], plus a "job-interview" variable (invite or not), also in [0, 1].
- V2 adds professional transcriptions (Rev): 435,984 words (183,861 non-stopwords), ≈ 43 words per clip; 14,535 unique words.
- Additional released annotations: gender, ethnicity (3 categories) and age group (8 ranges) labels (Kaya, Salah; cite Escalante et al. 2020, IEEE TAC); raw pairwise annotations; predicted attractiveness and perceived age (WACVW 2021).

## Claims (evidence)
- None (dataset description).

## Contradictions / context differences
- Labels are **perceived** (observer) traits from thin slices, which matches PerPerE's target, not self-report.
- Ethnicity has 3 categories only, and clips are English-only YouTube vlogs: cultural and language transfer is untested here.

## Links
- Dataset: [First Impressions V2](../datasets/first-impressions-v2.md)
- Concept: [perceived personality estimation](../concepts/perceived-personality-estimation.md)

## [check] items
1. Licence and terms of use of the clips (YouTube source) and labels.
