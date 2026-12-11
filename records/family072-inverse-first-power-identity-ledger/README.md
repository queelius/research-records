# Exact audit of the printed inverse-first-power identities for Family 072

Two independently written exact implementations agree on 47 printed identities and bounds used in the strict inverse-first-power estimate for normalized univalent functions. The ledger checks the upper-half-plane affine model, dyadic grids, critical-map Jacobian, Hessian, transport integrals and harmonic barrier.

The original check also extracts the explicit strip constant 64 from the lower Koebe bound and shows that the critical circle has radius 1/2 for every k in the formula. Compactness, the eigenmeasure and strict transport argument rely on analytical inputs from the paper. OpenAI’s existing StrictMeans comparator covers the source theorem. This contribution checks the printed intermediate formulas.

- [Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/82)
- [Pinned merged source](https://github.com/piiiico/openai-math-counterexamples/tree/d7adb4f4cb8008c9352c79c031f95b4e38bb6c56/rows/072/identities)
- [Independent maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/82#pullrequestreview-6107801751)
- [Archive version](https://doi.org/10.5281/zenodo.25095244)
- [Archive series](https://doi.org/10.5281/zenodo.25095243)
- [Draft manuscript reference](https://github.com/mathcommunity/oai-math-revised/pull/118)
- [Existing StrictMeans comparator](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/ComparatorChallenges/StrictMeans.lean)
- [Community comparator replay](https://github.com/mathcommunity/oai-math-revised/blob/main/checks/comparator-2026-10-26/results.tsv)
- [Scope and replay](ARCHIVE-NOTE.md)
