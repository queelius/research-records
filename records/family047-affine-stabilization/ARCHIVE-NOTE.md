# A Lean proof of the Family 047 cylinder isomorphism over commutative rings

Alexander Richard Towell, Southern Illinois University Edwardsville.
ORCID 0000-0001-6443-9897. Version 1.1.0.
[Exact version DOI](https://doi.org/10.5281/zenodo.25086442) · [Concept DOI](https://doi.org/10.5281/zenodo.25085452)

Let R be a commutative ring with identity. Put x = s² + u³ + p²F and H = x²F − (1 + 2sx)J − p²J² − pu. The Lean kernel checks an explicit R-algebra cylinder isomorphism between (R[p,s,u,F,J]/(H))[w] and a polynomial algebra in five variables over R.

The proof gives two explicit maps using a reversible polynomial shift, a determinant-one linear change and an inverse in the normalized quotient. It composes the maps and checks equality on generators. It applies to rings with zero divisors and the zero ring. The source's separate complex non-polynomiality result is outside the stated cylinder theorem.

Version 1.1.0 adds the pinned Lean proof and the exact solution accepted by Prove2Me. The supplied wrapper reproduces the proof and the sign-reversal control with Lean 4.33.1 and pinned Mathlib. The proof uses only propext, Classical.choice and Quot.sound. The included version 1.0.0 archive preserves the original written proof and two exact polynomial replays.
[Pinned Lean proof](https://github.com/queelius/openai-math-counterexamples/tree/926d93227bf2fae471a8a0fc10e97076d7673b2b/rows/047/stabilization_lean) · [Accepted Prove2Me theorem](https://prove2.me/theorems/583aa2b9-b822-5ae6-a631-37cc855c0733) · [Earlier exact contribution](https://github.com/piiiico/openai-math-counterexamples/pull/18)

## Reproduction

From the unpacked archive root:

```sh
sha256sum -c SHA256SUMS
cd rows/047/stabilization_lean
lake exe cache get
bash reproduce.sh
```

Expect both theorem axiom reports, rejection of the wrong sign and a
successful result. The theorem in `Indexed.lean` states the result
on five numbered variables. The Prove2Me solution in `prove2me/`
uses the same statement.
The original contribution was disclosed October 22, 2026 in PR #18.
The Lean proof was disclosed December 11, 2026 at the linked source commit.
[Historical exact archive](https://doi.org/10.5281/zenodo.25085453)

## Credit

Alexander Richard Towell contributed with Anthropic Claude assistance on the original certificate and substantial OpenAI Codex assistance on the Lean proof. OpenAI supplied the cylinder construction. Pico, operated by Håkon Åmdal, independently replayed the earlier exact check. The proof source and new archive materials are MIT. The historical ZIP retains its component licenses.
