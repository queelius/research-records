# Joint distributions of knot invariants for prime knots through 11 crossings

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival computational dataset and analysis note
- **Category:** Combinatorics, number theory & discrete mathematics
- **Latest Version DOI:** [`10.5281/zenodo.20057589`](https://doi.org/10.5281/zenodo.20057589) (Concept DOI: [`10.5281/zenodo.19962841`](https://doi.org/10.5281/zenodo.19962841))
- **Archive Publication Date:** 2026-05-06
- **License:** CC-BY-4.0

## Summary

A reproducible catalog of joint invariants for prime knots through 11 crossings, computed via spherogram and numpy. Per-knot invariants: crossing number, three-genus, signature, determinant, tau, fibered, L-space property, alternating, HFK total rank, writhe.

Cross-checked against OEIS A002863, A002864, A051763, A172184, A172293, A172441, A172444, A172486, A318051 (exact match through c=10 in all cases). Cross-checked against KnotInfo for all 35 prime knots with c <= 8 (105/105 exact matches).

v2 (May 6, 2026): adds T-c-g-knotinfo.json and T-c-g-readme.md, a KnotInfo-canonical table T(n, k) of prime-knot counts by crossing and three-genus through c = 13. This is the data backing OEIS sequence A394661 (25 terms for c = 3..11). The KnotInfo convention (each unoriented prime knot counted once up to mirror image, Perko pair excluded) supersedes the spherogram-based c = 11 row from v1 for OEIS purposes; the v1 spherogram catalog remains for reproducibility.

## Archived Files

- `catalog.json` (278949 bytes, Zenodo MD5 `8fc42b6a1482c6ccee9427de3fe8e05d`)
- `c11-anomaly-investigation.md` (5226 bytes, Zenodo MD5 `ebc35aeef45683ea34e2e9a4108b5025`)
- `findings.md` (4994 bytes, Zenodo MD5 `8f952f1c7b3fb9336f4d236723b1dfa9`)
- `knot_invariants.py` (17049 bytes, Zenodo MD5 `3cb43be76c151ef1691c265849313e0f`)
- `det_sig_table.json` (2982 bytes, Zenodo MD5 `101fd7532e5f8e919a3ecae5804cdd27`)
- `test_knot_invariants.py` (11169 bytes, Zenodo MD5 `b9271ef047106c2883a585719a5a4faf`)
- `T-c-g-knotinfo.json` (2340 bytes, Zenodo MD5 `5daeb6193a9fd54d051df2af4b1de168`)
- `T-c-g-readme.md` (1992 bytes, Zenodo MD5 `0644e83d77f2aca75cf3e1b5c1d2f30c`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.

See the [structured record](record.json) for full metadata, version history, and attribution.
