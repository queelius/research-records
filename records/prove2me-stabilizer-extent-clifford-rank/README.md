# Lean 4 Formalization of Foundational Lemmas for Stabilizer Extent and Clifford Rank (v1.0.0)

## Claim and Scope

This archival packet contains four self-contained, axiom-clean Lean 4.33.1 formalizations of foundational lemmas from Sinha and Lovitz, *Improved bounds on stabilizer extent and Clifford rank* (arXiv:2610.06819v1), verified and accepted against Prove2Me Mission `3c793571-c6d6-4710-931f-f9a030c95f78`:

| Declaration | Prove2Me Theorem ID | Accepted Submission | Source SHA-256 |
|---|---|---|---|
| `StabExtentRank.lemma_2_2` | `0698bb9a-a351-585d-bf1a-32f02da812a7` | `28e3cef3-9145-4915-a627-e7b6bdd76d87` | `9fc0d58bc6aba3079e5c1a043016a43023f14913ec6a6031ea515bb4a1b7ab5e` |
| `StabExtentRank.lemma_2_13` | `b60e349b-afc7-5c85-aa17-7fa0c981b44f` | `32f7f2c5-faaa-42dc-90e2-b4edf30d2e1a` | `f3fe7698fa98fddf7f720543a71f0de2a3840dc0bd17cead30a1ce27bd935496` |
| `StabExtentRank.lemma_2_15` | `1b5d7e1f-fa4f-5fe6-89b8-42d84385a12a` | `89f7a865-21cc-450b-be53-44c16bc2827f` | `dd8204d6102e0e515645b43282dc4348f8c6150de3fd32c0815087740df6a77d` |
| `StabExtentRank.lemma_5_5` | `a0688cfb-ff6e-5333-9a32-f4259dfdc819` | `5a1e6491-ac0c-4ef5-9964-fb92f1d4d2df` | `ce9aff6417ab6b9a04b930e289becbb407765832c0368349db7942b66e044f6f` |

- **Lean / Mathlib Pin:** Lean `4.33.1`, Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`
- **Axioms:** Standard Lean 4 axioms only (`propext`, `Classical.choice`, `Quot.sound`); zero `sorry`, zero custom axioms.
- **Archive Zip:** `stabilizer-extent-clifford-rank-lean4-v1.0.0.zip` (`8604` bytes, SHA-256 `86e5021e1700a33687884d14370c5c7f84ba40a44866202d3d70f7df2aba9012`)

## Summary of Proved Results

1. **`StabExtentRank.lemma_2_2` (`0698bb9a`, Lemma 2.2):** Proves Pauli trace orthogonality $\operatorname{Tr}(W_p W_q) = 2^n \delta_{p,q}$ by factoring the $n$-qubit trace into a product of single-qubit traces (`Fintype.prod_sum`), and proves transpose symmetry $W_p^T = \tau_p W_p$ with $\tau_p \in \{\pm 1\}$.
2. **`StabExtentRank.lemma_2_13` (`b60e349b`, Lemma 2.13):** Proves the overlap bound $|\langle \phi, v \rangle| \le \sqrt{F_S(\phi)}\, \Lambda_S(v)$ and $\xi(v) F_S(v) \ge 1$ for normalized $v$, establishing that computational basis states $|x\rangle = X^x |0^n\rangle$ are stabilizer states (`pauliMatrix_x_isClifford`) and unitary norm preservation for Clifford unitaries.
3. **`StabExtentRank.lemma_2_15` (`1b5d7e1f`, Lemma 2.15):** Proves all four elementary normalized function-norm inequalities on $\mathbb{F}_2^n \to \mathbb{C}$: Cauchy–Schwarz $|\langle f, g \rangle| \le \|f\|_2 \|g\|_2$, $2^{-n} \|f\|_\infty^2 \le \|f\|_2^2 \le \|f\|_\infty^2$, and $\|f\|_2^2 \le (|\operatorname{supp} f| / 2^n) \|f\|_\infty^2$.
4. **`StabExtentRank.lemma_5_5` (`a0688cfb`, Lemma 5.5):** Proves quantitative logarithmic inversion ($L^2 \le C k \log_2(1+k) \implies c L^2 / \log_2(1+L) \le k$ for $k, L \ge 1$) with explicit constant $c = \min(1, 1/(2C))$.

## Verification, Authorship, and Limitations

- **Author:** Alexander Richard Towell (ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville, `lex@metafunctor.com`)
- **Predecessor credit:** Sinha and Lovitz (arXiv:2610.06819v1) and Prove2Me mission `3c793571-c6d6-4710-931f-f9a030c95f78` definition authors.
- **AI-assistance disclosure:** Substantial AI assistance (LLM-assisted Lean 4 proof engineering and automated verification orchestration) was used; correctness is established by the Lean 4.33.1 kernel and Prove2Me automated acceptance.
- **Limitations:** Formalizes four published foundational lemmas; no mathematical novelty or independent human peer review is claimed.

## License

Apache-2.0.
