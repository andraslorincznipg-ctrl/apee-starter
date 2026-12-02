---
id: sources/2006-ziegler-anonymous-accountable-communities
type: source
title: "A framework for anonymous but accountable self-organizing communities"
label: public
authors: Ziegler G, Farkas C, Lőrincz A
year: 2006
venue: Information and Software Technology 48 (2006) 726–744
link: https://doi.org/10.1016/j.infsof.2005.08.007
pdf_licence: "© 2005 Elsevier B.V. All rights reserved."
evidence_level: E5
version: 1
updated: 2026-11-26
validity_range: "Security architecture and protocols for privacy-preserving web communities; implemented in the SyllabNet anonymous course-evaluation system; no clinical data"
status: draft
reviewed_by:
---

# Ziegler, Farkas & Lőrincz 2006 — anonymous but accountable self-organising communities

## Question
How can a web community keep members anonymous while keeping them accountable, internally and to the outside world, without relying on a single trusted third party?

## Methods
- Two-layer privacy architecture:
  - **external accountability** layer: protects the mapping from real users to base virtual identities; stronger confidentiality;
  - **internal accountability** layer: mappings between virtual identities; relaxed security for efficiency and transparency.
- Trust distributed among community members. Protocols in the appendix. Implementation in SyllabNet (anonymous student course evaluations).

## Claims
- The protocols enforce accountability while limiting exposure of private identity mappings and trust in any single entity (design claims; no quantitative evaluation in the extracted text).

## Hypotheses / authors' interpretations
- Full anonymity is a security problem; accountability and self-organisation can coexist with anonymity.

## Limitations (stated by the authors)
- Assumes zero answering time between databases, which may be hard to satisfy.

## Contradictions / context differences
- Not a health paper. Conceptually related to federated, label-based access control (see [federated knowledge sharing and privacy](../concepts/federated-knowledge-sharing-and-privacy.md)).

## Links
- Concept: [federated knowledge sharing and privacy](../concepts/federated-knowledge-sharing-and-privacy.md)
