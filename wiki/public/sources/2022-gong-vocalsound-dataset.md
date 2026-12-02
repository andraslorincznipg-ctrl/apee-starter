---
id: sources/2022-gong-vocalsound-dataset
type: source
title: "VocalSound: a dataset for improving human vocal sounds recognition"
label: public
authors: Gong Y, Yu J, Glass J
year: 2022
venue: "arXiv:2205.03433v2 [cs.SD], 18 Jun 2022 (peer-reviewed venue not printed [check])"
link: https://arxiv.org/abs/2205.03433
pdf_licence: "[check] (none printed; dataset licence on project page [check])"
evidence_level: E3
version: 1
updated: 2026-11-26
validity_range: "Crowdsourced (Amazon Mechanical Turk) acted vocal sounds from 3,365 adults (18–80) in 60 countries: laughter, sighs, coughs, throat clearing, sneezes, sniffs; non-clinical"
status: draft
reviewed_by:
---

# Gong et al. 2022 — VocalSound dataset

## Question
Does a large, class-balanced dataset of human non-speech vocal sounds improve vocal-sound recognition?

## Data
- > 21,000 recordings from 3,365 speakers (60 countries, ages 18–80); six classes. Metadata: age, gender, native language, country, health condition. Dataset and code on GitHub.

## Claims (evidence)
- Adding VocalSound to an existing training set improved recognition of *real* (non-acted) vocal sounds by 41.9%.
- Classifier accuracy on VocalSound: 90.5 ± 0.2% (evaluation set). It varied by group: ages 18–25 91.5%, 26–48 90.1%, 49–80 90.9%; males 89.2%, females 91.9%.

## Limitations (stated by the authors)
- Sounds are acted, not spontaneous.

## Contradictions / context differences
- Includes **sighs** as a class, one of the planned clinical pause categories. Acted sighs may differ from spontaneous sighs in clinical speech.

## Links
- Concept: [non-verbal vocalisations](../concepts/non-verbal-vocalisations.md)
- Dataset: [VocalSound](../datasets/vocalsound.md)

## [check] items
1. Venue; dataset licence.
