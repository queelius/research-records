# Lean 4 Formalization of OEIS A135064: Galois Group A_5 for x^5 - 10nx^2 - 24n and the Odd-Indexed Lucas Bisection

## Overview

This archive provides a self-contained, purely algebraic Lean 4.33.1 formalization of the theorem recorded at OEIS A135064 (originally proved mathematically by Siman Wong, *Proceedings of the American Mathematical Society* 145 (2017), 3741–3754):

> For every positive integer `n`, the rational quintic polynomial `x^5 - 10*n*x^2 - 24*n` over `ℚ` has Galois group isomorphic to the alternating group `A_5` if and only if `n` is an odd-indexed Lucas number `L_{2k+1} = F_{2k} + F_{2k+2}` (OEIS A002878) with `k ≠ 1` (excluding `n = 4`).

**Claim and scope:** This contribution is a machine-checked Lean 4 formalization of a known published theorem, submitted to `lefttosolve2/open-math-agents` (PR #202569, opened 2026-12-06 UTC). **No new mathematical discovery and no independent human peer review are claimed.** Upstream CI/merge status is tracked separately on GitHub and in `queelius/lefttosolve-ledger`.

## Proof Architecture (`proofs/oeis-a135064.lean`, 2,488 lines, 122,252 bytes)

The proof uses only the three standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) and avoids complex analysis or elliptic-curve Chabauty machinery:

1. **Pell / Odd-Indexed Lucas Equivalence:** Proves `n^2 + 4 = 5*m^2 ↔ ∃ k, n = F_{2k} + F_{2k+2} ∧ m = F_{2k+1}` and `L_{2k+1} = 4 ↔ k = 1`.
2. **Irreducibility for All Odd-Indexed Lucas Numbers:** A 3-prime covering (`p ∈ {17, 19, 23}`) verified via a pure-`Nat` mod-`p` polynomial irreducibility checker and Gauss's Lemma.
3. **Kernel-Reflected Triangular Gröbner Resolvent:** Establishes the sextic pentagon resolvent `t^6 = 6000*n^2*t^2 + 10000*n^4 + Δ*t` over arbitrary commutative rings via a structural 4-stage triangular normalizer (`splitR3..splitR0`) and bottom-up merge (`mergeAll`), verified inside the Lean kernel (`decide`).
4. **Elementary Diophantine Obstruction:** Rules out odd `n` mod 4; reduces even `n = 4K, m = 2M, t = 20v` via prime-by-prime valuation to `5*(25*A^8 - 15*A^2*B^2 - B^8)^2 - 324*A^2*B^10 = 81`; checks `A*B < 64` finitely (`decide`, unique solution `(1, 1) → n = 4`); and eliminates `A*B ≥ 64` via 9 all-positive polynomial certificates contradicting `5 ∣ 125*(B^4 - 5*A^4)^2`.
5. **Purely Algebraic Separability, Discriminant, and Splitting Field Roots:** Proves separability by an explicit Bézout identity and `Δ^2 = 259200000*n^4*(n^2 + 4)` algebraically via `-f(X)f(-X)` composed with `X^2`.
6. **Group Theory (`A_5` and `D_5`) and `n = 4` Exclusion:** Shows any subgroup `H ≤ A_5` with `5 ∣ |H|` and `3 ∤ |H|` lies in a conjugate of `D_5` and fixes a pentagon sum `t`; rules out `n = 4` via an explicit quadratic factorization over `ℚ(R)` forcing any root-fixing automorphism to satisfy `σ^2 = 1`.

## Verification Summary

Replayed from the staged packet on SIUE cluster node `cn19` (`clab` job `j-5c851877`) against Lean 4.33.1, `formal-conjectures@9097e2f90e66d2f6244209cb1c07f7120d17ec53`, and `lefttosolve2/open-math-agents@de1ff4871f2fe35ca3316b4ea9af0443dbbe97da`:

- **Positive replay (`tools/check.sh`):** `verdict: accepted` in 83s; axioms `[propext, Classical.choice, Quot.sound]`; exact statement bytes match (`sha256: 93c7de1a87c95b1746808d50c9b0ead897f5a3b0b82a2661235da77dbe939343`).
- **Negative control A (`sorry` injection):** `verdict: rejected`.
- **Negative control B (byte mutation `k ≠ 1` → `k ≠ 2`):** `verdict: rejected`.

## Attribution & AI-Assistance Disclosure

- **Author / Steward:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville).
- **Predecessor Credit:** Original mathematical theorem by Siman Wong (*Proc. Amer. Math. Soc.* 145 (2017), 3741–3754, DOI: `10.1090/proc/13514`); OEIS entry [A135064](https://oeis.org/A135064); Lean statement `statements/oeis-a135064.lean` authored by `@max-otc` in `lefttosolve2/open-math-agents` (Apache-2.0).
- **AI Assistance:** Substantial formalization, proof engineering, Gröbner normalizer design, verification automation, and archive preparation were performed with Antigravity (`gemini-4-neon`) under the direction of Alexander Richard Towell. AI assistance is not represented as independent human peer review.

## Limitations

- Formalizes a known published theorem rather than an open conjecture.
- Pinned Mathlib `.olean` caches were reused during verification; rebuilding Mathlib from source was not tested.
- Upstream PR #202569 was open and queued in `lefttosolve2/open-math-agents` at the time of archive assembly; upstream merge is not claimed by this archive.

## License

Apache-2.0 (see `LICENSE`), matching `lefttosolve2/open-math-agents` and `formal-conjectures`.
