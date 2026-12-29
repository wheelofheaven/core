# Architecture decisions

ADRs preserve adopted conceptual and repository decisions. Open proposals live
under `rfcs/`.

Acceptance records a project decision, not empirical truth. Later changes add a
superseding ADR and update both records; accepted history is not rewritten.

## Index

| ADR | Status | Decision |
| --- | --- | --- |
| [0001](0001-durable-research-core.md) | Accepted | Establish a durable research core distinct from sources, publication, and operations |
| [0002](0002-artifact-derivation-contract.md) | Accepted | Adopt the artifact derivation contract (RFC 0003, closing RFC 0002 by adoption) and the production role charters |
| [0003](0003-depiction-notes.md) | Accepted | Adopt depiction notes as the fourth core document class (RFC 0004) |
| [0004](0004-source-holdings-registry.md) | Accepted | Adopt the source holdings registry and its ingest pipeline (RFC 0005); the data-sources licensing correction stays open |
| [0005](0005-claim-catalog-acceptance.md) | Accepted | Promote claims 0005-0053 to accepted lifecycle; pilots 0001-0004 stay draft pending their own review |
| [0006](0006-claim-catalog-completion-acceptance.md) | Accepted | Accept the completed claim catalog (0054-0069); ratify the consonance discipline and no-enlistment source families |
| [0007](0007-split-canonical-contact-report.md) | Accepted | Split the canonical contact report (woh-claim-0070) out of claim 0001; full four-way split deferred (RFC 0006) |
| [0008](0008-pilot-claims-promotion.md) | Accepted | Promote pilots 0001-0004 and woh-claim-0070 to accepted; catalog carries no draft records |
| [0009](0009-reproducible-review-records.md) | Accepted | Adopt reproducible review records as the instrument that moves a claim beyond `scoped` (RFC 0007); no claim advanced |
| [0010](0010-continental-breakup-promotion.md) | Accepted | Promote woh-claim-0071 (continental breakup at the Flood) to accepted; catalog again carries no draft records |
| [0011](0011-sendy-comparison-promotion.md) | Accepted | Promote woh-claim-0072 (Sendy and the Messages) at 0.2.0 to accepted; catalog again carries no draft records |
| [0012](0012-dragons-passage-promotion.md) | Accepted | Promote woh-claim-0073 (the dragons passage as compositional signature) at 0.1.0 to accepted; catalog again carries no draft records |
| [0013](0013-wiki-batch-2026-11-promotions.md) | Accepted | Promote woh-claim-0074–0079 (wiki batch: Xenobiology, Tabernacle, Hebrews, Buddha, Joseph Smith) at 0.1.0; revise 0024, 0038, 0048; Buddha = Siddhārtha Gautama (no Maitreya); Raël's commentary voice is canon, always marked |
| [0014](0014-canon-consistency-rulings-2026-11.md) | Accepted | Founder rulings from the 2026-11 canon-consistency scan; 0036 to 0.2.0 (design premise direct, minority detection arguments reported), 0071 to 0.3.1 (Raël's dating commentary registered) |
| [0015](0015-flood-claim-0010-revision.md) | Accepted | Revise woh-claim-0010 to 0.2.0 ("The Flood as a contested decision"): canon two-faction account (destroy → circumvent → reverse), passage-specific flood features, alternatives list cited to Gilgamesh XI |
| [0016](0016-cycle-0001-rulings.md) | Accepted | Founder decisions from research cycle-0001: scope note on woh-claim-0001 (0.2.1, earlier creations per LWTE-1:15 outside the claim); within-kind natural selection compatible with design; Genesis 2:7 row removed from the 0001 evidence map (0.3.0); Joshua 10:13 pending Dhorme; woh-exp-0011 registered |
| [0017](0017-research-programme-adoption.md) | Accepted | Adopt RFC 0009 (research programme of registered expectations) with the pilot's five amendments: pre-registration check, favouring-result rule, families, controls apart, source-report intake |
| [0018](0018-canon-boundary-dictated-messages.md) | Accepted | The canon is the dictated Messages: Raël's commentary and the signed contributions in the third book (Terrusse) are not canon. Supersedes ADR 0013 decision 4 and part of ADR 0014 decision 2. Recorded only; affected records listed for review |
| [0019](0019-claim-0080-review-decisions.md) | Accepted | Founder decisions on draft woh-claim-0080 (wording accepted, derived, still draft); woh-claim-0001 to 0.2.2 (earlier-creations note relabelled as Raël's opinion); in LWTE chapter 2 the Elohim's reported words are canon, the narration is not |
| [0020](0020-compressed-chronology-promotion.md) | Accepted | Promote woh-claim-0080 (the compressed chronology of terrestrial life: planet old, all life within about 25,000 years) at 0.1.0 to accepted |
| [0021](0021-independent-inquiry.md) | Accepted | Independent inquiry around the parent-civilization hypothesis; Raëlism as source and authorial conviction, source-withholding discipline, claim 0001 dependency migration |
| [0022](0022-passage-parallels-adoption.md) | Accepted | Adopt RFC 0011 (passage parallels); seed records woh-par-0001–0006 reviewed; the two seed source sheets and the Library sheets link approved |
| [0023](0023-aquarius-opens-in-1946.md) | Accepted | The Age of Aquarius runs 1946–4106 CE; Pisces ends in 1946 (about 2,155 years); earlier ages unchanged; the 1950 rounding is dropped. woh-claim-0003 to 0.2.0 |
| [0024](0024-the-keys-and-later-messages.md) | Accepted | "The Keys" (`ETTMTTP-3`, except its last three paragraphs) and the messages of March 14, 1978 and December 13, 1997 are Messages; Raël's narration, answers and essays stay outside the canon; the hard sentences of "The Keys" are never advice for today and never quoted without the site's own view |
| [0025](0025-monuments-and-the-generation-count.md) | Accepted | A monument may be argued from as a sign of its age, never as proof; the 666-generation sum (about 11,375 BCE) may be given as the corpus's own. woh-claim-0050 and 0058 to 0.2.0 |
| [0026](0026-claim-record-corrections-2026-12.md) | Accepted | Corrections to 27 claim records after the encyclopedia pass of December 2026 |
| [0027](0027-speakers-in-the-third-book.md) | Proposed | In chapter 2 of the third book, `LWTE-2:1–94` is Raël's narration and `LWTE-2:95–235` Yahweh's message, which is canon; nine records follow |
