---
title: "ADR 0025: Monuments may be read as signs of their age; the generation count may be worked out"
status: accepted
date: 2026-12-29
decision_makers:
  - project founder
supersedes: []
superseded_by: null
related_rfcs: []
---

# ADR 0025: Monuments may be read as signs of their age; the generation count may be worked out

## Context

Two claim records forbade what the published timeline does.

- `woh-claim-0058` said that no site or alignment is evidence for the
  framework and that a touch on the chronology is "consonance, never
  support". The Age of Leo argues from the Great Sphinx as a monument of its
  age, after giving the Egyptologists' dating and reasons.
- `woh-claim-0050` excluded "verification arithmetic in prose". The timeline
  and the encyclopedia entry on the number 666 work out the third book's
  count: 666 generations of 20 years before 1945, about 11,375 BCE.

## Options considered

- **Change the public pages.** Removes an argument and a date that the
  founder wants kept.
- **Change the records.** Keeps the safeguards that matter: the mainstream
  dating stated in full, the reading marked as the corpus's own, no claim of
  proof.

## Decision

Change the records. The founder agreed on 2026-12-29.

1. A monument may be read as a sign of its age and argued from as such, at
   the grade of the thesis concerned. It is not presented as proof, the
   archaeologists' dating stands beside it in full, and the chronology of
   `woh-claim-0003` depends on no single site.
2. The sum of the 666 generations may be given in public prose as the
   corpus's own. The date, about 11,375 BCE, lies about 365 years before the
   Age of Leo opens in 11,010 BCE; prose says "at the threshold of the Age
   of Leo".

## Consequences

- `woh-claim-0058` and `woh-claim-0050` go to 0.2.0 with their
  specifications, evidence maps and catalog entries. Ids, kinds, relations,
  evidence statuses and public labels are unchanged.
- Bound pages move `core_versions` to 0.2.0.
- Unchanged: no argument that a monument was impossible to build, no dates
  for the end of the age, no other apocalyptic numbers.

## Validation and review

`python3 scripts/validate.py`, with publication integration after the page
bumps.
