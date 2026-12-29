---
title: "ADR 0023: The Age of Aquarius opens in 1946"
status: accepted
date: 2026-12-23
decision_makers:
  - project founder
supersedes: []
superseded_by: null
related_rfcs: []
---

# ADR 0023: The Age of Aquarius opens in 1946

## Context

The public site gave three different years for the opening of the Age of
Aquarius. The age chapters and `woh-claim-0003` used 1950, a rounded
working boundary. The timeline rail and the map used 1945, the year of the
first atomic explosions. The canon counts 1946 as year 1 of the new era
(`TBWTT-5:1`). Several pages explained the difference between 1946 and
1950 as a feature of the dating.

## Decision

The founder ruled on 2026-12-23:

1. The Age of Aquarius runs from 1946 to 4106 CE, a full 2,160 years.
2. The Age of Pisces ends in 1946 and therefore lasts about 2,155 years
   (there is no year zero; corrected from 2,156 on 2026-12-29).
3. All earlier ages keep their published boundaries.
4. The 1950 rounding is dropped, together with the wording that presented
   it as a second, astronomical boundary.

1945 remains the atomic threshold that precedes year 1. Dates that belong
to other authors stay as those authors give them; Jean Sendy's 1950 is his
own reckoning.

## Alternatives considered

- **Shift every age by four years.** Keeps all ages equal, but changes every
  age date in the corpus for a model whose boundaries are rounded anyway.
- **Keep 1950 underneath and show 1946.** Keeps two dates that every page
  then has to explain.

## Consequences

- `woh-claim-0003` goes to 0.2.0: record, catalog entry, specification and
  glossary. Its id, kind, framework relation, evidence status and public
  label are unchanged.
- Bound pages move `core_versions` to 0.2.0. Pages in all ten languages,
  the timeline rail, the map, the World Ages dataset and the API context
  endpoint give the new years.
- The boundary year remains a convention. The year comes from the canon,
  not from an astronomical computation.

## Validation and review

`python3 scripts/validate.py`, with publication integration after the page
bumps.
