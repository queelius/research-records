# Novelty and Prior-Work Audit — OpenGoat `pnp` v2 Formal Proofs (Release v8.0.0)

**Author:** Alexander Richard Towell (`queelius`, ORCID [`0000-0001-6443-9897`](https://orcid.org/0000-0001-6443-9897), Southern Illinois University Edwardsville, `lex@metafunctor.com`)  
**Archive Concept DOI:** [`10.5281/zenodo.24694734`](https://doi.org/10.5281/zenodo.24694734) (Version `8.0.0`, 2026-12-20; supersedes v7.0.0 `10.5281/zenodo.25437921`)  
**Scope:** Novelty, overlap, and uncertainty assessment for the complete OpenGoat `pnp` v2 Lean 4.36.0 proof corpus (Waves 1–5; 52 submitted proofs, including all 30 Wave 5 proofs), distinguishing OpenGoat `pnp` problem statements from our machine-checked proof constructions, certificates, and formalization architecture.

---

## 1. Executive Summary and Scope Boundaries

1. **Problem Statements vs. Proof Contributions:**
   All theorem statements (`OG.S...`) originate from the [OpenGoat `pnp`](https://pequalnp.com/) automated proof-decomposition hub (under `doctrine 50a2d6f3ea9e`). We claim **no authorship of the theorem statements** and **no progress toward resolving P vs. NP**. Our contribution consists strictly of:
   - self-contained, machine-checked Lean 4.36.0 proofs and explicit finite/symbolic witnesses (zero `sorry`, zero `native_decide`, standard axioms `[propext, Classical.choice, Quot.sound]`),
   - **zero-Mathlib pure Lean 4 core** algebraic proof-complexity engines (**28 of 30 Wave 5 proofs** have zero `import` statements and **all 30** have zero `decide +kernel` calls),
   - explicit closed-form integral syzygy duals (including a zero-table, zero-denominator telescoping $\mathbb{Z}$-dual for all $m \ge 4$ over all odd moduli), multiplicative PC dual-lifting reductions, induced-subgraph `Xi_5` duals, ordered-composition / `PairTableDual` dual functionals, universal local-metric Sherali-Adams primal distributions, homomorphism-pullback Sherali-Adams barriers, and sparse exact $\mathbb{Z}$-Farkas impossibility certificates,
   - deterministic archival packaging with SHA-256 checksums, hub judge fingerprints, and live receipt metadata.

2. **Methodological Caution on Novelty Claims:**
   A negative literature search alone cannot establish mathematical novelty. Many concrete algebraic proof-complexity bounds, dual functionals, and small-graph LP refutations may exist in unpublished notes, folklore, dissertations, or concurrent OpenGoat `pnp` submissions. Below we cite the closest published prior work, identify exact overlaps, highlight what appears new in technique or formalization, and state explicitly what remains uncertain.

---

## 2. Track A — Universal & Arbitrary-Modulus Polynomial Calculus (PC) and Nullstellensatz (NS) Chromatic Degree Lower Bounds

### 2.1 Archived Wave 5 Results

- **All $m \ge 4$, All Loopless Graphs, All Odd Moduli $\mathrm{PC}_{2m-5}$ Lower Bound (`96e3539c7986`, L2 60p, newly added in v8.0.0):**
  Proves for **every** $m = m_0 + 4 \ge 4$, **every** loopless finite graph $G$, and **every** odd modulus $M = 2r + 3$, a universal $\mathrm{PC}_{2m-5}$ degree lower bound via a closed-form $\mathbb{Z}$-valued dual functional `phiAllZ = phiV + phiG0 + phiG1` with `stepVal` telescoping — requiring **zero lookup tables and zero denominators** (pure Lean 4.36 core, zero Mathlib, zero `decide +kernel`).
- **Universal Triangle-Free 5-COL $\mathrm{PC}_8$ Low-Degree Vanishing over All Odd Moduli (`0fbb03f84c83`, L2 60p, newly added in v8.0.0):**
  Proves over **every** odd modulus $2q + 3$ and **every** triangle-free simple graph $G$ that every polynomial of `topDeg5 <= 3` derived in a valid $\mathrm{PC}_8$ trace from $G$'s 5-coloring axioms vanishes identically mod $(2q+3)$. Constructed via an exact denominator-$2$ integral $2\cdot\Xi_5$ induced-subgraph dual (86 sorted shapes, 582 nonzero entries across $k=1\dots 5$, max $|\mathrm{val}| = 4$, zero $(1,1,1,1,4)$ 5-vertex shapes) compiled as inline balanced BSTs with `EqKeyPerm` adjacent equal-key swap invariance and chunked `allPow2` `rfl` verification.
- **Multiplicative PC Dual-Lifting Meta-Theorem (`0d69cf438275`, L2 60p):**
  For $m = p \cdot k$ ($p \ge 4$, $k \ge 1$) and arbitrary modulus $M = q + 2 \ge 2$, any $p$-coloring PC dual witness $\phi$ of degree $d_Y \le p - 2$ with invertible normalization constant $c \in (\mathbb{Z}/M\mathbb{Z})^\times$ lifts via `SpanWitness` and a shifted functional $\Lambda_{r_0}$ ($r_0 = k\beta + \rho$) to refute $m$-coloring PC refutations below the lifted shift bound over $\mathbb{Z}/M\mathbb{Z}$.
- **All Even $m = 2a \ge 6$ Universal PC Degree Lower Bound with Zero Prime Exclusions (`02aef9c52a2a`, L2 60p):**
  Proves $D_{\mathrm{PC}}(2a\text{-COL}) \ge 3a + 1$ (shift bound $3a_0 + 8$ for $a = a_0 + 3$) for **every** graph, **every** even $m = 2a \ge 6$, and **every** modulus $M = q + 2 \ge 2$ (prime or composite, with no coprimality exclusions). Combines `PairTableDual` $\mathbb{Z}$-dual tries for $a = 3, 4$ with a **uniform closed-form integral syzygy dual `phiClosed`** for all $a \ge 5$, plugged into the `0d69cf438275` lifting framework.
- **Concrete Multiplicative PC Lower Bounds (`ba46309ae94b`, `2e1ce3379c62`, `a8f76f1bec2a`, L2 60p each):**
  All-modulus PC degree bounds for $(6k)$-COL ($D_{\mathrm{PC}} \ge 10k$), fixed $6$-COL ($D_{\mathrm{PC}} \ge 10$, settled `proved`), and $(8k)$-COL ($D_{\mathrm{PC}} \ge 14k$), built via compact `PairTableDual` $\mathbb{Z}$-dual tries (37 entries for $p=6$; 202 entries for $p=8$) and `rfl`-checked edge syzygies.
- **Unrestricted- and Coprime-Modulus NS Lower Bounds (`6102d95bc6ca`, `e25d1c751dd7`, `fefac6303882`, `1484e7633c1f`, `230efa08b71e`, `24d54a008ef2`, L2 60p each):**
  - `6102d95bc6ca`: All-modulus $(30k)$-COL NS degree $\ge 120k$ via four symmetric duals on $p \in \{6, 15, 10\}$ splitting $M \bmod 2, 3, 7$.
  - `e25d1c751dd7`: All-modulus $(8k)$-COL NS degree $\ge 24k$ via $Y_u = X_u^k$ projection and ordered-composition $\mathbb{Z}$-dual `w8` trie.
  - `fefac6303882`: Odd-modulus $(7k)$-COL NS degree $\ge 21k$ via $M \bmod 3$ split (20-nnz $\mathbb{Z}$-dual + 375-nnz ordered $\mathbb{F}_3$-dual).
  - `1484e7633c1f`: $(11k)$-COL NS degree $\ge 44k$ for $\gcd(M, 30) = 1$ via 894-nnz $p=11$ $\mathbb{Z}$-dual ($x[()] = 2{,}592{,}000 \mid 30^8$).
  - `230efa08b71e`: $(9k)$-COL NS degree $\ge 36k$ for $\gcd(M, 70) = 1$ splitting $3 \mid M$ ($p=3$ $\mathbb{F}_3$-dual + 1,649-nnz $p=9$ $\mathbb{Z}$-dual).
  - `24d54a008ef2`: $(10t)$-COL NS degree $\ge 40t$ ($t \ge 2$, $3 \mid t \vee \gcd(M,3)=1$) via 4-way $M \bmod 2, 3, 7$ split.
- **Triangle-Free Odd-Modulus 3-COL PC Degree Lower Bound (`821080768c41`, L2 60p, settled `proved`):**
  Proves $D_{\mathrm{PC}}(3\text{-COL}) \ge 5$ for all triangle-free graphs over all odd moduli $M = 2q + 3$ via a 3-line degree-3 dual $\psi_0$ and a 12-line degree-4 dual $\phi_A$ with coefficients in $\{-2, \dots, 2\}$ (denominator $2$ invertible mod $2q+3$).
- **$\mathbb{Z}/2^a\mathbb{Z}$ Hensel PC vs. $Q(C_5)$-NS Separation, Grötzsch $\mathrm{PC}_5$, & Girth-5 / $\mathbb{F}_2$ / $\mathbb{F}_4$ Bounds (`cb032f427c56`, `ccadbe146b29`, `96abb5620d23`, `18842c4b8c0f`, `a0ece46acc2f`, `b0c780188a3d`, `7ca6bf1a4111`, `f121e0297574`, L2 60p each):**
  - `cb032f427c56`: Separates degree-$\le 5$ PC over $\mathbb{Z}/2^{a_0+2}\mathbb{Z}$ from $Q(C_5)$-NS via an 11-term $3\cdot Q(C_5)$ identity, top-down Hensel doubling mod $2^{a_0+2}$, and the integral dual functional from `96abb5620d23` ($10 \not\equiv 0 \pmod{2^{a_0+2}}$).
  - `ccadbe146b29`: Explicit degree-5 PC refutation of the 11-vertex Grötzsch graph over **all** moduli $M = q + 2$ with $3 \nmid M$ (6 prior hub give-backs), constructed by eliminating the 5 inner vertices in 80 steps and running a 610-step unit-pivot $\mathbb{Z}$-integral $\mathrm{PC}_5$ trace deriving $27 \cdot 1$ (lifted symbolically to all $3 \nmid M$ via `inv27`), checked by pure kernel `rfl` via base-8 packed `ZPoly` + 10-bit `BTrie` + balanced `StepTree`.
  - `96abb5620d23`: Girth-$\ge 5$ $C_5$-augmented NS degree lower bound over arbitrary modulus $M$ with $10 \not\equiv 0 \pmod M$, using an explicit 6-weight integral dual functional $(10, -5, +1, +4, -2, +1)$.
  - `18842c4b8c0f`: Universal degree-$(D+1)$ $\mathbb{F}_4$-PC linear edge-forcing from a degree-$D$ $\mathbb{F}_4$-NS refutation using the characteristic-2 identity $(x_1 + x_2)(x_1^2 + x_1 x_2 + x_2^2) = (x_1^3 + 1) + (x_2^3 + 1)$.
  - `a0ece46acc2f`: Cyclic-triangle $\mathbb{F}_2$-NS degree lower bound via an explicit Boolean dual functional.
  - `b0c780188a3d`, `7ca6bf1a4111`, `f121e0297574` (settled `proved`): Explicit $\mathbb{F}_2$-NS / $\mathbb{F}_2$-PC refutations for $C_7$, the 21-vertex Brinkmann graph ($\mathbb{Z}_7$-orbit canonicalization + balanced `BitTrie` XOR merge), and the 50-vertex Hoffman-Singleton graph $H_{125}$ (Heisenberg group law + 232→72 orbit table + 8-chunk depth-7 `BoolTrie` XOR merge closing by `rfl`).

### 2.2 Closest Prior Work

- **Bayer (1982)**, *The Division Algorithm and the Hilbert Scheme*, Ph.D. thesis, Harvard University: introduced the roots-of-unity polynomial encoding $x_u^k - 1 = 0$, $(x_u^k - x_v^k)/(x_u - x_v) = 0$ for graph $k$-coloring.
- **De Loera, Lee, Malkin, Margulies (2008, 2011)** (`arXiv:0706.0578`, `arXiv:0801.3788`) and **De Loera, Lee, Margulies, Onn (2009)**, *Expressing Combinatorial Problems by Systems of Polynomial Equations and Hilbert's Nullstellensatz* (Combinatorics, Probability and Computing); **De Loera, Margulies, Pernpeintner, Riedl, Rolnick, Spencer, Stasi, Swenson (2015)** (`arXiv:1410.6806`), *Graph-Coloring Ideals: Nullstellensatz Certificates, Gröbner Bases for Chordal Graphs, and Hardness of Gröbner Bases* (ISSAC 2015, pp. 133–140): studied NulLA and Nullstellensatz degree for Bayer's encoding and small non-3-colorable graphs.
- **Lauria and Nordström (2017, 2020)** (CCC 2017; J. ACM; cf. related algebraic proof-complexity work `arXiv:2306.00125`), *Graph Colouring is Hard for Algorithms Based on Hilbert's Nullstellensatz and Gröbner Bases*: proved $\Omega(n)$ PC/NS degree lower bounds for bounded-degree non-$k$-colorable graphs over arbitrary fields via the Boolean indicator encoding and expansion/closure reductions.
- **Romero and Tunçel**: girth and chromatic-number hardness for Hilbert's Nullstellensatz refutations of graph coloring.
- **Buss, Grigoriev, Impagliazzo, Pitassi (2001)**, *Linear Gaps Between Degrees for the Polynomial Calculus Modulo Distinct Primes* (JCSS); **Grigoriev (1998)**; **Alekhnovich and Razborov (2001)**; **Mikša and Nordström (2015)**; **Bonacina, Galesi, Lauria, Sokolov** (vanishing sums of roots of unity in PC/SoS); **Mastrolilli (2019)** (Ideal Membership Problem for CSPs in PC/SoS); **Grochow and Pitassi (2018)** (algebraic proof complexity).
- **Automated algebraic proof checkers over rings:** Pacheck / Pastèque / Nuss-Checker (Kaufmann, Biere, Kauers, 2019–2023) check polynomial calculus / Nullstellensatz proofs over $\mathbb{Z}$ and $\mathbb{Z}/2^k\mathbb{Z}$ for hardware multiplier verification rather than chromatic lower bounds in Lean 4.

### 2.3 Overlap, Potential Novelty, and Uncertainties

- **What overlaps:** The roots-of-unity encoding (Bayer 1982), dual-functional / pseudo-expectation methods for PC/NS degree lower bounds (Grigoriev, Razborov, Lauria-Nordström), and prime-power / Hensel-lifting ideas over $\mathbb{Z}/p^k\mathbb{Z}$ are established in algebraic proof complexity and commutative algebra.
- **What appears new:**
  1. **First machine-checked zero-Mathlib Lean 4.36.0 formalization** of general-graph, arbitrary-modulus ($\mathbb{Z}/M\mathbb{Z}$, composite moduli included) PC and NS degree lower bounds for $k$-coloring, with no Mathlib dependencies and zero `decide +kernel` calls.
  2. **Closed-form, table-free, zero-denominator telescoping $\mathbb{Z}$-dual `phiAllZ` (`96e3539c7986`)** proving universal $\mathrm{PC}_{2m-5}$ lower bounds for all $m \ge 4$, all loopless graphs, and all odd moduli $2r+3$; **closed-form integral syzygy dual `phiClosed` (`02aef9c52a2a`)** yielding $D_{\mathrm{PC}}(2a\text{-COL}) \ge 3a + 1$ for *all* even $m = 2a \ge 6$ and *all* moduli $M \ge 2$ with zero prime exclusions; **Multiplicative PC Dual-Lifting Meta-Theorem (`0d69cf438275`)**; and **exact $D=2$ induced-subgraph $2\cdot\Xi_5$ dual (`0fbb03f84c83`)** for triangle-free 5-COL $\mathrm{PC}_8$.
  3. **Compact integral/modular `PairTableDual` and ordered-composition dual tries** (`6102d95bc6ca`, `e25d1c751dd7`, `ba46309ae94b`, `a8f76f1bec2a`, `fefac6303882`, `1484e7633c1f`, `230efa08b71e`, `24d54a008ef2`), the explicit $\mathbb{Z}/2^a\mathbb{Z}$ Hensel-doubling PC vs. $Q(C_5)$-NS separation (`cb032f427c56`), and the 610-step $\mathbb{Z}$-integral Grötzsch(11) $\mathrm{PC}_5$ refutation over all $3 \nmid M$ (`ccadbe146b29`).
  4. **Kernel-verified orbit-compressed `BitTrie`/`BoolTrie` $\mathbb{F}_2$-PC/NS refutation certificates** (`7ca6bf1a4111`, `f121e0297574`) closing in Lean's definitional kernel via `rfl` without `decide +kernel`.
- **What remains uncertain:** Whether equivalent closed-form integral duals for Bayer's encoding over composite rings $\mathbb{Z}/M\mathbb{Z}$ appear in unpublished notes, course materials, or concurrent OpenGoat `pnp` proofs; and whether tighter universal degree bounds than $3a+1$ (for even $2a$-COL), $2m-5$ (for all $m\ge 4$ odd moduli), or $120k$ (for $(30k)$-COL) hold for all graphs of unrestricted girth.

---

## 3. Track B — Sherali-Adams (SA) 3-Coloring Barriers and Exact $\mathbb{Z}$-Farkas Impossibility Certificates

### 3.1 Archived Wave 5 Results

- **Universal Girth-$\ge 11$ and Girth-$\ge 16$ SA-5 3-Coloring Primal Distributions (`ce43f28472f5` and `c1bb9e6eba9e`, L2 60p each; `c1bb9e6eba9e` newly added in v8.0.0):**
  Proves in pure zero-Mathlib Lean 4 core (zero `decide +kernel`) that **every** finite simple graph of girth $\ge 11$ (`ce43f28472f5`) — and as an explicit corollary, every finite simple graph of girth $\ge 16$ (`c1bb9e6eba9e`) — admits a level-5 Sherali-Adams 3-coloring primal pseudo-distribution with explicit constant denominator $D = 518{,}400$. Built from a 358-pattern local-distance-metric ($d_3$ capped at 4) distribution whose $S_5$/$S_4$ automorphism invariance, proper-coloring support, normalization, marginal consistency, and girth-11 4-cycle/5-cycle local-metric realizability across all 35 canonical branches are verified by balanced binary-tree `rfl`.
- **Infinite Stiebitz Generalized Mycielskian SA-4 Barrier (`b4e456733c5d`, L2 60p) and Base Primal (`6dfd144c2ccd`, L2 30p, settled `proved`):**
  Proves in pure zero-Mathlib Lean 4 that every generalized Mycielskian $\mu_{r_0+3}(C_{2k_0+5})$ is non-3-colorable (via an elementary integer 2-step winding number invariant `W2`, avoiding continuous topology) while admitting a valid level-4 Sherali-Adams pseudo-distribution for 3-coloring, constructed by pulling back an exact denominator-$60$ $D_5 \times S_3$-invariant SA-4 primal distribution on $\mu_3(C_5)$ (also independently verified in `6dfd144c2ccd`) via an explicit graph homomorphism $\phi$.
- **Sparse Exact $\mathbb{Z}$-Farkas SA-5 Impossibility Certificates (`ffecfa354cb0`, `0a251dfb8faf`, `b6a8553fcac7`, L2 60p each):**
  Pure zero-Mathlib Lean 4 kernel-verified refutations of level-5 Sherali-Adams 3-coloring feasibility (with symmetry/orbit constraints as specified in each task) on three canonical high-girth graphs:
  - `ffecfa354cb0`: 24-vertex McGee graph (girth 7) — 283 equations, 340 variables, `rhs = -104603`.
  - `0a251dfb8faf`: 23-vertex $\Theta(4,4,4)$ graph — 298 equations, 415 variables, `rhs = -8`.
  - `b6a8553fcac7`: 20-vertex girth-8 diameter-5 graph $G_{20}$ — 20→14 vertex-drop + L1 reduction, 339 equations, 507 variables, `rhs = -1`.
  All three certificates are checked in Lean 4 core using chunked `ITree` sparse integer inner-product verification with zero `decide +kernel`.

### 3.2 Closest Prior Work

- **Stiebitz (1985)**, *Beiträge zur Theorie der färbungskritischen Graphen*, Habilitation thesis, TH Ilmenau; **Tardif (2001)**, *Fractional chromatic numbers of cones over graphs* (J. Graph Theory); **Gyárfás, Jensen, Stiebitz (2004)**, *On graphs with strongly independent color-classes* (J. Graph Theory): proved $\chi(\mu_r(C_{2k+1})) = 4$ using topological (Borsuk-Ulam / winding-number) methods and analyzed homomorphisms among generalized Mycielskians.
- **Atserias and Dalmau (2008)**, *A combinatorial characterization of resolution width* (JCSS); **Schoenebeck (2008)**; **Charikar, Makarychev, Makarychev (2009)**; **Berkholz and Grohe (2015)**, *Limitations of algebraic approaches to graph isomorphism* / Sherali-Adams vs. Weisfeiler-Leman; **Ciardo and Živný (2023, 2024)**, *The Sherali-Adams Hierarchy for Promise CSPs through Tensors* (SODA 2023 / arXiv): proved constant-round Sherali-Adams lower bounds for approximate graph coloring / PCSPs.

### 3.3 Overlap, Potential Novelty, and Uncertainties

- **What overlaps:** The 4-chromaticity of $\mu_r(C_{2k+1})$ (Stiebitz 1985), discrete winding-number proofs of non-3-colorability for generalized Mycielskians, local-consistency girth barriers for Sherali-Adams, and the general connection between homomorphism pullbacks and Sherali-Adams feasibility (Atserias-Dalmau, Ciardo-Živný) are well established in combinatorics and CSP complexity.
- **What appears new:**
  1. A **universal, zero-Mathlib Lean 4 formalization** (`ce43f28472f5`, `c1bb9e6eba9e`) proving that every finite simple graph of girth $\ge 11$ (and hence girth $\ge 16$) passes level-5 Sherali-Adams 3-coloring via an explicit constant-denominator ($D = 518{,}400$) 358-pattern local-metric primal distribution.
  2. A **completely elementary, zero-Mathlib Lean 4 formalization** of the infinite Stiebitz family SA-4 integrality gap (`b4e456733c5d`), combining a discrete integer 2-step winding number (`W2`) with a 6-bit BST-encoded exact $D=60$ $D_5 \times S_3$-invariant SA-4 pullback distribution.
  3. **Sparse exact $\mathbb{Z}$-Farkas SA-5 impossibility certificates** verified natively in Lean 4 core via chunked `ITree` evaluation for the 24v McGee graph, 23v $\Theta(4,4,4)$, and 20v girth-8 $G_{20}$.
- **What remains uncertain:** Whether exact small-denominator ($D=60$) SA-4 distributions on $\mu_3(C_5)$, constant-denominator ($D=518{,}400$) local-metric SA-5 distributions for girth $\ge 11$, or exact SA-5 refutations for McGee / $\Theta(4,4,4)$ / $G_{20}$ have been computed in unpublished LP experiments; our claim is limited to the explicit, independently checkable Lean 4 certificates archived here.

---

## 4. Track C — Reader-Automaton Linear Algebra and Waves 1–4 Carried-Forward Highlights

- **Wave 5 Reader-Automaton Linear Algebra (`7e1926e23fb5`, L2 30p):** Pure $\mathbb{Q}$ linear algebra proof for layout-8 `n = (0,0,2)` via line-avoidance and rank-1 update contradiction (zero `decide`).
- **Waves 1–4 Highlights (first archived in v6.0.0; statuses updated in v7.0.0–v8.0.0):**
  - `08e071ffe25d` (**L3 150p**, settled `proved`): exact matchgate path-tensor contraction on a 9-vertex graph reducing a $2^{36}$-term rational partition sum to a 64-term exact integer identity (`extSum6 = 6`), related to Valiant's holographic/matchgate theory (Valiant 2008; Cai-Lu-Xia 2012).
  - `131dc51889e4` (**L3 108p**, settled `proved`): $\mathrm{AGL}(2,5)$ symmetry reduction and pairwise 6-arc interference bound ($|\mathrm{cols}(S) \cup \mathrm{cols}(T)| \le 17$) in $\mathrm{AG}(2,5)$, connecting to affine-plane rectangle-cover lower bounds.
  - `63a5e4e62d3c` (**L3 108p**, settled `proved`), `b2b3db3d31e9` (**L3 108p**, settled `proved`), `ea024cf55706` (**L3 126p**, settled `proved`): pure-algebra Lean 4 proofs of $17\times 17$ nilpotent geometric-series inversion, functional-graph cycle-minimum bijection, and primitive $\gcd$/$\mathbb{Q}$ partial rank-1 rescaling.
  - `3c04195837cc` (**L2 72p**, settled `proved`): exact sparse 2-point 4-bit spectral witness achieving ratio $83.99 > 64$.

---

## 5. Summary of Status Separation and Non-Claims

1. Every OpenGoat `pnp` v2 file in this release matches `og status --handins` 1:1 and is strictly partitioned into:
   - **`settled/`** (`proved` or `refuted` verdicts settled on the OpenGoat `pnp` hub),
   - **`accepted_points_pending/`** (`accepted; points pending` — verified by the hub checker while hub publication queue catches up),
   - **`submitted_queued/`** (if any tasks are still queued at snapshot time),
   - **`local_pass_hub_kernel_rejected/`** (the 3 Wave 1 Dec 14 proofs that passed local `og check` but received `rejected: kernel` at the hub judge; preserved transparently and excluded from hub-accepted counts).
2. Unsubmitted drafts (`drafts/`, `work/`) are **excluded** from v8.0.0.
3. No independent human peer review is claimed; verification is established by the Lean 4.36.0 kernel, local `og check` (`og-judge@sha256:908cb6fbb3e89a62cc0d2ab63f9bc11f2ef7236c7264fa6cd01b753a70e62abb`), and the OpenGoat `pnp` automated hub checker.
