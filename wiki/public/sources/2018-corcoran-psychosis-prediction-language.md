---
id: sources/2018-corcoran-psychosis-prediction-language
type: source
title: "Prediction of psychosis across protocols and risk cohorts using automated language analysis"
label: public
authors: Corcoran CM, Carrillo F, Fernández-Slezak D, Bedi G, Klim C, Javitt DC, Bearden CE, Cecchi GA
year: 2018
venue: World Psychiatry 17(1):67–75
link: https://doi.org/10.1002/wps.20491
pdf_licence: "[check] (eScholarship copy; no licence statement extracted)"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "English-speaking clinical high-risk (CHR) youths: UCLA prompt-based 'Story Game' (19 converters / 40 non-converters) and NYC narrative interviews (5 / 29); UCLA recent-onset psychosis (16) vs controls (21); transcripts only; 2–2.5-year follow-up for conversion"
status: draft
reviewed_by:
---

# Corcoran et al. 2018 — automated language analysis predicts psychosis onset across cohorts (English)

## Question
Does an automated semantic-coherence and syntax classifier predict psychosis onset in a second CHR cohort, across elicitation protocols?

## Data
- **UCLA:** 59 CHR (19 converted within 2 years, 40 did not), plus 16 recent-onset psychosis and 21 healthy controls; Caplan's "Story Game" (story retelling, questions, new story). Responses mean < 20 words.
- **NYC:** 34 CHR (5 converted within 2.5 years, 29 did not); ~1-hour open-ended narrative interviews.
- SIPS/SOPS criteria for CHR and conversion.

## Methods
- Transcripts processed with NLTK; latent semantic analysis (TASA corpus) for semantic coherence. UCLA responses were too short for sentence-level coherence, so k-level word-to-word coherence (k = 5–8) was used. Penn Treebank POS tags.
- Factor-based features; logistic regression classifier. Cross-protocol test on NYC after a Procrustes alignment.

## Claims (evidence)
- Classifier: lower semantic coherence, higher variance of coherence, fewer possessive pronouns.
- UCLA intra-protocol: accuracy 83%, post hoc AUC 0.87.
- NYC cross-protocol: accuracy 0.79 (true negatives 24/29, true positives 3/5), AUC 0.72; p < 0.05 by label randomisation.
- Recent-onset psychosis vs controls: accuracy 72%.
- Automated features correlated with earlier manual linguistic predictors (canonical r = 0.71) but not with SIPS/SOPS ratings. Age correlated with some coherence measures.

## Hypotheses / authors' interpretations
- Automated language analysis can improve psychosis prediction and identify targets for remediation.

## Limitations (stated by the authors)
- Sample size; unknown developmental norms.
- Different elicitation methods across cohorts required k-level coherence and an alignment transformation.

## Contradictions / context differences
- The NYC cohort (34 CHR, 5 converters, ~1-h interviews) appears to be the same as in [Agurto 2020](2020-agurto-acoustic-prosodic-psychosis-chr.md) `[check]`.
- Semantic coherence here is LSA-based word/k-level coherence, not the sentence-embedding coherence of [Felletár 2025](2025-felletar-bpd-coherence-temporal.md); see [narrative coherence](../concepts/narrative-coherence.md).

## Links
- Condition: [schizophrenia and psychosis spectrum](../conditions/schizophrenia.md)
- Concepts: [narrative coherence](../concepts/narrative-coherence.md), [linguistic features of spontaneous speech](../concepts/linguistic-features-of-spontaneous-speech.md)

## [check] items
1. Whether the UCLA 83% accuracy is cross-validated or in-sample ("post-hoc analysis yielded an AUC of 0.87").
2. Licence.
3. Identity of the NYC cohort with Agurto 2020 and Bedi et al. 2015.
