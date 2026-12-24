<p align="center">
  <a href="https://github.com/wheelofheaven/core#readme">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.png">
      <img alt="Wheel of Heaven Core: what we claim, why, and what would change it" src=".github/assets/banner-light.png" width="100%">
    </picture>
  </a>
</p>

Wheel of Heaven Core is the durable research corpus and conceptual
specification behind the Wheel of Heaven project.

It records what the framework claims, where those claims come from, how the
project reasons from sources, which alternatives and objections matter, and
how meanings change over time. It is intentionally separate from the reading
website, its translations, the source-text library, the bibliography database,
and the software that publishes them.

## Purpose

Wheel of Heaven independently investigates the hypothesis that life on Earth was engineered by a human-like parent civilization, that religions and mythology preserve traces of its interventions, and that it still evaluates humanity for a possible scientific and technological inheritance.
The programme also examines humanity's possible future in abundance, AI, robotics, life engineering and space exploration.
Each part requires its own evidence.

The [independent-inquiry charter](docs/foundations/independent-inquiry.md) defines the project's purpose and source independence.
The core makes claims, evidence, alternatives, dependencies and revision history inspectable so others can reproduce, challenge and extend the work.

## Repository boundaries

| Repository | Owns |
| --- | --- |
| `core` | Conceptual meaning, research state, source interpretation, and decision history |
| `data-sources` | Raw upstream PDFs, scans, and source artifacts |
| `data-library` | Digitized texts, translations, passages, and stable textual references |
| `data-bibliography` | Bibliographic identity, source metadata, and licensing fields |
| `data-content` | Reader-facing prose, articles, wiki entries, and translations |
| `www.wheelofheaven.world` | Web presentation and the aggregated public source registry |
| `api.wheelofheaven.world` | Public machine distribution |
| `docs.wheelofheaven.world` | Contributor, architecture, and developer documentation |

The core references stable Wheel source IDs. It does not duplicate raw texts or
bibliographic records. Source notes add research interpretation and access
status while pointing back to those IDs.

## Declared stance

The founder, Zara Zinsfuss, is a Raëlian and regards the evidence as persuasive.
Raëlism is a major source and, in his assessment, the most prominent exponent of the hypothesis.
His conviction is disclosed; it does not determine the investigation's conclusions.

The framework, methods and data must remain usable if a source or Raëlism itself proves unreliable.
Individual claims must be revised when their support fails.
The dictated Messages remain a defined source corpus, not a final authority on historical or physical reality.
[ADR 0021](decisions/0021-independent-inquiry.md) records this clarification.
Project adoption, source reports and empirical support remain separate.

## Repository map

| Path | Purpose |
| --- | --- |
| `docs/foundations/` | Scope, epistemic principles, and conceptual architecture |
| `docs/framework/` | Human-readable specifications for framework claims and components |
| `docs/evidence/` | Passage-level evidence maps for individual claims |
| `docs/methodology/` | Claim typing, evidence, source use, comparison, and versioning |
| `docs/research/` | Research agenda, questions, and review programmes |
| `model/` | Machine-readable catalog, claim records, and schemas |
| `source-notes/` | Notes separating source content from project interpretation |
| `rfcs/` | Open proposals and structured requests for comment |
| `decisions/` | Adopted Architecture Decision Records (ADRs) |
| `GLOSSARY.md` | Canonical research terminology |
| `ROADMAP.md` | Dependency-ordered research stages |
| `CONTRIBUTING.md` | Contribution and review workflow |
| `CLAUDE.md` | Constraints for Claude and other AI coding and research agents |

## Current status

The catalog contains 80 accepted project records.
Acceptance describes repository use, not external verification.
The central Elohim-civilization hypothesis remains `scoped` and `contested`.
The 2026-12-05 stance correction changes its dependency model, not its evidence status.
Existing cycles and decisions retain their historical versions.

## Validation

Run:

```sh
mise run check
```

or directly:

```sh
python3 scripts/validate.py
```

When the repository is checked out beside the other Wheel repositories, the
validator also checks source IDs against
`www.wheelofheaven.world/data/sources.json`.

## License

CC0-1.0. Source texts and quoted material retain their own rights and licensing
conditions; this dedication applies only to original material in this
repository.
