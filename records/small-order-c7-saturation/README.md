# Small-Order C_7 Saturation Numbers sat(n, C_7) for n = 1..14 and Complete Minimum Families through n = 13 (v1.0.0)

**Author:** Alexander Richard Towell (ORCID [`0000-0001-6443-9897`](https://orcid.org/0000-0001-6443-9897), Southern Illinois University Edwardsville, `lex@metafunctor.com`)  
**Version:** `1.0.0` (2026-12-14)  
**Source pins:**
- `queelius/oeis` commit `cfc5cb22970282fdeea2b4ae90f4bfd4325d1748`
- `queelius/hog-contrib` commit `6bf484d21010ace24399fc1f9cfbfb84e29bc789`  
**License:** MIT (see `LICENSE`)

## Main Results

A graph `G` is `C_7`-saturated if `G` contains no 7-cycle `C_7`, yet adding any non-edge creates at least one `C_7`. The saturation number `sat(n, C_7)` is the minimum number of edges in a `C_7`-saturated graph on `n` vertices.

This self-contained archive records the exact values of `sat(n, C_7)` for `n = 1..14`:

```text
0, 1, 3, 6, 10, 15, 12, 10, 12, 13, 14, 16, 17, 18
```

| Order `n` | `sat(n, C_7)` | Complete minimum isomorphism classes | Census coverage |
| :---: | :---: | :---: | :--- |
| `1..6` | `0, 1, 3, 6, 10, 15` | `1` each (`K_n`) | Vacuous (`n < 7`) |
| `7` | `12` | `2` | All unlabeled graphs on 7 vertices (`1,044`) |
| `8` | `10` | `1` | All unlabeled graphs on 8 vertices (`12,346`) |
| `9` | `12` | `3` | All unlabeled graphs on 9 vertices (`274,668`) |
| `10` | `13` | `5` | All unlabeled graphs on 10 vertices (`12,005,168`) |
| `11` | `14` | `6` | All unlabeled graphs on 11 vertices, `e = 0..16` |
| `12` | `16` | `62` | All unlabeled graphs on 12 vertices, `e = 0..16` |
| `13` | `17` | `117` | All unlabeled graphs on 13 vertices, `e = 0..17` |
| `14` | `18` | `>= 7` (full `e=18` class count not enumerated) | Exhaustive lower bound over all `40,488,327` graphs with `e = 0..17` + 7 verified 18-edge witnesses from shard `0/100` |

Notable structural observations:
- The `n + 3` run at `n = 9, 10, 11` (`12, 13, 14`) jumps to `16` at `n = 12`, mirroring the jump in `sat(n, C_6)`.
- At `n = 14`, `sat(14, C_7) = 18` drops strictly below `sat(14, C_6) = 19` (compare our separate frozen archive `small-order-c6-saturation`, `doi:10.5281/zenodo.23527267`).

## Independent Verification Methodology

- Every generated unlabeled graph across all exhaustive censuses (`nauty 2.8.9 geng`) was independently checked by two distinct implementations:
  1. Anchored DFS in Python (`src/cycle_saturation_census.py`), and
  2. Bitmask subset dynamic programming in C (`src/cycle_saturation_dp.c`).
- Per-edge-level line counts were matched against exact Polya-Burnside unlabeled graph counts (`unlabeled_counts_by_edges`).
- Positive/regression controls reproduce `sat(9, C_6) = 12` (5 minima), `sat(10, C_6) = 13` (2 minima), `A185306(7) = 7`, and `A185306(9) = 18`.
- All 196 complete minimum witnesses for `n = 7..13` plus all 7 recorded 18-edge witnesses for `n = 14` (203 graphs total) are included in `sequences/sat-C7/census_summary.json`, alongside 11 House of Graphs candidate witness `.g6` files and documentation under `hog/`.

## Reproduction and Verification

Verify all 203 recorded witnesses with BOTH the Python DFS checker and the compiled C bitmask DP checker, plus all Polya-Burnside coverage totals, under `python3 -O`:

```sh
python3 -O sequences/sat-C7/reproduce.py
python3 -O -m pytest -q tests/test_cycle_saturation_census.py
```

## Prior Art, Caveats, and Credits

- **General asymptotic bounds:** Z. Furedi and Y. Kim, *"Cycle-saturated graphs with minimum number of edges"* (*J. Graph Theory* 73(2), 2013, arXiv:1103.0067), establishing `(10/9)n - 1 < sat(n, C_7) < (4/3)n + 3` for `n >= 9`; C. A. Barefoot, L. H. Clark, R. C. Entringer, T. D. Porter, L. A. Szekely, and Z. Tuza (1996).
- **Important prior-art caveat (`n <= 9`):** A. Jambulapati and R. Faudree (2014/2016) reported small-order cycle saturation tables for `n <= 9`, but the hosted PDF returned HTTP 403 during our 2026-12-14 check and remained uninspected. Small-order values for `n <= 9` may therefore overlap with that table; no novelty claim is made without inspecting it.
- **Related separate archive:** `small-order-c6-saturation` (`doi:10.5281/zenodo.23527267`, frozen v6; untouched by this release).
- **Software credit:** `nauty 2.8.9` (`geng`) by B. D. McKay and A. Piperno.

## AI Assistance Disclosure and Limitations

- Directed and authorized by Alexander Richard Towell with substantial AI assistance from Anthropic Claude (`Claude Opus 5.5`) and Google DeepMind (`Gemini 4 Neon`) via Antigravity for census tooling, independent C/Python checker implementation, verification, and packaging.
- Exhaustive completeness trusts `nauty 2.8.9 geng`'s isomorph-free generation contract (cross-checked by Polya-Burnside counts at every edge level).
- At `n = 14`, the exact minimum value `sat(14, C_7) = 18` is established, while the total number of non-isomorphic 18-edge minimum graphs across all `101,403,945` unlabeled graphs of order 14 and size 18 was not enumerated.
- Candidate OEIS sequence and House of Graphs witnesses are not yet submitted upstream; no independent human peer review is claimed.
