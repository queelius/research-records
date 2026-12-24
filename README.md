# Research records

**Browse & search online:** [queelius.github.io/research-records](https://queelius.github.io/research-records/) (auto-built from `catalog.json` and `records/*/record.json`, with instant search, category/status filters, one-click BibTeX, [`data.json`](https://queelius.github.io/research-records/data.json), [`pubs.bib`](https://queelius.github.io/research-records/pubs.bib), [`feed.xml`](https://queelius.github.io/research-records/feed.xml), and [`llms.txt`](https://queelius.github.io/research-records/llms.txt)).

Public, citable records of research contributions by **Alexander Richard
Towell** ([ORCID](https://orcid.org/0000-0001-6443-9897)), with collaborators
and predecessors credited in each record. Substantial AI assistance is
disclosed where used.

This is a curated index across projects and subjects. Development and review
remain in the owning repositories. Important completed contributions receive
self-contained archival packets, preferably on Zenodo, and stable citations
to exact versions.

## A shared catalog, with research kept in its project

Use this repository to answer **what have we contributed, what supports it,
and where can it be read or cited?** Each owning project continues to hold
its proofs, code, experiments, failed approaches, open questions, and
detailed research history.

| Location | Responsibility |
| --- | --- |
| Owning project | Develop and verify the work; maintain the full research record and current status. |
| `records/<id>/record.json` | Describe one coherent contribution, its exact scope, canonical source, evidence, attribution, and publication status. |
| `catalog.json` | Locate records across projects using stable contribution IDs. |
| Versioned public release or archival deposit | Distribute the exact evidence packet; preserve citation and integrity information. Prefer Zenodo for durable archival DOIs. |

One project may produce several independently useful contributions. A
contribution can be complete while the larger question remains open.
Experiments stay local until they support a coherent result worth recording;
the central catalog does not need an entry for every run.

The JSON records are the machine-readable registry, versioned in Git.
Search pages, tables, and other views should derive from these records
rather than maintain another inventory. Record summaries and citation files
must agree with the structured facts. Link each contribution back to its
owning project, and record its stable ID and central URL in the project's
publication metadata or handoff.

The broader contribution catalog here includes useful work without a journal or
conference submission. The separate [pubs tracker](https://github.com/queelius/pubs)
holds venue histories and actionable follow-ups. Cross-link the two records;
keep the owning project's source and evidence canonical. A journal submission
does not by itself establish a public technical disclosure, DOI or peer review.

## Records

- [How much can a better estimate of a normal variance save with five observations?](records/variance-five-observations/README.md)
  proves that the largest saving is 4.925734…% of the risk within the class studied by
  Rukhin (1987). [Zenodo, version 1.0.0](https://doi.org/10.5281/zenodo.25609444).

- [A normal variance estimate that beats a published 4% limit](records/variance-four-percent/README.md)
  gives a minimax rule for five observations that saves more than 4.169% of the risk
  at one mean, against the limit reported by Rukhin (1987).
  [Zenodo, version 1.0.0](https://doi.org/10.5281/zenodo.25600812).

- [Waiting for a squarefree remainder in Erdős problem 11](records/erdos11-waiting/README.md)
  proves that 16 is the largest first successful exponent below 2⁶⁴ and
  bounds the density of long waits.
  [Zenodo, version 1.0.0](https://doi.org/10.5281/zenodo.25440462).

- [Long runs of nonsquarefree remainders](records/erdos11-shifts128/README.md)
  give upper bounds for A377587 through 26. Lean also certifies a prime
  congruent to 7 modulo 36 whose first success is at exponent 24.

- [Induced trees and pentagon colorings in Conjecture 199](records/wowii-199-pentagons/README.md)
  proves the pentagon-coloring case and counts maximum induced trees in two families.
  [Zenodo, version 1.0.0](https://doi.org/10.5281/zenodo.25437805).

- [Lagarias’ criterion in Lean](records/lagarias-criterion/README.md)
  assembles 21 checked inputs into a proof of the known strict equivalence with RH.

- [Shorter Lean proofs for five mixed van der Waerden numbers](records/green14-mixed/README.md)
  use seven smaller computations to verify known values and upper-bound cases.

- [A matching reduction for Written on the Wall II, Conjecture 40](records/wowii-40-matching/README.md)
  reduces the full conjecture to two open directed graph inequalities. Lean checked the implication.

- [Two binary covering tori](records/binary-torus-window-covering-2-7-2/README.md)
  use 256 cells each to cover all 2 × 7 targets at radius two. The
  [archive](https://doi.org/10.5281/zenodo.25442887) includes a Lean proof for each array.

- [A 406-word constant-weight code](records/constant-weight-code-28-10-12/README.md)
  gives A(28,10,12) ≥ 406. [Version 2](https://doi.org/10.5281/zenodo.25442891)
  reconstructs the code from six orbits and checks all 82,215 pairs.

- [A 17-coloring of 4,277 integers](records/van-der-waerden-17-3/README.md)
  extends Arihant Lodha’s coloring by six positions. The
  [archive](https://doi.org/10.5281/zenodo.25442889) verifies W(17,3) ≥ 4,278.

- [Single-prime Hales-Jewett certificates](records/hales-jewett-rabung-lower-bounds/README.md)
  include HJ(8,3) ≥ 153,734. [Version 3](https://doi.org/10.5281/zenodo.25442892)
  checks 22 certificates. Stronger unrestricted bounds are known.

- [A 133-bit cyclic covering sequence](records/binary-cyclic-covering-sequence-10-1/README.md)
  covers all ten-bit targets within distance one. The
  [archive](https://doi.org/10.5281/zenodo.25106894) checks every window and every single deletion.

- [Certified Zarankiewicz Number z(12,13;3,4) = 96 and Upper Bounds z(13,13;3,4) <= 103, z(12,12;3,4) <= 90](records/zarankiewicz-k34-12-13-certificates/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25211521), 2026-12-14): Certifies the exact Zarankiewicz number z(12,13;3,4) = 96 (candidate OEIS A006622 term a(12) = 97) via two independently verified weight-96 matrices (free in both (3,4) and (4,3) orientations) and direct...
- [Small-Order C_7 Saturation Numbers sat(n, C_7) for n = 1..14 and Complete Minimum Families through n = 13](records/small-order-c7-saturation/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25211533), 2026-12-14): Exact C_7 saturation values sat(n, C_7) for n = 1..14 are 0, 1, 3, 6, 10, 15, 12, 10, 12, 13, 14, 16, 17, 18, with complete minimum isomorphism families of 2, 1, 3, 5, 6, 62, and 117 graphs across n = 7..13 (196...
- [Non-Incidence Rectangle Cover Numbers of Finite Projective and Affine Planes: Exact Values, Certified Lower Bounds, and Pure-Python Verifiers](records/finite-plane-rectangle-covers/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25211510), 2026-12-14): Pure-Python exact rational verification (zero solver trust, active under python3 -O) establishes exact non-incidence rectangle cover numbers c_0(AG(2,2)) = 4, c_0(PG(2,2)) = 7, c_0(AG(2,3)) = 9, c_0(AG(2,4)) = 11...
- [Compact Reverse-Process Witnesses Enable Zero-Teacher Self-Improvement Across Symbolic Integration and Abductive Circuit Diagnosis](records/rpsdg-compact-witnesses/README.md) ([version 1.2.0](https://doi.org/10.5281/zenodo.25099821), 2026-12-11): In a three-scale ablation on Qwen3.5 (0.8B, 2B, 4B), mechanically reversed symbolic steps (Raw-Sym: 4.2-6.3% Real OOD) and direct answers (Direct: 8.5-12.7% Real OOD) severely degrade OOD generalization, whereas...
- [Exact Brenier stability constants and sharp scalar absorption for Family 374](records/family374-brenier-constants/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25093270), 2026-12-11): For nonnegative real A, B and R, the midpoint absorption inequality A/4 ≤ R²B/8 + (R/2)√(AB) holds exactly when A ≤ (5/2 + √6)R²B. The coefficient is optimal, with equality at B = R = 1. Its substitution in the...
- [A Lean proof of the Family 361 partial-group spectral selection](records/family361-spectral-selection/README.md) ([version 1.1.0](https://doi.org/10.5281/zenodo.25090992), 2026-12-11): An explicit partial-group selection for the September 25 harmonic dimension comparison example exceeds the Euclidean comparator. In each selected degree the exact mean eigenvalue lies strictly below k(k+14), which...
- [Exact curvature and pinching algebra for the Family 359 Kähler threefold](records/family359-kahler-pinching-algebra/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25095434), 2026-12-11): Two exact implementations agree on 44 algebraic checks for the Hartogs Kähler metric, including its 81 curvature tensor components, real-plane Gram identities and the pinching calculations. The limiting...
- [Exact construction algebra and the positive stationary-point threshold for Family 353](records/family353-affine-maximal-stationary-threshold/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25094945), 2026-12-11): For the general-parameter autonomous vector field in the affine maximal graph construction, with k = m + 2 and γ = (m + 3)/(m + 2), a stationary point with A, B, D positive exists exactly when real m ≥ 9 for m ≥ 1...
- [Exact warped Ricci-flow identities and barrier thresholds for Family 351](records/family351-ricci-barrier-thresholds/README.md) ([version 1.0.1](https://doi.org/10.5281/zenodo.25095140), 2026-12-11): For the branch parameter p = 2, the exponent d(q) = (q + 1 − √((q + 1)(q − 7)))/2 has nonnegative radicand exactly when q ≥ 7. In this domain, d(q) > 2 and d(q) < 5/2 exactly when q ≥ 12. Uniform radius bounds on the...
- [Integral torsion generator counts and the sharp fixed-point deficit for Family 347](records/family347-integral-homology-counts/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25094562), 2026-12-11): Convolving the stated primary torsion profiles and taking degreewise maxima gives torsion-generator totals 68m and 280m. The resulting counts are 20 + 488m and 80 + 1968m, with excess 16m over the fourfold first...
- [Exact Coulomb margin ledger and strip-series bound for Family 278](records/family278-coulomb-margins/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25093824), 2026-12-11): The series with terms 20(1+n)² 100ⁿ/(2n)! converges to s with 8480189 < s < 8480190. The polynomial 2(s+1) + 2(3s+3) + 6(s+1)² is below 432000000000000. Two independent implementations also reproduce 45 selected...
- [An exact geometry-to-channel certificate for the Family 272 PPT construction](records/family272-ppt-channel/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25090708), 2026-12-11): In the Family 272 integer-coordinate construction, an explicit 21-dimensional trace-preserving PPT channel has a square whose exact rank-80 Choi corner is nonseparable. The certificate checks the geometry, tensor...
- [Explicit finite-field witnesses for the Family 209 orbit lemma](records/family209-explicit-orbit/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25091288), 2026-12-11): The explicit Fermat-quartic point P = (alpha : 1 : beta) maps to Q = (alpha, 2 − alpha). Its four images are Q, −Q, −Q, Q, and their weighted sum is four times Q. Lean verifies the explicit point has order 40 in the...
- [Explicit type table and word-decay certificate for Family 197](records/family197-design-word-decay/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25092416), 2026-12-11): For the original order-128 instance, the explicit Singer-plane type table at m = 13 has 214,669 and 198,156 vertices in the two classes. Its exact type counts verify label balance and parity. The word-decay...
- [Kummer branch independence and an exact Chern-number ledger for Family 195](records/family195-kummer-chern-ledger/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25094563), 2026-12-11): The two integral valuation vectors at each node of the complete quadrangle and exceptional branch curves have a 2 × 2 minor of determinant ±1, for every omitted line. The resulting coefficient equations imply...
- [Exact small-cube bounds for the square-root Boolean degree problem](records/family192-small-cube-bound/README.md) ([version 1.3.0](https://doi.org/10.5281/zenodo.25437965), 2026-12-20) — Only signed dictators attain the square-root bound through 16 variables. Nine signs suffice for a low-degree partition to retain more variance than its cost.
- [Checking bounds for low-degree observations of a sum of signs](records/family192-sign-sum-observations/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25444491), 2026-12-20) — The largest gain at degree five is 11/2 from ten signs on. The programs check all numbers of signs.
- [Explicit reporting, finite-sign transfer, and amplification budgets for Family 192](records/family192-reporting-amplification-budgets/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25095621), 2026-12-11): This packet fixes the Gaussian reporting parameters and gives a sufficient averaging count of 2⁵¹² independent signs per input. Each amplification stage on n input signs uses 2⁵¹² n² copies per input, and the final...
- [Heilbronn triangle bounds: exact arithmetic audit and Lean reduction](records/family191-heilbronn-bounds/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25096367), 2026-12-11): Any eventual power-law improvement over n⁻² with a positive exponent implies the logarithmic lower bound in the Left to Solve statement. Combining it with the published upper bound gives the destination target.
- [Necessary order bounds for the balanced Ryser construction in Family 162](records/family162-ryser-construction-order-bound/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25095951), 2026-12-11): The paper’s compatibility condition on four generator directions per slot yields q ≥ 24. Separately, its occupancy and concentration conditions force q ≥ 48 by counting incidences of deleted lines, hence q ≥ 53 for...
- [Explicit rigid residue transversals for the Family 155 tiling gadget](records/family155-rigid-residue-transversals/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25095476), 2026-12-11): Explicit rigid residue transversals exist for each modulus from 4 through 27 and for modulus 64. The modulus-four witness covers all 702 required differences with 63 nonzero-residue lifts. Counting rules out modulus two.
- [Exact bin-packing pattern encoding and cover threshold for Family 118](records/family118-bin-packing-encoding/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25093826), 2026-12-11): For five items and radix at least 21, the primary score in the bin-packing reduction is zero exactly for the four table patterns. At rho = 1/8, the exact normalized cutoff for the last cover-size inequality is 219 +...
- [Exact Fourier support and squared norms through depth five in Family 076](records/family076-balanced-fourier-recursion/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25096225), 2026-12-11): Through depth five, two exact calculations of the balanced recursion's squared norms agree. Every frequency has last nonzero coordinate ±1 and the depth-five expansion contains 18,362 nonzero frequencies.
- [Exact audit of the printed inverse-first-power identities for Family 072](records/family072-inverse-first-power-identity-ledger/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25095244), 2026-12-11): Two independently written exact implementations agree on 47 printed identities and bounds used in the strict inverse-first-power estimate for normalized univalent functions. The ledger checks the upper-half-plane...
- [Exact scalar-chain audit and Lean residue sign for Family 053](records/family053-scalar-residue/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25090899), 2026-12-11): Lean proves strict negativity of the normalized scalar in the explicit binomial residue formulas for every positive chi, and that the infinity residue vanishes exactly from chi four on. The earlier exact scalar-chain...
- [Exact gluing exponent and bidegree range for Family 050](records/family050-gluing-bidegrees/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25091676), 2026-12-11): The three printed relative matrices have orders 6, 6 and 8, so their common exponents are exactly multiples of 24. For even degree n, the alternating bidegree recursion gives the full n + 1 displayed factors. For m ≥...
- [The Family 049 companion over commutative rings: an integral critical point and Lean proof](records/family049-integral-companion/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25089152), 2026-12-11): The September 24 companion polynomial has value −1 and zero gradient at the integral point (2,1,−1,1). Its zero-fibre algebra is polynomial in three variables over any commutative coefficient ring. Over any nonzero...
- [A Lean proof of the Family 047 cylinder isomorphism over commutative rings](records/family047-affine-stabilization/README.md) ([version 1.1.0](https://doi.org/10.5281/zenodo.25086442), 2026-12-11): For every commutative ring R, set x = s² + u³ + p²F and H = x²F − (1 + 2sx)J − p²J² − pu. Lean checks explicit mutually inverse R-algebra maps between (R[p,s,u,F,J]/(H))[w] and a polynomial ring in five variables over R.
- [Exact Frattini involution and Golod-Shafarevich margin for Family 046](records/family046-involution-margin/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.25092164), 2026-12-11): The explicit Frattini model satisfies the involution, translation and weight-one identities for all twelve admissible shifts. Its split differential has equal kernel and image, and the relator bases have checked...
- [Lean 4 Formalization of Foundational Lemmas for Stabilizer Extent and Clifford Rank (Prove2Me Mission 3c793571)](records/prove2me-stabilizer-extent-clifford-rank/README.md) ([version 1.7.0](https://doi.org/10.5281/zenodo.24966827), 2026-12-08): Twenty Prove2Me ACCEPTED & reconciled Lean 4.33.1 formalizations (20/34 milestones, #836-#855) for Sinha and Lovitz (arXiv:2610.06819v1), opening Section 4 with Section 4.1 eq. (4.3) (Clifford Choi states and lamM...
- [Lean 4 Formalization of Schaefer's Graph Ramsey Theory in the Polynomial Hierarchy (Pi_2^p Membership, Cook-Levin Pi_2^p Tableau Reduction, Star-Clique Reduction, and Explicit TM Poly-Time Transfer)](records/prove2me-schaefer-graph-ramsey-pi2p/README.md) ([version 1.6.0](https://doi.org/10.5281/zenodo.24963713), 2026-12-08): Lean 4.33.1 formalization of Schaefer's Pi2P-completeness reduction for strong star-clique Ramsey arrowing (Prove2Me 576d0655): v1.6.0 completely eliminates the Pi2P membership obligation (hMem) via an explicit...
- [Certified Rigorous Upper Bounds on the Cubic Lattice Site Percolation Threshold via Exact-Integer 3x3x3 Block Renormalization (p_c <= 849/2000 and Extended 4233/10000)](records/cubic-lattice-site-percolation-ub-2026/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24960496), 2026-12-08): Certified rigorous upper bounds on the site percolation threshold p_c^{site}(Z^3) of the simple cubic lattice via 3x3x3 full-union block renormalization with LP-dual 32-entry monotone scoring and D4-equivariant...
- [Lean 4 Formalization of Parameterized Complexity: FPT, XP, Kernelization, Fortnow–Santhanam, and OR-Composition (Mission Complete: 10/10 Milestones + Root)](records/prove2me-param-complexity-fpt-xp/README.md) ([version 1.4.0](https://doi.org/10.5281/zenodo.24951592), 2026-12-07): Nine Prove2Me-accepted Lean 4.33.1 proofs completing the Parameterized Complexity mission (10/10 milestones + root): FPT reductions, XP slices, FPT-kernelization equivalence, Fortnow–Santhanam (OR-distillation → NP ⊆...
- [Lean 4 Formalization of the Cavalar-Kumar-Rossman Monotone Circuit Lower Bound for CLIQUE (n^Omega(k))](records/prove2me-ckr-monotone-clique-lower-bound/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24919592), 2026-12-07): Complete Lean 4.33.1 (Mathlib rev 0df444a360eaa60ab8c11dca51a86af692955474) formalization of RamseyLB.clique_mono_lower_bound (Razborov 1985; Alon-Boppana 1987) via the Cavalar-Kumar-Rossman (2022) robust (p, q...
- [Formal Lean 4 Proof of Chebyshev's Bound theta(n) < n for 1000 <= n <= 10^4 (Prove2Me 602f7a42)](records/prove2me-chebyshev-theta-10k/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24954535), 2026-12-07): Prove2Me-accepted Lean 4.33.1 proof of Chebyshev's bound theta(n) < n for 1000 <= n <= 10^4 (602f7a42, sub c00cb34a, #835) via an elementary derivative log bound, a 2*3*5*7 wheel prime filter, and a depth-7...
- [Machine-Verified Lean 4 Proof of MathOverflow 66904: Infimum over All Vector-Valued L^2 Spaces](records/mo-66904-vector-valued-l2-infimum/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24939162), 2026-12-07): Complete, self-contained, kernel-verified Lean 4.33.1 proof of OMA.S_mo_66904.main (MathOverflow 66904 / lefttosolve.com open problem mo-66904): establishes exact SDP/quadratic-majorant strong duality infL2Sq T =...
- [Machine-Verified Lean 4 Proof of MathOverflow 402576: Multivariate Gaussian Variation Diminution and Counterexamples](records/mo-402576-multivariate-variation-diminution/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24943406), 2026-12-07): Complete, self-contained, kernel-verified Lean 4.33.1 proof of OMA.S_mo_402576.main (MathOverflow 402576 / lefttosolve.com open problem mo-402576): establishes explicit 2D Gaussian heat formulas for polynomial and...
- [Machine-Verified Lean 4 Proof of MathOverflow 334008: Holomorphicity of Partial Taylor Coefficients in Hartogs' Lemma](records/mo-334008-hartogs-taylor-coefficients/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24940923), 2026-12-07): Complete, self-contained, kernel-verified Lean 4.33.1 proof of OMA.S_mo_334008.main (MathOverflow 334008 / lefttosolve.com open problem mo-334008): for every m, r > 0, R > 0, jointly holomorphic function f on...
- [Machine-Verified Lean 4 Formalization of Tychonoff's 1935 Non-Uniqueness Solution for the 1D Heat / Kolmogorov Equation (mo-326854)](records/mo-326854-tychonoff-heat-nonuniqueness/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24944607), 2026-12-07): Complete, self-contained, zero-warning, kernel-verified Lean 4.33.1 formalization of Tychonoff's (1935) classical nonzero solution u(t, x) = sum_{n>=0} g^(n)(t)/(2n)! * x^(2n) (g(t) = exp(-1/t^2) for t > 0) to the 1D...
- [Machine-Verified Lean 4 Proof of MathOverflow 230346: Pairing for Non-Uniformizable Anderson T-Motives](records/mo-230346-anderson-t-motive-pairing/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24946182), 2026-12-07): Complete, self-contained, kernel-verified Lean 4.33.1 proof of OMA.S_mo_230346.main (MathOverflow 230346; Grishkov-Logachev arXiv:1807.08675 Sec. 4): for A = !![theta, theta^6; theta^(-2), 0] over any complete...
- [Machine-Verified Lean 4 Refutation of MathOverflow 199031: Trigonometric Multiple Integral Identity](records/mo-199031-trigonometric-multiple-integral-refutation/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24950662), 2026-12-07): Complete, self-contained, kernel-verified Lean 4.33.1 refutation (OMA.disproof) of OMA.S_mo_199031.main (MathOverflow 199031, Trigonometric multiple integral identity, kind=open, 47 pts on lefttosolve.com): disproves...
- [Machine-Verified Lean 4 Proof of MathOverflow 132786: Polynomial-Size Two-Intercept Regression Contrast Scan and Exact Calibration](records/mo-132786-regression-contrast-scan/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24943844), 2026-12-07): Complete, self-contained, kernel-verified Lean 4.33.1 proof of OMA.S_mo_132786.main (MathOverflow 132786 / lefttosolve.com open problem mo-132786): proves the crossing-slope candidate family has size at most...
- [Lean 4 Formalization of Brändén's Theorem 8.5 & Corollary 8.6 (Polynomial Matrices Preserving Interlacing) and Precedence Fix for lefttosolve mo-68365](records/mo-68365-branden-interlacing-formalization/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24907430), 2026-12-06): Self-contained Lean 4.33.1 formalization of Petter Brändén's Theorem 8.5 and Corollary 8.6 (arXiv:1410.6601, characterizing polynomial matrices preserving real-rooted interlacing for m,n >= 2, matrix powers G^j, and...
- [Lean 4 Formalization of Zhi-Wei Sun's Three Second-Order Harmonic Zeta(5) Series (mo-436279)](records/mo-436279-sun-zeta5-formalization/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24891665), 2026-12-06): Self-contained Lean 4.33.1 formalization of Zhi-Wei Sun's three second-order harmonic zeta(5) series identities (MathOverflow 436279, Conjecture 1, Eqs. (4)-(6); cataloged as kind=open on lefttosolve.com; proved...
- [Machine-Verified Lean 4 Proof of MathOverflow 145533 (Uniqueness of Gaussian-Sum Superlevel Sets in Dimension d > 1) via Formalized Differential Ax-Schanuel](records/mo-145533-gaussian-superlevel-uniqueness/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24908737), 2026-12-06): Complete, self-contained, kernel-verified Lean 4.33.1 proof of OMA.S_mo_145533.main (MathOverflow 145533 / lefttosolve.com open problem mo-145533): in dimension d > 1, two finite linear combinations of isotropic...
- [When Better Code Judges Make Worse Decisions: Correlated Errors, Docstring Bias, and Cross-Modal Peer Prediction for Live RL](records/correlated-code-judges-peer-prediction/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24898968), 2026-12-06): On naturally occurring Tier-0B stealth bugs harvested from official Google Research MBPP (2,446 real generations across 160 tasks), native chat prompting drives Qwen2.5-7B-Instruct vs. Phi-4-14B error correlation to...
- [What Survives When We Erase the Answer? Interface Placement, Auditable Small-Model Co-Processing, and Full-Cost Routing](records/auditable-coprocessor-placement-routing/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24895065), 2026-12-06): Across four open-weight model families (Qwen2.5-1.5B, SmolLM2-1.7B, Llama-3.1-8B-Instruct, Phi-4-14B), prepending ephemeral thoughts before the prompt eliminates Induction-Head open-tag echo (0% vs. 55% to 100% under...
- [Lean 4 Disproof of arxiv-2210.11184: Nonexistence of Strength-1 Completely Regular Codes in J(n,4) with Quotient Spectrum {theta_0, theta_2, theta_3}](records/arxiv-2210-11184-johnson-cr-disproof/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24898368), 2026-12-06): Self-contained Lean 4.33.1 disproof (OMA.disproof : ¬ (type_of% @OMA.S_arxiv_2210_11184.main)) of the remaining open existence case from Mogilnykh & Vorob'ev (arXiv:2210.11184, Theorem 8(3) and Section 5): for every...
- [Lean 4 Formalization of Learned-Miller & Thomas (2019) Conjecture 1 / Gaffke (2005) Conjecture (arxiv-1905.06208)](records/arxiv-1905-06208-lmt-gaffke-formalization/README.md) ([version 1.0.0](https://doi.org/10.5281/zenodo.24891279), 2026-12-06): Self-contained Lean 4.33.1 formalization of Learned-Miller & Thomas (2019) Conjecture 1 / Gaffke (2005) Conjecture (lefttosolve problem arxiv-1905.06208; proved mathematically by Nikos Vlassis & Philip S. Thomas...
- [Linear Sources for Prefix Decoders: Leaf Laws and Grouped Outputs](records/canonical-prefix/README.md):  [Version 1.0.0](https://doi.org/10.5281/zenodo.24885434).
- [Hybrid open access after the NIH ended its publication embargo](records/nih-open-access-hybrid-licensing/README.md): In 75 held-out subscription journals, the hybrid access gap for US-affiliated NIH-tagged articles widened by 13.92 percentage points in July–December 2025 relative to the 2023–2024 baseline. The corresponding adjusted... [Version 1.1.0](https://doi.org/10.5281/zenodo.24890134).
- [BAYESTAR and Bilby Sky Areas with and without Virgo in Observing Run O4](records/bayestar-virgo-o4-sky-inflation/README.md): Across 236 public, non-retracted compact binary merger candidates with paired BAYESTAR and Bilby sky maps in LVK Observing Run O4 (O4a, O4b, and prespecified holdout O4c), BAYESTAR closely matches Bilby when only LIGO... [Version 1.2.0](https://doi.org/10.5281/zenodo.24882997).
- [Lean 4 Formalization of OEIS A135064: Galois Group A_5 for x^5 - 10nx^2 - 24n and the Odd-Indexed Lucas Bisection](records/oeis-a135064-a5-quintic-lucas-formalization/README.md): Self-contained, purely algebraic Lean 4.33.1 formalization of the theorem recorded at OEIS A135064 (originally proved by Siman Wong, Proc. AMS 145 (2017), 3741-3754): for every positive integer n, the quintic x^5 -... [Version 1.0.0](https://doi.org/10.5281/zenodo.24884353).
- [Lean 4 Formalization of OEIS A290653: Tutte's 1948 Conjecture on the Smallest Perfect Equilateral Triangle Dissection](records/oeis-a290653-tutte-triangle-dissection-formalization/README.md): Self-contained Lean 4.33.1 formalization of the theorem recorded at OEIS A290653 (conjectured by W. T. Tutte in 1948; proved computationally by A. Drápal and C. Hämäläinen in 2010, arXiv:0910.5199): IsLeast {n : ℕ | 2 ≤... [Version 1.0.0](https://doi.org/10.5281/zenodo.24885920).
- [Lossless Heap Pruning, Result-Heap Elimination, and Stagnation-Modulated Stopping for HNSW Vector Search](records/hnsw-lossless-heap-pruning-autoslo/README.md): Monotonic heap-admission pruning (kb, Theorem 1) and lazy compacted result buffering (LazyR, Theorem 2) preserve exact HNSW Layer-0 trajectories under deterministic lexicographic tie-breaking while lifting... [Version 1.0.0](https://doi.org/10.5281/zenodo.24890616).
- [Hadamard matrices of order 2396](records/hadamard-2396-obstructions/README.md)
  ([version 1.5.0](https://doi.org/10.5281/zenodo.24960588)).
  The record covers multiplier obstructions and the classification of 22
  quotient cases modulo 9. Unrestricted existence remains open.

- [Closing the Computational Gap in Two-Sided Approximate Membership: Rate-Distortion Optimal Filters in Linear and Polynomial Time](records/rate-distortion-two-sided-amq/README.md): Closes the computational gap left by Guo and Li (arXiv:2602.00906, 2026) in sparse-regime two-sided approximate membership queries with the first linear-time (+eta*n bits, Stage-1 search independent of eps) and polynomial-time (O(n^(1+c)), +O(n(log log n)^2/log n) bits) rate-distortion optimal filters with O(1) worst-case queries, using a two-stage KL chain-rule decomposition, a flat argmax bucketed selector with exact Poisson Jensen curvature, zero-pointer chunked Siegel word-RAM derandomization, and real C W=64 Ribbon benchmarks. [Version 1.0.0](https://doi.org/10.5281/zenodo.24890010) ([concept DOI](https://doi.org/10.5281/zenodo.24890009)).
- [Finite-Band Mixing, the alpha_c = ln 2 Local-Row-Space Phase Transition, and Query-Budget Thresholds in Banded F_2-Linear Retrieval](records/banded-f2-mixing-okvs/README.md): Analyzes local row-space geometry, multi-query non-member transcript leakage under the complete observer view (A, Z, T), and zero-fill back-substitution mixing in random w-banded F_2-linear retrieval (Ribbon/BuRR and RB-OKVS). Proves the exact two-sided alpha_c^loc = ln 2 local-row-space phase transition (unconditionally and conditioned on full-rank builds), O(w) targeted local-window parity extraction on RB-OKVS with tight two-sided dense-stash bounds, and the zero-fill causal light-cone Theta(1/h) dead-suffix bias theorem. [Version 1.0.0](https://doi.org/10.5281/zenodo.24890044) ([concept DOI](https://doi.org/10.5281/zenodo.24890043)).
- [Walsh-Hadamard Rearrangement and Weighted Matroid Cogirth Maximization on the Boolean Cube](records/walsh-hadamard-cogirth/README.md): Formulates one-sided Walsh-Hadamard spectral rearrangement on the Boolean cube (equivalently weighted cogirth maximization on M(PG(k-1,2)) and fixed-multiplicity binary linear code minimum distance). Proves Parseval cut-variance invariance, the sharp half-cut barrier, and Theta(sqrt(K)) anti-Parseval skewness separation; the generalized Plotkin-Griesmer subspace upper-bound hierarchy U_sub(m); a sharp universality dichotomy at k = 4; strong NP-completeness in K = 2^k via 3-PARTITION; an exact reduction from two-sided l_inf WHT; and a deterministic O(K^2 log K) FWHT potential-guided weight-independent 1/(log_2 k + 4)-approximation closing U_sub's worst-case integrality gap across all nonnegative profiles at exact Theta(log k). [Version 1.0.0](https://doi.org/10.5281/zenodo.24890059) ([concept DOI](https://doi.org/10.5281/zenodo.24890058)).

- [pequalnp.com contributions](records/pequalnp-contributions/README.md): 179 Lean 4.36.0 locally kernel-verified proofs and 12 open-source certificate generators across pequalnp.com (127 v1–v5 proofs) and OpenGoat `pnp` v2 Waves 1–5 (52 submitted proofs: 21 settled, 27 hub-verified points-pending, incl. arbitrary-modulus PC/NS chromatic degree lower bounds, universal girth>=11/16 SA-5 primals, Stiebitz Mycielskian SA-4 barriers, and sparse exact Z-Farkas SA-5 impossibility certificates), plus `NOVELTY_AUDIT.md`. [Version 8.0.0](https://doi.org/10.5281/zenodo.25440785) ([concept DOI](https://doi.org/10.5281/zenodo.24694734)).

- [What masked failures can still tell you](records/masked-exponential-total-rate/README.md): an existing exponential total-rate result with a source-pinned reproduction, selection and identification controls, and explicit maintenance scope. [Paper and companion, v0.2.1](https://doi.org/10.5281/zenodo.24250929).

- [Checked characteristic-five connector exclusion](records/connector-c5-proof-certificate/README.md): independent certificate evidence for an existing result; written bridge, DRAT and corrected LRAT replay. [Version 0.1.0](https://doi.org/10.5281/zenodo.23777615).

- [Finite sampling total variation](records/sampling-one-pair-total-variation/README.md): Lean proofs of the exact one-pair identity and general repeated-population bound with strictness. [Version 1.1.0](https://doi.org/10.5281/zenodo.23833164); the original version remains archived.

- [Independent finite Hankel seed verification](records/family095-hankel-seed-certificate/README.md): source-pinned modular arithmetic corroborates the Family 095 seed certificate; full real/nonliftability arguments remain unchecked. [Archived packet](https://doi.org/10.5281/zenodo.23648332).

- [Triangular-base rotation obstruction](records/family172-triangular-rotation-obstruction/README.md).
  Lean checks the rotation moments and the tensor obstruction for a centered
  isotropic base, including the equilateral case. The original exact checks
  and accepted Prove2Me solution are preserved in the [version 1.1.0 archive](https://zenodo.org/records/25087228).

- [Prove2Me formalization collection](records/prove2me-verified-collection/README.md).
  [Version 1.3.0](https://doi.org/10.5281/zenodo.25263868) covers 940 accepted targets.
  It includes 912 Lean proofs, 13 disproofs and 796 platform modules.
  Fifteen other targets have metadata only. The
  [collection DOI](https://doi.org/10.5281/zenodo.23590810) links all editions.

- [Substitution overbooking: transportation duality and expected-revenue structure](records/overbooking-expected-revenue/README.md).
  Four accepted Lean formalizations complete the transportation, service-value,
  sample-path and expected-revenue chain under the platform's uncapacitated
  virtual-class model. All four targets and fourteen platform modules reproduce;
  five invalid controls reject. Karaesmen–van Ryzin, miao, Harry_Xu, platform
  contributors and Lean/Mathlib retain specific credit. Metadata and an original
  technical note are public; a self-contained DOI archive awaits confirmation
  of legacy dependency redistribution grants.

- [Mixed-regularity relaxed Peaceman–Rachford contraction](records/relaxed-prs-mixed-regularity/README.md).
  Four complete Lean formalizations establish both regularity orientations of
  the contraction theorem and its auxiliary, decrease and distance bounds.
  The [version 1.0.0 archive](https://zenodo.org/records/23543153) includes exact proofs,
  six definitions, original community sources, full-type audits and six rejecting
  controls. Davis–Yin mathematics, vebis and Nickrobbins95 proof reuse, Bubeck
  attribution and substantial Codex assistance are explicit. Fixed-point existence
  and a uniform strict rate for arbitrary relaxation schedules are outside scope.

- [Weighted Hilbert–Schmidt least-change updates and DFP](records/quasi-newton-least-change/README.md).
  Two complete Lean formalizations characterize the unique weighted secant
  perturbation and its DFP specialization under the supplied invertible factor.
  The [version 1.0.0 archive](https://zenodo.org/records/23541281) includes exact proofs,
  three definitions, original vebis sources, full-type audits and four rejecting
  controls. Gilbert–Lemaréchal and Dennis–Moré mathematics, community proofs
  and substantial Codex assistance are separately credited. Factor existence,
  updated-operator positivity and algorithm convergence are outside this edition.

- [Exact checks, explicit homotopy and parameter restrictions for Family 199](records/family199-cocycle-interface/README.md).
  The [version1.2.0 archive](https://doi.org/10.5281/zenodo.23605758) preserves the
  cocycle and homotopy certificates and adds a written exceptional-parameter
  classification, with30 exact finite-field cases and an independent binary
  oracle. Earlier PR23 components were accepted; parameter PR25 awaits review.
  The full Auslander–Reiten counterexample remains outside scope.
  [PR23](https://github.com/piiiico/openai-math-counterexamples/pull/23), accepted after maintainer computational replay;
  [version 1.1.0](https://doi.org/10.5281/zenodo.23597123).

- [Exact weighted GCD verification of the Family 059 product relation](records/family059-gcd-relation/README.md).
  Independently verifies the complete 849-coefficient arithmetic witness by a
  different exact route, with written soundness, tests and rejecting controls.
  [PR21](https://github.com/piiiico/openai-math-counterexamples/pull/21) was accepted after maintainer AI replay;
  the topology theorem is outside scope. [Exact v1.0.0 archive](https://doi.org/10.5281/zenodo.23590947).

- [A matching repair for the ordered binary matrix construction](records/family190-matching-repair/README.md).
  Written all-depth repair and independently certified depth-one optimum four;
  source lower bound retained for unrestricted sharpness. Accepted after a maintainer AI replay. [PR16](https://github.com/piiiico/openai-math-counterexamples/pull/16), [v1.0.0 DOI](https://doi.org/10.5281/zenodo.23541166).

- [Graphon aggregates, Nash equilibria and fixed-profile perturbations](records/graphon-game-equilibrium-formalization/README.md).
  Five complete Lean formalizations of Carmona–Cooney–Graves–Laurière results,
  including aggregate and Nash existence/uniqueness under the stated contractions.
  The [version 1.0.0 archive](https://zenodo.org/records/23534943) includes accepted sources,
  two platform definitions, exact audits and seven rejecting controls. All
  92 internal files are verified; its DOI resolves. Original mathematics,
  the Parise–Ozdaglar predecessor estimate, platform contributors and Lean/Mathlib
  retain specific credit. Full equilibrium perturbation remains outside this edition.

- [Exact all-parameter algebra for the four-torus cone example](records/family342-exact-torus/README.md).
  Independent exact identities, written positivity and a direct amplitude corollary;
  OpenAI and Pico credited; accepted after a maintainer AI replay.
  [Exact v1.0.0 archive](https://doi.org/10.5281/zenodo.23532784).

- [Dual-sourcing optimal orders, regions and reliability](records/dual-sourcing-optimal-orders/README.md).
  Six complete Lean formalizations include the corrected deterministic-demand
  optimizer classification and hedge-size/region comparisons, with distinct
  hypotheses and prior platform repairs explicit. The [version 1.2.0 archive](https://zenodo.org/records/23540084)
  preserves both earlier editions. Six full targets reproduce, seven invalid
  controls reject, and all 159 packet files and three public downloads match.
  Wang, Gilland, Tomlin, platform contributors and Lean/Mathlib retain credit;
  substantial Codex assistance is disclosed. No novelty or human-review claim.
  DOI `10.5281/zenodo.23540084`. The exact-version DOI resolves.

- [House of Graphs witness ledger](records/hog-witness-ledger/README.md).
  26 byte-exact House of Graphs witnesses (saturation and Zarankiewicz), each
  accepted only when two code-independent checkers agree, with per-record
  claims and dated prior art. House of Graphs and prior work retain credit.
  [Exact v1.0.1 archive](https://doi.org/10.5281/zenodo.23633619).
  All 26 claims now have prior-art assessments; this release archives eight
  completed attribution and annotation corrections, not new graph research.

- [Small-order C6 saturation: exact values and complete minimum families](records/small-order-c6-saturation/README.md).
  Exact values through 15 vertices and the complete 24-class order-15 family,
  with independent witness checks, leaf/core and weighted-kernel evidence.
  Prior small cases and upper constructions retain specific credit.
  [Exact v6 archive](https://doi.org/10.5281/zenodo.23527267).

- [Two exact sandpile-group statistics at nine vertices](records/sandpile-nine-vertices/README.md).
  A395521(9)=76953 group types and A401195(9)=177478 graphs with cyclic group.
  All 261080 graph classes checked with two Smith algorithms and determinants;
  [exact archived version](https://doi.org/10.5281/zenodo.23528939).
  Earlier nine-vertex Jacobian censuses are credited. Human review is pending.

- [Continuum Fisher welfare counterexample](records/continuum-fisher-welfare-counterexample/README.md).
  A two-buyer Pareto-optimal allocation with positive utilities has no supporting
  integrable price. The full quantified Lean disproof, four platform definitions,
  exact audits and rejecting controls are in the [version 1.0.0 archive](https://doi.org/10.5281/zenodo.23527887).
  All 56 packet files and public downloads are verified. Gao–Kroer source and
  platform/community contributions are credited; no general claim about other
  paper results, mathematical novelty or independent human review is made.

- [Codec-controlled retrieval and fixed-build profile leakage](records/codec-controlled-retrieval/README.md).
  Conditional output laws and a reproducible implementation case study;
  submitted to PeerJ Computer Science on October 20, 2026 (151306).
  Resubmitted November 7 after the AI-disclosure correction and again December 5
  (revision 333891, receipt 2026-12-06); staff checks confirmed, external peer review and waiver approval unconfirmed. The new
  journal proof still needs archiving. Source and resume paths are indexed;
  no public evidence archive or DOI is established for this integrated version.

- [Distinct Rado numbers: partial results and reproducible certificates](records/rado-x2y-partial-proofs-and-certificates/README.md).
  Written partial proofs, scoped proof-route limitations, exact certificate
  checkers, and 236 passing focused tests. The uniform upper bound remains
  open and exact novelty is unresolved. Self-contained selected source;
  [archived version](https://doi.org/10.5281/zenodo.23497760).

- [Expert Iteration: Experiments and Lessons](records/expert-iteration-lessons/README.md).
  Pedagogical research archive with eight reconstructed comparisons and a local
  learning/search example. The compact packet passes 59 tests; broader historical
  limitations and unsuccessful controller comparisons are documented.
  [Archived version](https://doi.org/10.5281/zenodo.23526852).

- [Uniform candidate families and knapsack rounding for nested-logit assortments](records/nested-logit-knapsack-rounding/README.md).
  Four accepted Lean proofs establish a single feasible family of at most
  `(n+1)^2` assortments with a factor-two guarantee for every nonnegative parameter,
  an actual fractional-knapsack optimizer, and both rounding inequalities.
  Established Gallego–Topaloglu mathematics; shared-model, platform and
  Lean/Mathlib contributions retain specific credit. The self-contained
  [version 1.2.0 archive](https://doi.org/10.5281/zenodo.23529835) reproduces all
  four targets, rejects three invalid controls, and has 90 verified packet files.
  The global revenue theorem, running-time bound and refined uniform small-item
  family remain separate claims. The previous exact archive remains available.

- [Finite-support empirical DRO reduction](records/empirical-dro-finite-support-reduction/README.md).
  Three accepted Lean proofs identify the attainable sample-weight and
  support-weight objective sets, completing the finite-support reduction.
  Established Henry Lam mathematics; platform authors and support qualifications
  retain specific credit. The standalone [version 1.1.0 archive](https://doi.org/10.5281/zenodo.23527418)
  reproduces all three targets and includes five required platform definitions,
  rejected controls and verified public downloads. No asymptotic coverage claim.

- [Polynomial-latency selfish routing](records/selfish-routing-polynomial-latency/README.md).
  Six accepted Lean proofs complete the potential-characterization and polynomial
  cost-bound mission. Roughgarden–Tardos mathematics; mrfancypants' accepted
  existence proof and naimengye's shared definition retain specific credit.
  Metadata and canonical platform links are public. No DOI or self-contained
  public source packet yet; a legacy dependency's redistribution terms need confirmation.

- [Bayesian bandit value interpolation](records/bandit-information-relaxation-interpolation/README.md).
  Complete accepted Lean formalization, including finite-history Bayes updating,
  conditioning on other arms, all step inequalities and endpoint identities.
  Exact source, pinned reproduction and a rejecting control are public.
  Established Min–Maglaras–Moallemi mathematics;
  [archived version](https://doi.org/10.5281/zenodo.23504263).
  All three Zenodo files and the archive manifest are verified.

- [Ten-label obstruction without downward closure](records/family156-down-omission/README.md).
  A complete RUP certificate corroborates Pico's earlier omission observation;
  version 1.1.0 adds a Lean forward reduction with exact external CNF binding.
  All 46 focused tests pass. Certificate accepted; formalization review pending.
  UNSAT replay remains external. [Exact archive](https://doi.org/10.5281/zenodo.23530387).
- [Adjacent-domain disclosure from public occupancy in GBFPlus](records/gbfplus-public-occupancy-disclosure/README.md).
  Protocol-specific counterexample with written proofs, author approval, and
  reproducible finite checks. Archival preprint; no human peer review or journal
  acceptance. [Exact archived version](https://doi.org/10.5281/zenodo.23497466).

- [Pure information-sharing equilibria in competing supply chains](records/competing-supply-chain-equilibrium/README.md).
  Complete accepted Lean formalization of the three open pure-equilibrium regimes,
  ordered thresholds and strict middle-regime payoff comparison. Exact source and
  pinned reproduction evidence are public. Established Ha–Tian–Tong mathematics;
  the standalone [version 1.1.0 archive](https://doi.org/10.5281/zenodo.23527408)
  includes both platform definitions and rejected controls. Boundary cases and
  mixed equilibria are excluded; full source-paper access remains unavailable.

- [Sharp integer full-slack inequality and conditional coordinate bound](records/sidorenko-integer-full-slack/README.md).
  Written proof of the sharp integer constant 1, exact checks, and a conditional
  M ≤ 49 consequence. Upstream review remains pending; the complete dimension
  threshold is unchanged. [Archived version](https://doi.org/10.5281/zenodo.23497476).
- [Exact spectral exclusions and residual-six lemmas for degree-five Boolean candidates](records/boolean-degree-five-spectral-exclusions/README.md).
  The [version 1.4.0 archive](https://doi.org/10.5281/zenodo.23544931) retains
  earlier conditional exclusions, singleton classifications and graph locality,
  and adds derivative/disk proofs giving a conditional support-union bound of 12
  at residual defect at most 6. All 65 exact public file bodies and the new
  public tar's normal/optimized replays pass. Older premises remain explicit;
  the full Boolean application is not self-contained and the existence problem is open.
  The [version 1.5.0 archive](https://doi.org/10.5281/zenodo.23999933) adds, conditionally on
  AI-reviewed written reductions, the exclusion of every residual at most 6 instance with a
  negative-free coordinate and of the whole patterns (2,2,2,2) and (2,2,2,2,1), with 6,871 LRAT
  certificates replayed in a network-less container. Residual six is not closed; 27 of 73
  patterns remain open.

- [Coprime paths: exact thresholds, linear bounds, and reproducible
  evidence](records/computational-explorations-coprime-paths/README.md).
  Public written proof of `P_cop(9) = 17`, independently checked finite
  certificates, and an author-revised manuscript. Human mathematical review
  remains pending. Exact archived version:
  [10.5281/zenodo.23497967](https://doi.org/10.5281/zenodo.23497967).

- [Sum-free partitions and multiplicative Schur numbers](records/computational-explorations-schur-extensions/README.md).
  Existing version-2 manuscript, odd-order doubling theorem, order-49 split,
  and a freshly replayed `MS(3)=16383` lower witness. Full grid replay remains
  outside this handoff. Archived manuscript:
  [10.5281/zenodo.20634736](https://doi.org/10.5281/zenodo.20634736).

- [The 0.4993 barrier for arbitrary radial profiles in a fixed tetrahedron
  cylinder family](records/tetrahedron-fixed-axis-barrier/README.md).
  Written proof extension and exact computational certificate; accepted
  upstream. Its scope is one specified family of axes, not arbitrary
  cylinder covers. Archived version:
  [10.5281/zenodo.23495382](https://doi.org/10.5281/zenodo.23495382).

- [HARV2020 bird survey structure and source identifiability](records/harv2020-survey-structure-audit/README.md).
  Reproducible recording audit and synthetic information-loss controls; original
  source cardinality/completion remain unvalidated. Archived version:
  [10.5281/zenodo.23496031](https://doi.org/10.5281/zenodo.23496031).

- [European replication of the US geomagnetic-storm migration drop](records/geomagnetic-migration-europe-null/README.md).
  Negative result: three tests with analysis plans frozen before data download all exclude the US-sized
  reduction; plans were frozen privately, not in a public registry. Archived version:
  [10.5281/zenodo.23584188](https://doi.org/10.5281/zenodo.23584188).

- [Smooth strongly convex interpolation: Lean formalization](records/smooth-strong-convex-interpolation/README.md).
  Complete accepted formalization in the real-valued class, with exact-type and
  axiom checks, pinned reproduction and rejecting controls. Established mathematics
  by Taylor, Hendrickx and Glineur; no mathematical novelty or human peer review claimed.
  Archived version: [10.5281/zenodo.23496220](https://doi.org/10.5281/zenodo.23496220).

The [machine-readable catalog](catalog.json) locates each structured record.
The record's metadata and publication receipt distinguish proof evidence,
review, acceptance, public disclosure, and DOI deposition.

## How to read and cite these records

Use the **specific version DOI** in an individual record when citing its
findings. If a public contribution has not yet been archived, cite its exact
source commit and record version; do not borrow a DOI for earlier material.
Each record also links to the canonical source, its immutable
commit, earlier public disclosures, and any superseding version.

A DOI identifies an archived contribution. Its presence does not establish
mathematical correctness, novelty, peer review, or legal priority. Original
disclosure dates are supported by public URLs and are recorded separately
from the archive's publication date.

Corrections preserve the earlier evidence and link to a corrected version.
Failed attempts and partial results qualify when they contain useful,
verifiable evidence and their scope is explicit.

See [the publication workflow](PUBLISHING.md). The pilot establishes a
record format, not an exhaustive inventory of the author's previous work.

- [Mesh-aware tetrahedron cylinder coverage](records/family100-mesh-coverage/README.md):
  explicit coverage and area budgets for coarser or nonuniform partitions;
  written proof with exact checks, submitted for upstream review.

- [Sharp factor cap for simplex-product maxima](records/family088-simplex-product-threshold/README.md)
  ([version 1.5.0](https://doi.org/10.5281/zenodo.25263528)).
  Lean proves that every maximizing list has all parts at most 19.
  The singleton [19] attains the maximum at sum 19, so the cap is sharp.

- [Family 132 dyadic tournament labeling in Lean](records/family132-dyadic-labeling/README.md)
  ([version 1.2.0](https://doi.org/10.5281/zenodo.25262898), 2026-12-16).
  The increasing orientation attains the uniform bound for every positive
  size. The proof gives the exact palette, strict threshold and numeric cutoffs.

## Collected Zenodo and `pubs` Publications (Backfill & Cross-Index)

The entries below collect published Zenodo research preprints, papers, theses, datasets, and peer-reviewed or submitted manuscripts tracked in [`queelius/pubs`](https://github.com/queelius/pubs) (excluding fiction books, general CLI/software-only tool releases, and unpublished double-blind drafts). Duplicate historical Zenodo concept families are consolidated into one record per work.

### Empirical & observational studies

- [Solar-cycle height variations of sporadic video meteors in GMN (Cycle 25) and SonotaCo (Cycle 24)](records/gmn-solar-cycle-meteor-heights/README.md) ([`10.5281/zenodo.24890129`](https://doi.org/10.5281/zenodo.24890129); 2026-12-06): Archival preprint, Word submission file, vector figures, observer attribution roster, and reproducibility package for Solar-cycle height variations of sporadic video meteors in GMN (Cycle 25) and...

### Cognitive MRI & AI conversation networks

- [Cognitive MRI of AI Conversations: Analyzing AI Interactions through Semantic Embedding Networks](records/cognitive-mri-knowledge-networks/README.md) ([`10.1007/978-3-032-16723-1_27`](https://doi.org/10.1007/978-3-032-16723-1_27); Complex Networks & Their Applications XIV (Complex Networks 2025), Springer Studies in Computational Intelligence 1265, pp. 315-327; `pubs`: published; 2026-02-25): Analyzes human-AI interaction histories through semantic embedding networks, introducing the Cognitive MRI framework. Published as an oral paper in Complex Networks & Their Applications XIV (Springer...
- [From Episodes to Abstractions: Latent Hierarchical Memory in 1,908 AI Conversations](records/cognitive-mri-hierarchical-memory/README.md) (ISCS 2026 (Sixth International Symposium on Complex Systems), Springer Studies in Systems, Decision and Control (SSDC) Volume 709, Chapter 12; `pubs`: in press): Studies latent hierarchical memory structure across 1,908 AI conversations. Accepted for oral presentation at ISCS 2026 (2026-03-30) and in press as Chapter 12 of Springer Studies in Systems...
- [What is personal in an AI conversation history? Concept co-occurrence networks against matched controls and null models](records/cognitive-mri-hierarchical-memory-ans/README.md) (Applied Network Science (ISCS 2026 special collection, Springer Nature); `pubs`: under review): Invited extended journal article evaluating concept co-occurrence networks in personal AI conversation histories against matched controls and null models. Submitted to Applied Network Science (ISCS...

### Masked series systems & coarsening at random

- [Reliability Estimation in Series Systems: Maximum Likelihood Techniques for Right-Censored and Masked Failure Data](records/reliability-estimation-series-systems/README.md) ([`10.5281/zenodo.19021018`](https://doi.org/10.5281/zenodo.19021018); `pubs`: posted; 2026-03-14): This paper investigates maximum likelihood techniques to estimate component reliability from masked failure data in series systems. A likelihood model accounts for right-censoring and candidate sets...
- [Identifiability under imperfect coarsening: sensitivity bounds and the singleton sample complexity that restores them](records/coarsening-sensitivity/README.md) ([`10.5281/zenodo.20604315`](https://doi.org/10.5281/zenodo.20604315); `pubs`: seeking venue; 2026-06-09): Coarsening at random (the conditions C1, C2, C3) makes a latent parameter identifiable and the face-value maximum-likelihood fit consistent, but the symmetry condition C2 is the exception rather than...
- [One consistency theorem for coarsened-data maximum likelihood: a cross-domain synthesis of the coarsening-at-random framework](records/coarsening-synthesis/README.md) ([`10.5281/zenodo.20633365`](https://doi.org/10.5281/zenodo.20633365); `pubs`: retired; 2026-06-10): A recurring statistical structure appears, under different names, across reliability, single-cell and spatial genomics, differential privacy, programmatic weak supervision, and...
- [When Is Model Simplification Safe? Consequence and Detectability for Common-Shape Weibull Series Systems under Masked Data](records/weibull-series-consequence/README.md) ([`10.5281/zenodo.20701990`](https://doi.org/10.5281/zenodo.20701990); `pubs`: in preparation; 2026-06-15): A reliability engineer modeling a Weibull series system must choose between a full model with a separate shape parameter for each component and a parsimonious reduced model that assumes a common...
- [Statistical Inference for Series Systems from Masked Failure Time Data: The Exponential Case](records/expo-masked-fim/README.md) ([`10.5281/zenodo.18676571`](https://doi.org/10.5281/zenodo.18676571); 2026-02-18): We consider the problem of estimating component failure rates in series systems when observations consist of system failure times paired with partial information about the failed component. For the...
- [Masked Causes of Failure in Series Systems: A Likelihood Framework](records/masked-causes-in-series-systems/README.md) ([`10.5281/zenodo.20457290`](https://doi.org/10.5281/zenodo.20457290); 2026-05-30): We develop a distribution-agnostic likelihood framework for estimating component reliability from series system data with masked failure causes. Under three sufficient conditions on the masking...
- [Coarsening at random for spatial transcriptomics: identifiability conditions for cell-type deconvolution](records/coarsening-spatial-transcriptomics/README.md) ([`10.5281/zenodo.20422884`](https://doi.org/10.5281/zenodo.20422884); 2026-05-28): Spatial transcriptomics (ST) measures gene expression at spatial positions in tissue, but each measured 'spot' typically aggregates multiple cells of unknown type composition. Recovering...
- [Coarsening at random for differential privacy: analyst-side identifiability under privacy mechanisms](records/coarsening-differential-privacy/README.md) ([`10.5281/zenodo.20422886`](https://doi.org/10.5281/zenodo.20422886); 2026-05-28): Differential privacy (DP) releases a statistic only after a curator perturbs it with calibrated noise. An analyst who then performs statistical inference from the release faces a recovery problem...
- [Programmatic weak supervision as masked-cause inference: identifiability of label models without gold data](records/coarsening-weak-supervision/README.md) ([`10.5281/zenodo.20422889`](https://doi.org/10.5281/zenodo.20422889); 2026-05-28): Programmatic weak supervision trains classifiers from multiple noisy labeling functions (LFs) instead of hand-labeled data. Frameworks such as data programming and Snorkel fit a label model that...
- [Electronic phenotyping as coarsening at random: identifiability of clinical states from diagnosis codes](records/coarsening-electronic-phenotyping/README.md) ([`10.5281/zenodo.20422891`](https://doi.org/10.5281/zenodo.20422891); 2026-05-28): Objective: To formalize identifiability conditions for electronic phenotyping when diagnosis codes are informative of latent clinical severity, and to characterize the bias of code-only and...
- [Coarsening-at-random conditions for scRNA-seq zero inflation: a reliability-theoretic perspective](records/coarsening-scrna-zero-inflation/README.md) ([`10.5281/zenodo.20468532`](https://doi.org/10.5281/zenodo.20468532); 2026-05-30): The single-cell RNA-sequencing (scRNA-seq) community has long debated whether observed zeros reflect biological absence of expression or technical dropout. Jiang et al. (2022) formalize this as a...
- [Coarsening at random for multiple instance learning: identifiability conditions for instance-level inference](records/coarsening-multiple-instance-learning/README.md) ([`10.5281/zenodo.20502965`](https://doi.org/10.5281/zenodo.20502965); 2026-06-02): Multiple instance learning (MIL) trains on bags of instances labelled only at the bag level: a bag is positive when at least one of its instances is positive, and the instance labels are latent. We...
- [Coarsening at Random: A Small Monograph on Masked-Data Identifiability Across Domains](records/coarsening-at-random-monograph/README.md) ([`10.5281/zenodo.20755364`](https://doi.org/10.5281/zenodo.20755364); 2026-06-19): The coarsening-at-random program is a family of papers showing that several unrelated-looking data problems (reliability with masked failure causes, single-cell and spatial transcriptomics...

### Encrypted search, trapdoor computing & Bernoulli model

- [Encrypted Search: Enabling Standard Information Retrieval Techniques for Several New Secure Index Types While Preserving Confidentiality Against an Adversary With Access to Query Histories and Secure Index Contents](records/encrypted-search-thesis/README.md) ([`10.5281/zenodo.15151253`](https://doi.org/10.5281/zenodo.15151253); `pubs`: published; 2015): Encrypted Search is a way for a client to store searchable documents on untrusted systems such that the untrusted system can obliviously search the documents on the client's behalf, i.e., the...
- [A Forward (epsilon, omega) Calculus for Quantum Readout Error and the Classical Post-Processing of Measurement Outcomes](records/bernoulli-quantum-readout/README.md) ([`10.5281/zenodo.23531276`](https://doi.org/10.5281/zenodo.23531276); `pubs`: retired; 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 19. Applies known forward...
- [Error contracts for approximate relations](records/bernoulli-relations/README.md) ([`10.5281/zenodo.23531330`](https://doi.org/10.5281/zenodo.23531330); `pubs`: retired; 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 12. Separates exact relation...
- [The Entropy Ratio: Quantitative Confidentiality for Trapdoor Computing](records/maximizing-confidentiality/README.md) ([`10.5281/zenodo.20607278`](https://doi.org/10.5281/zenodo.20607278); `pubs`: in preparation; 2026-06-09): Develops the entropy ratio e = H(Q)/n as the security measure for trapdoor computing primitives in the quantitative information flow (QIF) tradition. Proves the Fannes-Audenaert bridge connecting the...
- [Estimating How Confidential Encrypted Searches Are Using Moving Average Bootstrap Method](records/estimating-es-conf-mab/README.md) ([`10.1109/CloudCom.2016.0066`](https://doi.org/10.1109/CloudCom.2016.0066); 2016 IEEE International Conference on Cloud Computing Technology and Science (CloudCom); `pubs`: published; 2016-12-12): Develops confidence intervals for encrypted-search confidentiality using a moving-average bootstrap method. Published in the proceedings of the 2016 IEEE International Conference on Cloud Computing...
- [Estimating Confidentiality of Encrypted Search Systems: A Probabilistic Framework](records/encrypted-search-confidentiality/README.md) ([`10.5281/zenodo.18364458`](https://doi.org/10.5281/zenodo.18364458); 2026-01-25): We develop a probabilistic framework for quantifying the confidentiality of encrypted search systems based on the sampling distribution of a confidentiality statistic. Using the Bootstrap method with...
- [Algebraic Cipher Types: Confidentiality Trade-offs in Type Constructors over Trapdoor Computing](records/algebraic-cipher-types/README.md) ([`10.5281/zenodo.20607285`](https://doi.org/10.5281/zenodo.20607285); 2026-06-09): A functorial framework for structured computation over trapdoor encodings. Develops cipher type constructors (sum, product, function) with explicit confidentiality trade-offs, including the...
- [Cipher Maps: A Unified Framework for Oblivious Function Approximation](records/cipher-maps/README.md) ([`10.5281/zenodo.18371022`](https://doi.org/10.5281/zenodo.18371022); 2026-01-26): Cipher Maps: A Unified Framework for Oblivious Function Approximation Initial release of the theoretical framework unifying: - Algebraic cipher types - cipher functors that lift monoids to cipher...
- [Cryptographic Perfect Hash Functions: A Theoretical Analysis on Space Efficiency and Algebraic Composition](records/cryptographic-perfect-hash-functions/README.md) ([`10.5281/zenodo.18371606`](https://doi.org/10.5281/zenodo.18371606); 2026-01-26): We analyze a theoretical perfect hash function that has three desirable properties: (1) it is a cryptographic hash function; (2) its in-place encoding obtains the theoretical lower-bound for the...
- [Cipher Rekeying via Closures](records/cipher-rekeying-via-closures/README.md) ([`10.5281/zenodo.20607283`](https://doi.org/10.5281/zenodo.20607283); 2026-06-09): Unifies cipher values, cipher maps, and cipher data structures under a single SICP-style closure-over-a-secret abstraction. Introduces the rekeying functor as a natural transformation between cipher...
- [Bernoulli sets: a model for random approximate sets](records/bernoulli-sets/README.md) ([`10.5281/zenodo.23531295`](https://doi.org/10.5281/zenodo.23531295); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapters 2, 4, 5 and 7. A probabilistic...
- [Composition of Bernoulli sets](records/bernoulli-sets-composition/README.md) ([`10.5281/zenodo.23531300`](https://doi.org/10.5281/zenodo.23531300); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 6. Error rates for complement...
- [Binary classification measures for random approximate sets](records/bernoulli-binary-classification-measures/README.md) ([`10.5281/zenodo.23531308`](https://doi.org/10.5281/zenodo.23531308); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 7. Distributions, expectations...
- [Entropy and space complexity of random approximate sets](records/bernoulli-entropy-space-complexity/README.md) ([`10.5281/zenodo.23531319`](https://doi.org/10.5281/zenodo.23531319); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 8. The joint entropy of...
- [The Bernoulli Hash Function: Optimal Bernoulli Sets and Bernoulli Maps](records/bernoulli-hash-function/README.md) ([`10.5281/zenodo.23531320`](https://doi.org/10.5281/zenodo.23531320); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 14. The Bernoulli hash function...
- [The Perfect Hash Filter: An Efficient Implementation of the Positive Bernoulli Set and Bernoulli Map](records/bernoulli-perfect-hash-filter/README.md) ([`10.5281/zenodo.23531323`](https://doi.org/10.5281/zenodo.23531323); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 15. The perfect hash filter...
- [The Algebra of the Random Approximate Map Model](records/bernoulli-maps-algebra/README.md) ([`10.5281/zenodo.23531328`](https://doi.org/10.5281/zenodo.23531328); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 9. The Bernoulli map, a...
- [The Bernoulli Model: A Probabilistic Framework for Data Structures and Types](records/bernoulli-model-data-structures/README.md) ([`10.5281/zenodo.23531335`](https://doi.org/10.5281/zenodo.23531335); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapters 1, 2, 3, 4 and 13. An overview...
- [Random approximate values over algebraic types](records/bernoulli-algebraic-types/README.md) ([`10.5281/zenodo.23531336`](https://doi.org/10.5281/zenodo.23531336); 2026-10-21): Final version (October 2026), with errata; superseded by the monograph Bernoulli Types: Two-Sided Error in Approximate Membership, Retrieval, and Computation, Chapter 13. Random approximate values...

### Combinatorics, number theory & discrete mathematics

- [Functional Graphs of Power Maps over Finite Fields: Cycle Structure, Rho-Length Anomalies, and the d-Adic Valuation](records/power-map-dynamics/README.md) ([`10.5281/zenodo.23981306`](https://doi.org/10.5281/zenodo.23981306); `pubs`: seeking venue; 2026-11-05): For prime d and primes p with d | p-1, the trees of the functional graph of x -> x^d mod p rooted at nonzero cyclic points have height h = v_d(p-1), d-1 children at the root and d children at every...
- [Three new problems from the Erdős corpus](records/three-new-problems-erdos-corpus/README.md) ([`10.5281/zenodo.18638638`](https://doi.org/10.5281/zenodo.18638638); 2026-02-14): We introduce three problems arising from a systematic study of the Erdős problem corpus: (1) density-relaxed Schur numbers DS(k,α), with a complete determination for k=2 and Lean 4 formalization; (2)...
- [Mathematical Epidemiology: Survival Analysis of 1,183 Erdos Problems](records/erdos-problems-survival-analysis/README.md) ([`10.5281/zenodo.19058655`](https://doi.org/10.5281/zenodo.19058655); 2026-03-17): First application of survival analysis to mathematical problem resolution. Dataset: 1,183 Erdos problems. Kaplan-Meier survival curve (median survival at problem 966), Cox proportional hazards (prize...
- [Coprime Ramsey Numbers: Exact Values, Structural Properties, and October 2026 Correction Packet](records/coprime-ramsey-numbers/README.md) ([`10.5281/zenodo.23433640`](https://doi.org/10.5281/zenodo.23433640); 2026-10-17): Research software for combinatorics and number theory. This snapshot repairs coprime Ramsey proof-status handling, complete-witness validation, and bounded counting, and includes independently...
- [Graph Saturation Numbers for Small Cycles and Paths: Exact Computations via SAT](records/graph-saturation-small-cycles-paths/README.md) ([`10.5281/zenodo.19210389`](https://doi.org/10.5281/zenodo.19210389); 2026-03-24): We compute exact graph saturation numbers sat(n, F) for F in {C_4, C_5, P_4, K_4} and small n using SAT-based encoding. Results include sat(n, C_4) for n=5..9, sat(n, C_5) for n=5..8, and sat(n, P_4)...
- [Davenport Constants for Rank-3 Finite Abelian Groups](records/davenport-constants-rank3/README.md) ([`10.5281/zenodo.19211134`](https://doi.org/10.5281/zenodo.19211134); 2026-03-24): We compute the Davenport constant D(G) for nine rank-3 finite abelian groups by branch-and-bound search with bitmask memoization. Key values include D(Z_4^3)=10, D(Z_3 x Z_3 x Z_6)=10, and D(Z_2 x...
- [Distinct-Variable Rado Numbers for x+y=kz: Computation, Closed-Form Formula, and Complete Proof](records/rado-numbers-x-plus-y-eq-kz/README.md) ([`10.5281/zenodo.19372727`](https://doi.org/10.5281/zenodo.19372727); 2026-04-01): We determine the 2-color Rado numbers for the equation x+y=kz with distinct variables. Using SAT solvers, we compute R(x+y=kz, 2; distinct) for k=1,...,500. The values are sporadic for k<=7, but for...
- [Distinct-Variable Rado Numbers Across Multiple Equation Families](records/rado-multiple-equation-families/README.md) ([`10.5281/zenodo.20636179`](https://doi.org/10.5281/zenodo.20636179); 2026-06-10): Version 2 (June 10, 2026): corrected edition. Seven table entries in v1 were corrupted (x+2y=kz at k=25,33,47 and x+y+z=kw at k=16,19,20,22) and contradicted the conjectures stated beside them. All...
- [The Perfect Square Law for Distinct-Variable Rado Numbers: R(x + by = bz, 2; distinct) = b^2](records/rado-perfect-square-law/README.md) ([`10.5281/zenodo.20636185`](https://doi.org/10.5281/zenodo.20636185); 2026-06-10): Version 3 (June 10, 2026): the manuscript prepared for journal submission, after an adversarial verification pass that confirmed every lemma, forcing triple, and case of the proof. Changes vs v2: the...
- [De Morgan Formula Size Catalogs for Small Boolean Functions](records/de-morgan-formula-size-catalogs/README.md) ([`10.5281/zenodo.20636170`](https://doi.org/10.5281/zenodo.20636170); 2026-06-10): Version 2 (June 10, 2026): corrected edition. The v1 distribution tables for n=3 and n=4 were erroneous (the n=4 table did not sum to 65,536); both are replaced with the machine-verified...
- [A Complete Catalog of Boolean Function Complexity Measures for n = 5 Variables](records/boolean-complexity-measures-n5/README.md) ([`10.5281/zenodo.20636176`](https://doi.org/10.5281/zenodo.20636176); 2026-06-10): Version 2 (June 10, 2026): corrected edition. The v1 inequality chain asserted D <= deg^2 <= bs^3, which is not established (and the last link is refuted by the catalog itself); the correct chain s...
- [Seven New Zarankiewicz Numbers z(m,n;3,4)](records/zarankiewicz-numbers-k34/README.md) ([`10.5281/zenodo.20636180`](https://doi.org/10.5281/zenodo.20636180); 2026-06-10): Version 2 (June 10, 2026): expanded and corrected edition. Now covers all seven new K_{3,4} values: z(9,10)=60, z(9,11)=66, z(10,10)=66 (partition decomposition) and z(10,11)=72, z(10,12)=78...
- [Joint distributions of knot invariants for prime knots through 11 crossings](records/knot-invariants-joint-distributions/README.md) ([`10.5281/zenodo.20057589`](https://doi.org/10.5281/zenodo.20057589); 2026-05-06): A reproducible catalog of joint invariants for prime knots through 11 crossings, computed via spherogram and numpy. Per-knot invariants: crossing number, three-genus, signature, determinant, tau...
- [Filtrations and Orbit Dynamics: A Unified Mean Rho-Length Theorem](records/unified-orbit-dynamics/README.md) ([`10.5281/zenodo.23981315`](https://doi.org/10.5281/zenodo.23981315); 2026-11-05): For an endomorphism of a finite abelian group with Fitting decomposition into a nilpotent summand A (of order greater than one, nilpotency index D, kernel sizes N_k) and a bijective summand, the mean...

### AI, logic programming & machine learning

- [Compression Enables Generalization: Wake-Sleep Cycles for Logic Programming with LLM Integration](records/compression-enables-generalization-dreamlog/README.md) ([`10.5281/zenodo.20617575`](https://doi.org/10.5281/zenodo.20617575); 2026-04-09): Knowledge bases in logic programming grow through fact accumulation but do not learn. We present DreamLog, a system that compresses its knowledge base through wake-sleep cycles, discovering rules...

### Cybersecurity & systems

- [Preventing Ransomware Damages using In-Operation Off-Site Backup to Achieve a 10^-8 False-Negative Miss-Detection Rate](records/ransomware-icci2025/README.md) (IEEE International Conference on Computer and Information (ICCI) 2025; `pubs`: published; 2025-01-01): Proposes an in-operation off-site backup architecture targeting a 10^-8 false-negative miss-detection rate to prevent ransomware damages. Published at IEEE ICCI 2025 (Hiroshi Fujinoki first author...
