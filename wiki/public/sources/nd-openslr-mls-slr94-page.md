---
id: sources/nd-openslr-mls-slr94-page
type: source
title: "Multilingual LibriSpeech (MLS), OpenSLR resource SLR94 (web page)"
label: public
authors: "OpenSLR page; dataset paper: Pratap V, Xu Q, Sriram A, Synnaeve G, Collobert R (2020)"
year: n.d.
venue: "OpenSLR web page SLR94; cites arXiv:2012.03411 (2020)"
link: https://www.openslr.org/94/
pdf_licence: "[check] (print of a web page; no licence for the page printed)"
evidence_level: E5
version: 2
updated: 2026-11-27
validity_range: "Read audiobook speech (LibriVox), 8 languages; resource description"
status: draft
reviewed_by:
---

# Multilingual LibriSpeech (MLS) — OpenSLR SLR94

## Content
- Large multilingual corpus derived from LibriVox read audiobooks; 8 languages: English, German, Dutch, Spanish, French, Italian, Portuguese, Polish.
- **Dataset licence printed on the page: CC BY 4.0.**
- ASR resources: train/dev/test per language plus limited-supervision sets (10 h, 1 h, 10 min). Download sizes (flac): English 2.4 TB, German 115 GB, Dutch 86 GB, French 61 GB, Spanish 50 GB, Italian 15 GB, Portuguese 9.3 GB, Polish 6.2 GB (opus versions smaller).
- LM resources: LM corpora and pre-trained 3-gram and 5-gram LMs per language.
- The page says the dataset was updated after the INTERSPEECH paper (more hours, better transcripts) and points to the arXiv paper for accurate statistics.

## Claims (evidence)
- None (resource description). Hours per language are not printed here `[check arXiv:2012.03411]`.

## Contradictions / context differences
- Read audiobook speech: pausing is shaped by text punctuation and reading style, not by spontaneous planning. Not suitable as a norm for spontaneous-speech pause parameters; usable for ASR/aligner training.
- No Hungarian, Danish or Catalan.

## Links
- Dataset: [Multilingual LibriSpeech](../datasets/multilingual-librispeech.md)

## [check] items
1. Hours per language and speaker counts (arXiv paper).
