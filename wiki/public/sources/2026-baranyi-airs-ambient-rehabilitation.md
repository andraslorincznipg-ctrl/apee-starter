---
id: sources/2026-baranyi-airs-ambient-rehabilitation
type: source
title: "Adaptive framework for ambient intelligence in rehabilitation assistance"
label: public
authors: Baranyi G, Csibi Zs, Fenech K, Fóthi Á, Gaál Zs, Skaf J, Lőrincz A
year: 2026
venue: Journal of Ambient Intelligence and Humanized Computing 17:141–152
link: https://doi.org/10.1007/s12652-025-05025-8
pdf_licence: "© The Author(s), under exclusive licence to Springer-Verlag GmbH Germany, part of Springer Nature 2025"
evidence_level: E4
version: 1
updated: 2026-11-26
validity_range: "Total-knee-replacement (TKR) home-rehabilitation exercises performed by an expert physiotherapist (43 correct exercises, 263 error videos); smartphone RT-3D reconstruction, body-matched avatar, VLM feedback; no patient evaluation yet"
status: draft
reviewed_by:
---

# Baranyi et al. 2026 — AIRS: ambient intelligence for home rehabilitation

## Question
Can a smartphone-based framework guide recording set-up, localise exercise errors from a single camera, and give useful feedback with vision–language models (VLMs) for home rehabilitation?

## Data
- 43 TKR exercises and 263 error videos (13 error types), all performed by an expert physiotherapist.

## Methods
- Smartphone real-time 3D reconstruction of the room; navigation for camera placement, patient position and initial pose; body-matched avatar for visual feedback (also as a privacy measure).
- Single-camera pose; DTW alignment of error vs reference video; frame pair with the largest skeleton RMSE. Two raters judged localisation.
- VLM feedback: GPT-4 Vision, Phi-3-vision, InternLM-XComposer-2.5, LLaVA 1.6. Compared with ground truth using LLaMA-3-8B embeddings and pairwise judgments.

## Claims (evidence)
- Error localisation: **234 of 263 (89%)** correctly localised by consensus. Raters agreed initially in 245/263 (93.2%), Cohen's κ 0.68. The 29 misses involved subtle errors (e.g. minor balance).
- VLMs: GPT-4 Vision best (81% embedding match with ground truth vs 62–73.5% for open models), but inconsistent. The authors conclude current VLMs are not sufficient for full automation.
- Software components are made available (project page).

## Hypotheses / authors' interpretations
- The avatar addresses privacy and supports AI Act compliance. The framework generalises beyond TKR (not yet evaluated).

## Limitations (stated by the authors)
- Single-camera limits for subtle errors; inconsistent VLM feedback; real-time 3D needs compute; TKR-specific evaluation; no patient testing yet.

## Contradictions / context differences
- Not a speech study. All videos come from one physiotherapist; patient movements may differ.

## Links
- Concept: [wearable and movement sensing](../concepts/wearable-and-movement-sensing.md)
