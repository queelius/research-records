# Triangular-base rotation obstruction

Alexander Richard Towell, with substantial OpenAI Codex assistance.

A centered isotropic planar base gives vanishing zeroth and mixed moments
under the identity and two opposite rotations with weights `−2,1,1`. Lean
checks the remaining derivative moment and the obstruction for arbitrary
coefficient tensors. For an equilateral base the remaining moment is
`diag(0,3,3)`, and the identity diagonal would force `0=6`.
The earlier written argument constructs the real example using a transcendental
parameter and takes the Ramsey classification as a hypothesis. The Lean proof
covers the algebra.

- [Version 1.1.0 archive](https://zenodo.org/records/25087228) and [exact version DOI](https://doi.org/10.5281/zenodo.25087228).
- [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/0a623baf352c4d38c46e6380d0ffbf5f1daf2ac7/rows/172/rotation_moments/lean) and [accepted Prove2Me theorem](https://prove2.me/theorems/1edee90c-345d-5be3-b61e-e48c742859b9).
- [Original symbolic certificate and written proof](https://doi.org/10.5281/zenodo.23613220) and [merged Counterexamples PR #28](https://github.com/piiiico/openai-math-counterexamples/pull/28).
- [Structured scope, attribution and verification](record.json).

The Lean replay checks the general theorem and the triangle specialization,
prints their axioms, and rejects the wrong central weight. The downloaded
Prove2Me solution matches the checked bytes. The new archive preserves the
earlier packet with its 54 symbolic moment entries, 72 product-rule
coefficients and 15 tests. OpenAI, Pico/Håkon Åmdal and Dömötör Pálvölgyi
retain predecessor credit. Pico's separately published checker is linked
from the historical archive.
