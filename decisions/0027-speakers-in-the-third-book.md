---
title: "ADR 0027: Who speaks in the third book, and nine records that follow"
status: proposed
date: 2026-12-29
decision_makers:
  - project founder
supersedes: []
superseded_by: null
related_rfcs: []
---

# ADR 0027: Who speaks in the third book, and nine records that follow

## Context

ADR 0018 and ADR 0019 make the words of the Elohim in chapter 2 of *Let's
Welcome the Extraterrestrials* canon and leave Raël's narration outside it.
The rule was applied unevenly. A review of 2026-12-29 took the count of 666
generations (`LWTE-2:208–209`) for narration, although Yahweh speaks it, and
`woh-claim-0019` was published for a few hours with that mistake. Other
records still filed Raël's narration or commentary as canonical basis.

## Decision

1. **The speakers of chapter 2.** `LWTE-2:1–94` is Raël's narration. Words of
   the Elohim quoted inside it (such as `2:85–88`) are canon.
   `LWTE-2:95–235` is Yahweh's message, "through the words of my prophet
   Rael", and is canon throughout.
2. **Chapters 1, 3 and 4** hold no canon.
3. A reference to the third book names the speaker whenever a record or page
   rests on it.

## Records changed

| Record | Version | Change |
| --- | --- | --- |
| 0010 | 0.3.0 | `LWTE-2:25–28` is Raël's narration, not canonical basis; the promise after the Flood rests on `TBWTT-2:66` and `ETTMTTP-3:219` |
| 0019 | 0.2.1 | `LWTE-2:208–209` is canonical basis again |
| 0030 | 0.2.0 | The canon says that "the chain has always continued"; "no first creator" is the corpus's reading |
| 0035 | 0.3.0 | Yahweh is the principal speaker of the dictated parts other than "The Keys" |
| 0038 | 0.1.2 | Raël's lists of prophets are commentary |
| 0050 | 0.2.1 | Names Yahweh as the speaker |
| 0062 | 0.3.0 | The strike on Sodom is the creators'; the passage names no council |
| 0066 | 0.3.0 | Adds the editorial note of 2005 on the Dhorme Bible |
| 0077 | 0.2.0 | Two voices, of which only the first is canon |

No label, kind, relation or claim id changes.

## Consequences

English pages bound to these records move `core_versions`. No sentence on
those pages depended on the old wording. Translations keep the version they
were made from until they are redone.

## Validation and review

`python3.13 scripts/validate.py --wheel-root <workspace>`, with publication
integration and the JSON schema check.
