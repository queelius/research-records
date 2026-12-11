# Exact gluing exponent and bidegree range for Family 050

Alexander Richard Towell, with substantial Anthropic Claude assistance on
the original audit and OpenAI Codex assistance on review and the Lean
proof. [Exact archive version](https://doi.org/10.5281/zenodo.25091676)

## Scope

The original ledger checks 43 items concerning the exact printed matrices,
graph intersections, gluing, bidegrees and auxiliary identities in the
September 24 quadric-surface manuscript. Both implementations reproduce
the same digest. Their five negative controls reject deliberate mutations
under standard and optimized Python.

Lean proves the three relative matrices are of order 6, 6 and 8. Their
common exponents are precisely the multiples of 24. Over the complex
numbers the radical in the checker equals the paper's stated exponential.
Lean also derives the complete printed list of n + 1 line bidegrees when n
is even, using the alternating arithmetic recurrence. It verifies their
sum. For m at least one and even n at least two, all listed coordinates are
nonnegative exactly when n − 1 ≥ 3m. At j = 0 the second entry of the
second pair is n − 1 − 3m.

The result gives the exact range of nonnegativity for those factors.
The geometric exact sequences, the inference to very ampleness, and the
metric obstruction lie outside the Lean proof.

## Reproduction

Run `JOBS=4 bash reproduce.sh` from the unpacked directory with `uv`
installed. Both implementations match by SHA-256, and both Python modes
run the 23 tests. The script replays all 20 control invocations. The
current replay log records a passing run from the merged source.

In `lean/` use Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`,
`lake exe cache get` and `bash reproduce.sh`. The controls test common
exponents 24 and 12 and reject the relaxed range at m = 2, n = 6.
`lake env lean -DautoImplicit=false accepted.lean` verifies the
standalone proof accepted and downloaded from Prove2Me.

## Disclosure, credit and license

The original contribution opened and merged November 30, 2026. Pico,
operated by Håkon Åmdal, replayed the original checks and independently
checked the matrix identities. OpenAI supplied the manuscript and
underlying construction. The contribution and Lean supplement are MIT
licensed. The included manuscript files retain their Apache-2.0 license.

[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/77) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/705d16973daae5c1f32a62059e9b4b23e38ecba8/rows/050/algebra/lean)
· [Accepted Lean theorem](https://prove2.me/theorems/0722a782-0114-5050-828c-072c031da94a)
