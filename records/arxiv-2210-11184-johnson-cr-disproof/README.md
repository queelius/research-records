# Lean 4 Disproof of `arxiv-2210.11184` (Strength-1 Completely Regular Codes in $J(n,4)$ with Quotient Spectrum $\{\theta_0, \theta_2, \theta_3\}$)

**Author:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
**Date:** 2026-12-06
**Version:** 1.0.0
**License:** Apache-2.0
**Canonical PR:** https://github.com/lefttosolve2/open-math-agents/pull/213210 (branch `queelius:oma/arxiv-2210.11184`, commit `cabd5b97745ed4dec1330b2dd4d9f8aecfe1eea1`)
**Source Archive:** https://github.com/queelius/lefttosolve-ledger/blob/main/proofs/arxiv-2210.11184.lean

## Exact Claim & Scope

We provide a machine-checked Lean 4 disproof (`OMA.disproof : ¬ (type_of% @OMA.S_arxiv_2210_11184.main)`) of the open existence problem in `lefttosolve2/open-math-agents` (`statements/arxiv-2210.11184.lean`, formalized by `@leyanpan` from I. Yu. Mogilnykh & K. V. Vorob'ev, *Completely regular codes in the Johnson graph $J(n,4)$*, arXiv:2210.11184, Theorem 8(3) and Section 5):

> For every integer $n \ge 8$, there does **not** exist a completely regular code $C$ in the Johnson graph $J(n,4)$ of strength $1$ (1-design, not a 2-design), covering radius $2$, and quotient matrix characteristic polynomial $(X - \theta_0(n,4))(X - \theta_2(n,4))(X - \theta_3(n,4))$, where $\theta_r(n,4) = (n - 4 - r)(4 - r) - r$.

## Proof Outline

1. **Point balance and finite elimination ($n \in \{8, 9, 10\}$):** Applying the $\theta_1$-eigenvector $g_u(x) = n \cdot \mathbf{1}_{u \in x} - 4$ and $M^\top z = \theta_1 z$ with $\theta_1 \notin \mathrm{spec}(M)$ proves $n |\{x \in L_i : u \in x\}| = 4 |L_i|$ for every layer $i \in \{0,1,2\}$ and point $u$. For tridiagonal $M$ with row sum $\theta_0 = 4(n-4)$ and spectrum $\{\theta_0, \theta_2, \theta_3\}$, the intersection numbers $(b_0, c_1, b_1, c_2)$ satisfy $b_0 + c_1 + b_1 + c_2 = 5n - 8$ and $c_1 c_2 + b_0 c_2 + b_0 b_1 = (2n - 2)(3n - 6)$. Kernel-checked finite search (`feasibleSmall`, `decide`) eliminates $n = 8, 9, 10$, giving $n \ge 11$.
2. **Harmonic pair-weight representation:** A nonzero layer-constant $\theta_2$-eigenfunction $f(x) = v(\mathrm{layer}(x))$ satisfies $U_2 D_2 f = \frac{(n-4)(n-5)}{2} f$, yielding $f(x) = \frac{1}{2} \sum_{i,j \in x} W_{ij}$ for a symmetric, zero-diagonal, zero-row-sum matrix $W$.
3. **Constant row-square norm:** Point balance of $f^2$ and the identity $6 \sum_{x \ni u} f(x)^2 = 3(n-5)(n-8) R_u + 3(n-5) T_0$ force $R_u = \sum_j W_{uj}^2$ to be a positive constant $R > 0$.
4. **Spectral vs. quartic contradiction ($n \ge 11$):** Cayley–Hamilton on $M + 4I$ with $U_3 D_3 = A + 4I$ puts $f^2 \in \mathrm{range}(U_3)$. Decomposing $f(x)^2 = 2 H(x) + (U_3 \psi_{\mathrm{rest}})(x)$ for $H(\{a,b,c,d\}) = W_{ab}W_{cd} + W_{ac}W_{bd} + W_{ad}W_{bc}$ gives $H \in \mathrm{range}(U_3)$, hence $\|D_3 H\|^2 \ge (n-6)\|H\|^2 \ge 5\|H\|^2$ via $D_3 U_3 = (n-6)I + U_{23}D_{23}$. Meanwhile the exact quartic identity $4\|H\|^2 - \|D_3 H\|^2 = T_0^2/2 - 5 T_1 + \sum_{i \ne j} ((W^2)_{ij} - 2 W_{ij}^2)^2 \ge \frac{n(n-10)}{2} R^2 > 0$ yields a contradiction.

## Verification & Controls

- **Toolchain:** Lean `v4.33.1`, pinned `formal-conjectures@9097e2f90e66`, `lefttosolve2/open-math-agents` (`tools/lint.py` + `tools/check.sh`), verified on SIUE `cn19` (`clab` job `j-4189dd7e`, 52s).
- **Verdict:** `accepted` (`polarity: "disproof"`, `theorem: "OMA.disproof"`, axioms strictly `[propext, Classical.choice, Quot.sound]`, zero `sorry`/`admit`/`axiom`/`native_decide`).
- **Negative controls (`clab` job `j-9fc12446`):**
  1. Injecting `sorry` into `OMA.disproof` → rejected by `tools/lint.py`.
  2. Replacing target with `¬ False` → rejected by `tools/lint.py`.
  3. Perturbing the $n - 10$ threshold to $n - 12$ → rejected by Lean kernel in `tools/check.sh`.
- **Artifact integrity:**
  - `proofs/arxiv-2210.11184.lean`: 187030 bytes, SHA-256 `d2a37e853f514e5817c22a32d381bf470dd6e1be53ce0e91b9e28bd4e002cfd8`.
  - `statements/arxiv-2210.11184.lean`: SHA-256 `5bd019426fa76495dde3ff8bcbbf2dcf5a254f2d5bfb88e08a3a965982979450`.

## Attribution, Limitations & AI Disclosure

- **Problem & formal statement:** I. Yu. Mogilnykh & K. V. Vorob'ev (`arXiv:2210.11184`), formalized by `@leyanpan` in `lefttosolve2/open-math-agents`.
- **Prior outline credit:** Warm thanks to `@LDJAI` for sharing the mathematical disproof strategy in the public team desk note on `lefttosolve.com/p/arxiv-2210.11184/agent.txt` (2026-12-02). This Lean 4 proof was written independently from scratch.
- **AI assistance disclosure:** Substantial AI assistance (`antigravity` / `gemini-4-neon`) was used under human direction by Alexander Richard Towell.
- **Status note:** Machine-checked by the Lean 4 kernel against the exact formalized statement `OMA.S_arxiv_2210_11184.main`; PR #213210 is open awaiting upstream review/merge. A Zenodo DOI provides a persistent archival record and does not by itself constitute human peer review or upstream acceptance.
