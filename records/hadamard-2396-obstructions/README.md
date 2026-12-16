# Hadamard matrix order 2396

[Latest release, v1.5.0](https://doi.org/10.5281/zenodo.24960588) · [All editions](https://doi.org/10.5281/zenodo.24890630) · [Version history](record.json)

Version 1.5.0 completes the classification of all 22 canonical quadruples modulo 9. The witnesses concern the quotient search. The unrestricted length-1197 Legendre-pair problem remains open.

## Subgroup obstructions and the Lean 4 prime-square multiplier theorem

The following account describes [v1.3.0](https://doi.org/10.5281/zenodo.24933312), published on 7 December 2026. The subsequent [v1.4.0](https://doi.org/10.5281/zenodo.24959209) and v1.5.0 releases extend the quotient-witness search.

1. **General Prime-Square Multiplier Obstruction Theorem (Lean 4.33.1 Kernel-Verified, Zero `sorry`s):**
   - **Theorem (`Hadamard2396.PrimeSquareObstruction.no_legendre_pair_prime_sq_invariant`):** For every odd prime $p \ge 3$ and positive integer $m \ge 1$, let $n = p^2 m$ and $h = 1 + pm \in (\mathbb{Z}/n\mathbb{Z})^\times$ (order $p$). Every $\{\pm 1\}$-valued sequence $a$ on $\mathbb{Z}/n\mathbb{Z}$ invariant under multiplication by $h$ satisfies $a(x + pm) = a(x)$ for all $(p-1)pm$ indices $x \not\equiv 0 \pmod p$, forcing
     $$\mathrm{PAF}_a(pm) \ge (p - 2)pm.$$
     Consequently, every $h$-invariant pair $(a, b)$ satisfies $\mathrm{PAF}_a(pm) + \mathrm{PAF}_b(pm) \ge 2(p - 2)pm > -2$, and **no Legendre pair of length $n = p^2 m$ can be invariant under any multiplier subgroup containing $1 + pm$**.
   - **Corollary for $n = 1197 = 3^2 \cdot 133$ (`no_legendre_pair_1197_400`):** For $p = 3, m = 133, h = 400$, every $\langle 400 \rangle$-invariant pair satisfies $\mathrm{PAF}_a(399) + \mathrm{PAF}_b(399) \ge 798 > -2$. This **eliminates the order-3 subgroup $\langle 400 \rangle$ and all 4 elementary abelian $C_3 \times C_3$ order-9 subgroups of $(\mathbb{Z}/1197\mathbb{Z})^\times$ containing $400$** (as well as every larger subgroup containing $400$):
     - `E9_5` (`m9=3, m7=3, m19=1`): `{1, 58, 172, 400, 457, 571, 799, 856, 970}`
     - `E9_8` (`m9=3, m7=1, m19=3`): `{1, 64, 106, 400, 463, 505, 799, 862, 904}`
     - `E9_19` (`m9=3, m7=3, m19=3`): `{1, 121, 277, 400, 520, 676, 799, 919, 1075}`
     - `E9_20` (`m9=3, m7=3, m19=3`): `{1, 163, 235, 400, 562, 634, 799, 961, 1033}`
   - Verified in **Lean 4.33.1** (Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`), zero `sorry`s, standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), file `PrimeSquareObstruction.lean` (SHA-256 `4c1bcc3c4d90a33fce068fcc88abcf2f4dfac5d59a51e4e871b291eb86f7f918`).

2. **Exact Exhaustive Compression & Direct Search Evidence (Turns 10–12):**
   - **Exhaustive $\mathbb{Z}/133\mathbb{Z}$ ($7 \times 19$) `PAF = -18` search** (`z133_c9_exact.cpp`, 138.9B lifts per class, self-tested vs direct $O(133^2)$ PAF $< 10^{-12}$): proves that neither $\mathbb{Z}/171\mathbb{Z}$ nor $\mathbb{Z}/133\mathbb{Z}$ compression alone obstructs `S9_01, S9_02, S9_09, S9_10` (`G1`: `4,039,318` exact matches; `G2`: `6,903,306` exact matches).
   - **64-core direct $\mathbb{Z}/1197\mathbb{Z}$ incremental SA survey across all 22 order-9 subgroups** (`hunt_c9_1197.cpp`, 24.6B moves, self-tested vs direct $O(1197^2)$ PAF): uncovered the sharp energy wall $E \ge 3{,}667{,}328$ on the 4 subgroups containing $400$ (vs $E \in [56{,}960,\, 121{,}536]$ on the remaining 18 order-9 subgroups), directly motivating the analytic theorem above.

## Continuity with Earlier Versions (Concept DOI `10.5281/zenodo.24890630`)

This release extends v1.0.0–v1.2.0 (`10.5281/zenodo.24916196`), which established complete nonexistence for larger multiplier subgroups and compression obstructions on $\mathbb{Z}/19\mathbb{Z}$, $\mathbb{Z}/57\mathbb{Z}$, and $\mathbb{Z}/63\mathbb{Z}$ for length-1197 Legendre pairs (Prove2Me open target `a322b709-e0af-518e-8fde-9a167ff74084`).

## Scope & Limitations

- The Prime-Square Multiplier Obstruction Theorem is a **fully machine-verified Lean 4.33.1 proof** (not merely finite computation) covering all odd primes $p \ge 3$ and $m \ge 1$.
- Existence or nonexistence of a general (unrestricted or remaining order-9 / order-3) length-1197 Legendre pair remains open.

## Attribution & AI-Assistance Disclosure

- **Author:** Alexander Richard Towell (ORCID: `0000-0001-6443-9897`, Southern Illinois University Edwardsville).
- **AI-assistance disclosure:** Substantial AI assistance (autonomous research, C++ search engineering, and Lean 4 formalization agents) was used in discovering, computing, and proving these results. The Lean 4 theorem was mechanically checked by the Lean 4.33.1 kernel with zero `sorry`s and standard axioms only.

## License

Apache-2.0.
