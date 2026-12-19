# Exact small-cube bounds for the square-root Boolean degree problem (v1.1.0)

Alexander Richard Towell, with substantial Anthropic Claude assistance on v1.0.0
(n <= 11 audit and independent C/Python checkers), OpenAI Codex assistance on
v1.0.0 review/BeatArXiv adaptation, and Antigravity (Shannon, Gemini 4 Neon)
assistance on v1.1.0 (Terwilliger-RLT exact rational certificates closing n = 12
and reducing n = 13). [Version citation](https://doi.org/10.5281/zenodo.25431297) ·
[Concept series](https://doi.org/10.5281/zenodo.25093494)

## What is new in v1.1.0

Version 1.1.0 preserves the v1.0.0 archive (`family192-small-cube-bound-v1.0.0.zip`,
unchanged byte for byte) and adds `family192-n12-closure-v1.1.0.zip`
(`queelius/math-research` PR #74, commit `b152d1ecb48259dfe0fd35e14b3a78d6b4863d60`),
which closes the previously open 12-variable case and settles BeatArXiv benchmark
`boolean-fourier-degree-n12` (PR #96, merged 2026-12-19) at the dictator baseline:

1. **Complete n <= 12 closure and strict dictator uniqueness (Theorem 1):**
   For every 1 <= n <= 12 and every nonconstant Boolean function
   f : {-1, 1}^n -> {-1, 1}, sum_i |fhat({i})| <= sqrt(deg f), with equality
   if and only if f = +-x_i is a dictator. Exact rational S_n-isotypic
   Terwilliger sum-of-squares + pairwise Boolean RLT-cut dual certificates
   (verified by pure-Python exact rational LDL^T factorization with zero solver
   trust) establish:
   - A(12, 5) <= 1114193/500000 = 2.228386 < sqrt(5) < 9/4 (granularity floor
     35/16; together with `best125.json`'s 17/8, A(12, 5) in {34/16, 35/16}).
   - A(13, 4) <= 77773/40000 = 1.944325 < 2 (floor 15/8 < 2), closing strict
     uniqueness at (11, 4), (12, 4), and (13, 4).
   - A(7, 3) <= 1516701/1000000 < 7/4 (floor 3/2), giving A(n, 3) = 3/2 for all
     n >= 3 by averaging without enumerating D(5, 3).
2. **Reduction of n = 13 to a single open case (Theorem 2):**
   Combining A(13, 4) <= 15/8, A(13, 6) <= 2404101/1000000 (floor 19/8 < sqrt(6)),
   the two-term LP dual B(13, 8) = 79/32 < sqrt(7) (y_9 = 1/5, y_13 = -2; bounds
   both d = 7 and d = 8 since D(13, 7) subset D(13, 8)), and M_13 = 3003/1024 < 3
   (d >= 9), every degree d != 5 on 13 variables satisfies A(13, d)^2 < d strictly.
   At n = 13 the only remaining open case is (d = 5, L = 9/4, L^2/d = 81/80),
   certified via A(13, 5) <= 356881/156250 (floor 9/4).

## Verification and Reproduction

- **v1.1.0 pure-Python exact verification** (unpack `family192-n12-closure-v1.1.0.zip`):
  `sha256sum -c MANIFEST.sha256`, `python3 research/family192_n12_closure/check.py`,
  `python3 -O research/family192_n12_closure/check.py` (10/10 ok,
  `summary_sha256: 68157a79b783a645565383a8a59e205de966251a6ee629e0053593e612164a1e`),
  all 4 negative controls under normal and `-O` (8/8 exit 1), and `pytest` (5 passed,
  4 subtests passed).
- **Independent Schur-free full-cube check:** `independent_cube_check.py` directly
  assembles the full 2^n x 2^n operator from `(s00, lam, u)` and checks the full
  degree <= d Fourier operator without symmetry reduction: `(7, 3)` `[65x65]`
  `min_eig = 8.073e-05` (`Maj_3` residual `1.25e-16`); `(12, 5)` `[1587x1587]`
  `min_eig = 2.853e-05` (`best125` residual `2.50e-16`).
- **v1.0.0 preservation:** `family192-small-cube-bound-v1.0.0.zip` is retained
  verbatim (`sha256: f449167485126207dd408bae6893f6d58721efa8c134d28b682626304c0eff7b`).
- **Limitations:** The algebraic derivations in `PROOF.md` are written proofs,
  not formalized in Lean 4; no independent human peer review is claimed. The
  13-variable degree-5 case (L = 9/4) remains open.

## Source and Credit

- [Original audit (PR #54)](https://github.com/piiiico/openai-math-counterexamples/pull/54) ·
  [Portability supplement (PR #61)](https://github.com/piiiico/openai-math-counterexamples/pull/61) ·
  [BeatArXiv benchmark (merged PR #96)](https://github.com/beatarxiv/beatarxiv/pull/96) ·
  [v1.0.0 archive](https://doi.org/10.5281/zenodo.25093495) ·
  [Kudin and Pašalić (2020)](https://doi.org/10.1016/j.dam.2020.11.005)
