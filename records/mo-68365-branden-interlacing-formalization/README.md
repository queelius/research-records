# Lean 4 Formalization of Brändén's Theorem 8.5 & Corollary 8.6 (Polynomial Matrices Preserving Interlacing) and Upstream Precedence Fix for lefttosolve `mo-68365`

## Summary & Claim

This archive provides a self-contained Lean 4.33.1 formalization of Petter Brändén's characterization of polynomial matrices preserving real-rooted interlacing (**Theorem 8.5 and Corollary 8.6** of *Hyperbolic polynomials and the Kadison–Singer problem*, arXiv:1410.6601, 2014), answering MathOverflow question 68365 (`lefttosolve2/open-math-agents` problem `mo-68365`, catalog `kind=open`, known published theorem).

It also documents an **operator-precedence bug** discovered in the upstream Lean statement `statements/mo-68365.lean` (at commit `4355e43c4cbccdcd3780dd33cbd7ba01b3aaa87e`): in Lean 4, `→` binds tighter than `↔`, so Conjuncts 1 and 2 parse as `(2 ≤ m → 2 ≤ n → ∀ v, ...) ↔ Criterion G`, making the unparenthesized statement formally false at `m = n = 1, G = ![![-1]]`. Rather than filing a trivial disproof of a formalization typo, we submitted a clean statement-fix PR ([lefttosolve2/open-math-agents#216636](https://github.com/lefttosolve2/open-math-agents/pull/216636)) adding the intended parentheses and completed the full Lean 4 proof of all three conjuncts of Brändén's theorem.

## Exact Scope & Verification

- **Lean / Mathlib pin:** Lean `v4.33.1`, `formal-conjectures@9097e2f90e66d2f6244209cb1c07f7120d17ec53`, `open-math-agents@4355e43c4cbccdcd3780dd33cbd7ba01b3aaa87e`.
- **Official checker replay (`mo-68365.lean` against parenthesized `mo-68365-fixed.lean`):** Passed `python3 -I tools/lint.py` and `OMA_FC=.oma/formal-conjectures tools/check.sh` on SIUE `cn19` (`clab` job `j-84e0dd5c`, 51s wall / ~20s Lean compile) with **`verdict: accepted`** and axioms strictly `[propext, Classical.choice, Quot.sound]`.
- **Standalone verification (`mo-68365-branden.lean` importing unmodified upstream `OMAStatements.S_mo_68365`):** Compiled cleanly (`clab` job `j-bb45fa84`, 20.1s, `LEAN_RC=0`) with axioms strictly `[propext, Classical.choice, Quot.sound]`.
- **Three negative controls (SIUE `cn19`, `clab` job `j-84e0dd5c`):**
  1. Unparenthesized upstream `OMA.S_mo_68365.main` is formally refuted in 5 lines via `m = 1, n = 1, G = ![![-1]]` (`NC1_UPSTREAM_REFUTED_RC=0`).
  2. `sorry` injection into `OMA.solution` is rejected by `tools/lint.py` / `sorryAx`.
  3. Weakening `2 ≤ m → 2 ≤ n` to `1 ≤ m` is formally refuted via `G = ![![X^2 + 1]]` (`NC3_PERTURBED_FALSE_RC=0`).

## Proof Architecture

1. **Necessity (`Preserves → Criterion`):** Elementary test vectors `Pi.single i 1` and `v i = 1, v j = C c * X + C d`.
2. **Sufficiency (`Criterion → Preserves`):**
   - Elementary D'Alembert local-minimum lemma and boundary minimum criterion giving closedness of `RealRooted` under small linear perturbations and local root-splitting for multiplicity `m ≥ 2`.
   - Coprime root simplicity and compact-interval separation yielding strict root interlacing.
   - Real-valued phase function `phase p z = ∑ arg(z - r)` with telescoping bound `0 ≤ phase q z - phase p z ≤ z.arg` (invariant under common real-root cancellation).
   - Reverse-interlacing dot-product theorem bounding all active terms `p i * v i` inside a sector of width `≤ z.arg < π`, followed by the `a = b = 1/ε` perturbation limit.

## Attribution & AI-Assistance Disclosure

- **Author / Steward:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville).
- **Mathematical attribution:** Petter Brändén (2014), *Hyperbolic polynomials and the Kadison–Singer problem* (arXiv:1410.6601, Theorem 8.5 & Corollary 8.6); MathOverflow question 68365. Upstream Lean statement `statements/mo-68365.lean` credited to `@romechenko`.
- **AI assistance:** Substantial Lean 4 formalization, phase/perturbation proof engineering, checker replay, negative controls, PR creation, and archive preparation performed with Antigravity (`gemini-4-neon`). Not represented as human peer review.

## Limitations

- This formalizes a **known published theorem** (Brändén 2014); no mathematical priority or novelty is claimed.
- Statement-fix PR [#216636](https://github.com/lefttosolve2/open-math-agents/pull/216636) was `OPEN` at archive time; `proofs/mo-68365.lean` is held pending merge of `#216636` to respect `lefttosolve` `filed-early` rules.
- Pinned Mathlib `.olean` caches were reused during replay; no independent human peer review is claimed.

## Included Files & SHA-256

- `proofs/mo-68365.lean`: `c3e43e7c9fd5df3b47623073329d8976628e7b55632cb5f35d507fe200d139e0` (120041 bytes)
- `proofs/mo-68365-branden.lean`: `2c27189a4b73173531f325c59bf3483030963be76d462db335f18210c5a72cc3` (120790 bytes)
- `statements/mo-68365-fixed.lean`: `6f6bd5d889e10f31dd966c4131e3e1c02340e961be7ee1d48480b9c80a76d686` (1939 bytes)
- `statements/mo-68365-upstream.lean`: `7a27d6aad6ff054061e7f9f0790647deffacdde89d9a14f303492eeeff8b9b13` (1933 bytes)
