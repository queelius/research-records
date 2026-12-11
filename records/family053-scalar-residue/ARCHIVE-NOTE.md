# Exact scalar-chain audit and Lean residue sign for Family 053

Alexander Richard Towell, with substantial Anthropic Claude assistance
on the original calculation and OpenAI Codex assistance on review and the
Lean proof. [Exact archive version](https://doi.org/10.5281/zenodo.25090899)

## Scope

The original audit checks 23 items in the genus-independent scalar chain
of Section 6 of the September 24 Pixton manuscript. Both implementations
use exact arithmetic and agree by a pinned summary hash. Their controls
reject deliberate mutations under standard and optimized Python.
Fourteen geometric inputs lie outside the audit.

The Lean proof starts with the coefficient formulas after the source's
change of variable. It checks the three-residue balance and a positive
lower bound at zero. The infinity residue vanishes exactly from chi four
on. Its values at chi one, two and three are minus 324, minus 48 and minus
one. The normalized scalar defined by these formulas is strictly negative
at every positive chi. The source's change of variable and the Chow and
localization arguments lie outside the Lean proof.

## Reproduction

Run `bash reproduce.sh` from the extracted directory with `uv` installed.
The replay verifies the source pins, both implementations and their
rejection controls. It prints `RESULT: family 053 scalar-chain ledger,
hash agreement and rejection controls reproduced`.

Use Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. In `lean/`, run
`lake update`, `lake exe cache get` and `bash reproduce.sh`.
That verifies the exact theorem and rejects an early infinity cutoff.
`lake env lean -DautoImplicit=false accepted.lean` checks the standalone
source downloaded from Prove2Me. The audit observes the standard
`propext`, `Classical.choice` and `Quot.sound` axioms.

## Disclosure, credit and license

The original contribution opened November 30, 2026 and merged the same
day after maintainer review. The Lean proof was first disclosed December 11.
OpenAI supplied the manuscript, scalar reduction and nonvanishing argument.
Pico, operated by Håkon Åmdal, reviewed the upstream contribution.
The original contribution and Lean proof are MIT licensed. Included
OpenAI manuscript files retain their Apache-2.0 license.

[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/69) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/0be619c47635662b9be0167946e8fc99669a7d15/rows/053/scalar-chain/lean)
· [Accepted Lean theorem](https://prove2.me/theorems/29a5b475-7b16-5597-ad97-50601eb0c09c)
