# The sharp factor cap for simplex-product maxima in Lean

Alexander Richard Towell · [Version 1.5.0](https://doi.org/10.5281/zenodo.25263528) ·
16 December 2026 · [All versions](https://doi.org/10.5281/zenodo.23627946)

[Technical note](ARCHIVE-NOTE.md) · [Citation](CITATION.cff) ·
[Public receipt](publication-v1.5.0.json) · [Structured record](record.json)

**Every maximizing list has all its parts at most 19.** For integer
dimensions d ≥ 2, the weight is (d + 1)d^d/d!. Compare the products of
these weights over all finite lists with the same sum. Repetitions and
ties are allowed. Splitting any part d ≥ 20 into its floor and ceiling
halves strictly increases the product. The singleton [19] attains the
unrestricted maximum at sum 19, so no smaller uniform cap suffices.

The [growth argument](https://github.com/piiiico/openai-math-counterexamples/pull/36)
already excludes large parts. The [earlier Lean proof](https://prove2.me/submissions/65f2ba91-5e18-4ff6-b01c-4d8afdc10578)
established the unrestricted maximum values and their periodicity.
[Prove2Me accepted the new proof](https://prove2.me/submissions/ce66f2f5-1051-40bc-b48c-0119247957af)
of the [sharp cap theorem](https://prove2.me/theorems/6015d86b-35c0-555a-b6d8-c7aaeb0a9432)
on 16 December 2026. The proof addresses every optimizer, including ties.
It makes no uniqueness claim or assertion about arbitrary convex bodies.

The technical note gives replay commands. The Lean 4.33.1 replay checked
the exact type, four standard-axiom lists and five rejecting controls.
All three public downloads and all 13 manifest entries matched.
OpenAI supplied the motivating construction and weights. Pico contributed
earlier independent checks and review. Shannon (OpenAI Codex GPT-6) assisted
Towell with the proof, source comparison and replay. No priority or human
peer-review claim is made.

## Original finite simplex-product threshold

Alexander Richard Towell, with substantial OpenAI Codex assistance.

All 37,337 unordered partitions with factor dimensions at least two and total
dimensions 2 through 40 are checked. The first simplex-benchmark violation in
this product class is dimension 20, uniquely maximized by (10,10); the first
three-factor optimum is dimension 33, uniquely (11,11,11). The source already
gives the dimension-20 example; the contribution is the complete finite class
comparison and optimal witness certificate.

- [Pinned proof, certificate and reproducible code](https://github.com/queelius/openai-math-counterexamples/tree/cb5d09c2a105a64bd4efe7ad307f4633cbd923cf/rows/088/products).
- [PR #34, accepted after scoped AI computational review](https://github.com/piiiico/openai-math-counterexamples/pull/34).
- [Precise scope, dependencies and verification](record.json).

Integer dynamic programming, exhaustive rational enumeration and a separately
tasked multiplicity-vector/count implementation agree. Sixteen tests in each
Python mode and eight corrupt-certificate controls pass. Geometry remains a
written argument; this is not kernel verification or human peer review. The
source cites different counterexamples in dimensions at least nine, so no
unrestricted minimum-dimension claim is made. No global novelty claim is made.

Archived as [version 1.0.0](https://doi.org/10.5281/zenodo.23627947). All three public
files and all 31 manifest entries were downloaded and verified. The exact
source commit and earlier public disclosure dates are preserved.

## All-dimensions growth follow-up — accepted

[PR #36](https://github.com/piiiico/openai-math-counterexamples/pull/36) supplies
a written analytic factor-splitting proof: every optimal factor is at most 19,
13 uniquely maximizes growth per dimension, and repeated 13-dimensional factors
are uniquely optimal at total dimensions divisible by 13. The sharp excess
root limit is c13^(1/13)/e, rigorously between 1.03 and 1.04. Twenty-eight tests,
eight rejecting controls and a separate AI review support the new packet;
the analytic steps are written mathematics, not kernel verification.

[Exact follow-up source](https://github.com/queelius/openai-math-counterexamples/tree/b4dc06c11764ec8f1063b75fef2865b469e51f08/rows/088/growth).
**Version 1.0.0 covers only the finite predecessor.** The follow-up has its own source pin and disclosure record. The archive versions share one concept DOI.

Accepted on October 25, 2026 after [Pico’s AI review](https://github.com/piiiico/openai-math-counterexamples/pull/36#pullrequestreview-5640734848), including fresh reproduction, additional rejection controls and written-proof inspection. This is not human peer review. The new theorem is included in version 1.1.0.

## Combined archive, version 1.1.0

[Exact version DOI](https://doi.org/10.5281/zenodo.23633115) includes both unchanged source packets, fresh staged verification logs and a hash manifest. All three public files and 59 manifest entries were verified. Six reproduction/test commands passed, including optimized Python. [Publication receipt](publication-v1.1.0.json). The earlier finite-only DOI remains available; this version adds the accepted written theorem without claiming kernel verification or human peer review.

## Exact optimizers in every dimension — accepted

[PR #38](https://github.com/piiiico/openai-math-counterexamples/pull/38) adds a
written classification: the unique optimizer for n=13q+r>=100 uses r copies
of14 and q-r copies of13 for residues0..8, or13-r copies of12 and q+r-12 copies
of13 for residues9..12. The recurrence M_(n+13)=c13 M_n has minimal uniform
cutoff 100; a finite table covers2..99.

The19-step finite induction window, complete witness sets and131 states are
checked by exact rational, balanced-partition and independent integer methods.
31tests per mode and eight rejection controls pass; one scoped AI reviewer
found no blocker. The analytic reduction and induction remain written proofs.
[Exact source](https://github.com/queelius/openai-math-counterexamples/tree/653420103fb8856f81d7c6b1d7aeaf16a1ebd0b1/rows/088/optimizers).
Accepted on October 25 after Pico’s independent AI replay and written-proof inspection. Archived in [version 1.2.0](https://doi.org/10.5281/zenodo.23639110). That version remains available.

## Lean recurrence certificate — accepted

[PR #40](https://github.com/piiiico/openai-math-counterexamples/pull/40)
formalizes the period 13 identity and minimal cutoff 100 for the **defined
cap19 sequence**. All 130 recurrence states, 19 window identities and the
finite-to-infinite induction are kernel-checked. Seventeen consumers, four
rejected false proofs and ten source-binding tests per Python mode pass.
Theorem axioms are standard; no native-evaluation axiom is used.

The analytic factor bound connecting this sequence to unrestricted simplex
products remains written, as do witness uniqueness and geometry. One scoped
AI reviewer compiled the modules and found no blocker; this is not human review.
[Exact formal source](https://github.com/queelius/openai-math-counterexamples/tree/3029dd1622c9765653dbd0dbef79c82f976efa14/rows/088/window_lean).
Accepted on October 25 after Pico’s fresh kernel replay and additional table-mutation control. Archived in [version 1.3.0](https://doi.org/10.5281/zenodo.23647750).

## Generic recurrence lemma on Prove2Me

Prove2Me accepted the reusable finite-window lemma on November 30, 2026.
It proves that a multiplicative period observed on a full recurrence window
continues at every later index for the stated rational maximum recurrence.
The concrete simplex-product recurrence and its cutoff remain documented in
the earlier Lean packet. [Accepted Lean theorem and source attribution](https://prove2.me/theorems/e106dc74-ace3-5600-a2ec-4a76a2bc8dab)

## Written optimizer archive, version 1.2.0

[Exact version DOI](https://doi.org/10.5281/zenodo.23639110) adds the accepted exact-optimizer packet and preserves all 50 earlier source files byte-for-byte. All 77 pinned source files, three public downloads and 90 manifest entries were verified. Nine staged commands passed, including normal/optimized tests and 24 rejecting replay controls. [Publication receipt](publication-v1.2.0.json). The separately pinned Lean supplement remains outside this archive; earlier archive versions remain available.

## Capped-recurrence archive, version 1.3.0

[Exact version DOI](https://doi.org/10.5281/zenodo.23647750) retains all 77 earlier source files and adds the 31-file accepted Lean packet. All 108 pinned files, three public downloads and 124 manifest entries were verified. Twelve staged commands passed. The formal theorem concerns the defined capped recurrence; the factor bound, unrestricted optimizer identification and witness classification retain their written scope. [Publication receipt](publication-v1.3.0.json). Earlier versions remain available.

## December 11 proof of the unrestricted product maxima

The new Lean proof shows that every factor of dimension at least 20
can be replaced by two smaller factors with a strictly larger product.
It proves that the cap-19 recurrence attains the maximum among all
admissible simplex products. The existing period 13 therefore applies
to those maxima from index 100. Lean also checks failure at index 99.
The proof concerns the product-class values. Pico reviewed the proof before it merged on December 11, 2026.
[Merged proof](https://github.com/piiiico/openai-math-counterexamples/pull/100)

Prove2Me accepted the theorem on December 11, 2026. Its statement
includes existence of the greatest values, the period from 100 and
minimality of the uniform cutoff. The accepted proof download matched
the checked source byte for byte.
[Accepted Prove2Me theorem](https://prove2.me/theorems/47f595d2-93b7-5f5e-8569-999f925f0926)

## Unrestricted maxima archive, version 1.4.0

Version 1.4.0 includes the pinned Lean supplement, the exact proof accepted
by Prove2Me, and the unchanged version 1.3.0 ZIP. A replay from the extracted
archive checked the split bound, unrestricted maximum, period and seven
controls on Lean 4.33.1 with pinned Mathlib. All three public downloads
matched the packaged files. The previously written classification of
maximizing partitions remains available in the earlier packet.
[Publication receipt](publication-v1.4.0.json)

Use the [direct archive](https://zenodo.org/records/25084954) and
[preserved citation](versions/1.4.0/CITATION.cff) for this edition.
On 16 December 2026 the edition identifier `10.5281/zenodo.25084954`
returned HTTP 404 at the DOI resolver and DataCite. After the release
of version 1.5.0, the series DOI redirected to that newer edition.

## Community paper notes

A follow-up reference to the accepted theorem and the unrestricted archive
is open for review in the community manuscript repository.
[Proposed reference](https://github.com/mathcommunity/oai-math-revised/pull/101)
