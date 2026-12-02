---
id: concepts/test-retest-reliability-and-longitudinal-change
type: concept
title: Test–retest reliability and longitudinal change of speech measures
label: public
sources:
  - path: wiki/public/sources/2023-robin-longitudinal-speech-composite-ad.md
  - path: wiki/public/sources/2024-hegedus-donepezil-sgap.md
  - path: wiki/public/sources/2025-tang-longitudinal-psychosis-speech-markers.md
  - path: wiki/public/sources/2025-hidalgo-julia-depression-vocal-facial-remote.md
  - path: wiki/public/sources/2022-matcham-radar-mdd-remote-measurement.md
  - path: wiki/public/sources/2025-keba-pd-rest-tremor-wrist-imu-dbs.md
  - path: wiki/public/sources/2024-kouba-smartphone-calls-irbd-parkinsonism.md
  - path: wiki/public/sources/2022-montalban-floodlight-smartphone-ms.md
evidence_level: n/a
version: 5
updated: 2026-11-26
validity_range: "As reported in the listed sources"
status: draft
reviewed_by:
---

# Test–retest reliability and longitudinal change

Within-person trend measurement needs (a) stable repeated measurement (reliability) and (b) sensitivity to real change. These are reported separately here.

## Reliability (reported)
| Source | Measure | Interval | ICC |
|---|---|---|---|
| [Robin 2023](../sources/2023-robin-longitudinal-speech-composite-ad.md) | 9 selected features | screening→baseline (≤ 8 weeks); 17→18 months | 0.20–0.70; MFCC variance > 0.65; linguistic features lower |
| Robin 2023 | speech composite | same | 0.50–0.55 (training), 0.64–0.69 (held-out) |
| [Keba 2025](../sources/2025-keba-pd-rest-tremor-wrist-imu-dbs.md) | wrist mean linear acceleration (tremor) | repeated segments | ICC 0.921 |
| [Montalban 2022](../sources/2022-montalban-floodlight-smartphone-ms.md) | smartphone active tests in MS (cognition, hand, gait) | consecutive 2-week windows | ICC(2,1) 0.61–0.85 (PwMS) |

No test–retest reliability is reported for S-GAP temporal parameters in the ingested sources.

## Longitudinal change (reported)
| Source | Design | Finding |
|---|---|---|
| Robin 2023 | 18-month AD trial cohort, pooled arms | composite time effect β 0.29, similar to CDR-SB |
| [Hegedűs 2024](../sources/2024-hegedus-donepezil-sgap.md) | 24-week open-label donepezil, n = 20 | filled-pause measures decrease; no control arm |
| [Tang 2025](../sources/2025-tang-longitudinal-psychosis-speech-markers.md) | 4 visits over ~6 months, 66 inpatients with psychosis | composite tracks thought disorder, negative and positive symptoms; relationships differ in acute vs stable phases |
| [Hidalgo Julia 2025](../sources/2025-hidalgo-julia-depression-vocal-facial-remote.md) | 6 time points over ~4 months, 954 participants | within-person speaking rate and loudness track PHQ-8; features add R² ≈ 0.04 over the person-mean baseline (0.49) |
| [Matcham 2022](../sources/2022-matcham-radar-mdd-remote-measurement.md) | speech every 2 weeks, up to 24 months, 623 MDD | median 12 speech tasks per person; 82% with any speech data |

## Open questions
- Whether repeated administration of the same task (practice/familiarity) changes pause measures independently of disease or treatment. Neither study includes a control group that could separate this.
- How much do speech features add beyond a person-specific baseline? In Hidalgo Julia 2025 the gain was small.
- How much speech is needed per measurement? About 18 min of everyday calls (≈ 9 calls) or 3 readings reached near-maximal discrimination in Kouba 2024.

## Related
[temporal speech parameters](temporal-speech-parameters.md) · [speech elicitation tasks](speech-elicitation-tasks.md)
