---
id: concepts/self-supervised-speech-embeddings
type: concept
title: Self-supervised speech embeddings as clinical features
label: public
sources:
  - path: wiki/public/sources/2025-gosztolya-alcohol-dependency-wav2vec.md
  - path: wiki/public/sources/2022-sztaho-pd-fragmentation-encodings.md
  - path: wiki/public/sources/2024-jenei-pd-multimodal-phd-booklet.md
evidence_level: n/a
version: 2
updated: 2026-11-26
validity_range: "As used in the listed sources"
status: draft
reviewed_by:
---

# Self-supervised speech embeddings as clinical features

Frame-level representations from pre-trained models (e.g. wav2vec 2.0 / XLSR-53), aggregated by mean and SD over a recording and fed to a simple classifier.

## Uses
| Source | Model | Layer(s) | Task | Result |
|---|---|---|---|---|
| [Gosztolya 2025](../sources/2025-gosztolya-alcohol-dependency-wav2vec.md) | wav2vec2-large-xlsr53-hungarian (8 h CV fine-tune) | last CNN layer (1024) / last transformer layer (2048) | ADS vs HC | AUC 0.885–0.982; outperformed 3 interpretable pause features (AUC 0.73–0.83) |
| [Sztahó 2022](../sources/2022-sztaho-pd-fragmentation-encodings.md) | i-vector (100-dim), x-vector (speaker-verification embeddings) | utterance | PD vs HC, read text | i-vector best, up to 90% accuracy |
| [Jenei 2024](../sources/2024-jenei-pd-multimodal-phd-booklet.md) | x-vector, ECAPA | utterance | PD vs HC across tasks | read text best; sustained vowel ≈ chance (ECAPA) |

## Notes
- The embeddings are not interpretable; the authors call for interpretable features.
- Gosztolya 2025 notes that convolutional-layer features are expected to carry lower-level information (e.g. pauses) and fine-tuned layers phonetic information.
- Speaker-verification embeddings (i-vector, x-vector, ECAPA) are a related but distinct family (supervised on speaker identity); listed here for comparison.

## Related
[silent and filled pauses](silent-and-filled-pauses.md)
