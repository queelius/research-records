# Formal Lean 4 Proof of Chebyshev's Bound $\theta(n) < n$ for $1000 \le n \le 10^4$

## Claim and Scope

This archival packet contains a self-contained, axiom-clean Lean 4 formal proof of the finite-range Chebyshev first function bound:

```lean
theorem LL_DecompF6575.leaf_theta_nat_lt_F6575 :
    ∀ n : ℕ, 1000 ≤ n → n ≤ 10 ^ 4 → Chebyshev.theta (n : ℝ) < (n : ℝ)
```

where `Chebyshev.theta` is Mathlib's first Chebyshev function $\theta(x) = \sum_{p \le x,\; p\text{ prime}} \log p$.

- **Prove2Me Mission:** `59d12d10-7346-449d-9a43-051bef68b02f` (0 open sub-milestones; mission completed by root acceptance)
- **Prove2Me Theorem:** [`602f7a42-c74f-5f35-80c7-f7ba7c5fa858`](https://prove2.me/theorems/602f7a42-c74f-5f35-80c7-f7ba7c5fa858)
- **Prove2Me Accepted Submission:** `c00cb34a-16cb-4cb6-b429-ec8292a2cdc2` (accepted 2026-12-07T21:20:26Z)
- **Lean / Mathlib Pin:** Lean `4.33.1`, Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`
- **Axioms:** Standard Lean 4 axioms only (`propext`, `Classical.choice`, `Quot.sound`); zero `sorry`, zero custom axioms.

## Proof Method

The file `ChebyshevThetaBound10k.lean` depends only on `import Mathlib` (zero external platform definitions) and proves the bound in three transparent stages:

1. **Analytic logarithm upper bound:** Using `Real.log_two_lt_d9` and an elementary mean-value / derivative inequality $\log\frac{1+z}{1-z} \le 2z + z^3$ on $[0, 1/3]$, every prime $p \in [2, 10000]$ is reduced into $[2^{e}, 2^{e+1})$ with a dyadic midpoint so that $\log p \le \frac{u(p)}{1000}$ for an explicit computable rational numerator `logUpper1000 p : ℕ`.
2. **Wheel-based prime filter:** A proved sound 2·3·5·7 wheel divisibility filter (`isPrimeWheel`) overestimates the indicator of primality, guaranteeing $\sum_{p \le n,\, p\text{ prime}} \log p \le \frac{1}{1000} \sum_{k \le n,\, \text{isPrimeWheel } k} \text{logUpper1000}(k)$.
3. **Depth-7 binary-tree prefix-sum certificate:** A balanced binary-tree checker (`stepTree 7`) partitions $[0, 10112)$ into 79 blocks of width 128, verifying by kernel `rfl` that the scaled prefix sum stays strictly below $1000 n$ for every $1000 \le n \le 10^4$ (minimum slack $> 22.1$ at $n = 1627$).

## Artifacts and Verification

| File | SHA-256 |
|---|---|
| `ChebyshevThetaBound10k.lean` | `2bdf847b248a03f7e236a0e99f3e001ea294b30c9fb9cf72dc6a16b29464b48d` |

- **Verification level:** Independently kernel-verified in Lean 4.33.1 (zero `sorry`, standard axioms only) and accepted by the Prove2Me automated Lean checker (`c00cb34a-16cb-4cb6-b429-ec8292a2cdc2`).
- **Scope and limitations:** This deposit verifies the specific finite-range bound $1000 \le n \le 10^4$ required by Prove2Me theorem `602f7a42-c74f-5f35-80c7-f7ba7c5fa858`; it is an archival formalization artifact, not a claim of mathematical novelty (Rosser–Schoenfeld established $\theta(x) < 1.01624 x$ and Schoenfeld / Dusart established $\theta(x) < x$ for $0 < x \le 10^8$ and beyond).

## Authorship and AI-Assistance Disclosure

- **Author:** Alexander Richard Towell (ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville, `lex@metafunctor.com`)
- **AI-assistance disclosure:** Substantial AI assistance (LLM-assisted Lean 4 proof engineering, certificate design, and automated verification orchestration) was used in authoring this proof; mathematical correctness is guaranteed by the Lean 4 kernel and independent Prove2Me verification.

## License

Apache-2.0.
