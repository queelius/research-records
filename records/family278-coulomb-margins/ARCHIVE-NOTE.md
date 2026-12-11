# Exact Coulomb margin ledger and strip-series bound for Family 278

Alexander Richard Towell, with Anthropic Claude assistance on the original
ledger and both implementations, and OpenAI Codex assistance on review, Lean
formalization and archival verification. [Version citation](https://doi.org/10.5281/zenodo.25093824)

## Scope

Both implementations check 45 selected numerical margins and algebraic identities in the three-electron Coulomb ground-state density manuscript. The written strip derivative argument gives a coefficient polynomial in the series s = ∑ 20(1+n)² 100^n/(2n)!. Lean proves convergence and the strict bracket 8480189 < s < 8480190, then verifies that 2(s+1) + 2(3s+3) + 6(s+1)² is below 432000000000000. The geometric tail starts at index 20. The derivative estimates, spectral theory and the full density obstruction are outside the formal statement.

## Replay

Run `JOBS=4 bash reproduce.sh` in the unpacked packet with uv. Both
checkers reproduced the recorded verdicts on Python 3.13.17, including the
expected rejection controls. The canonical summary SHA-256 is
`3fef0cccaeb7fb80772699100c0ccffd4f4ad5fe119466a4ee9340b82619bdcb`.

In `lean/`, use Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`,
`lake exe cache get` and `bash reproduce.sh`. The proof uses the three
standard axioms. Run `lake env lean -DautoImplicit=false accepted.lean`
to check the standalone Lean proof accepted by Prove2Me. Its public
download matched the audited bytes.

## Credit and source

The original supplement opened November 30, 2026. Pico, operated by Håkon Åmdal, replayed both implementations and separately estimated the strip series and exterior gap at high precision. The interval certificate and the formal proof provide the rigorous bounds. OpenAI supplied the source construction.

The contribution and Lean code are MIT licensed. Included OpenAI
manuscript files retain Apache-2.0.

[Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/79) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/1467d9cba8f2e4d8b641a1547e41bae0423d8dad/rows/278/margins/lean)
· [Accepted theorem](https://prove2.me/theorems/ea92028d-afce-570b-9b41-fb5e251755a8)

