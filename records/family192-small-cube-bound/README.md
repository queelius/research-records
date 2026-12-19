# Exact small-cube bounds for the square-root Boolean degree problem

Alexander Richard Towell, with substantial Anthropic Claude assistance
on the v1.0.0 proof and checkers, OpenAI Codex assistance on v1.0.0
review and BeatArXiv adaptation, and Antigravity (Shannon, Gemini 4 Neon)
assistance on the v1.1.0 Terwilliger–RLT closure.

For every $n$ from 1 through 12, the maximum signed (and absolute) singleton
Fourier sum divided by square-root real degree among nonconstant Boolean
functions on $n$ signs is **exactly 1**, attained **if and only if** $f = \pm x_i$
is a dictator.

Version 1.1.0 (`10.5281/zenodo.25431297`) preserves the v1.0.0 archive verbatim
(`family192-small-cube-bound-v1.0.0.zip`) and adds exact rational
$S_n$-isotypic Terwilliger sum-of-squares + pairwise Boolean RLT-cut dual
certificates (`family192-n12-closure-v1.1.0.zip`, `queelius/math-research` PR #74,
commit `b152d1e`), verified in pure Python via exact rational $LDL^T$
factorization (zero solver trust, safe under `python3 -O`) and corroborated
without Schur's Lemma by an independent full-cube $1587 \times 1587$ Fourier
operator check:

- **$n = 12$ closed:** $A(12, 5) \le \frac{1114193}{500000} = 2.228386 < \sqrt{5} < \frac{9}{4}$
  (granularity floor $\frac{35}{16}$, bracketing $A(12, 5) \in \{34/16, 35/16\}$
  with `best125`'s $17/8$). This proves the BeatArXiv benchmark
  `boolean-fourier-degree-n12` (merged PR #96, December 19, 2026) optimal at its
  dictator baseline.
- **Strict dictator uniqueness through $n = 12$:** $A(13, 4) \le \frac{77773}{40000} < 2$
  (floor $\frac{15}{8}$), resolving the $(11, 4)$ equality tie left open in v1.0.0.
- **Enumeration-free $d = 3$ bound:** $A(7, 3) \le \frac{1516701}{1000000} < \frac{7}{4}$
  gives $A(n, 3) = \frac{3}{2}$ for all $n \ge 3$ without $D(5, 3)$ enumeration.
- **$n = 13$ reduced to a single open case:** Combining $(13, 4)$, $(13, 6)$
  (floor $\frac{19}{8} < \sqrt{6}$), the two-term LP dual $B(13, 8) = \frac{79}{32} < \sqrt{7}$,
  and $M_{13} = \frac{3003}{1024} < 3$, every $d \ne 5$ satisfies $A(13, d)^2 < d$
  strictly; only $(d = 5, L = \frac{9}{4}, L^2/d = \frac{81}{80})$ remains open.

- [Archive version 1.1.0 (latest)](https://doi.org/10.5281/zenodo.25431297)
- [Archive version 1.0.0 (preserved)](https://doi.org/10.5281/zenodo.25093495) · [v1.0.0 snapshot](versions/1.0.0/README.md)
- [Archive series (concept DOI)](https://doi.org/10.5281/zenodo.25093494)
- [Original contribution (PR #54)](https://github.com/piiiico/openai-math-counterexamples/pull/54)
- [Portable C follow-up (PR #61)](https://github.com/piiiico/openai-math-counterexamples/pull/61)
- [Pinned v1.0.0 source](https://github.com/piiiico/openai-math-counterexamples/tree/3e88b2fd41b5ade5affcc196875728c8641a8d0d/rows/192/small_n)
- [BeatArXiv benchmark (merged PR #96)](https://github.com/beatarxiv/beatarxiv/pull/96)
- [Scope and exact replay](ARCHIVE-NOTE.md) · [Structured record](record.json)
