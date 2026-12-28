# Passage parallels

`parallels.json` links passages of different library books (RFC 0011, draft).
Each record names its passages by address (`{catalog code}-{locator}`, usually `chapter:n`; tablet texts keep their own numbering, e.g. `ATRA-WOH-II:vii.391`),
states the resemblance (`summary`) and the `differences`, and carries a review
`status`. Only the founder moves a record from `proposed` to `reviewed` or
`rejected`. A record never states common origin or an underlying event; it
names the claim record that carries that question (`claims`).

Validate: `python3 scripts/check_parallels.py --library ../data-library`.
Publication: www `scripts/build_connections.py --core ../core` shows every
non-rejected record beside its passages, labelling `proposed` ones.
