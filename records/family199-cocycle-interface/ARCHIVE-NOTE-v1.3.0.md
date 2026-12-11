# Parameter strata of the Family 199 seed complex in Lean

Alexander Richard Towell, Southern Illinois University Edwardsville.
ORCID 0000-0001-6443-9897. Version 1.3.0.
[Exact version DOI](https://doi.org/10.5281/zenodo.25088281) · [Concept DOI](https://doi.org/10.5281/zenodo.23592159)

Lean formalizes the displayed coordinate complex in Section 4 of OpenAI’s Family 199 Auslander–Reiten manuscript over any field of characteristic two. Degree zero is exact iff q is not one. A positive degree n is exact iff neither qⁿ nor qⁿ⁺¹ equals one. Thus the entire complex is exact when no positive power of q equals one, including q=0. At finite order d>1 the first failure is in degree d−1.

The proof checks cycle and image conditions, higher-coordinate representatives and the zero-parameter dual. At zero the quotient by boundaries is linearly equivalent to the product of two copies of the field in every dual degree from two. The nonzero-parameter residuals describe cohomology of the displayed dual complex. The written predecessor explains the coordinate model and its Ext interpretation when the seed is a resolution.

This version preserves the full version 1.2.0 archive and adds the modular Lean proof, the exact accepted Prove2Me solution, and a rejection control at parameter one. The formal result covers the coordinate complex and its dual. The cocycle, general homotopy and wider Auslander–Reiten construction retain their prior verification scopes.

## Reproduction

From the unpacked archive root:

```sh
sha256sum -c SHA256SUMS
cd rows/199/parameters/lean
lake update
lake exe cache get
bash reproduce.sh
```

The supplied toolchain is Lean 4.33.1 with pinned Mathlib. Expect four
axiom reports, rejection of exactness at parameter one, and a successful
result. The original parameter audit was disclosed on October 23, 2026.
The Lean proof was disclosed December 11, 2026 at the linked source commit.
[Pinned proof](https://github.com/queelius/openai-math-counterexamples/tree/a18dea67d15ee8726dd7d0f97a421066a9c09d49/rows/199/parameters/lean) · [Accepted Prove2Me theorem](https://prove2.me/theorems/27f30dbf-af64-54b5-b1d7-2b951ca975e5) · [Original audit](https://github.com/piiiico/openai-math-counterexamples/pull/25)

## Credit

Alexander Richard Towell contributed with substantial OpenAI Codex assistance. OpenAI supplied the ten-dimensional algebra, the coordinate formulas and generic resolution. Pico, operated by Håkon Åmdal, independently reran the earlier arithmetic audit. The new proof and prose are MIT. Historical materials retain their original licenses.
