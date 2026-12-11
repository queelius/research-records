# Family 132 dyadic tournament labeling and exact parameter thresholds

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Version 1.1.0](https://doi.org/10.5281/zenodo.25095302) · [Concept DOI](https://doi.org/10.5281/zenodo.25082633)

In the numeric parameter model from Counterexamples PR #58, let h(M) be Nat.log2(2M²) + 1, r(M) the least natural number whose square reaches M for M > 0, and t(M) = h(M) + 2. The bound t(M)² ≤ 4M holds exactly for M ≥ 57. For M ≥ 81, the label height satisfies h(M) ≤ r(M) exactly when M ≥ 290. Widening r to max(r, h) fits all labels and satisfies the square budget for M ≥ 57.

In particular, the cutoff is 290 for retaining the paper’s original ceiling-root label range among M ≥ 81. The widened label range satisfies the numeric budget. The manuscript supplies the remaining sensitivity and block-sensitivity recursion.

This version includes the two exact Python implementations of the parameter audit, the written verification, and the Lean proof accepted by Prove2Me. The original archive of the arbitrary-size tournament labeling lemma is included byte for byte.

Alexander Richard Towell contributed with Anthropic Claude assistance on the written substitution and exact checkers and OpenAI Codex assistance on the Lean proof and replay. OpenAI supplied the original construction. Pico separately replayed the checkers and reviewed the merged contribution.

Supplemental code and prose use MIT, with Apache-2.0 retained on the manuscript material.

## Replay

```sh
sha256sum -c SHA256SUMS
bash reproduce.sh
```

The replay on Python 3.13.17 checks both exact outputs and summary hash
`54c3f8b58c4c8089a0f0f7e521c3c005876c8ac661153ae188fc1337f8f9ad82`. It includes 32 primary and 11 independent
tests per Python mode. The checkers reject six and four deliberately
invalid inputs respectively in both modes.

In `lean/`, run `lake update`, `lake exe cache get` and `bash reproduce.sh`.
The standalone proof matches the downloaded Prove2Me submission.
The earlier archive in `predecessor/` has its own reproduction guide.

## Sources

- [Pinned merged substitution packet](https://github.com/piiiico/openai-math-counterexamples/tree/c309790a9e94b3c1bace12b6f7f7faf4bb66536c/rows/132/substitution)
- [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/58)
- [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/58#pullrequestreview-6107786582)
- [Pinned Lean files](https://github.com/queelius/openai-math-counterexamples/tree/87d9e87692b566e9ba609feacbdb516ffbb422f3/rows/132/substitution/lean)
- [Accepted parameter theorem](https://prove2.me/theorems/32abbf0c-4d0c-5b72-89df-c35bfcd7491a)
- [Earlier Lean tournament bound](https://prove2.me/theorems/15ef5247-c3ad-5be4-9b56-245668b2c214)
- [Earlier archive version](https://doi.org/10.5281/zenodo.25082634)
