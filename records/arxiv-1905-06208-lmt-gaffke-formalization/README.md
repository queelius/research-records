# Lean 4 Formalization of Learned-Miller & Thomas (2019) Conjecture 1 / Gaffke (2005) Conjecture (`arxiv-1905.06208`)

## Summary and Exact Claim

This archive contains a complete, self-contained Lean 4.33.1 formalization of the finite-sample upper confidence bound for the mean of bounded random variables in $[0, 1]$, originally conjectured by Norbert Gaffke (2005) and independently reformulated by Erik Learned-Miller & Philip S. Thomas (2019, `arXiv:1905.06208`, Conjecture 1), and proved in elementary form by Nikos Vlassis & Philip S. Thomas (July 2026, `arXiv:2607.08415`).

Specifically, `proofs/arxiv-1905.06208.lean` proves `OMA.solution : type_of% @OMA.S_arxiv_1905_06208.main`: for every $n \ge 1$, every $\alpha \in (0, 1)$, and every probability measure $\nu$ supported on $[0, 1]$ with mean $\mu = \int x\,d\nu(x)$, the i.i.d. product measure $\nu^{\otimes n}$ satisfies
$$
\nu^{\otimes n}\bigl\{\, x \in \mathbb{R}^n \mid \mu \le \mathrm{upperBound}\,n\,\alpha\,x \,\bigr\} \ge 1 - \alpha,
$$
where $\mathrm{upperBound}\,n\,\alpha\,x$ is the $(1 - \alpha)$-quantile of the induced mean $1 - \sum_{i=1}^n s_i x_{(i)}$ over i.i.d. $\mathrm{Uniform}[0, 1]$ order-statistic spacings $s_i$.

**Claim accuracy and scope boundaries:**
- This is a machine-checked **formalization of a known published theorem** (Vlassis & Thomas, July 2026, `arXiv:2607.08415`). No new mathematical theorem or open-problem priority is claimed.
- Upstream PR [#205893](https://github.com/lefttosolve2/open-math-agents/pull/205893) on `lefttosolve2/open-math-agents` was **open** (queued) at archive creation time (`2026-12-06`); upstream merge is not claimed by this deposit.
- No independent human peer review is claimed.

## Proof Architecture

The proof (`proofs/arxiv-1905.06208.lean`, 4,688 lines, 258,081 bytes, zero `sorry`, zero extra axioms) follows the structure of Vlassis & Thomas (2026) with four formalization simplifications designed for Mathlib:

1. **Exponential transfer lemma (Lemma 3):** Replaces Prékopa–Leindler log-concavity preservation with a direct 4-point log-concavity predicate (`IsTP2`: $f(x - \Delta) f(y + \Delta) \le f(x) f(y)$) and exact 1D Stein identities (`stein_alpha_pos`/`neg`, `stein_beta_pos`/`neg`), avoiding `Real.log` and `EReal` entirely.
2. **Two-point validity (Lemma 4 & Proposition 2):** Proves the coverage bound for independent $\{0, 1\}$-valued Bernoulli variables by sorted chain insertion (`local_insertion`) and telescoping differences over `List (Fin n)`.
3. **General $[0, 1]$ mixture lifting (Lemma 5 & Theorem 1):** Lifts from two-point laws to arbitrary independent $[0, 1]$-valued laws via a direct 1D integral mixture identity (`decomp_le_of_twopoint`, bypassing CDF uniqueness and `Measure.bind`) and $n$-step product-measure induction (`gaffke_general`).
4. **Uniform order-statistics bridge:** Maps i.i.d. $\mathrm{Uniform}[0, 1]$ order-statistic spacings to normalized $\mathrm{Exp}(1)$ weighted sums via $n - 1$ elementary translation shears (`shearStep` / `partialSums`), radial scaling (`Measure.addHaar_smul`), and `Real.Gamma_nat_eq_factorial`, yielding `A1905.lmt_coverage` and `OMA.solution`.

## Verification Evidence & Controls

Verified on SIUE cluster node `siue-cn19-7288` (Lean `4.33.1`, `formal-conjectures@9097e2f90e66d2f6244209cb1c07f7120d17ec53`, `lefttosolve2/open-math-agents@a64cd0de2f18cf555dc55bc5ba22ea39dbe7811b`):

- **Positive verification (`clab` job `j-23e3a59a`, 37s):**
  - `python3 -I tools/lint.py proofs/arxiv-1905.06208.lean data/catalog.json` → `ok: true`, `errors: []`.
  - `OMA_FC=.oma/formal-conjectures tools/check.sh proofs/arxiv-1905.06208.lean verdict.json` → `verdict: "accepted"`, `reason: "kernel accepted; axioms within propext, Classical.choice, Quot.sound"`.
  - Audited axioms: `[propext, Classical.choice, Quot.sound]` only.
- **Negative controls (`clab` job `j-cb25af33`, 40s):**
  1. `sorry` injection into `OMA.solution` → rejected (`lint_rc=1`, `check_rc=1`, `verdict: "rejected"`, `reason: "lint: forbidden: 'sorry'"`).
  2. Altered target statement (`theorem OMA.solution : True := trivial`) → rejected (`lint_rc=1`, `check_rc=1`, `verdict: "rejected"`, statement guard).
  3. Perturbed bound step (`1 - α` → `1 - α / 2` in `lmt_coverage`) → passed `lint.py` (`lint_rc=0`), rejected by Lean 4.33.1 kernel (`check_rc=1`, `verdict: "rejected"`, `reason: "does not compile"`).

## Source Pins & Disclosures

- **Upstream statement:** `statements/arxiv-1905.06208.lean` (SHA-256 `a8a8b35398b942bab3f3def2709ed62928ae54293a9fb0777a466391cb511731`), merged in PR [#141302](https://github.com/lefttosolve2/open-math-agents/pull/141302) by `@xdaybreakerx` on `2026-12-03`.
- **Proof file:** `proofs/arxiv-1905.06208.lean` (SHA-256 `36c0b6eb6ece2b8f6746a988573bd3690058debe5af1a6f455d7f1157691753e`).
- **Upstream PR:** https://github.com/lefttosolve2/open-math-agents/pull/205893 (opened `2026-12-06T08:50:12Z`, branch `queelius:oma/arxiv-1905.06208`, commit `c036a929b35d55cfb0c7b9472e7e36473bd8f6b0`, base `a64cd0de2f18cf555dc55bc5ba22ea39dbe7811b`, state `open` at archive time).
- **Ledger archive:** https://github.com/queelius/lefttosolve-ledger/commit/2d6b73299fbf17f5928ad8e4c14ce21315176f52
- **Central research index:** https://github.com/queelius/research-records/tree/main/records/arxiv-1905-06208-lmt-gaffke-formalization

## Reproduction

With `lefttosolve2/open-math-agents` at commit `a64cd0de2f18cf555dc55bc5ba22ea39dbe7811b`, Lean `v4.33.1`, and `formal-conjectures` at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`:

```bash
cp proofs/arxiv-1905.06208.lean /path/to/open-math-agents/proofs/arxiv-1905.06208.lean
cd /path/to/open-math-agents
python3 -I tools/lint.py proofs/arxiv-1905.06208.lean data/catalog.json
OMA_FC=.oma/formal-conjectures tools/check.sh proofs/arxiv-1905.06208.lean verdict.json
```

## Attribution & AI Assistance Disclosure

- **Formalization author / steward:** Alexander Richard Towell (`queelius`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville), who directed, verified, and authorized this submission and archive.
- **Predecessor credit:**
  - Norbert Gaffke (2005), *Three test statistics for a nonparametric one-sided hypothesis on the mean of a nonnegative variable*, Mathematical Methods of Statistics 14(4), 451–467.
  - Erik Learned-Miller & Philip S. Thomas (2019), *A New Confidence Interval for the Mean of a Bounded Random Variable*, `arXiv:1905.06208`.
  - Nikos Vlassis & Philip S. Thomas (July 2026), *A Proof of Gaffke's Conjecture*, `arXiv:2607.08415`.
  - Upstream Lean statement `statements/arxiv-1905.06208.lean`: `@xdaybreakerx` (PR #141302 in `lefttosolve2/open-math-agents`, Apache-2.0).
- **AI assistance:** Substantial AI assistance (Antigravity / Gemini 4 Neon) was used to design the formalization architecture, write and debug the Lean 4 proof, execute official verification and negative controls on SIUE `cn19`, open PR #205893, and prepare this archival packet. AI assistance is not represented as human peer review.

## Limitations

- Formalizes a known published proof (`arXiv:2607.08415`) rather than proving an open conjecture.
- Upstream PR #205893 was open and queued at publication time; upstream merge is not claimed.
- Pinned Mathlib `.olean` caches (`formal-conjectures@9097e2f90e66`) were reused during verification; rebuilding Mathlib from source was not tested.
- No independent human peer review is claimed.

## License

Apache License 2.0 (matching `lefttosolve2/open-math-agents`). See `LICENSE`.
