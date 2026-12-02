---
id: sources/2022-fenech-perceived-personality-state-groups
type: source
title: "Perceived personality state estimation in dyadic and small group interaction with deep learning methods"
label: public
authors: Fenech K, Fodor Á, Bergeron SP, Saboundji RR, Oertel C, Lőrincz A
year: 2022
venue: "arXiv:2211.04979v1 [cs.HC], 9 Nov 2022 (preprint)"
link: https://arxiv.org/abs/2211.04979
pdf_licence: "[check] (none printed; arXiv)"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "English (and other) multimodal interaction corpora: MULTISIMO (validation against 8 external raters), UDIVA (dyads, 4 tasks), ELEA and AMI (small groups); thin-slice perceived big-five estimation; no clinical samples"
status: draft
reviewed_by:
---

# Fenech et al. 2022 — perceived personality state in dyads and small groups (PerPerE precursor)

## Question
Can a multimodal transformer estimate perceived big-five personality states from thin slices of interaction as well as human raters? Do perceived personalities cluster within collaborating groups?

## Data
- MULTISIMO (8 external raters' perceived personality); UDIVA (dyads, several tasks); ELEA (emergent-leader groups, with a group performance metric); AMI meeting corpus.

## Methods
- Multimodal linear transformer trained for perceived personality (first impressions) and applied to thin slices; session averages per person.
- ICC(2,k) of human raters; TOST equivalence of model error vs individual raters; PERMANOVA for group clustering; meta-traits (stability, plasticity).

## Claims (evidence)
- Human rater ICC(2,k): openness 0.55, conscientiousness 0.62, emotional stability 0.57, extraversion 0.81, agreeableness 0.43; plasticity 0.80, stability 0.62.
- Model absolute error was equivalent to at least half of the human raters for the big-five traits. For meta-traits: plasticity equivalent to 3 of 8 raters, stability to 7 of 8.
- Perceived personality clustered by group in ELEA and AMI (p < .001). In UDIVA it clustered in only 1 of 4 tasks (the collaborative task). In ELEA no clustering was found for self-reported personality.
- Group-average *perceived* personality predicted group performance better than group-average *self-reported* personality.

## Hypotheses / authors' interpretations
- In collaborative tasks, how personality is expressed converges within the group (a "group personality").

## Limitations
- Preprint; perceived (other-report) labels only in MULTISIMO; ELEA has one session per group.

## Contradictions / context differences
- Perceived personality behaves as a **state** (task- and group-dependent), unlike stable self-reported traits. This is the construct basis for PerPerE.

## Links
- Concepts: [perceived personality estimation](../concepts/perceived-personality-estimation.md)
- Related: [Fodor 2022](2022-fodor-multimodal-sentiment-personality-transformers.md)

## [check] items
1. Peer-reviewed version and licence.
