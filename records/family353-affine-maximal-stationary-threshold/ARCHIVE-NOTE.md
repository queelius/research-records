# Exact construction algebra and the positive stationary-point threshold for Family 353

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Version 1.0.0](https://doi.org/10.5281/zenodo.25094945) · [Concept DOI](https://doi.org/10.5281/zenodo.25094944)

For the general-parameter autonomous vector field in the affine maximal graph construction, with k = m + 2 and γ = (m + 3)/(m + 2), a stationary point with A, B, D positive exists exactly when real m ≥ 9 for m ≥ 1. At m = 9, the only stationary point with A, B positive is (9/2, 7/2, 33/7).

The two ledgers check 35 identities in the Hessian, radial reduction, polynomial system and invariant-box calculation. The Lean proof formalizes the least-parameter stationary-point observation and supplies the converse for all real m ≥ 9. Stationarity is a property of this vector field. The continuation argument for the actual solution, geometric construction and rigidity theorem have separate hypotheses in the source papers.

## Replay

From the extracted packet root, run the source manifest and both checkers.

```sh
sha256sum -c SHA256SUMS
JOBS=2 bash reproduce.sh
```

The fresh replay used Python 3.13.17. It passed both exact
implementations, 13 unit tests in each Python mode, and
5 expected rejections per implementation per mode.
The canonical summary SHA-256 is `e6df546b822216d3c81aa803f30c888f2e3d39ffa9a24a06b3dde68a6ed248ee`.

In `lean/`, run `lake update`, `lake exe cache get`, and `bash reproduce.sh` with the pinned Lean 4.33.1 and Mathlib. The standalone `accepted.lean` matches the Prove2Me download. The kernel checks the proof using propext, Classical.choice and Quot.sound.

## Credits and sources

Alexander Richard Towell contributed with Anthropic Claude assistance on the original ledgers and their two implementations. Pico, operated by Håkon Åmdal, independently replayed the checkers and cross-checked the algebra. OpenAI supplied the original manuscript and construction. OpenAI Codex assisted with the Lean formalization and archival replay.

Supporting code and prose use MIT. Included manuscript material keeps
Apache-2.0. The original PR opened on 2026-11-30 and merged on
2026-11-30. This archive was published on 2026-12-11.

- [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/71)
- [Pinned merged packet](https://github.com/piiiico/openai-math-counterexamples/tree/ff370c282a08cee29b04f201820587f415fbeb1b/rows/353/construction)
- [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/71#pullrequestreview-6106297086)
- [Pinned Lean files](https://github.com/queelius/openai-math-counterexamples/tree/ec6a7153689958e538d8ca1b7ade62a4af7a3059/rows/353/construction/lean)
- [Accepted Prove2Me theorem](https://prove2.me/theorems/69d59ae4-12b1-56a4-984e-937fa93e9963)
- [OpenAI formalization of the companion rigidity theorem](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/docs/353.md)
