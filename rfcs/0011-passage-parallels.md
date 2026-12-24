---
title: "RFC 0011: Passage parallels"
status: accepted
authors: ["zarazinsfuss"]
created: 2026-12-06
review_until: null
related_adrs: ["0017", "0021"]
supersedes: []
superseded_by: null
---

# RFC 0011: Passage parallels

## Review question

Should the core corpus hold typed, reviewable records that link passages of
different library books, as the source of the "Parallels" shown beside a passage
in the library reader, on the /ref/ passage page and in the API?

## Summary

A parallel record names two or more library passages by their passage address
(`{catalog code}-{locator}`, e.g. `GEN-WOH-6:13` or `ATRA-WOH-II:vii.5`), says what kind of
relation is claimed between them (shared motif, quotation, retelling, allusion,
contrast, parallel), states the resemblance and the differences in a sentence
each, and carries a review status. Only the founder moves a record from
`proposed` to `reviewed` or `rejected`. Publication shows every non-rejected
record, and labels `proposed` ones as not yet reviewed.

## Problem and scope

The library now gives every unit an address and shows, beside it, what points to
it: canon citations, site pages that quote it, notes in other books. Those are
facts about our own texts. A comparison between traditions is different in
kind: it is a reading, and under ADR 0021 the comparative reading is part of the
inquiry, not a premise. Today such comparisons live only inside per-verse notes
(e.g. the Heavenly Cow 1:23 note) or in the flood concordance, which compares
whole accounts by feature, not passages.

In scope: the record format, its schema and validator, the review states, and
the projection into www (`scripts/build_connections.py`) and the API. Not in
scope: automatic discovery of parallels; changing the flood concordance, which
stays the instrument for feature-level comparison of whole accounts.

## Claim kinds and evidence

A parallel record is an **interpretation**: it asserts that two passages share
something a reader can check on the page. It is not a source report and not a
hypothesis about history. It must not state or imply common origin, borrowing or
an underlying event; where a record bears on such a question it names the claim
record instead (`claims`), and the claim carries the argument and its status.
Every record states its **differences**, so that resemblance is never shown
without them (content-editing rule: preserve irreducible differences).

## Detailed proposal

File: `model/parallels/parallels.json`; schema:
`model/schemas/parallel.schema.json`; validator:
`scripts/check_parallels.py --library <data-library checkout>`, which checks the
schema and that every address resolves to a unit.

```json
{
  "id": "woh-par-0001",
  "type": "shared-motif",
  "title": "A decision to destroy humankind",
  "passages": [{"ref": "ATRA-WOH-II:vii.5", "role": "decree"}, {"ref": "GEN-WOH-6:13"}],
  "summary": "In each passage a divine speaker announces …",
  "differences": "Who decides, why, and by what means differ: …",
  "claims": ["woh-claim-0010"],
  "status": "proposed",
  "basis": "Signed-off notes on …; standard comparison (Lambert and Millard 1969).",
  "created": "2026-12-06",
  "reviewed": null
}
```

Types: `shared-motif` (the same narrative element, no dependence claimed),
`quotation` (one text quotes another), `retelling` (one text rewrites another's
passage), `allusion`, `contrast` (a pointed difference worth seeing together),
`parallel` (otherwise close correspondence).

Statuses: `proposed` (drafted, shown labelled "Proposed, not yet reviewed"),
`reviewed` (founder sign-off), `rejected` (kept for the record, not shown).

## Alternatives

1. Status quo: comparisons only in notes. Readers cannot see them from the other
   side, and they cannot be reviewed as a set.
2. Extend the flood concordance. It compares accounts by feature, not passages,
   and covers one motif.
3. Keep parallels in www or data-library. They are research judgements and need
   the core's review discipline.

## Risks, limitations, and dissent

Parallels invite parallelomania: resemblance read as identity. Mitigations: the
mandatory `differences` field, the `proposed` label, and the rule against
implying origin. The seed set is small and drawn from comparisons already made
in signed-off notes or standard scholarship.

## Compatibility and migration

New files only. Addresses use catalog codes; books whose stored refIds use a
shorter prefix (isaiah-woh `ISA-…`) are addressed by the canonical form.

## Validation plan

`check_parallels.py` in CI against the data-library checkout; founder review of
the seed set before the first records are shown as reviewed.

## Resolution
