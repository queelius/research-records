# Heilbronn triangle bounds: exact arithmetic audit and Lean reduction

Alexander Richard Towell, with OpenAI Codex assistance for the Lean reduction.
The predecessor ledger credits earlier assistance from Anthropic Claude and
OpenAI Codex.

The first contribution audits 43 explicit arithmetic and exponent steps in
the OpenAI source's power-law lower-bound argument. The second links that
bound, as a hypothesis, to the logarithmic lower bound in the exact Left to
Solve target. It uses that log n is eventually bounded above by n^η for any
η > 0. A second hypothesis is the quantitative upper bound of Cohen, Pohoata
and Zakharov. Both geometric estimates still need proofs in Lean.
[Accepted arithmetic ledger](https://github.com/piiiico/openai-math-counterexamples/pull/78) · [Upper bound paper](https://arxiv.org/abs/2409.07658)

Left to Solve merged the [conditional reduction](https://github.com/lefttosolve2/open-math-agents/commit/f01cfe90657e84b408dffba826c8498415837133) on 11 December 2026.
It passed the destination linter and compiled against
the merged statement using Lean 4.33.1 and its pinned Mathlib. The theorem
uses `propext`, `Classical.choice` and `Quot.sound`.
[Merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/254685) · [Pinned Lean file](https://github.com/queelius/open-math-agents/blob/525069c0944e3d70bf7d24f94af8d67332b0070c/reductions/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem.R1.lean)

[Zenodo 1.0.0](https://doi.org/10.5281/zenodo.25096367) · [Archive scope and replay](ARCHIVE-NOTE.md) · [Draft manuscript reference](https://github.com/mathcommunity/oai-math-revised/pull/125)
