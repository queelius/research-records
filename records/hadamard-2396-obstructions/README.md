# Formally Verified Algebraic Obstructions for Hadamard Matrices of Order 2396

**Author:** Alexander Richard Towell (ORCID: [0000-0001-6443-9897](https://orcid.org/0000-0001-6443-9897)), Southern Illinois University Edwardsville  
**Version:** 1.0.0  
**License:** Apache-2.0  
**AI-Assistance Disclosure:** Substantial AI assistance was used (Antigravity / Gemini) for proof engineering, Lean 4 formalization, and C++/Python verification scripts. All formal theorems are machine-checked by the Lean 4.33.1 kernel against Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474` with standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

---

## Summary of Verified Results

Order `2396 = 4 * 599` (with `599` prime, `599 ≡ 3 (mod 4)`, `599 ≡ 2 (mod 3)`) is one of the smallest open orders for Hadamard matrices. This archival packet provides **33 machine-checked Lean 4 declarations** (`Hadamard2396Obstructions.lean`) proving exact algebraic and group-theoretic obstructions across the four principal structured construction families for `H(2396)`, together with finite computational eliminations and controls:

### 1. Formally Verified Theorems (`Hadamard2396Obstructions.lean`, Lean 4.33.1)
1. **Cyclic Goethals–Seidel arrays over `ZMod 599`** (`no_gs599_nontrivial_multiplier`):
   No cyclic Goethals–Seidel array of order `2396` is invariant under any multiplier subgroup `H ≤ (ZMod 599)ˣ` with `2 < Nat.card H` (eliminating orders `13, 23, 26, 46, 299, 598`).
2. **Legendre pairs of length `1197 = 9 * 7 * 19`**:
   - `legendre1197_comp3_eisenstein`: Exact pure-integer 3-compression Eisenstein-norm identity `N(c) + N(d) = 2396`.
   - `no_legendre1197_mult_mod3_eq2` & `no_legendre1197_symmetric`: No Legendre pair of length `1197` is invariant under any multiplier `u ≡ 2 (mod 3)` (eliminating 550 of all 800 subgroups of `(ZMod 1197)ˣ`, including symmetric pairs `A(-x) = A(x), B(-x) = B(x)`).
   - `no_legendre1197_swap_pair`: No swap-Legendre pair `B(x) = ± A(α x + s)` exists on `ZMod 1197`.
   - `no_legendre1197_constant_nonzero_compress`: No divisor compression `m ∣ 1197` (`m > 1`) can be constant on nonzero residues (eliminating 150 further subgroups transitive mod `7`, `9`, or `19`).
   - `no_legendre1197_mult_400`: `399`-compression Parseval obstruction (`5054 > 2390`) eliminating multiplication by `u = 400` (`23` further subgroups, including the order-81 subgroup `H₈₁` without computer search).
   - `no_legendre1197_mult_316`: `63`-compression Parseval obstruction (`3150 > 2358`) eliminating multiplication by `u = 316` (`5` further subgroups).
   - **`no_legendre1197_order_gt_27`**: Universal subgroup order bound — **no Legendre pair of length `1197` is invariant under any subgroup `H ≤ (ZMod 1197)ˣ` with `Nat.card H > 27`**. Together, these formal theorems eliminate **728 of all 800 subgroups (91.0%)** of `(ZMod 1197)ˣ`, leaving only `72` subgroups (`21` maximal, maximum order `27`).
3. **Spence bordered Goethals–Seidel arrays over `ZMod 46 × ZMod 13`**:
   - `no_spence46x13_full_mult`: Parseval obstruction (`22264 > 2344`) eliminating `|H₁₃| = 12`.
   - `spence46x13_q13_parseval_law`: Exact Diophantine Parseval law `5 * n₁₁ + 7 * n₁₃ = 90` for `|H₁₃| = 6`, forcing `(n₁₁, n₁₃) ∈ {(18, 0), (11, 5), (4, 10)}`.
4. **Border-12 Goethals–Seidel arrays over `ZMod 4 × ZMod 149`**:
   - `no_border12_parseval`: Parseval obstruction eliminating `|H₁₄₉| ∈ {37, 74, 148}`.

### 2. Finite Computation & Controls
- `verify_all_subgroups_1197.py` + `subgroup_classification_output.json`:
  - Positive control: deterministically locates and verifies a genuine length-9 Legendre pair (`3 ∣ 9`) satisfying the 3-compression Parseval (`14`) and Eisenstein-norm (`20`) identities.
  - Exhaustive lattice enumeration of all `800` subgroups of `(ZMod 1197)ˣ`, verifying the exact partition `550 + 150 + 23 + 5 = 728` formally eliminated vs. `72` surviving (`21` maximal, max order `27`).
  - Independent Python Stage-1 verification for `H₈₁` (`378,480` sum-1 `Z₆₃` vectors, `25,077` PSD-viable, `0` hits).
- `search_h27_diag.cpp` + `h27_diag_search_receipt.json`:
  - Exact OpenMP C++ Stage-1 `Z₆₃` search (`56` threads, `5.70s`) passing the `H₈₁` control (`378,480 / 25,077 / 0`) and exhaustively eliminating **two of the nine remaining maximal order-27 subgroups** (`H27_diag_g58` and `H27_diag_g16`: `536,081,286` sum-1 vectors each, `6,889,287` and `6,893,121` PSD-viable, `0` Stage-1 hits each).

## Scope & Limitations
- These results are **structural nonexistence (obstruction) theorems** ruling out specific symmetry classes; they do **not** establish existence or nonexistence of an unrestricted Hadamard matrix of order `2396`.
- Finite computational eliminations (`H27_diag_g58`, `H27_diag_g16`) use floating-point DFT PSD checks (`2396.01` threshold, `±0.005` tolerance) cross-checked against an independent Python reference on `H₈₁`, and are distinguished from the kernel-checked Lean 4 theorems.
- A Zenodo DOI supplies a persistent archival record and citation; it does not itself imply peer review or novelty adjudication.

## Contents of `hadamard-2396-obstructions-v1.0.0.zip`
- `Hadamard2396Obstructions.lean` — Standalone Lean 4.33.1 formalization (33 owned declarations, zero `sorry`)
- `Audit.lean` — Automated axiom-audit wrapper confirming standard axioms only
- `verification_receipt.json` — Lean 4.33.1 / Mathlib `0df444a` compilation and axiom audit receipt
- `verify_all_subgroups_1197.py` & `subgroup_classification_output.json` — Positive control, 800-subgroup lattice classifier, and `H₈₁` control
- `search_h27_diag.cpp` & `h27_diag_search_receipt.json` — Exact OpenMP C++ Stage-1 solver and exhaustive receipt for `H27_diag_g58` & `H27_diag_g16`
- `README.md`, `CITATION.cff`, `LICENSE` (Apache-2.0)
