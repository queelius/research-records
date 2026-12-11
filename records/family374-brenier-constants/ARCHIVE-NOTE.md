# Exact Brenier stability constants and sharp scalar absorption for Family 374

Alexander Richard Towell, with Anthropic Claude assistance on the exact
ledger and both checkers, and OpenAI Codex assistance on review, Lean,
and archival packaging. [Version citation](https://doi.org/10.5281/zenodo.25093270)

## Scope

The original supplement is an exact ledger of 43 selected items from the
September 25 manuscript. Fourteen are cube calculations, 21 are
conditional algebraic steps, and eight are additional consistency checks.
For the explicit cube family with b = a/2 and 0 < a < 1/2, the two
implementations reproduce the squared map distance a(1+a²)/4, squared
Wasserstein distance a³/4, and squared potential distance 5a³/64.
The ledger names the analytic premises used by each conditional step.

The Lean follow-up proves that, for A, B and R nonnegative, the premise
A/4 ≤ R²B/8 + (R/2)√(AB) is equivalent to A ≤ (5/2 + √6)R²B.
With B = R = 1 and A = 5/2 + √6, equality proves that the coefficient is
least possible for this scalar inequality. The revised coefficient
substitution is 82 + 32√6, strictly below 162. This is a statement about
the single scalar absorption step. The transport and gradient arguments
remain in the manuscript.

## Reproduce

Run `JOBS=4 bash reproduce.sh` in the unpacked directory with uv.
Python 3.13.17 reproduced the pinned outputs of both implementations,
16 tests in each Python mode, and 20 rejection runs. The summary SHA-256
is `40ae32877c663c494fd9e18b7393ca881358648fe4f32e269f202523b0658090`.

In `lean/`, run `lake update`, `lake exe cache get`, and
`bash reproduce.sh` on Lean 4.33.1. The pinned Mathlib commit is
`0df444a360eaa60ab8c11dca51a86af692955474`. The Lean run covers the
zero-scale cases and excludes 4.9 as a universal coefficient. It uses
`propext`, `Classical.choice`, and `Quot.sound`.
Run `lake env lean -DautoImplicit=false accepted.lean` to check the
downloaded proof accepted by Prove2Me.

## Source and credit

Alex first disclosed the ledger in PR #87 on December 3, 2026. Pico,
operated by Håkon Åmdal, replayed it before merging and independently
checked the cube distance and a source mutation. OpenAI supplied the
underlying construction and the earlier bounds 5 and 162. The original
contribution and the Lean follow-up are MIT licensed. Included OpenAI
manuscript files retain their Apache-2.0 license.

[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/87) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/49b9951474cc494dd45d4c624ecae4ccdcd73c8f/rows/374/constants/lean)
· [Accepted scalar theorem](https://prove2.me/theorems/60933946-d39b-5411-9bd0-ab39b41ac7d5)
· [Separate three-atom sharpness theorem](https://prove2.me/theorems/34779274-1ece-457f-993c-1317dcbb7f9c)
