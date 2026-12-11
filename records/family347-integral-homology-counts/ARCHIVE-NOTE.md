# Integral torsion generator counts and the sharp fixed-point deficit for Family 347

Alexander Richard Towell, with Anthropic Claude assistance on the original
ledger and both implementations, and OpenAI Codex assistance on review, Lean
formalization and archival verification. [Version citation](https://doi.org/10.5281/zenodo.25094562)

## Scope

Convolving the stated primary torsion profiles and taking degreewise maxima gives torsion-generator totals 68m and 280m. The resulting counts are 20 + 488m and 80 + 1968m, with excess 16m over the fourfold first count. For m ≥ 1, the relative deficit m/(5 + 123m) has minimum 1/128, attained at m = 1, and least upper bound 1/123.

Given the input homology profiles, the Lean proof checks the convolution and the counts for arbitrary natural multiplicity and the exact deficit bounds for positive multiplicity. The original ledger independently checks 41 items, including Smith normal forms and the field and cyclic comparisons.

The homology building blocks, blow-up and Künneth theorems, and geometric and analytic results enter as premises.

The ledger and Lean proof do not construct a manifold or a Hamiltonian diffeomorphism.

## Replay

Run `JOBS=4 bash reproduce.sh` in the unpacked packet with uv. Both
checkers reproduced the recorded verdicts on Python 3.13.17, including the
expected rejection controls. The canonical summary SHA-256 is
`21c26c03eca07911f2a248cb84b0032e39a3193daa990c4fd96e69d6355fe10b`.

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

[Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/89) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/9bf72289c7b5febabcfb3ce9602f54d1dc5f645f/rows/347/counts/lean)
· [Accepted theorem](https://prove2.me/theorems/c0224823-7b6a-5056-afb3-88eff5a62696)
