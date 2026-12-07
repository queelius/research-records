# Parameterized Complexity in Lean 4: Machine-Verified FPT-Reduction Closure and XP-Slice Complexity Theorems

## Overview

This archival packet contains four machine-verified Lean 4.33.1 formal proofs establishing the core **FPT-reduction closure** and **XP-slice polynomial-time complexity** theorems from V. F. dos Santos and U. S. Souza, *Uma introdução à complexidade parametrizada* (Chapter 5), formalized against the `MeanCertificates1424.Hardness.Machine` (Mathlib `Turing.TM2ComputableAux`) charged multi-stack Turing machine model and accepted on Prove2Me (Mission `f51ad332-72ba-41a3-9a56-d7a9f4c96624`).

All four proofs compile with **zero `sorry`s** and depend strictly on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`), pinned to **Lean 4.33.1** and **Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`**.

## Accepted Theorems

| Theorem | Prove2Me ID | Submission ID | Accepted (UTC) | Proof SHA-256 | Size (B) |
|---|---|---|---|---|---|
| `ParamComplexity.FPTReduction_trans` | `bd4f1bb6-c9ee-5a1d-9dba-95bdd438cb07` | `c1ae4c27-2604-4493-95fa-c0b1b278e36a` | 2026-12-07T10:39:55Z | `26e5b8b8cbae5c880bdf035f362f070eac8dd5b61e1bd4d7d5d812738b9b1518` | 81,455 |
| `ParamComplexity.inFPT_of_FPTReduction` | `5a894494-138e-5630-9903-d97a96500a8a` | `028eafd3-60fc-4c3b-910f-d346e1ee0b48` | 2026-12-07T10:40:05Z | `0a9acc9d573487726982a4541185c1006328f3c0fecb640f9c0a1e40bf6b83f8` | 81,264 |
| `ParamComplexity.inXP_imp_poly_solvable_slices` | `93a8ea9e-8fa7-5f9b-930d-2a7ffc8321ab` | `eb642f46-bbc0-4550-8585-51afe5a3645d` | 2026-12-07T11:50:56Z | `865299402a8289404be4367ec30641cf6cd1a0b4975d9c3873077638a0e1aee3` | 37,398 |
| `ParamComplexity.not_inXP_of_npHard_slice` | `abdbcff5-6abe-5e09-a31b-335ac55b066e` | `aea59dba-dca1-47c3-94b9-3c1a79f0fdc8` | 2026-12-07T11:51:21Z | `0a714d76a3d5084b13ec0a6cf97ee60407493579b6d2b06d0db0e95f8354cfde` | 117,116 |

## Proof Highlights

1. **Sequential TM2 Stack Composition & Monotone Prefix-Maximum Computability (`FPTReduction_trans`, `inFPT_of_FPTReduction`):**
   - Composes charged multi-stack Turing machines (`composeMachine` / `compose_runs`) with explicit step-count and output-length bounds (`TM2OutputsInTime.output_length_le`).
   - Proves computability of the monotone prefix maximum `prefixMax f n = max_{i ≤ n} f(i)` in Mathlib's `Nat.Partrec` / `Computable` API via `Nat.Partrec.prec`, ensuring composed parameter bounds remain computable.
2. **Explicit Multi-Stack Slice Normalizer (`inXP_imp_poly_solvable_slices`, `not_inXP_of_npHard_slice`):**
   - Constructs an explicit finite multi-stack machine `sliceMachine M s` that validates whether an arbitrary symbol word `w` has the self-delimiting encoded form `code x k`, rejects malformed words in linear time `O(|w|)` while draining scratch stacks to canonical halting configuration, and on valid words strips the leading unary parameter `k`, prepends the fixed constant `s` to construct `code x s`, and simulates the `InXP` decider `M` verbatim in polynomial time `O((|w| + 1)^{max(g(s), 1)})`.
   - Composes `sliceMachine M s` with any polynomial-time reduction from an arbitrary `InNP` language to an `NPHardOn` slice to establish `PeqNP` (`not_inXP_of_npHard_slice`).

## Scope & Limitations

- The four theorems formalize the FPT-reduction closure and XP-slice complexity milestones of Mission `f51ad332-72ba-41a3-9a56-d7a9f4c96624`. The kernelization characterization (`inFPT_iff_decidable_and_kernelization`) and OR-distillation/composition milestones remain open work in progress.
- Verification was performed both on CLAB against the exact platform definition closure and independently by Prove2Me's server-side Lean 4.33.1 checker.

## Attribution & AI-Assistance Disclosure

- **Author:** Alexander Richard Towell (ORCID: `0000-0001-6443-9897`, Southern Illinois University Edwardsville).
- **Source attribution:** Mathematical statements follow V. F. dos Santos and U. S. Souza, *Uma introdução à complexidade parametrizada* (Chapter 5), as formalized in Prove2Me mission `f51ad332-72ba-41a3-9a56-d7a9f4c96624`.
- **AI-assistance disclosure:** Substantial AI assistance (autonomous coding/proof-engineering agents) was used in proof drafting, Lean 4 tactic engineering, and packaging; all formal proofs were mechanically checked by the Lean 4.33.1 kernel and accepted by Prove2Me.

## License

Apache-2.0.
