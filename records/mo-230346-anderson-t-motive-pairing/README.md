# Lean 4 Formalization of mo-230346: Pairing for Non-Uniformizable Anderson T-Motives

- **Author:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **License:** Apache-2.0
- **Source Problem:** MathOverflow 230346 (`https://mathoverflow.net/questions/230346`), formalized in `lefttosolve2/open-math-agents` (`statements/mo-230346.lean`, `@yizhizhangxiu`) from Grishkov and Logachev (arXiv:1807.08675, §4)
- **Canonical PR:** `https://github.com/lefttosolve2/open-math-agents/pull/223391` (branch `queelius:oma/mo-230346`, commit `06a7a0b502`, status: open PR submitted 2026-12-07)
- **AI Assistance Disclosure:** Substantial AI assistance (Antigravity / Gemini 4 Neon) was used in proof search, algebraic cancellation design, Lean 4 formalization, and verification scripting; all proofs were mechanically checked by the Lean 4.33.1 kernel.

## Claim and Scope

For any complete, algebraically closed, ultrametric normed field $K$ of characteristic $2$ extending $\mathbb{F}_2((T))$ with $\|\theta\| = 2$ ($\theta = T^{-1}$) and the $2 \times 2$ matrix
$$A = \begin{pmatrix} \theta & \theta^6 \\ \theta^{-2} & 0 \end{pmatrix},$$
`OMA.solution` proves all four conjuncts of `OMA.S_mo_230346.main`:
1. Every small row solution for $A$ vanishes (`∀ y, rowSol θ A y → y = 0`).
2. There exists a nonzero small column solution for $A$ (`∃ x, colSol θ A x ∧ x ≠ 0`).
3. There exists a nonzero small row solution for $A^T$ (`∃ y, rowSol θ A.transpose y ∧ y ≠ 0`).
4. Every small column solution for $A^T$ vanishes (`∀ x, colSol θ A.transpose x → x = 0`).

This witnesses that for non-uniformizable Anderson $T$-motives, the pairing map $H_1(E) \to \mathrm{Hom}(H^1(M), \mathbb{F}_q[T])$ can fail to be injective and can fail to be surjective.

## Proof Method

- **Vanishing directions (`rowSol θ A`, `colSol θ A.transpose`):** Characteristic-2 Frobenius squaring cancels the coupled leading terms, yielding exact reduced recurrences (`d_n + θ^8 c_n^4 + θ^10 c_n^8 = d_{n-1}^4 + θ^6 c_{n-1}^8` and `θ b_n + θ^4 a_n^8 + θ^6 a_n^4 = b_{n-1} + θ^4 a_{n-1}^2`). Pure ultrametric polynomial invariants (`1 ≤ ‖d_n‖ ∧ ‖d_n‖^4 ≤ 8 ∧ 8 ‖c_n‖^4 < ‖d_n‖^2` and `1/2 ≤ ‖a_n‖ ∧ ‖a_n‖^2 ≤ 2 ∧ ‖b_n‖^4 ≤ 128`) propagate forward from the first nonzero index, contradicting convergence to $0$.
- **Existence directions (`colSol θ A`, `rowSol θ A.transpose`):** Construct the initial step $n=0$ via a 1D Banach contraction (`‖b_0‖ ≤ 1/8`, `b_0 ≠ 0`; `‖d_0‖ ≤ 1/16`, `d_0 ≠ 0`) and each inductive step $n \ge 1$ via a $(1/2)$-contraction on scaled closed balls in $K \times K$, guaranteeing geometric decay to $0$.

## Verification and Controls

- **Kernel & Axiom Audit:** Lean 4.33.1 (`formal-conjectures@9097e2f90e66`) via `tools/lint.py` + `tools/check.sh` on `an21` (`clab` job `j-d9598418`, 45.32 s total / 38.24 s Lean): `verdict: accepted`, axioms strictly `[propext, Classical.choice, Quot.sound]`.
- **SHA-256 (`mo-230346.lean`):** `54ede6d3d2d589c7c85bcc6863c3384b6d60180e072c2d9efb0ae5ab179d1f67`
- **Controls (`j-d9a0174f`, `j-9c47b6ff`):**
  1. `sorry` injection rejected by `tools/lint.py` (`rc=1`, `forbidden: sorry`).
  2. Wrong-polarity `OMA.disproof` rejected by `tools/check.sh` (`rc=1`, `rejected`).
  3. Sharpness control (`mo-230346-control.lean`, `lake env lean` `rc=0`): proves replacing $A$ by the diagonal matrix `!![θ^4, 0; 0, 0]` admits a nonzero small `rowSol`, showing the vanishing property depends sensitively on the matrix entries.
