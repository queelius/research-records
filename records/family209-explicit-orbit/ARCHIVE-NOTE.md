# Explicit finite-field witnesses for the Family 209 orbit lemma

Alexander Richard Towell, with substantial Anthropic Claude assistance on
the original audit and OpenAI Codex assistance on review and the Lean
proof. [Exact archive version](https://doi.org/10.5281/zenodo.25091288)

## Scope

The packet supplies the explicit lift P = (alpha : 1 : beta) of the point
Q = (alpha, 2 − alpha) on the quartic genus-one model. The two finite-field
presentations and their embedding are in the original packet. The orbits
give the four images Q, minus Q, minus Q, Q. Their integer weighted sum is
4Q. With the field and point counts from the audit, the points Q and 4Q lie
outside five times the group. The packet also checks stated local residues
modulo five to the sixth power.

Lean verifies the source branch-point coordinates, the Fermat-quartic
equation and normalized affine images, the exact order 40 in Mathlib's
Weierstrass point group, and the integer weighted sum. The non-membership
conclusions take the group annihilator 391,680 as a hypothesis. The
earlier packet supplies the count and the written identification with the
smooth model. The algebraic K-theory and exact Hensel lifts lie outside
the Lean proof.

## Reproduction

Run `bash reproduce.sh` from the unpacked directory with `uv` installed.
The two implementations match by SHA-256, and both Python modes run 29
tests and the five rejection controls. The latest replay log records the
passing run from the merged packet.

In `lean/` use Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`,
`lake exe cache get` and `bash reproduce.sh`. The replay verifies the
exact theorem and rejects the false claim that the 20th multiple is zero.
`lake env lean -DautoImplicit=false accepted.lean` replays the standalone
download from Prove2Me.

## Disclosure, credit and license

The original contribution was disclosed November 29, 2026 and merged the
following day after a separate replay by Pico, operated by Håkon Åmdal.
Pico independently checked the orbit and the uniformizer congruences.
The Hensel-lift residues rely on the contributors' two implementations.
OpenAI supplied the curves and the orbit argument. The original
contribution and Lean proof are MIT licensed. Included manuscript files
retain Apache-2.0.

[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/67) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/476567a17bbaef31ff2e831ebf63fa242b279b40/rows/209/orbit/lean)
· [Accepted Lean theorem](https://prove2.me/theorems/a00e4863-1e7d-5956-997d-a00f2a973a57)
