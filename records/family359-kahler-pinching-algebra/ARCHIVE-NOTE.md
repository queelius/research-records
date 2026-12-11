# Exact curvature and pinching algebra for the Family 359 Kähler threefold

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Version 1.0.0](https://doi.org/10.5281/zenodo.25095434) · [Concept DOI](https://doi.org/10.5281/zenodo.25095432)

Two exact implementations agree on 44 algebraic checks for the Hartogs Kähler metric, including its 81 curvature tensor components, real-plane Gram identities and the pinching calculations. The limiting sectional-curvature model has range [−2, −1/2] with both endpoints attained.

The ledger gives explicit constants for two scalar estimates and isolates the pure quadratic gauge condition for derivative tables. The curvature tensor identity survives the coordinate change even though those tables change. The base construction, regularity, completeness and uniform positivity arguments use the analytic hypotheses of the source. OpenAI’s existing PinchedKahler comparator covers the selected geometric theorem. The ledger concerns the printed calculations.

## Replay

From the extracted packet root, run the source manifest and both checkers.

```sh
sha256sum -c SHA256SUMS
JOBS=2 bash reproduce.sh
```

The fresh replay used Python 3.13.17. It passed both exact
implementations, 12 unit tests in each Python mode, and
6 expected rejections per implementation per mode.
The canonical summary SHA-256 is `1d1f07cd1ad0b218b58e338254ecb324aa0060243437f3be1df5ce0fe92e3061`.

## Credits and sources

Alexander Richard Towell contributed with Anthropic Claude assistance on the original ledgers and their two implementations. Pico, operated by Håkon Åmdal, independently replayed the checkers and cross-checked the algebra. OpenAI supplied the original manuscript and construction. OpenAI Codex assisted with the archival replay.

Supporting code and prose use MIT. Included manuscript material keeps
Apache-2.0. The original PR opened on 2026-11-30 and merged on
2026-11-30. This archive was published on 2026-12-11.

- [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/83)
- [Pinned merged packet](https://github.com/piiiico/openai-math-counterexamples/tree/3af5ebee2dd0d0d615ce659e12636e0d1d223b6d/rows/359/algebra)
- [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/83#pullrequestreview-6107816540)
- [Existing PinchedKahler comparator](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/ComparatorChallenges/PinchedKahler.lean)
- [Community comparator replay](https://github.com/mathcommunity/oai-math-revised/blob/main/checks/comparator-2026-10-26/results.tsv)
