# Machine-Verified Lean 4 Proof of MathOverflow 145533 (Uniqueness of Gaussian-Sum Superlevel Sets in Dimension d > 1) via Formalized Differential Ax–Schanuel

- **Author:** Alexander Richard Towell (ORCID: `0000-0001-6443-9897`, Southern Illinois University Edwardsville, `lex@metafunctor.com`)
- **Problem ID:** `mo-145533` (catalog `kind=open`, MathOverflow question 145533, lefttosolve.com)
- **Upstream PR:** https://github.com/lefttosolve2/open-math-agents/pull/217679 (status at deposit: OPEN; branch `queelius:oma/mo-145533`, commit `77ca5b11d660aa71f0a7c75d4a998350d2203c77`)
- **Ledger Archive:** https://github.com/queelius/lefttosolve-ledger (`proofs/mo-145533.lean`)
- **License:** Apache-2.0
- **Date of Public Disclosure:** 2026-12-06 (GitHub PR #217679)

## Exact Claim and Scope

We present a complete, self-contained, kernel-verified Lean `v4.33.1` proof of `OMA.S_mo_145533.main` against `lefttosolve2/open-math-agents` (`formal-conjectures@9097e2f90e66`):

> Let $d > 1$, $n > 0$, $\sigma > 0$, centers $c_1, \dots, c_n \in \mathbb{R}^d$, and real coefficients $a_1, \dots, a_n, b_1, \dots, b_n \in \mathbb{R}$. Set
> $f(x) = \sum_{i=1}^n a_i e^{-\|x - c_i\|^2 / \sigma^2}$ and $g(x) = \sum_{i=1}^n b_i e^{-\|x - c_i\|^2 / \sigma^2}$.
> If the superlevel set $\{x \in \mathbb{R}^d : f(x) \ge 1\}$ has nonempty interior and equals $\{x \in \mathbb{R}^d : g(x) \ge 1\}$, then $f = g$.

## Proof Architecture

1. **Self-contained Differential Ax–Schanuel Theorem in Lean 4 (`ax_schanuel_dim_le`):** Formalized from scratch over `LaurentSeries K` without Kähler differentials or Galois theory, using formal Laurent derivation `laurentDeriv`, rational-function logarithmic-derivative residues, Jacobi's determinant derivative formula, the Lie-bracket derivation trick, primitive-element derivation extension via `PowerBasis`, connection matrices $M(da) = M(a)' + [C, M(a)]$, greedy transcendence basis extension, and Kolchin–Ax–Rosenlicht residue obstruction.
2. **Reduction to $d = 2$ and $C^\infty$ Boundary Germ Extraction:** Restricts to a 2D affine plane through an interior point and a witness of $f(q) \ne g(q)$, extracts an uncountable family of boundary points via Rolle exponential-sum finiteness and Cantor nested intervals, finds a condensation point, and applies the 2D $C^\infty$ implicit function theorem (`ContDiffAt.to_localInverse`) to obtain a smooth local boundary curve $\varphi$.
3. **Borel Jet Map & Contradiction:** Maps $\varphi$ and its Gaussian exponentials into `LaurentSeries ℝ` via the Borel Taylor-jet map, rules out affine $\varphi$ via 1D analytic continuation and Gaussian decay at infinity, and applies `ax_schanuel_dim_le` to derive a transcendence-degree contradiction.

## Verification Evidence and Controls

- **Official checker verdict:** `tools/lint.py` + `tools/check.sh` on SIUE `cn19` (job `j-25c058c1`, 29 s compile time): `verdict: accepted`, `errors: []`, axioms strictly `[propext, Classical.choice, Quot.sound]`.
- **Negative Control 1 (sorry injection):** Injecting `sorry` into `proofs/mo-145533.lean` was rejected by `tools/lint.py` (`forbidden: 'sorry'`, job `j-ab68f3ab`).
- **Negative Control 2 (wrong polarity):** Changing `OMA.solution` to `OMA.disproof` was rejected by `tools/lint.py` (job `j-ab68f3ab`).
- **Negative Control 3 (sharpness of `1 < d`):** `controls/neg_ctrl_d1.lean` formally proves in Lean `v4.33.1` (job `j-15de3544`, rc=0) that the theorem fails in $d = 1$: with $\sigma = 1$, $f(x) = e \cdot e^{-x^2}$ and $g(x) = (e - e - e^{-1}) e^{-x^2} + e^{1/4} e^{-(x - 1/2)^2} + e^{1/4} e^{-(x + 1/2)^2}$ share the identical superlevel set $[-1, 1]$ (nonempty interior), yet $f(0) = e \ne g(0) = 2 - e^{-1}$.

## Attribution, AI Disclosure, and Limitations

- **Predecessor credit:** This Lean 4 formalization implements the Ax–Schanuel proof strategy outlined on the `lefttosolve.com` problem board for `mo-145533` by `@lozeio` (notes #912882, #912936, #913735; see also `@JJYYY-JJY` note #1620081).
- **AI assistance disclosure:** Substantial AI assistance was used in constructing and debugging the Lean 4 formalization (Antigravity agent with `gemini-4-neon`). All mathematical claims are machine-checked by the Lean 4 kernel without `sorry` or non-standard axioms.
- **Limitations:** A Zenodo DOI supplies a persistent archival record and citation; it does not itself constitute human peer review, upstream PR merge acceptance, or a novelty claim beyond formal verification of the stated Lean theorem.
