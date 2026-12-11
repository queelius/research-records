# Exact bin-packing pattern encoding and cover threshold for Family 118

Alexander Richard Towell, with Anthropic Claude assistance on the original
ledger and both implementations, and OpenAI Codex assistance on review, Lean
formalization and archival verification. [Version citation](https://doi.org/10.5281/zenodo.25093826)

## Scope

The supplement checks 46 selected items in the bin-packing construction. Two independent implementations exhaust all 6,188 five-item multisets across the thirteen subclasses and find exactly four zero-score patterns. Lean verifies their classification for every radix at least 21, including the paper’s radix 100. The corrected printed construction threshold at rho = 1/8 is 960K. For the final cover-size inequality alone, the Lean theorem proves the exact cutoff d/K ≥ 219 + √45657 when d/K > 6. Thus 433 is the least integer coefficient that suffices uniformly for this particular scalar bound. The full reduction, configuration LP and complexity consequences belong to the source.

## Replay

Run `JOBS=4 bash reproduce.sh` in the unpacked packet with uv. Both
checkers reproduced the recorded verdicts on Python 3.13.17, including the
expected rejection controls. The canonical summary SHA-256 is
`2a63a0ade73da43209eade0901c24f576aec844c17c66da39cb86f55e46771a3`.

In `lean/`, use Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`,
`lake exe cache get` and `bash reproduce.sh`. The proof uses the three
standard axioms. Run `lake env lean -DautoImplicit=false accepted.lean`
to check the standalone Lean proof accepted by Prove2Me. Its public
download matched the audited bytes.

## Credit and source

The original ledger opened November 30, 2026. Pico, operated by Håkon Åmdal, replayed it, independently checked parameter arithmetic and corrected the census wording. OpenAI supplied the reduction and underlying theorem.

The contribution and Lean code are MIT licensed. Included OpenAI
manuscript files retain Apache-2.0.

[Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/73) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/d3c9ed4b63fc341ef3751850996937506c7bf443/rows/118/ledger/lean)
· [Accepted theorem](https://prove2.me/theorems/943962a8-5276-5a9a-bc41-3d7415e48962)
· [Census correction](https://github.com/piiiico/openai-math-counterexamples/pull/84) · [Separate NP-hardness theorem](https://prove2.me/theorems/fad9f5e4-1ac6-4b6e-b658-301561d0288a)
