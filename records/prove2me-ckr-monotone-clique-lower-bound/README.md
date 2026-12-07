# Lean 4 Formalization of the Cavalar–Kumar–Rossman Monotone Circuit Lower Bound for CLIQUE

**Author:** Alexander Richard Towell (`0000-0001-6443-9897`, Southern Illinois University Edwardsville)  
**Version:** 1.0.0 (2026-12-07)  
**License:** Apache-2.0  
**Target Theorem:** `RamseyLB.clique_mono_lower_bound` on Prove2Me (`https://prove2.me/theorems/8b8296a8-9540-51a6-8a61-79c86acc1f83`)  
**Prove2Me Acceptance:** Submission `812ad170-2c47-40da-9781-81e58ca5e8df`, accepted `2026-12-07T07:38:39Z` (`source_sha256`: `565ec90bc7b221b2b3fd91989a0ab1a570cf1aec3c530138998250b5fe8b87ba`)

## Claim and Scope

This archive provides a complete, machine-checked Lean 4.33.1 (`mathlib_rev = 0df444a360eaa60ab8c11dca51a86af692955474`) formalization of the superpolynomial/exponential monotone circuit lower bound for the `k`-clique problem (Razborov 1985; Alon–Boppana 1987), proved via the robust clique-sunflower approximation framework of Cavalar, Kumar, and Rossman (2022):

```lean
theorem RamseyLB.clique_mono_lower_bound :
    ∃ c : ℝ, 0 < c ∧ ∀ (k n : ℕ), 3 ≤ k → (k : ℝ) ≤ (n : ℝ) ^ ((1 : ℝ) / 4) →
      ∀ (C : NaturalProofs.Circuit (Fin n × Fin n)), RamseyLB.IsMonoCircuit C →
        (∀ x : RamseyLB.Graph n, C.eval x = RamseyLB.CliqueFun k n x) →
          (n : ℝ) ^ (c * k) ≤ (C.size : ℝ)
```

We establish the theorem with explicit constant `c = 1 / 10000` using standard Lean axioms only (`[propext, Classical.choice, Quot.sound]`) and zero `sorry`s.

## Modular Proof Architecture (`3,880` lines)

1. **`BernoulliJanson.lean` (1,117 lines):** Finite product Bernoulli measure on `Finset ι`, Harris/FKG correlation inequality for monotone events, Janson's exponential upper-tail inequality, and block marginalization.
2. **`CliqueSunflower.lean` (975 lines):** Rossman's recursive polynomial sequence `sPoly` (`s_ℓ(t) ≤ (ℓ · t)^ℓ`), two-sorted vertex-edge Bernoulli space `GU n`, and the full Cavalar–Kumar–Rossman `(p, q, ε)`-clique-sunflower lemma (`exists_pq_clique_sunflower`).
3. **`CKRClosure.lean` (730 lines):** `q = 1` specialization (`exists_p_clique_sunflower`), `IsClosed` predicate, existence of bounded-error closures (`exists_closure`), closed `ℓ`-minterm cardinality bound (`closed_mintms_card_le`), and positive-input trimming error bounds (`trimFam_pos_err_le`, `trimFam_pos_prob_le`).
4. **`CKRCliqueLB.lean` (1,040 lines):** Symmetric graph embedding `symGraph`, small-`k` (`3 ≤ k < 10000`) sensitivity lower bound (`small_k_lower_bound`), and large-`k` (`10000 ≤ k ≤ n^(1/4)`) monotone circuit induction (`approx_mono_gates`, `large_k_lower_bound`) yielding `RamseyLB.clique_mono_lower_bound`.
5. **`Candidate_clique_mono_lower_bound.lean` (243,827 bytes):** Single-file self-contained Prove2Me submission bundle (importing canonical `Definitions.Def_ramsey_lb_core` and Mathlib) matching the exact bytes accepted by Prove2Me (`565ec90bc7b221b2b3fd91989a0ab1a570cf1aec3c530138998250b5fe8b87ba`).

## Verification Summary

- **Toolchain:** Lean `4.33.1`, Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`.
- **Standalone verification:** Verified cleanly with `lean -DautoImplicit=false` and exact-type + axiom audit (`[propext, Classical.choice, Quot.sound]`).
- **Platform verification:** Verified and accepted by Prove2Me's server (`submission_id: 812ad170-2c47-40da-9781-81e58ca5e8df`, `status: ACCEPTED`, `2026-12-07T07:38:39Z`).

## Attribution, Limitations, and AI-Assistance Disclosure

- **Predecessor credit:** Formalizes classical results of A. A. Razborov (1985), N. Alon & R. B. Boppana (1987), and the robust clique-sunflower proof of B. P. Cavalar, M. Kumar, & B. Rossman (2022); problem statement formalized on Prove2Me under `RamseyLB.clique_mono_lower_bound` (see S. Jukna, *Boolean Function Complexity*, Theorem 9.1). No mathematical novelty or priority is claimed; the contribution is the complete, axiom-clean Lean 4 formalization.
- **AI-assistance disclosure:** Substantial Lean 4 proof engineering, tactic debugging, and archive packaging were carried out with AI assistance (Antigravity / Gemini and prior Codex/Claude Code campaign tooling) under the direction and authorization of Alexander Richard Towell. All claims are kernel-verified by Lean 4.33.1 and accepted by the Prove2Me automated checker; no independent human peer review is claimed.
