# Certified Zarankiewicz Number z(12,13;3,4) = 96 and Upper Bounds z(13,13;3,4) <= 103, z(12,12;3,4) <= 90 (v1.0.0)

**Author:** Alexander Richard Towell (ORCID [`0000-0001-6443-9897`](https://orcid.org/0000-0001-6443-9897), Southern Illinois University Edwardsville, `lex@metafunctor.com`)  
**Version:** `1.0.0` (2026-12-14)  
**Source pins:**
- `queelius/oeis` commit `cfc5cb22970282fdeea2b4ae90f4bfd4325d1748`
- `queelius/hog-contrib` commit `6bf484d21010ace24399fc1f9cfbfb84e29bc789`  
**License:** MIT (see `LICENSE`)

## Main Certified Results

This self-contained archive provides witness matrices, two independent DIMACS CNF encoders (`src/zarankiewicz_degree_cnf.py` and `src/zarankiewicz_cnf_b.py`), deterministic verification scripts, House of Graphs candidate witness `hog/graphs/z12_13_34.g6`, and complete `cake_lpr` (LRAT) and `drat-trim` (DRAT) proof receipts for:

1. **Exact value `z(12,13;3,4) = 96` (candidate OEIS A006622 term `a(12) = 97`):**
   - **Lower bound `>= 96`:** Two independently generated `12 x 13` binary matrices of weight `96` (`w96_encA.txt`, `w96_encB.txt`), each verified by two independent checkers in `src/zarankiewicz_witness_check.py` to contain no `3 x 4` (and no `4 x 3`) all-ones submatrix. Note: `w96_encA` is isomorphic to deleting degree-6 column 7 from Rosero's verified `12 x 14` weight-102 witness (`doi:10.5281/zenodo.21926348`).
   - **Unconditional upper bound `<= 96`:** Direct unconditional SAT refutation of `12 x 13` weight `97` (`a12x13w97_nodeg`, zero degree assumptions) certified by both `cake_lpr` (`s VERIFIED UNSAT`) and `drat-trim` (`s VERIFIED`), independently corroborated by `kissat 4.0.4` (`UNSATISFIABLE`), and independently cross-checked via a 2-step derivation (`a11x13w90_nodeg` + Encoder A & Encoder B refutations of `12 x 13 w=97 --row-min 8`, all `cake_lpr` + `drat-trim` verified).
2. **Certified upper bound `z(13,13;3,4) <= 103` (OEIS A006615 `a(13) <= 104`, narrowing `z(13,13;3,4)` to `[102, 103]`):**
   - Given the unconditional certified bound `z(12,13;3,4) = 96`, any `K_{3,4}`-free `13 x 13` matrix of weight `104` must have every row degree `>= 104 - 96 = 8`, hence all 13 rows of degree exactly `8`.
   - Refutations of `13 x 13 w=104` under `--row-exact 8,...,8` and `--row-min 8` across BOTH Encoder A (`a13x13w104_rex8`, `a13x13w104_rmin8`) and Encoder B (`b13x13w104_rmin8`) are each certified by both `cake_lpr` (`s VERIFIED UNSAT`) and `drat-trim` (`s VERIFIED`), and corroborated by `kissat 4.0.4`.
   - Combined with Rosero's `13 x 13` weight-102 witness (`doi:10.5281/zenodo.22018548`), this brackets `102 <= z(13,13;3,4) <= 103` (bounded 1,500s CaDiCaL/Kissat probes at weight 103 timed out).
3. **Independent unconditional re-certifications:**
   - `z(12,12;3,4) <= 90` (`a12x12w91_nodeg`, matching Rosero's `z(12,12;3,4) = 90`), `z(11,13;3,4) <= 89` (`a11x13w90_nodeg`), and `z(11,12;3,4) <= 84` (`a11x12w85_nodeg`, OEIS A006622 `a(11) = 85`), each `cake_lpr` + `drat-trim` certified.
4. **Open bracket recorded honestly:** `108 <= z(13,14;3,4) <= 110` (`A006622(13)` in `[109, 111]`), where bounded 1,500s solver probes at weights 108, 109, and 110 timed out; no exact value for `z(13,14;3,4)` is claimed.

## Reproduction and Verification

Verify both weight-96 witnesses and exact byte-for-byte SHA-256 regeneration of all 9 `cake_lpr` + `drat-trim` certified DIMACS CNFs under `python3 -O`:

```sh
python3 -O sequences/A006622/a12-2026-12-14/verify_a12.py
python3 -O sequences/A006622/a13-probe-2026-12-14/verify_z13_bounds.py
python3 -O -m pytest -q tests/test_zarankiewicz_degree_cnf.py
```

Note on large proof logs: the raw uncompressed LRAT/DRAT proof files (116 MB to 1.83 GB each) are summarized by exact byte sizes, SHA-256 digests, and tool versions/hashes in `proof_receipts.json` and `probe_receipts.json`, and can be regenerated with `cadical 2.1.3` and checked with `cake_lpr` / `drat-trim` against the exact regenerated CNFs.

## Prior Art and Credits

- **Previous values by the author:** A. R. Towell, *"Seven New Zarankiewicz Numbers z(m,n;3,4)"* (v2, 2026, `doi:10.5281/zenodo.20636180`, concept `doi:10.5281/zenodo.19165113`), covering `z(9,10)` through `z(11,12)` (OEIS A006615, A006622 rev 35, A006625).
- **Related concurrent/prior Zarankiewicz computations:**
  - Andrew Kay (2016), *"Efficient algorithms for the Zarankiewicz problem"*, Appendix A.5 (stops at side 10 for `m >= 10`).
  - Rosero (2026, v4, `doi:10.5281/zenodo.22018548`; witness `doi:10.5281/zenodo.21926348`), certifying `z(12,12;3,4) = 90`, `z(11,13;3,4) = 89`, `z(12,14;3,4) = 102`, and providing the `13 x 13` weight-102 and `13 x 15` weight-114 lower-bound witnesses.
  - Fan Ye (2026, `doi:10.5281/zenodo.24974938`), covering `z(m,16;3,4)` and `z(16,16;3,4)`.
- **Solvers and checkers:** CaDiCaL 2.1.3, Kissat 4.0.4, `cake_lpr`, `drat-trim`, PySAT.

## AI Assistance Disclosure and Limitations

- Directed and authorized by Alexander Richard Towell with substantial AI assistance from Anthropic Claude (`Claude Opus 5.5`) and Google DeepMind (`Gemini 4 Neon`) via Antigravity for CNF encoder design, independent cross-verification, proof orchestration, and packaging.
- Candidate OEIS extension `A006622(12) = 97` and House of Graphs candidate witness `z12_13_34.g6` have not yet been submitted upstream.
- No independent human peer review is claimed, and a bounded prior-art check as of 2026-12-14 does not establish global priority.
