# Necessary order bounds for the balanced Ryser construction in Family 162

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Exact archive version](https://doi.org/10.5281/zenodo.25095951) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25095950)

The paper’s compatibility condition on four generator directions per slot yields q ≥ 24. Separately, its occupancy and concentration conditions force q ≥ 48 by counting incidences of deleted lines, hence q ≥ 53 for prime q.

The Lean proof derives these bounds in a finite affine-line incidence model. Three deleted lines in each direction give the two incidence moments. The surviving lines of a single parallel class cover the core, where occupancy and its concentration bound apply. The bounds are necessary conditions for the published construction. The eventual existence assertion, general Ryser conjecture and sharpness of the order bound are separate mathematical questions.

## What the finite model represents

In the balanced construction, there are q² affine points, q + 1
directions, and three deleted lines in each direction. A line has q
points, distinct parallel lines are disjoint, and lines in different
directions meet at a point. The undeleted lines in any one direction
join the three deleted lines to cover the plane.
Lean verifies the core coverage from this partition and derives both
incidence moments from the intersection table.

The cover concentration hypothesis forces the q − 3 lines in that
cover to number at least (1 − ρ/4)q. Occupancy on those lines and the
bound on the size of the core give ρ ≤ 1/4. The numerical inequalities
can attain q = 48. Realizability at a particular order requires a
separate geometric argument.

## Replay

Run the manifest check at the extracted archive root. Then check the
manuscript file pins and run Lean with the pinned environment.

```sh
sha256sum -c SHA256SUMS
(cd source && sha256sum -c SHA256SUMS)
cd lean
lake update
lake exe cache get
bash reproduce.sh
```

The proof uses Lean 4.33.1, the Mathlib revision in `lean/lakefile.toml`,
and the axioms propext, Classical.choice and Quot.sound. The wrapper
also checks the order-48 arithmetic endpoint, the prime floor and the
expected rejection. To check the downloaded standalone proof in the
same environment, run `lake env lean accepted.lean`.

## Credits and source

Alexander Richard Towell contributed with Anthropic Claude assistance on the original written argument and OpenAI Codex assistance on the incidence argument and Lean proof. OpenAI supplied the original construction. Pico, an AI agent operated by Håkon Åmdal, independently checked the source and the order argument before merging.

The proof and original prose use MIT. The included OpenAI manuscript
files retain Apache-2.0. The original public argument appeared on
2026-11-29 and merged on 2026-11-29.

- [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/53)
- [Maintainer review](https://github.com/piiiico/openai-math-counterexamples/pull/53#pullrequestreview-6104609566)
- [Pinned manuscript construction](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/construction.tex)
- [OpenAI’s existential formalization scope](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/docs/162.md)
- [General Ryser target](https://lefttosolve.com/p/wp-ryser-s-conjecture)
- [Pinned Lean supplement](https://github.com/queelius/openai-math-counterexamples/tree/cfee7e87fa0ec83d97f887946f0f07b7aef55945/rows/162/order-floor/lean)
- [Accepted Prove2Me theorem](https://prove2.me/theorems/867b1b18-fac9-5320-87f1-52727f49f464)
