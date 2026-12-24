---
title: "ADR 0022: Adopt RFC 0011 (passage parallels); the six seed records reviewed"
status: accepted
date: 2026-12-12
decision_makers:
  - project founder
supersedes: []
superseded_by: null
related_rfcs: ["0011"]
---

# ADR 0022: Adopt RFC 0011 (passage parallels); the six seed records reviewed

## Context

[RFC 0011](../rfcs/0011-passage-parallels.md) proposes typed records in
`model/parallels/parallels.json` that link passages of different library
books by passage address, as the source of the parallels shown beside a
passage in the library reader, on the /ref/ passage page and in the API.
Six seed records were drafted on 2026-12-06 with status `proposed`. The
founder was given them, the RFC and two source sheets built on records
0001 and 0003 in the Atlas session `2026-12-10-passages-review`, and
directed on 2026-12-12: "mark all six parallels reviewed, accept RFC
0011, publish both sheets and the Library link".

(ADR 0021 is reserved by the independent-inquiry work on its own branch.)

## Decision drivers

- Parallels are comparative readings; only the founder moves a record out
  of `proposed` (RFC 0011).
- The passages work (addresses, /ref/, connections) is live and the
  parallels are its last missing source.

## Options considered

### Option A: adopt the RFC and review the seed set now

### Option B: adopt the RFC, keep the records proposed

They would be shown labelled "Proposed, not yet reviewed".

## Decision

Option A. RFC 0011 is accepted as written. Records woh-par-0001 to
woh-par-0006 move to `reviewed` with `reviewed: 2026-12-12`. The two
source sheets ("The Decision to Destroy Humankind", "The First Human:
Earth and Something of the Gods") and the Library page link to /sheets/
are approved for publication.

## Consequences

### Enables

- www connections data, the reader's connections panel and /ref/ show the
  six parallels; the API serves them at /v1/parallels/.
- /sheets/ is published with the two sheets.

### Costs and risks

- A reviewed parallel asserts a shared motif or retelling, not dependence
  between texts; the record's `differences` must keep carrying the
  separations. A later record that claims dependence needs its own review.

## Compatibility and migration

No claim record changes. New records start as `proposed` and follow the
RFC's review rule.

## Validation and review

`python3 scripts/check_parallels.py --library <data-library>` passes:
6 parallels, 0 errors, every address resolves to a unit.

## References

- [RFC 0011](../rfcs/0011-passage-parallels.md)
- `model/parallels/parallels.json`, `model/schemas/parallel.schema.json`
- [ADR 0017](0017-research-programme-adoption.md)
