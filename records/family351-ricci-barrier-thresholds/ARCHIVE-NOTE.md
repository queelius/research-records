# Exact warped Ricci-flow identities and barrier thresholds for Family 351

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Version 1.0.1](https://doi.org/10.5281/zenodo.25095140) · [Concept DOI](https://doi.org/10.5281/zenodo.25094943)

For the branch parameter p = 2, the exponent d(q) = (q + 1 − √((q + 1)(q − 7)))/2 has nonnegative radicand exactly when q ≥ 7. In this domain, d(q) > 2 and d(q) < 5/2 exactly when q ≥ 12. Uniform radius bounds on the specified closed moving cylinder hold exactly when q ≥ 16. For C ≥ 0, the margin (q − 28)/2 − C√q is positive exactly when √q > C + √(C² + 28), which requires q ≥ 29.

Two exact implementations check 45 displayed identities for doubly warped curvature, the radius-coordinate flow and the barrier algebra. The Lean follow-up proves the sharp thresholds for the scalar expressions. The geometric formulas and analytic barrier hypotheses enter as inputs. The parameter C remains unspecified in the source, so the dimension margin is an inequality in C. The Ricci-flow existence argument remains in the paper.

## Replay

From the extracted packet root, run the source manifest and both checkers.

```sh
sha256sum -c SHA256SUMS
JOBS=2 bash reproduce.sh
```

The fresh replay used Python 3.13.17. It passed both exact
implementations, 10 unit tests in each Python mode, and
6 expected rejections per implementation per mode.
The canonical summary SHA-256 is `f399d886b3f6e7a0d70a8c9260d16a8a5788bb99ecba895e7d27c5f2157b3682`.

In `lean/`, run `lake update`, `lake exe cache get`, and `bash reproduce.sh` with the pinned Lean 4.33.1 and Mathlib. The standalone `accepted.lean` matches the Prove2Me download. The kernel checks the proof using propext, Classical.choice and Quot.sound.

## Credits and sources

Alexander Richard Towell contributed with Anthropic Claude assistance on the original ledgers and their two implementations. Pico, operated by Håkon Åmdal, independently replayed the checkers and cross-checked the algebra. OpenAI supplied the original manuscript and construction. OpenAI Codex assisted with the Lean formalization and archival replay.

Supporting code and prose use MIT. Included manuscript material keeps
Apache-2.0. The original PR opened on 2026-11-29 and merged on
2026-11-30. This archive was published on 2026-12-11.

- [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/65)
- [Pinned merged packet](https://github.com/piiiico/openai-math-counterexamples/tree/e1686e6870ef54c82ed589845e7597593e7a5dcb/rows/351/identities)
- [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/65#pullrequestreview-6105661351)
- [Pinned Lean files](https://github.com/queelius/openai-math-counterexamples/tree/413e335840551bfc9310260748184138564b1e4b/rows/351/identities/lean)
- [Accepted Prove2Me theorem](https://prove2.me/theorems/a0be691a-4619-5a60-92df-0f42648b2608)

Version 1.0.1 corrects the wording of the square-root domain in the archive note. The proof and exact checker files are byte-identical to version 1.0.0. [Version 1.0.0](https://doi.org/10.5281/zenodo.25094946)
