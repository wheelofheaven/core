---
title: "RFC 0010: Independent inquiry around the parent-civilization hypothesis"
status: accepted
authors:
  - project founder
created: 2026-12-05
review_until: null
related_adrs:
  - ../decisions/0021-independent-inquiry.md
supersedes: []
superseded_by: null
---

# RFC 0010: Independent inquiry around the parent-civilization hypothesis

## Review question and resolution

Should the project be governed by the Raëlian canon or by independent investigation of the parent-civilization hypothesis?
The founder answered on 2026-12-05 while discussing the audiovisual strategy and explicitly directed corrections to the website and research core.
This RFC records the compatibility design implementing that direction; [ADR 0021](../decisions/0021-independent-inquiry.md) records its adoption.

## Problem and scope

The website promised a revisable working hypothesis while the editorial rules made Raëlism the interpretive centre.
Core's central hypothesis also depended formally on its record of the Raëlian contact report.
These arrangements allowed a source's internal authority to be mistaken for a requirement of the entire investigation.

## Decision

Adopt the [independent-inquiry charter](../docs/foundations/independent-inquiry.md).
The investigation concerns engineered life, a human-like parent civilization, its proposed historical and continuing relationship with humanity, evaluation for possible technological inheritance, and humanity's possible future.
These components have separate evidential burdens.
Raëlism remains a major source and the founder's declared conviction, without authority to predetermine research conclusions.

The Messages' textual boundaries under ADRs 0018 and 0019 remain unchanged.
`canonical_basis` continues to identify source provenance.
`framework` denotes an adopted, revisable project premise; it does not require a proposition to appear in a particular source.

## Compatibility and migration

- Claim 0001 retains its exact proposition and identifier, moves from 0.2.2 to 1.0.0 because its dependency changes, and keeps `accepted`, `scoped`, `contested`, and `framework` unchanged.
- Its mandatory dependency on claim 0070 is removed. The contact report remains named in the specification, evidence map and source references as provenance and currently recorded support.
- This does not create new independent evidence, remove source-critical alternatives, or establish a source-independent case for the hypothesis.
- Current public bindings to claim 0001 move together with the specification. Frozen expectations and historical decisions retain their original versions.
- Other claim propositions, source quotations, evidence statuses, rulings and dependencies remain unchanged. Their source-specific scope continues to control their use.
- Research cycles add an explicit source-withholding and dependency discussion to their digests. Conditional derivation remains; immunity from adverse evidence does not.
- Current public introductions, machine-readable introductions, editorial instructions and claim-label explanations must express the same stance across languages.

## Alternatives and limitations

Institutional independence alone would leave the epistemic dependence intact.
Removing Raëlian material would erase provenance and the founder's position.
Automatically declaring every claim independent would hide the actual support gaps.
The selected approach retains sources and history while requiring each inference to account for its support.

The charter is a governance decision, not an empirical review.
Detailed reassessment of a claim requires the existing passage-level evidence and review process; the change cannot relabel source reports as observations of events.

## Validation

Run the core validator against the revised content and current source registry, check the dependency and version changes, and verify that registered expectations have not changed.
Check public frontmatter, translated introductions and rendered entry points.
Preserve the distinction between local implementation and publication.
