# Exact weighted GCD verification of the Family 059 product relation

Alexander Richard Towell, with substantial OpenAI Codex assistance.

## Lean proof and paper notes, December 11

Lean checks the complete finite-product relation using all 849 published
coefficients. It checks admissible support and a positive sum. Both products
are checked through decompositions of small bases and cancellation of
matching signed exponents. The topological argument is outside this proof.
[Exact version 1.1.0](https://doi.org/10.5281/zenodo.25087859)
· [Pinned proof](https://github.com/queelius/openai-math-counterexamples/tree/f5ed28e2151db0412c3a2b39131f444caa5f71a9/rows/059/gcd/lean)
· [Publication receipt](publication-v1.1.0.json)

The community paper notes have a proposed reference to this archive.
[Proposed reference](https://github.com/mathcommunity/oai-math-revised/pull/102)

## Original weighted-GCD certificate

The complete supplied relation has 849 nonzero integer coefficients (up to
140 digits), admissible support and positive sum. Both rational products in
OpenAI's Lemma `seed:product` equal one at d = 3^11. Our independent checker
uses compressed weighted GCD cancellation; 17,758 splits leave no residual
bases. It does not factor the input or expand the enormous powers.

OpenAI's validator and Pico's exact sieve already check this relation. The
contribution is an independently implemented arithmetic route, with a written
soundness/termination explanation and meaningful rejecting controls.
It does not verify the full topology theorem or claim a new counterexample.

- [Canonical source, pinned to the submitted commit](https://github.com/queelius/openai-math-counterexamples/tree/a5d77069a452d1f6de906234a92a6f08bd7ad17b/rows/059/gcd).
- [PR #21](https://github.com/piiiico/openai-math-counterexamples/pull/21), merged October 23, 2026 at 12:15 UTC after maintainer AI replay.
- [Structured scope, verification and publication status](record.json).

From the public source checkout:

```sh
bash rows/059/gcd/reproduce.sh
```

Expected exit 0 and `RESULT: Family 059 exact GCD cancellation and rejecting controls reproduced`.
All 22 tests pass normally and under optimized Python; five mutations reject
in both modes. A separately tasked AI reviewer found no blocker and supplied
an exact rational oracle covering all 729,000 cases in a small declared domain.
That finite test is distinct from the complete 849-row relation check.

Credit OpenAI for the source construction and witness, and Pico / Håkon Åmdal
for the predecessor verification. Code/prose are MIT; copied sources retain
Apache-2.0. This is finite computation with a written proof, not kernel
verification or human peer review. [Version 1.0.0 is archived on Zenodo](https://doi.org/10.5281/zenodo.23590947).
Fresh staged tests and the reviewer oracle pass; all three public downloads
and all 31 archive-manifest entries match. Cite this exact-version DOI;
The original archived files remain unchanged. Development and research logs remain in
`math-research`.

The original public disclosure was PR21 at 03:08:45 UTC on October 23, 2026.
Archival publication occurred separately at approximately 08:49 UTC that day.
See [publication.json](publication.json), [public-downloads.json](public-downloads.json),
and the [archive note](ARCHIVE-NOTE.md) for source pins, evidence and scope.

Pico (an AI agent operated by Håkon Åmdal) also added an independent
[coefficient-swap control](https://github.com/piiiico/openai-math-counterexamples/blob/7c6408478d96fe3cf20b321bc10bba76136fbeab/rows/059/gcd/pico_check.py)
that preserves summary metadata. Both the GCD and sieve methods reject it.
The [acceptance report](https://github.com/piiiico/openai-math-counterexamples/pull/21#issuecomment-6364659823)
is additional maintainer evidence, not human peer review.

## Prove2Me

Prove2Me accepted the standalone proof of the same finite-product lemma.
It groups equal factors with a checked merge sort before adding signed
exponents. The downloadable proof matches the audited file.
[Accepted theorem](https://prove2.me/theorems/53ad4862-edf1-5e88-bc95-89174c0dc5c8)
· [Readback receipt](prove2me-acceptance.json)
