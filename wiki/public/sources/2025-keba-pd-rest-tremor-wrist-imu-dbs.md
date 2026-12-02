---
id: sources/2025-keba-pd-rest-tremor-wrist-imu-dbs
type: source
title: "Assessing Parkinson's rest tremor from the wrist with accelerometry and gyroscope signals in patients with deep brain stimulation: an observational study"
label: public
authors: Keba M, Bachmann M, Lass J, Rätsep T
year: 2025
venue: J. Clin. Med. 2025, 14, 2073
link: https://doi.org/10.3390/jcm14062073
pdf_licence: "CC BY 4.0 (© 2025 by the authors; MDPI)"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "18 Estonian PD patients with bilateral STN-DBS; wrist IMU during MDS-UPDRS 3.17 rest-tremor examination in DBS on/off (and dopa on/off) states; 108 tremor segments; observational"
status: draft
reviewed_by:
---

# Keba et al. 2025 — wrist IMU features of rest tremor under DBS

## Question
Which accelerometer and gyroscope features at the wrist best match the MDS-UPDRS rest-tremor amplitude rating (item 3.17)?

## Data
- 18 PD patients (15 men; age 59.5) with bilateral subthalamic DBS; 108 tremor segments in DBS-on/off states. MDS-UPDRS III fell by 32.2 points with stimulation (dopa-off); median tremor amplitude score fell by 3 points.

## Methods
- Wrist IMU; features: mean linear acceleration, mean angular velocity, RMS, maximum amplitude, 3–7 Hz band power. Log-transformed; linear regression against item 3.17; ICC.

## Claims (evidence)
- All features correlated strongly with the tremor rating. Accelerometry r = 0.964–0.970; gyroscope r = 0.942–0.956.
- Best: mean linear acceleration (r = 0.970, R² = 0.940, ICC = 0.921).

## Hypotheses / authors' interpretations
- Simpler accelerometry features are preferable for wrist-worn tremor assessment under DBS.

## Limitations (stated by the authors)
- No consensus methods across studies; small sample; clinical setting.

## Contradictions / context differences
- Not a speech study; it measures a different motor sign (tremor) in a DBS cohort.
- Segments are repeated within 18 patients, so correlations over 108 segments are not independent `[check analysis unit]`.

## Links
- Condition: [Parkinson's disease](../conditions/parkinsons-disease.md)
- Concept: [wearable and movement sensing](../concepts/wearable-and-movement-sensing.md)

## [check] items
1. Whether the regression and ICC accounted for repeated segments per patient.
