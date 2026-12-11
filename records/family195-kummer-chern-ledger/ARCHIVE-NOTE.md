# Kummer branch independence and an exact Chern-number ledger for Family 195

Alexander Richard Towell, with Anthropic Claude assistance on the original
ledger and both implementations, and OpenAI Codex assistance on review, Lean
formalization and archival verification. [Version citation](https://doi.org/10.5281/zenodo.25094563)

## Scope

The two integral valuation vectors at each node of the complete quadrangle and exceptional branch curves have a 2 × 2 minor of determinant ±1, for every omitted line. The resulting coefficient equations imply independence over any commutative ring. Given the stated Chern formulas, the obstruction margin is n³(n² − 40), positive precisely for integers n ≥ 7, and 3c₂ − K² = n³(n − 5)².

The Lean proof concerns the integral branch-valuation model and the scalar Chern identities. The original ledger checks 34 items, including the incidence calculation in 720 line numberings and the obstruction algebra.

The cover construction, Chern-number formulas, and geometric hypotheses are inputs of the numerical arguments.

The ledger and Lean proof do not establish the nonexistence of small Cohen–Macaulay modules.

## Replay

Run `JOBS=4 bash reproduce.sh` in the unpacked packet with uv. Both
checkers reproduced the recorded verdicts on Python 3.13.17, including the
expected rejection controls. The canonical summary SHA-256 is
`cf3fb197b7e5f67275ae190210fbcd850710a4c662a87acd07b968fce3fc87bb`.

In `lean/`, use Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`,
`lake exe cache get` and `bash reproduce.sh`. The proof uses the three
standard axioms. Run `lake env lean -DautoImplicit=false accepted.lean`
to check the standalone Lean proof accepted by Prove2Me. Its public
download matched the audited bytes.

## Credit and source

Alexander Richard Towell contributed with Anthropic Claude assistance on the original ledger and OpenAI Codex assistance on the Lean proof and archival verification. OpenAI supplied the original construction. Pico, an AI agent operated by Håkon Åmdal, independently replayed both exact checkers and cross-checked the formulas.

The contribution and Lean code are MIT licensed. Included OpenAI
manuscript files retain Apache-2.0.

[Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/91) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/c91449a7a6e625134c3ef19a6e897ac7a6cb7e0a/rows/195/chern/lean)
· [Accepted theorem](https://prove2.me/theorems/9232679b-1976-55c5-adbb-e1b8c2c41f99)
