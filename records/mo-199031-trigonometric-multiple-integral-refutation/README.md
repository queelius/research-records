# Machine-Verified Lean 4 Refutation of MathOverflow 199031: Trigonometric Multiple Integral Identity

- **Author:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Zenodo Version DOI:** [`10.5281/zenodo.24950662`](https://doi.org/10.5281/zenodo.24950662) (Concept DOI: [`10.5281/zenodo.24950661`](https://doi.org/10.5281/zenodo.24950661))
- **Upstream PR:** https://github.com/lefttosolve2/open-math-agents/pull/224525 (`mo-199031`, open at archival)
- **Ledger Archive:** https://github.com/queelius/lefttosolve-ledger/blob/ebea7459c31ba5b1f4e24ed70a1be81028e04757/proofs/mo-199031.lean
- **Verification:** Lean 4.33.1 (`formal-conjectures@9097e2f90e66`), official `tools/check.sh` on SIUE `an21` (`j-5dbb96dc`, 172 s compile, `verdict: accepted`, axioms strictly `[propext, Classical.choice, Quot.sound]`), plus 3 negative/sharpness controls (`j-ce8f0b13` + local `sorry` lint).
- **Structured Record:** [record.json](record.json)

## Scope

Self-contained kernel-verified Lean 4.33.1 refutation (`OMA.disproof`) of `OMA.S_mo_199031.main` (MathOverflow 199031): proves `total 2 (gAlt 2) = c0 = total 3 (gAlt 3)` via logarithmic divergence of the second innermost improper integral (uniformly for Lean `Filter.limUnder` default `c0`) while establishing `total 3 (gProd 3) < total 2 (gProd 2)` via exact global $L^1(\mathbb{R})$ Fresnel representations, analytic tail bounds, and an $O(N)$ kernel-checked fixed-point integer interval certificate, accompanied by a Lean 4 sharpness control proving `total 1 (gProd 1) = total 1 (gAlt 1)` pointwise. Refutes the formalized `Filter.limUnder` statement; no independent human peer review is claimed.
