# A 392-word binary constant-weight code for A(28,10,12)

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897)

A set of 392 distinct binary words of length 28 and weight 12 has minimum Hamming distance 10. This proves A(28,10,12) ≥ 392 and improves the 390-word construction listed in A. E. Brouwer’s table at the time of comparison by two words.

[Version 1.0.0](https://doi.org/10.5281/zenodo.25106892) appeared on Zenodo on 11 December 2026. Use the [concept DOI](https://doi.org/10.5281/zenodo.25106891) for the series.

[Technical note](https://zenodo.org/records/25106892/files/constant-weight-code-28-10-12-v1.pdf) · [Witness data](https://zenodo.org/records/25106892/files/constant-weight-code-28-10-12-v1.json) · [Reproduction archive](https://zenodo.org/records/25106892/files/constant-weight-code-28-10-12-v1.zip)

## Evidence and scope

A maximum-weight clique search with prescribed automorphisms and short-orbit seeding produced the code. Six representatives and a group of order 84 reconstruct the full code. Two orbits have size 28 and four have size 84.

The separate replay checks all 76,636 unordered pairs by intersecting their supports and verifies the full distance distribution. Exactly 13,188 pairs attain distance 10. Four deliberately invalid inputs are rejected. The comparison uses the d = 10 table entry checked on 11 December 2026. Christopher Dzoba’s arXiv:2610.24025 supplies methodological context for d = 6. Its reported values do not supply this baseline.

Extract the archive and run `python3 -I -O replay.py` in its directory with Python 3.10 or later. All public downloads matched the recorded SHA-256 digests. The downloaded archive passed offline replay. These are finite computational checks. No claim of optimality, exhaustive literature coverage, global priority, Lean formalization or human peer review is made.

## Sources and attribution

The [source snapshot](https://github.com/beatarxiv/beatarxiv/tree/f4528c35a6f610bab9a7540fbcee1e6255e7f8ab/papers/constant-weight-code-n28-d10-w12) includes the BeatArXiv verifier. The following public submissions preceded archival publication.

- [PR #15](https://github.com/beatarxiv/beatarxiv/pull/15) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/82134813c0ab380be99d67a33197f61dff3fae7b) on 2026-12-10. The 392-word code.

- [A. E. Brouwer, Bounds for constant weight codes, table for d = 10](https://aeb.win.tue.nl/codes/Andw.html)
- [Brouwer table, the 390-word orbit construction for n = 28 and w = 12](https://aeb.win.tue.nl/codes/cwc/d10/i28.12)
- [Christopher Dzoba, New lower bounds for binary constant-weight codes from prescribed-automorphism search, and two quantum codes meeting their upper bounds](https://arxiv.org/abs/2610.24025)

A. E. Brouwer maintains the comparison table and hosts the earlier 390-word construction. Christopher Dzoba’s work provides context for the search method.

Google Antigravity substantially assisted the search design and C++ implementation. OpenAI Codex assisted with the prior-art review, separate Python checks, technical note and archive. Text and certificate data are CC BY 4.0. The replay script is Apache-2.0.

[Record](record.json) · [Verification](verification.json) · [Publication receipt](publication.json) · [Citation](CITATION.cff)
