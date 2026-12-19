# Machine-Verified Lean 4 Proof of MathOverflow 66904: Infimum over All Vector-Valued L^2 Spaces

- **Author:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Zenodo Version DOI:** [`10.5281/zenodo.24939162`](https://doi.org/10.5281/zenodo.24939162) (Concept DOI: [`10.5281/zenodo.24939161`](https://doi.org/10.5281/zenodo.24939161))
- **Upstream PR:** https://github.com/lefttosolve2/open-math-agents/pull/222117 (`mo-66904`, open at archival)
- **Ledger Archive:** https://github.com/queelius/lefttosolve-ledger/blob/0573290adafbb51a509dc6ab382cd1e897998ea4/proofs/mo-66904.lean
- **Verification:** Lean 4.33.1 (`formal-conjectures@9097e2f90e66`), official `tools/lint.py` + `tools/check.sh` on SIUE `cn19` (`j-a5f78376`, 30 s compile, `verdict: accepted`, axioms strictly `[propext, Classical.choice, Quot.sound]`), plus 3 negative/sharpness controls (`j-39fa0b0f`).
- **Structured Record:** [record.json](record.json)

## Scope

Self-contained kernel-verified Lean 4.33.1 proof of `OMA.S_mo_66904.main` (MathOverflow 66904): establishes exact SDP/quadratic-majorant strong duality `infL2Sq T = dualSupSq T`, universal $L^2$-isometry lower bound, finite Parseval-frame attainment via Carathéodory compactness and geometric Hahn–Banach separation, Hilbert-space constancy, exact $\ell^\infty_2$ attainment, strict Mercedes-Benz $\ell^\infty_3$ separation (`infL2Sq = 3/2`), and failure of the triangle inequality on $\ell^1_4$, accompanied by a Lean 4 sharpness control proving the triangle inequality holds on the Hilbert space $E = \mathbb{R}$. Establishes the formalized finite-dimensional statement; no independent human peer review is claimed.
