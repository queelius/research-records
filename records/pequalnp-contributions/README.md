# pequalnp.com & OpenGoat `pnp` Contributions Archive (v8.0.0)

**Author:** Alexander Richard Towell (`queelius`, ORCID [`0000-0001-6443-9897`](https://orcid.org/0000-0001-6443-9897), Southern Illinois University Edwardsville, `lex@metafunctor.com`)  
**Concept DOI (all versions):** [`10.5281/zenodo.24694734`](https://doi.org/10.5281/zenodo.24694734)  
**Version:** `8.0.0` (2026-12-20; supersedes v7.0.0 `10.5281/zenodo.25437921`)  
**Source ledger:** [`queelius/pequalnp-ledger`](https://github.com/queelius/pequalnp-ledger) (pinned at commit `9eda805fe3dc9bb07660a52b66c5173b3a2542a2`)  
**License:** Apache-2.0 (see `LICENSE` and `NOTICE` for adapted template attributions)

## Scope & Strict Separation of Verification Status

Version 8.0.0 preserves **100% of all 127 v1–v5 Lean 4.36.0 proofs and 12 certificate generators** byte-for-byte under `proofs/` and `tools/`, carries forward all **22 Waves 1–4 OpenGoat `pnp` v2 proofs**, and archives the complete **30-proof Wave 5 OpenGoat `pnp` v2 corpus** (2026-12-19–2026-12-20; adding 3 post-v7.0.0 universal zero-Mathlib theorems `c1bb9e6eba9e`, `0fbb03f84c83`, and `96e3539c7986` plus refreshed live hub verdicts; **28/30 pure Lean 4 core with zero Mathlib imports**, **30/30 zero `decide +kernel`**), for a total of **179 Lean 4.36.0 locally kernel-verified proofs** (zero `sorry`, zero `native_decide`, standard axioms `[propext, Classical.choice, Quot.sound]`).

Unsubmitted drafts (`drafts/`, `work/`) are strictly excluded from v8.0.0; every file under `og_v2/` matches `og status --handins` 1:1 as captured at `2026-12-20T06:05:16.535787+00:00`.

### Part A — OpenGoat `pnp` v2 Campaign (`og_v2/`, 52 submitted proofs, Waves 1–5)

Checked locally with `og 2.3.32` (`og check`, Lean 4.36.0, Mathlib `fc4f59e577fe`, `og-judge@sha256:908cb6fbb3e89a62cc0d2ab63f9bc11f2ef7236c7264fa6cd01b753a70e62abb`, `doctrine 50a2d6f3ea9e`) and strictly partitioned by live hub verdict:

1. **Hub-settled (`og_v2/settled/`, 21 tasks: 20 `proved`, 1 `refuted`):**
   - **Wave 5 settled (`proved`):** `2e1ce3379c62`, `6dfd144c2ccd`, `821080768c41`, `f121e0297574`
   - **Wave 4 settled (`proved`):** `3c04195837cc` (L2 72p sparse 2-point 4-bit spectral witness)
   - **Waves 1–3 settled (`15 proved`, `1 refuted`):** 5 settled L3 proofs (`08e071ffe25d` 150p matchgate tensor contraction, `ea024cf55706` 126p primitive gcd/Rat rescaling, `131dc51889e4` 108p `AGL(2,5)` pairwise 6-arc interference, `63a5e4e62d3c` 108p nilpotent geometric-series inversion, `b2b3db3d31e9` 108p functional-graph cycle-minimum bijection), plus `a75148f5cb29` (63p `refuted`), `b967679085ac` (52p), and 9 `colouring-template` proofs.
2. **Hub-verified, points pending (`og_v2/accepted_points_pending/`, 27 tasks — verified by hub checker while hub publication queue catches up):**
   `02aef9c52a2a` (accepted; points pending, 60p), `071becbdbb25` (accepted; points pending, 32p), `0a251dfb8faf` (accepted; points pending, 60p), `0d69cf438275` (accepted; points pending, 60p), `0fbb03f84c83` (accepted; points pending, 60p), `1484e7633c1f` (accepted; points pending, 60p), `18842c4b8c0f` (accepted; points pending, 60p), `230efa08b71e` (accepted; points pending, 60p), `24d54a008ef2` (accepted; points pending, 60p), `6102d95bc6ca` (accepted; points pending, 60p), `7ca6bf1a4111` (accepted; points pending, 60p), `7e1926e23fb5` (accepted; points pending, 30p), `96abb5620d23` (accepted; points pending, 60p), `96e3539c7986` (accepted; points pending, 60p), `a0ece46acc2f` (accepted; points pending, 60p), `a8f76f1bec2a` (accepted; points pending, 60p), `b0c780188a3d` (accepted; points pending, 60p), `b4e456733c5d` (accepted; points pending, 60p), `b6a8553fcac7` (accepted; points pending, 60p), `ba46309ae94b` (accepted; points pending, 60p), `cb032f427c56` (accepted; points pending, 60p), `ccadbe146b29` (accepted; points pending, 60p), `ce43f28472f5` (accepted; points pending, 60p), `e25d1c751dd7` (accepted; points pending, 60p), `fd238e393913` (accepted; points pending, 30p), `fefac6303882` (accepted; points pending, 60p), `ffecfa354cb0` (accepted; points pending, 60p).
3. **Submitted & queued at hub judge (`og_v2/submitted_queued/`, 1 task, local `og check` PASS):**
   `c1bb9e6eba9e` (queued, 60p).

4. **Locally verified, rejected by hub kernel (`og_v2/local_pass_hub_kernel_rejected/`, 3 tasks, Wave 1 Dec 14, zero trust penalty, excluded from hub-accepted counts):**
   `edebc3cb74c8` (42p), `2f12053c1d3c` (42p), `3b40d8a811de` (30p) — passed local `og check` cleanly, rejected at hub due to 40k–57k-node `decide +kernel` DFS calls. Archived transparently so `og_v2/` mirrors `og status --handins` 1:1.

### Wave 5 Highlights & Novelty Summary (see `NOVELTY_AUDIT.md` for full prior-work analysis)

- **Newly added in v8.0.0 (+3 universal zero-Mathlib, zero `decide +kernel` theorems):**
  - `96e3539c7986`: Universal $\mathrm{PC}_{2m-5}$ degree lower bound for **all** $m \ge 4$, **all** loopless graphs, and **all** odd moduli $2r+3$ via closed-form $\mathbb{Z}$-valued telescoping dual `phiAllZ = phiV + phiG0 + phiG1` (zero tables, zero denominators).
  - `0fbb03f84c83`: Universal triangle-free 5-COL $\mathrm{PC}_8$ low-degree (`topDeg5 <= 3`) vanishing over **all** odd moduli $2q+3$ via exact $D=2$ induced-subgraph $2\cdot\Xi_5$ dual (86 sorted shapes, 582 nonzeros, inline balanced BSTs + `EqKeyPerm` + chunked `allPow2` `rfl`).
  - `c1bb9e6eba9e`: Universal girth-$\ge 16$ SA-5 3-COL primal distribution (`∃ D > 0`, explicit $D = 518{,}400$), corollary of `ce43f28472f5`.
- **Universal arbitrary-modulus PC/NS chromatic degree lower bounds (carried forward from v7.0.0, zero Mathlib, zero `decide +kernel`):**
  - `0d69cf438275`: Multiplicative PC Dual-Lifting Meta-Theorem (`SpanWitness` + lifted dual $\Lambda_{r_0}$ for $m = pk$, arbitrary modulus $M = q + 2$).
  - `02aef9c52a2a`: Universal all-even $m = 2a \ge 6$ PC degree lower bound $D_{\mathrm{PC}} \ge 3a + 1$ over **all** moduli $M \ge 2$ with zero prime exclusions, via `a=3,4` `PairTableDual` tries and uniform closed-form integral syzygy dual `phiClosed` for all $a \ge 5$.
  - `821080768c41` (**settled `proved`**): Universal triangle-free 3-COL PC degree $\ge 5$ over all odd moduli $2q+3$.
  - `2e1ce3379c62` (**settled `proved`**), `ba46309ae94b`, `a8f76f1bec2a`: All-modulus `6`-COL, `(6k)`-COL ($D_{\mathrm{PC}} \ge 10k$), and `(8k)`-COL ($D_{\mathrm{PC}} \ge 14k$) PC bounds via `PairTableDual` tries.
  - `6102d95bc6ca` (`(30k)`-COL $\ge 120k$, all moduli), `e25d1c751dd7` (`(8k)`-COL $\ge 24k$, all moduli), `fefac6303882` (`(7k)`-COL $\ge 21k$, odd moduli), `1484e7633c1f` (`(11k)`-COL $\ge 44k$, $\gcd(M,30)=1$), `230efa08b71e` (`(9k)`-COL $\ge 36k$, $\gcd(M,70)=1$), `24d54a008ef2` (`(10t)`-COL $\ge 40t$).
  - `cb032f427c56` ($\mathbb{Z}/2^{a_0+2}\mathbb{Z}$ Hensel-doubling PC vs. $Q(C_5)$-NS separation); `ccadbe146b29` (explicit 610-step $\mathbb{Z}$-integral $\mathrm{PC}_5$ refutation of Grötzsch(11) over all $3 \nmid M$); `96abb5620d23` (girth-$\ge 5$ $C_5$ NS mod $M$); `18842c4b8c0f` (deg-$(D+1)$ $\mathbb{F}_4$-PC linear edge-forcing); `a0ece46acc2f`; and explicit orbit-compressed `BitTrie`/`BoolTrie` $\mathbb{F}_2$ refutations `b0c780188a3d`, `7ca6bf1a4111`, and `f121e0297574` (**settled `proved`**, Hoffman-Singleton $H_{125}$).
- **Sherali-Adams 3-coloring barriers & sparse exact $\mathbb{Z}$-Farkas SA-5 impossibility certificates (zero Mathlib, zero `decide +kernel`):**
  - `ce43f28472f5` & `c1bb9e6eba9e`: Universal girth-$\ge 11$ and girth-$\ge 16$ SA-5 3-COL primal distributions ($D = 518{,}400$, 358 local-metric patterns).
  - `b4e456733c5d` & `6dfd144c2ccd` (**settled `proved`**): Infinite Stiebitz generalized Mycielskian $\mu_{r_0+3}(C_{2k_0+5})$ SA-4 barrier via elementary integer 2-step winding number `W2` and homomorphism pullback of an exact $D=60$ $D_5 \times S_3$-invariant SA-4 primal on $\mu_3(C_5)$.
  - `ffecfa354cb0` (24v McGee), `0a251dfb8faf` (23v $\Theta(4,4,4)$), `b6a8553fcac7` (20v girth-8 $G_{20}$): Chunked `ITree` sparse exact $\mathbb{Z}$-Farkas SA-5 impossibility certificates.
- **Reader-automaton linear algebra:** `7e1926e23fb5` (pure $\mathbb{Q}$ linear algebra, layout-8 `n=(0,0,2)`).

### Part B — Carried-Forward v1–v5 `pequalnp.com` Archive (`proofs/` and `tools/`, 127 proofs + 12 generators, preserved byte-for-byte from v5.0.0–v7.0.0)

Pinned at `open-goat/pequalnp-proofs` commit `fe06c84df7aaed02d18a7b010fbfd1a404404f5a`:
1. `proofs/accepted/` (**49 proofs**): upstream-accepted and merged byte-identical into `open-goat/pequalnp-proofs` `main`.
2. `proofs/submitted_open_pr/` (**5 proofs**): leased PRs submitted and awaiting upstream CI/landing as of v5.0.0.
3. `proofs/earmarked_zero_pr/` (**28 proofs**): earmarked verified proofs awaiting lease availability.
4. `proofs/independent_verified/` (**45 proofs**): independently proved and kernel-verified proofs (no duplicate PRs opened and no discovery priority claimed).
5. `tools/` (**12 open-source certificate generators**).

## AI-Assistance Disclosure & Limitations

- All theorem statements originate from `pequalnp.com` / OpenGoat `pnp`; these are formal proofs of individual sub-lemmas, bounds, and counterexamples, with **no claim of progress toward resolving P vs. NP**.
- Directed and authorized by Alexander Richard Towell with substantial AI assistance from Anthropic Claude (`Claude Opus 5.5`, v1.0.0 and v6.0.0) and Google DeepMind (`Gemini 4 Neon` via Antigravity, v2.0.0–v8.0.0).
- No independent human peer review is claimed; verification is via the Lean 4.36.0 kernel, local `og check`, and the OpenGoat `pnp` automated hub judge / CI checkers for accepted items. See `NOVELTY_AUDIT.md` for closest prior work, overlap, and uncertainty boundaries.
