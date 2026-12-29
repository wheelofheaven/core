---
title: "ADR 0026: Corrections to 27 claim records after the encyclopedia pass"
status: accepted
date: 2026-12-29
decision_makers:
  - project founder
supersedes: []
superseded_by: null
related_rfcs: []
---

# ADR 0026: Corrections to 27 claim records after the encyclopedia pass

## Context

In December 2026 all 156 encyclopedia articles were rewritten against the
passages they rest on. The work showed that a number of claim records
misreported their sources, or lagged behind [ADR 0018](0018-canon-boundary-dictated-messages.md)
and [ADR 0024](0024-the-keys-and-later-messages.md). The founder accepted the
list of corrections on 2026-12-29.

## Decision

### The record misreported its source

| Record | Correction |
| --- | --- |
| 0003 | The Age of Pisces lasts about 2,155 years; there is no year zero |
| 0016 | The Third Temple identification is Raël's (2005) and the corpus's; the messages do not make it. The first book names no country |
| 0017 | The motive of Babel, to obtain forgiveness, is stated at `TBWTT-2:72`; no council is named |
| 0021 | The light-second reading of the parasang is the first book's own (`TBWTT-5:52`) |
| 0026 | The scrolls were found as the first year ended, between November 1946 and February 1947 |
| 0030, 0041, 0043 | Exact passages; `TBWTT-3:305` is an editor's note, not dictated |
| 0033 | What the canon describes on the home planet is kept apart from what it proposes for the Earth |
| 0037 | The first book says "one of their own"; Yahweh is named as the father only at `LWTE-2:87` |
| 0042 | Paul Wallis has left his office and has worked with Mauro Biglino since 2022 |
| 0047 | The competition is in the first book (`TBWTT-3:113`, `4:55`, `4:88`) |
| 0062 | The Dead Sea as a trace, and the change of the Serpent as a consequence, are withdrawn |
| 0066 | The narrative names no edition of the Bible; Dhorme stands in the bibliography of the first printing, as reported |

### The corpus's own position is stated more exactly

| Record | Change |
| --- | --- |
| 0019 | The dates of the span; the corpus's use of "Adamites", kept apart from the racist use, with no ranking of peoples |
| 0044 | The rule of pairs comes from Heindel (1918) and Sendy (1970), not from *Hamlet's Mill* |
| 0045 | The covenant renewed with Abraham and at Sinai, as the corpus's reading |
| 0046 | `TBWTT-4:93` added, and `ETTMTTP-2:28`, which speaks against living by the past |
| 0055 | Cyberparadism is the author's term, not the Raëlian Movement's |
| 0057 | Public developments (the U.S. Space Force, the PURSUE releases) may be read as signs of the age, labelled as the corpus's own reading; none of it is evidence for the framework |
| 0064 | The history of the word "neo-euhemerism"; the three steps are the corpus's summary of Biglino |

### Following from ADR 0018 and ADR 0024

| Record | Change |
| --- | --- |
| 0020, 0035 | Two contact events for the three books, separate reports for the messages of 1978 and 1997; "The Keys" written down after the journey of 1975 |
| 0071 | Terrusse's essay stands outside the canon; that the strike broke the continent is the corpus's reading |
| 0073 | The entry on dragons no longer rests on this record |
| 0074 | Raël's gloss on the genetic alphabet is his own view, not canon |
| 0076 | The message of 1997 added, under the record's limits: no use of it against Jews |

## Consequences

- Records with a changed statement or scope go up one minor version; records
  with corrected locators only, and 0003, one patch version. 0073 changes
  only its list of pages. Specifications, evidence maps and the catalog
  follow. Claim ids, kinds, relations, evidence statuses and public labels are
  unchanged.
- English pages bound to these records move `core_versions`. Translations keep
  the version they were made from until they are redone.
- Every page that declares a record is now in that record's
  `public_derivatives`.

## Validation and review

`python3 scripts/validate.py --wheel-root <workspace>`, with publication
integration.
