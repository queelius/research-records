# A Lean proof of the centered isotropic rotation obstruction

Alexander Richard Towell, Southern Illinois University Edwardsville.
ORCID 0000-0001-6443-9897. Version 1.1.0.
[Exact version](https://doi.org/10.5281/zenodo.25087228) · [Concept DOI](https://doi.org/10.5281/zenodo.23613219)

A Lean proof of the rotation obstruction for a finite centered isotropic planar base over a characteristic-zero field with a rational-linear derivation. The derivation fixes the base coordinates and satisfies δu = −v and δv = u for u²+v²=1. The identity and the two opposite rotations carry weights −2, 1 and 1.

The zeroth and mixed moments vanish. The derivative–derivative moment is diag(0,2c,2c) when c is the isotropic second-moment coefficient. For arbitrary coefficients in the tensor ring, the weighted derivative of the evaluations equals 2c times the sum of the two multiplied spatial diagonal entries. This rules out zero evaluations with both multiplied diagonal entries equal to one for c nonzero. The equilateral-base specialization has c=3/2.

The Lean proof covers the specified differential-field algebra. The existence of a derivation at a real transcendental parameter, distinctness of the real points, and the Ramsey classification are outside its formal scope. Version 1.1.0 preserves the version 1.0.0 written proof and exact Python checks. It adds the reproducible Lean proof, an incorrect-weight rejection control, and the exact accepted Prove2Me solution.
[Pinned proof](https://github.com/queelius/openai-math-counterexamples/tree/0a623baf352c4d38c46e6380d0ffbf5f1daf2ac7/rows/172/rotation_moments/lean) · [Accepted Prove2Me theorem](https://prove2.me/theorems/1edee90c-345d-5be3-b61e-e48c742859b9)

## Reproduction

From the unpacked archive root:

```sh
sha256sum -c SHA256SUMS
cd rows/172/rotation_moments/lean
lake update
lake exe cache get
bash reproduce.sh
```

Expect four theorem axiom reports, rejection of the wrong weight, and a final
successful result. The earlier contribution was disclosed in PR #28 on
October 24, 2026. The Lean proof was disclosed December 11, 2026 at the linked
source commit.
[Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/28) · [Historical archive](https://doi.org/10.5281/zenodo.23613220)

## Credit

Alexander Richard Towell contributed with substantial OpenAI Codex assistance. OpenAI supplied the square construction and derivation mechanism. Pico, operated by Håkon Åmdal, independently checked the earlier calculations. The source credits Dömötör Pálvölgyi for earlier seven-point work. New archive materials are MIT and the original packet retains its component licenses.
