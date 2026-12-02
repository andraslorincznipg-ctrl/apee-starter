---
id: conditions/parkinsons-disease
type: condition
title: Parkinson's disease and prodromal parkinsonism
label: public
sources:
  - path: wiki/public/sources/2022-sztaho-pd-fragmentation-encodings.md
  - path: wiki/public/sources/nd-sztaho-pd-severity-hungarian-speech-tasks.md
  - path: wiki/public/sources/2024-jenei-pd-multimodal-phd-booklet.md
  - path: wiki/public/sources/2024-kouba-smartphone-calls-irbd-parkinsonism.md
  - path: wiki/public/sources/2025-keba-pd-rest-tremor-wrist-imu-dbs.md
  - path: wiki/public/sources/2024-oosterhof-slow-speed-nl-protocol-abstract.md
evidence_level: n/a
version: 2
updated: 2026-11-27
validity_range: "Findings as reported in the listed sources"
status: draft
reviewed_by:
---

# Parkinson's disease (PD) and prodromal parkinsonism

## Findings by source
| Source | Lang | n | Level | Finding |
|---|---|---|---|---|
| [Sztahó 2022](../sources/2022-sztaho-pd-fragmentation-encodings.md) | HU | 85 PD / 85 HC, read text | E3 | up to 90% accuracy (i-vector); telephone codecs cost 2–3% |
| [Sztahó 2019](../sources/nd-sztaho-pd-severity-hungarian-speech-tasks.md) | HU | 55 PD / 33 HC, 6 tasks | E4 | monologue 89.3%; H-Y regression ρ 0.787 |
| [Jenei 2024](../sources/2024-jenei-pd-multimodal-phd-booklet.md) | HU | 39 PD / 39 HC (+ multimodal set) | E4 | read text best; speech ≈ drawing + motion fusion |
| [Kouba 2024](../sources/2024-kouba-smartphone-calls-irbd-parkinsonism.md) | CS | 21 iRBD / 26 PD / 25 HC | E4 | everyday smartphone calls + reading: AUC 0.85 iRBD vs HC; ~18 min speech sufficient |
| [Keba 2025](../sources/2025-keba-pd-rest-tremor-wrist-imu-dbs.md) | — (IMU) | 18 PD with DBS | E4 | wrist accelerometry tracks rest-tremor rating (r 0.97) |
| [Oosterhof 2024](../sources/2024-oosterhof-slow-speed-nl-protocol-abstract.md) | — (smartwatch) | 110 iRBD planned | E5 | remote exercise RCT protocol; step count primary; no speech |

## Context differences
- **Best speech task:** monologue (Sztahó 2019) vs read text (Jenei 2024). Features and datasets differ.
- **Hungarian datasets** from BME may overlap ([Hungarian Parkinson's speech datasets](../datasets/hungarian-parkinsons-speech-datasets.md)).
- No ingested PD study yet uses S-GAP temporal parameters.

## Related
[recording quality and channel effects](../concepts/recording-quality-and-channel-effects.md) · [wearable and movement sensing](../concepts/wearable-and-movement-sensing.md)
