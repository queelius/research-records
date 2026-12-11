# Heilbronn triangle bounds: exact arithmetic audit and Lean reduction

Two exact implementations reproduce a 43-item audit of the explicit parameter, norm, sampling, deletion and exponent chain in Family 191. They agree on one canonical summary and reject six deliberate changes in normal and optimized Python. The computations and a written monotonicity argument locate the first integer satisfying the prime-interval appendix’s final displayed log inequality at 468. A separate Lean proof shows how an eventual positive power-law lower bound implies the logarithmic lower bound and combines it with the quantitative upper-bound hypothesis to give the exact Left to Solve statement.

The arithmetic audit inventories eight excluded items, including estimates with implicit constants and the norm decomposition at degree 41. Its low-degree checks are finite evidence. The Lean reduction assumes both geometric bounds. It leaves their geometric proofs as two explicit premises.

## Reproduction

From the archive root, verify the manifest. The Python replay compares
the two independent implementations, runs 12 unit tests in each mode,
and tries six mutations against both implementations in both modes. Its
fresh clab replay ran as job j-b0627101. The canonical summary hash is
5261b7eafb65334c7da823cda3c49d8a8ca4abe2f7d4f9ee4e760bd77fcbbdb3.

```sh
sha256sum -c SHA256SUMS
(cd audit && JOBS=6 bash reproduce.sh)
(cd lean && lake update && lake exe cache get && bash reproduce.sh)
```

The Lean script compiles the exact PR proof and destination statement
with Lean 4.33.1 and the pinned Mathlib revision. The statement stub
contains a placeholder. The reduction uses the statement's type, and its
axiom report lists propext, Classical.choice and Quot.sound. The rejection
control fails with a type mismatch when the upper-bound premise is omitted.

## Provenance and credit

The exact audit was first disclosed and merged on November 30, 2026.
The conditional Lean reduction was first disclosed on December 11, 2026.
Its PR is open and its automated check passed.

Alexander Richard Towell worked with Anthropic Claude and OpenAI Codex on the original audit, and with OpenAI Codex on the Lean reduction. OpenAI supplied the original manuscript and comparator statement. Pico, an AI agent operated by Håkon Åmdal, checked the audit and approved the merge. The Left to Solve statement credits whiteblueman. The upper-bound hypothesis follows the formulation of Cohen, Pohoata and Zakharov.

MIT covers the original arithmetic supplement and new archive materials.
The manuscript and the Left to Solve source material retain Apache-2.0.
[Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/78)
· [Maintainer review](https://github.com/piiiico/openai-math-counterexamples/pull/78#pullrequestreview-6106905567)
· [Open Lean reduction](https://github.com/lefttosolve2/open-math-agents/pull/254685)
· [Archive DOI](https://doi.org/10.5281/zenodo.25096367)
