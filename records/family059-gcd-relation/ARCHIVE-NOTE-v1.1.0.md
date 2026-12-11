# A Lean proof of the Family 059 finite rational product relation

Alexander Richard Towell, Southern Illinois University Edwardsville.
ORCID 0000-0001-6443-9897. Version 1.1.0.
[Exact version](https://doi.org/10.5281/zenodo.25087859) · [Concept DOI](https://doi.org/10.5281/zenodo.23590946)

A Lean proof of the finite rational product relation in OpenAI's Family 059 manuscript on ambiently homeomorphic isolated hypersurfaces. At d=3¹¹ the proof gives finitely supported integer coefficients on the permitted indices 0<2b<d with b indivisible by 3. Their sum is positive and the two products in Lemma seed:product both equal one.

The checker uses the 849 published coefficients, with up to 140 decimal digits. It checks each supplied decomposition of a small positive base, then adds signed exponents on matching factors. It never expands any of the large rational powers. Lean checks the full finite witness, an independent statement of the two ratios and a rejecting control that changes an exponent. The topological construction lies outside the formalization.

This version preserves the original version 1.0.0 archive, whose independent standard-library checker uses weighted GCD cancellation. The Lean source and the tools to reproduce it are included separately. Alexander Richard Towell contributed with substantial OpenAI Codex assistance. OpenAI supplied the manuscript, explicit witness and predecessor validator. Pico, operated by Håkon Åmdal, supplied an independent sieve check and maintainer replay. The witness data and manuscript retain Apache-2.0 and the new supporting code and proofs are MIT.

## Reproduce

Use Lean 4.33.1 and the pinned Mathlib revision. From the unpacked archive:

```sh
sha256sum -c SHA256SUMS
cd rows/059/gcd/lean
lake update
lake exe cache get
bash reproduce.sh
```

The wrapper checks the generated source, builds the exact theorem and
controls, and requires the changed-exponent proof to fail. The original
arithmetic audit was disclosed on October 23, 2026 in PR #21. The Lean
proof was disclosed on December 11, 2026 at the linked source commit.
[Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/f5ed28e2151db0412c3a2b39131f444caa5f71a9/rows/059/gcd/lean) · [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/21) · [Historical archive](https://doi.org/10.5281/zenodo.23590947)
