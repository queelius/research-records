# Machine-Verified Lean 4 Proof of MathOverflow 334008: Holomorphicity of Partial Taylor Coefficients in Hartogs' Lemma

- **Author:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Zenodo Version DOI:** [`10.5281/zenodo.24940923`](https://doi.org/10.5281/zenodo.24940923) (Concept DOI: [`10.5281/zenodo.24940922`](https://doi.org/10.5281/zenodo.24940922))
- **Upstream PR:** https://github.com/lefttosolve2/open-math-agents/pull/222271 (`mo-334008`, open at archival)
- **Ledger Archive:** https://github.com/queelius/lefttosolve-ledger/blob/d55fb7f4f4d25bfea35f1af804260614c893721e/proofs/mo-334008.lean
- **Verification:** Lean 4.33.1 (`formal-conjectures@9097e2f90e66`), official `tools/lint.py` + `tools/check.sh` on SIUE `an21` (`j-ef28be13`, 17 s Lean compile, `verdict: accepted`, axioms strictly `[propext, Classical.choice, Quot.sound]`), plus 3 negative/sharpness controls (`j-203985e6`, `j-39de8160`).
- **Structured Record:** [record.json](record.json)

## Scope

Self-contained kernel-verified Lean 4.33.1 proof of `OMA.S_mo_334008.main` (MathOverflow 334008): for every `m`, `r > 0`, `R > 0`, jointly holomorphic function `f` on `polydisc m r R`, and multi-index `k`, the partial Taylor coefficient `taylorCoeff m k f` is both `DifferentiableOn C` and `AnalyticOnNhd C` on `Metric.ball 0 R`, accompanied by a Lean 4 sharpness control showing `z * conj w` fails holomorphicity of `taylorCoeff`. Establishes the formalized Lean 4 statement; no independent human peer review is claimed.
