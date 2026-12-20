# Single-prime Rabung certificates for Hales-Jewett numbers, including HJ(8,3) ≥ 153,734

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897) · Southern Illinois University Edwardsville

This collection gives single-prime generalized Rabung certificates for HJ(8,3) ≥ 153,734, HJ(6,4) ≥ 46,890 and HJ(9,2) ≥ 12,764. The respective preceding BeatArXiv values were 146,318, 38,834 and 11,888.

Zenodo published [version 3.0.0](https://doi.org/10.5281/zenodo.25442892) on 20 December 2026. Use the [concept DOI](https://doi.org/10.5281/zenodo.24981034) for the series.

[Technical note](https://zenodo.org/records/25442892/files/hales-jewett-rabung-v3.pdf) · [Witness data](https://zenodo.org/records/25442892/files/hales-jewett-rabung-v3.json) · [Reproduction archive](https://zenodo.org/records/25442892/files/hales-jewett-rabung-v3.zip)

## Construction and scope

Version 3 adds four certificates to the 18 in version 2. They include both the intermediate prime 146,317 and the new prime 153,733 for eight letters and three colors. The collection covers ten parameter pairs with 22 certificates. The new searches used multiplicative cosets of subgroups of order two or three.

The comparisons are for single-prime certificates. Mouhib’s separate modular block constructions already give 436,218 for HJ(8,3) and 253,512 for HJ(6,4). No unrestricted record, priority, optimality or human peer review is claimed.

The earlier IRSI coloring for W(4,6), transcribed by tomo3141592653, also gives HJ(6,4) ≥ 51,122 by the sum-of-letters argument.

## Verification

The replay checks each prime, generator, residue set and parity condition. It counts nonzero power-residue classes in all 1,185,516 translates. Each translate meets at least two classes. Theorem 2 and Proposition 3 of Mouhib give the claimed bounds.

Seven controls test a composite modulus, an incompatible number of colors, a nongenerator, a repeated residue, constant parity, a noninteger input and a monochromatic translate.

Extract the archive and run `python3 -I -O replay.py` in its directory with Python 3.10 or later. The three public files matched their SHA-256 digests. The downloaded archive reproduced the expected results offline.

## Sources and credit

The construction follows Younes Mouhib, building on J. R. Rabung. Svyatoslav Shmidt used the three-coset families for the preceding (6,4) and (9,2) scores. The additional prime and weight choices are the contribution here. The earlier archive preserves the previous disclosures and credits.

The [source snapshot](https://github.com/beatarxiv/beatarxiv/tree/0fbba3fe7882be9d2a711d8b7c1dbb34ecac7811/papers/hales-jewett-t8-r3) includes the BeatArXiv verifier. The dates below distinguish public disclosure from acceptance into the repository.

- [PR #14](https://github.com/beatarxiv/beatarxiv/pull/14) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/94544e61076feeec0bd95c6509292024ba8257c3) on 2026-12-10. Seven subgroup certificates including HJ(8,3) ≥ 118,298.
- [PR #62](https://github.com/beatarxiv/beatarxiv/pull/62) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/eff8557e4f9df9e787b00339fa804eb47e55a133) on 2026-12-10. HJ(8,3) ≥ 138,494.
- [PR #81](https://github.com/beatarxiv/beatarxiv/pull/81) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/0c4e1ec40708fa4f4f1142a80cf41bed00365548) on 2026-12-10. HJ(8,3) ≥ 144,074.
- [PR #97](https://github.com/beatarxiv/beatarxiv/pull/97) opened on 2026-12-12 and [merged](https://github.com/beatarxiv/beatarxiv/commit/b4b8060064a5d725c426928791e68ddc4966eefc) on 2026-12-12. Opposite pairs at prime 146,317 for (8,3).
- [PR #149](https://github.com/beatarxiv/beatarxiv/pull/149) opened on 2026-12-20 and [merged](https://github.com/beatarxiv/beatarxiv/commit/b72fc8e9373fc391863031a6383c79ced353fb53) on 2026-12-20. Three cosets at primes 46,889 and 12,763.
- [PR #150](https://github.com/beatarxiv/beatarxiv/pull/150) opened on 2026-12-20 and [merged](https://github.com/beatarxiv/beatarxiv/commit/0fbba3fe7882be9d2a711d8b7c1dbb34ecac7811) on 2026-12-20. Opposite pairs at prime 153,733 for (8,3).

- [Version 2, 18 earlier certificates](https://doi.org/10.5281/zenodo.25106890)
- [Version 1, nine initial certificates](https://doi.org/10.5281/zenodo.24981035)
- [Mouhib, Theorem 2, Proposition 3 and Table 1](https://arxiv.org/abs/2611.22205v1)
- [Mouhib, modular block bounds](https://github.com/ysmouhib/hj-vdw-reproducibility/blob/1fae5a162002bb14a689ebb4b84020de95fab56a/docs/RESULTS_AND_TABLES.md)
- [Mouhib, earlier two-orbit certificates](https://github.com/ysmouhib/hj-vdw-reproducibility/blob/1fae5a162002bb14a689ebb4b84020de95fab56a/certificates/algebraic/cyclotomic_and_2orbit_rabung.json)
- [Svyatoslav Shmidt’s earlier three-coset constructions](https://github.com/beatarxiv/beatarxiv/issues/137)
- [IRSI, van der Waerden tables, W(4,6) > 255,606](https://irsi.ai/tables.html)
- [IRSI witness transcribed by tomo3141592653 for Leaps in Bounds](https://github.com/daniel-munro/leaps-in-bounds/blob/c933f2a8d8eeacc8bd5b7a03ffaa865ef402f826/certificates/van-der-waerden/van-der-waerden-4-6-lower-255607.yml)
- [Alexander Richard Towell, original nine certificates on Computational Frontier](https://github.com/queelius/computational-frontier/tree/007e5c5a8ff8afa0f93bd51eb50e86af6c5c1d94/problems/hales-jewett-rabung)

Alexander Richard Towell worked with Shannon (OpenAI Codex) on the latest searches, verification, literature review and writing. The searches used C++ and Python, with CUDA for the largest certificate. Google Antigravity assisted the earlier searches through PR 97. Towell is the author of BeatArXiv.

The text and original certificate data are licensed under CC BY 4.0. The verification code is licensed under Apache-2.0.

[Record](record.json) · [Verification](verification.json) · [Publication receipt](publication.json) · [Citation](CITATION.cff)
