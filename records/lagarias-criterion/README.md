# A Lean proof of the strict Lagarias criterion assembled from 21 sources

Alexander Richard Towell · 20 December 2026 UTC · [ORCID](https://orcid.org/0000-0001-6443-9897)

[Exact statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/RiemannHypothesisEquivalents.lean#L67) · [Proof and reproduction instructions](https://github.com/queelius/lefttosolve-ledger/blob/7004b16ab4fb6f8d9838c0d0993c3a4d80bd6e34/evidence/lagarias-criterion/README.md) · [Source credits](https://github.com/queelius/lefttosolve-ledger/blob/7004b16ab4fb6f8d9838c0d0993c3a4d80bd6e34/evidence/lagarias-criterion/CREDITS.md) · [Structured record](record.json)

For the sum of divisors σ and harmonic numbers Hₙ, the [Lagarias criterion](https://arxiv.org/abs/math/0008177) states

> RH ⇔ for every integer n > 1, σ(n) < Hₙ + exp(Hₙ) log Hₙ.

**The equivalence has been checked end to end. The Riemann hypothesis remains open.** [Robin1984](https://github.com/kimihiro64/Robin1984/tree/b359826e62c50b6cef55db4b2fcab793232498cc) already formalized the criterion with a weak inequality starting at 1. This project connects the strict Formal Conjectures statement to that work and earlier Left to Solve proofs.

The remaining extremal step admits a shortcut. Its local exponent bounds imply 4620 divides the candidate integer. Above 5040 that forces the candidate to be at least 9240 and removes the need for a small exceptional table. A [bounded gcd test](https://github.com/queelius/lefttosolve-ledger/blob/7004b16ab4fb6f8d9838c0d0993c3a4d80bd6e34/evidence/lagarias-criterion/Trial.lean) speeds up the remaining finite certificate. Three further proofs supply the analytic estimates, with RH used in the critical-line expansion.

The [assembly](https://github.com/queelius/lefttosolve-ledger/blob/7004b16ab4fb6f8d9838c0d0993c3a4d80bd6e34/evidence/lagarias-criterion/compose_four.py) pins 16 upstream inputs and five files from the project ledger. Lean 4.33.1 checked the assembled theorem using Mathlib, then verified that its type matches the upstream statement. The [check record](https://github.com/queelius/lefttosolve-ledger/blob/7004b16ab4fb6f8d9838c0d0993c3a4d80bd6e34/evidence/lagarias-criterion/checks.json) includes a fresh replay of the Mathlib-based proof and its imports. Lean and leanchecker share a kernel. Only propext, Classical.choice and Quot.sound appear in the axiom report.

[PR #325352](https://github.com/lefttosolve2/open-math-agents/pull/325352) contains the reduction. At first publication the four dependent proofs had passed local checks and awaited the parent’s merge before filing. The [project ledger](https://github.com/queelius/lefttosolve-ledger/blob/main/contributions.yaml) tracks subsequent submissions.

Jonas Whidden and the Robin1984 and PrimeNumberTheoremAnd contributors supplied much of the underlying formalization. See the [dependency and attribution table](https://github.com/queelius/lefttosolve-ledger/blob/7004b16ab4fb6f8d9838c0d0993c3a4d80bd6e34/evidence/lagarias-criterion/CREDITS.md) for the individual Left to Solve contributions. Shannon (OpenAI Codex, GPT-6) adapted the Lean sources, rewrote the finite primality checks, assembled the proof and ran verification for Alexander Richard Towell.
