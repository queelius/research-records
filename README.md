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

- [Hales-Jewett colourings](records/hales-jewett-rabung-lower-bounds/README.md)
  now give HJ(8,3) ≥ 144,074. [Version 2](https://doi.org/10.5281/zenodo.25106890)
  includes 18 certificates and identifies a stronger prior consequence for (6,4).

- [A 392-word constant-weight code](records/constant-weight-code-28-10-12/README.md)
  improves the 390-word construction for A(28,10,12). The
  [archive](https://doi.org/10.5281/zenodo.25106892) reconstructs the code from six orbits.

- [A 133-bit cyclic covering sequence](records/binary-cyclic-covering-sequence-10-1/README.md)
  covers all ten-bit targets within distance one. The
  [archive](https://doi.org/10.5281/zenodo.25106894) checks every window and every single deletion.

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

- [pequalnp.com contributions](records/pequalnp-contributions/README.md): 50 Lean 4.36.0 kernel-verified circuit-complexity, pebble-game, and matching-gadget proofs plus open-source certificate generators (`censusgen`, `exactgen`, `mono7gen`) and fresh replay evidence (8 upstream-merged proofs, 2 reserved open PRs, 7 zero-PR uncontested proofs, 33 independent verifications). [Version 3.0.0](https://doi.org/10.5281/zenodo.24888653).

- [What masked failures can still tell you](records/masked-exponential-total-rate/README.md): an existing exponential total-rate result with a source-pinned reproduction, selection and identification controls, and explicit maintenance scope. [Paper and companion, v0.2.1](https://doi.org/10.5281/zenodo.24250929).

- [Checked characteristic-five connector exclusion](records/connector-c5-proof-certificate/README.md): independent certificate evidence for an existing result; written bridge, DRAT and corrected LRAT replay. [Version 0.1.0](https://doi.org/10.5281/zenodo.23777615).

- [Finite sampling total variation](records/sampling-one-pair-total-variation/README.md): Lean proofs of the exact one-pair identity and general repeated-population bound with strictness. [Version 1.1.0](https://doi.org/10.5281/zenodo.23833164); the original version remains archived.

- [Independent finite Hankel seed verification](records/family095-hankel-seed-certificate/README.md): source-pinned modular arithmetic corroborates the Family 095 seed certificate; full real/nonliftability arguments remain unchecked. [Archived packet](https://doi.org/10.5281/zenodo.23648332).

- [Triangular-base rotation obstruction](records/family172-triangular-rotation-obstruction/README.md).
  Lean checks the rotation moments and the tensor obstruction for a centered
  isotropic base, including the equilateral case. The original exact checks
  and accepted Prove2Me solution are preserved in the [version 1.1.0 archive](https://zenodo.org/records/25087228).

- [Prove2Me formalization collection](records/prove2me-verified-collection/README.md).
  [Version 1.1.0](https://doi.org/10.5281/zenodo.23606989) preserves 354 complete accepted
  proof/evidence packets, 3 metadata-only targets and 267 freshly compiled platform
  modules. All public downloads and 3,034 internal files verified. The collection
  [concept DOI](https://doi.org/10.5281/zenodo.23590810) supports later snapshots; existing
  focused DOI families retain their identities. The record also highlights the
  later accepted Moreau consistency theorem, with DOI inclusion explicitly pending.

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
