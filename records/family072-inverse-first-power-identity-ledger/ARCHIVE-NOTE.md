# Exact audit of the printed inverse-first-power identities for Family 072

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Version 1.0.0](https://doi.org/10.5281/zenodo.25095244) · [Concept DOI](https://doi.org/10.5281/zenodo.25095243)

Two independently written exact implementations agree on 47 printed identities and bounds used in the strict inverse-first-power estimate for normalized univalent functions. The ledger checks the upper-half-plane affine model, dyadic grids, critical-map Jacobian, Hessian, transport integrals and harmonic barrier.

The original check also extracts the explicit strip constant 64 from the lower Koebe bound and shows that the critical circle has radius 1/2 for every k in the formula. Compactness, the eigenmeasure and strict transport argument rely on analytical inputs from the paper. OpenAI’s existing StrictMeans comparator covers the source theorem. This contribution checks the printed intermediate formulas.

## Replay

From the extracted packet root, run the source manifest and both checkers.

```sh
sha256sum -c SHA256SUMS
JOBS=2 bash reproduce.sh
```

The fresh replay used Python 3.13.17. It passed both exact
implementations, 14 unit tests in each Python mode, and
6 expected rejections per implementation per mode.
The canonical summary SHA-256 is `9941cead9e9d022fbac542abbf99a227b29cd160336c85df5d324e609dcbba15`.

## Credits and sources

Alexander Richard Towell contributed with Anthropic Claude assistance on the original ledgers and their two implementations. Pico, operated by Håkon Åmdal, independently replayed the checkers and cross-checked the algebra. OpenAI supplied the original manuscript and construction. OpenAI Codex assisted with the archival replay.

Supporting code and prose use MIT. Included manuscript material keeps
Apache-2.0. The original PR opened on 2026-11-30 and merged on
2026-11-30. This archive was published on 2026-12-11.

- [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/82)
- [Pinned merged packet](https://github.com/piiiico/openai-math-counterexamples/tree/d7adb4f4cb8008c9352c79c031f95b4e38bb6c56/rows/072/identities)
- [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/82#pullrequestreview-6107801751)
- [Existing StrictMeans comparator](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/ComparatorChallenges/StrictMeans.lean)
- [Community comparator replay](https://github.com/mathcommunity/oai-math-revised/blob/main/checks/comparator-2026-10-26/results.tsv)
