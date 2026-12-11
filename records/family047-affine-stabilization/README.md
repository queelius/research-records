# A Lean proof of the Family 047 cylinder isomorphism over commutative rings

For a commutative ring R, let x = s² + u³ + p²F and
H = x²F − (1 + 2sx)J − p²J² − pu. The Lean proof gives explicit inverse
R-algebra maps between (R[p,s,u,F,J]/(H))[w] and a polynomial algebra in
five variables over R.

The proof checks the quotient and polynomial generator maps. It also
checks the target over ℤ/4ℤ and the zero ring and rejects a wrong sign
in the cylinder shift. Prove2Me accepted the exact theorem, and the
resulting public proof matches the checked source byte for byte.
[Accepted theorem](https://prove2.me/theorems/583aa2b9-b822-5ae6-a631-37cc855c0733) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/926d93227bf2fae471a8a0fc10e97076d7673b2b/rows/047/stabilization_lean) · [Reproduction](ARCHIVE-NOTE.md)

Version 1.1.0 includes the Lean code and replay, the accepted proof, and
the unchanged version 1.0.0 archive with the original written argument
and two exact polynomial checkers. All public downloads and the archive
manifest were verified.
[Zenodo archive](https://zenodo.org/records/25086442) · [Exact version DOI](https://doi.org/10.5281/zenodo.25086442) · [Publication receipt](publication.json)

Alexander Richard Towell contributed with Anthropic Claude assistance on
the original written and exact-check packet and OpenAI Codex assistance on
the Lean proof. OpenAI supplied the construction. Pico, operated by
Håkon Åmdal, independently replayed the original check.
[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/18) · [Version 1.0.0 archive](https://doi.org/10.5281/zenodo.25085453) · [Earlier index entry](versions/1.0.0/README.md)
