# Lean 4 Formalization of Schaefer (2001): Graph Arrowing and Strong Arrowing in $\Pi_2^p$

Complete, machine-checked Lean 4.33.1 (`mathlib_rev=0df444a360eaa60ab8c11dca51a86af692955474`) formalization proving both $\Pi_2^p$ membership theorems for Graph Ramsey Theory (Schaefer, *Graph Ramsey Theory and the Polynomial Hierarchy*, JCSS 2001) over the published one-tape Turing machine complexity framework (`CookPvsNP` / `BudgetCoreExchange.Sigma2P` / `SchaeferGraphRamsey.Pi2P`).

## Verified Claims

1. **`SchaeferGraphRamsey.arrowing_in_pi2`**:
   `arrowingLanguage ∈ Pi2P GraphSymbol`
   - Prove2Me Theorem ID: `21cceadd-8281-566f-8a95-ee725a5c4894` (https://prove2.me/theorems/21cceadd-8281-566f-8a95-ee725a5c4894)
   - Accepted Submission ID: `22936dbe-0d7d-4642-b2ce-2273b07bd104` (accepted `2026-12-07T10:29:37Z`)
   - Candidate SHA-256: `63d7c3722eff496a09a6e38e997e6db0e463f0f987bfeef97abc004beca3650c` (`438,499` bytes, 0 `sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]`)

2. **`SchaeferGraphRamsey.strongArrowing_in_pi2`**:
   `strongArrowingLanguage ∈ Pi2P GraphSymbol`
   - Prove2Me Theorem ID: `8e520439-0dc1-541e-a09e-08a616149535` (https://prove2.me/theorems/8e520439-0dc1-541e-a09e-08a616149535)
   - Accepted Submission ID: `03aff2c6-fd8f-456e-ba9b-9da80a15f31d` (accepted `2026-12-07T10:30:06Z`)
   - Candidate SHA-256: `266ffb334ca25c3f933eaa9e54c9ecaaac60b0260305307c35a9ace38b97b1e8` (`438,511` bytes, 0 `sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]`)

## Architecture

To establish polynomial-time decidability (`CookPvsNP.InP`) of the 2-certificate relational checker without hand-encoding thousands of one-tape Turing machine transitions, we build and verify a reusable six-module compilation stack:

1. **`PointerMachine.lean`**: Defines deterministic $k$-head two-way finite automata (`PointerMachine Sym k`) and proves `PointerMachine.inP_of_pointerMachine` — compiling any polynomial-time $k$-head pointer machine into a one-tape `CookPvsNP.TM` with explicit polynomial step overhead.
2. **`PMProg.lean`**: Structured imperative DSL (`PMStmt`) with sequencing, conditionals, bounded loops, register updates, head copying, and exact step-cost / preservation semantics (`Execs`).
3. **`ArrowingPi2P.lean`**: Reduces `arrowingLanguage ∈ Pi2P` and `strongArrowingLanguage ∈ Pi2P` to `CookPvsNP.InP` of the two-certificate checking language (`checkLang_checkRel_in_P`).
4. **`CheckRelPM.lean` & `CheckRelParts.lean`**: Pointer-machine combinators for input format decomposition (`w # y # z`), graph triple syntax parsing, rectangular matrix length checks, irreflexivity, and symmetry checks (`stmtForRange`, `stmtRectLen`, `stmtSquareCheck`).
5. **`CheckRelFinal.lean`**: Complete relational checker `M_checkRel` verifying that `z` encodes an injective homomorphism (or induced embedding for `strong = true`) of the red pattern $H_1$ or blue pattern $H_2$ into the 2-colored host graph $(G, y)$, yielding both `SchaeferGraphRamsey.arrowing_in_pi2` and `SchaeferGraphRamsey.strongArrowing_in_pi2`.

## Verification & Limitations

- Independently kernel-verified in Lean 4.33.1 (`mathlib_rev=0df444a360eaa60ab8c11dca51a86af692955474`) with exact-type and axiom audits (`[propext, Classical.choice, Quot.sound]`) and accepted by Prove2Me's server checker on `2026-12-07`.
- Scope: establishes $\Pi_2^p$ *membership* (`arrowing_in_pi2` and `strongArrowing_in_pi2`) for Schaefer (2001); $\Pi_2^p$-hardness (`arrowing_pi2_complete` / `strongArrowing_pi2_complete`) is separate.

## Author, License, and AI-Assistance Disclosure

- **Author:** Alexander Richard Towell (ORCID: `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **License:** Apache-2.0
- **AI-Assistance Disclosure:** Substantial AI assistance (autonomous coding agents orchestrated by Alexander Richard Towell) was used in drafting, debugging, profiling, and verifying the Lean 4 formalization; all mathematical claims are mechanically kernel-verified in Lean 4.33.1 with zero `sorry` and standard axioms only.
