# Lean 4 Formalization of Zhi-Wei Sun's Three Second-Order Harmonic zeta(5) Series (`mo-436279`)

- **Author:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **License:** Apache-2.0
- **Contribution type:** Formalization of known published theorems (cataloged as `kind=open` on lefttosolve.com; mathematically proved by Chuanan Wei, arXiv:2303.07887, and Kam Cheong Au, arXiv:2212.02986)
- **Canonical submission PR:** https://github.com/lefttosolve2/open-math-agents/pull/209425 (open at deposit time; upstream merge is not claimed)
- **Ledger commit:** https://github.com/queelius/lefttosolve-ledger/commit/59fc8475e2f8d3c6be89a0b6ec783075cd527b80

## Claim & Scope

Self-contained Lean 4.33.1 / Mathlib formalization (`proofs/mo-436279.lean`, 522,360 bytes / 510.12 KiB, 9,717 lines) of `OMA.S_mo_436279.main`, the conjunction of Zhi-Wei Sun's three second-order harmonic zeta(5) series identities (MathOverflow 436279, Conjecture 1, Eqs. (4)-(6)):

1. `HasSum (fun n => t4 (n + 1)) (-8 * (riemannZeta 5).re)` (Chu-Zhang 2014 Omega-engine + Wei arXiv:2303.07887 Theorem 1.2)
2. `HasSum (fun n => t5 (n + 1)) (-124 * (riemannZeta 5).re)` (Chu-Zhang 2014 Omega-engine + Whipple transformation + Wei arXiv:2303.07887 Theorem 1.4)
3. `HasSum (fun n => t6 (n + 1)) (-31 * (riemannZeta 5).re)` (Wendel Gamma ratio limit, Gauss 2F1(1), Clausen identity, Watson 3F2(1), Kam Cheong Au arXiv:2212.02986 Example 9 WZ-pair + factorized 2D Beta integral limit via 1D DCT, Watson subtraction + sine-power ODE + radial Fourier integrals, and log-convexity digamma x^2 extraction)

## Verification & Controls

- **Lean / Mathlib:** Lean `v4.33.1`, `formal-conjectures@9097e2f90e66d2f6244209cb1c07f7120d17ec53`, `open-math-agents@6effa9a30160b2084273b4feea27e43531e08f5f`
- **Official checker replay:** `tools/lint.py` + `tools/check.sh` on SIUE `cn19` (`clab` job `j-a4000963`, 360 s) returned `verdict: "accepted"` with axioms strictly `[propext, Classical.choice, Quot.sound]`.
- **Negative controls (all rejected):**
  1. Injecting `sorry` into `OMA.solution` -> rejected by `tools/lint.py` (`forbidden: 'sorry'`).
  2. Mutating target statement to `True` -> rejected by `tools/lint.py` in `j-555f627e`.
  3. Perturbing `-31 * zeta5` to `-30 * zeta5` in `eq6` -> rejected by Lean kernel in `j-555f627e`.
- **Artifact SHA-256:**
  - `proofs/mo-436279.lean`: `95e6a3c8675e9a121921192920a916081ff5b7166ff2aff19321031a622fa262`
  - `statements/mo-436279.lean`: `287db1efc7a91e978849915d4c433130a2b55d69e3cc2af5eee59d65eabf9a8e`

## Attribution, AI Disclosure & Limitations

- **Predecessors:** Conjectured by Zhi-Wei Sun (MathOverflow 436279, 2022/2023); proved mathematically by Chuanan Wei (arXiv:2303.07887) and Kam Cheong Au (arXiv:2212.02986); upstream Lean statement `statements/mo-436279.lean` credited to `@max-otc`.
- **AI assistance:** Substantial AI assistance (`antigravity` / `gemini-4-neon`) in proof architecture, Lean 4 formalization, verification replay, and packaging under the direction of Alexander Richard Towell.
- **Limitations:** Formalizes known published theorems rather than an open mathematical conjecture; upstream PR #209425 was open at deposit time; no independent human peer review is claimed; a DOI supplies a persistent archival citation and does not establish peer review or mathematical novelty.
