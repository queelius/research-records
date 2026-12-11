# Generalized Rabung colourings for Hales-Jewett numbers, including HJ(8,3) ≥ 144,074

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897)

An explicit three-colouring of the words of length 144,073 on eight letters avoids every monochromatic combinatorial line. It proves HJ(8,3) ≥ 144,074, compared with 62,402 in Table 1 of Younes Mouhib (arXiv:2611.22205v1) and 73,328 in the first archive version. The same certificate gives a one-weight bracket ceiling of at least 144,072.

[Version 2.0.0](https://doi.org/10.5281/zenodo.25106890) appeared on Zenodo on 11 December 2026. Use the [concept DOI](https://doi.org/10.5281/zenodo.24981034) for the series.

[Technical note](https://zenodo.org/records/25106890/files/hales-jewett-rabung-v2.pdf) · [Witness data](https://zenodo.org/records/25106890/files/hales-jewett-rabung-v2.json) · [Reproduction archive](https://zenodo.org/records/25106890/files/hales-jewett-rabung-v2.zip)

## Evidence and scope

Version 2 adds nine certificates on seven parameter pairs to the original nine certificates. A subgroup search produced seven of the additions. Two later searches used four pairs of opposite residues for (8,3). Across both versions the archive contains 18 certificates for ten distinct pairs.

A separate power-residue check tests 825,814 translates. The deduction uses Theorem 2 and Proposition 3 of Mouhib. The checker also rejects seven invalid controls. The comparisons are with the cited table. In particular, the (6,4) construction gives 36,278. The earlier IRSI colouring for W(4,6) already implies HJ(6,4) ≥ 51,122 by the sum-of-letters argument, so this row carries no claim to a new unrestricted Hales-Jewett record.

Extract the archive and run `python3 -I -O replay.py` in its directory with Python 3.10 or later. All public downloads matched the recorded SHA-256 digests. The downloaded archive passed offline replay. These are finite computational checks. No claim of optimality, exhaustive literature coverage, global priority, Lean formalization or human peer review is made.

## Sources and attribution

The [source snapshot](https://github.com/beatarxiv/beatarxiv/tree/f4528c35a6f610bab9a7540fbcee1e6255e7f8ab/papers/hales-jewett-t8-r3) includes the BeatArXiv verifier. The following public submissions preceded archival publication.

- [PR #14](https://github.com/beatarxiv/beatarxiv/pull/14) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/94544e61076feeec0bd95c6509292024ba8257c3) on 2026-12-10. Seven subgroup certificates including HJ(8,3) ≥ 118,298.
- [PR #62](https://github.com/beatarxiv/beatarxiv/pull/62) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/eff8557e4f9df9e787b00339fa804eb47e55a133) on 2026-12-10. HJ(8,3) ≥ 138,494.
- [PR #81](https://github.com/beatarxiv/beatarxiv/pull/81) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/0c4e1ec40708fa4f4f1142a80cf41bed00365548) on 2026-12-10. HJ(8,3) ≥ 144,074.

- [Younes Mouhib, More lower bounds for Hales-Jewett and van der Waerden numbers, Table 1, equation (1), Theorem 2 and Proposition 3](https://arxiv.org/abs/2611.22205v1)
- [IRSI, van der Waerden tables, W(4,6) > 255,606](https://irsi.ai/tables.html)
- [IRSI witness transcribed by tomo3141592653 for Leaps in Bounds](https://github.com/daniel-munro/leaps-in-bounds/blob/c933f2a8d8eeacc8bd5b7a03ffaa865ef402f826/certificates/van-der-waerden/van-der-waerden-4-6-lower-255607.yml)
- [Alexander Richard Towell, original nine certificates on Computational Frontier](https://github.com/queelius/computational-frontier/tree/007e5c5a8ff8afa0f93bd51eb50e86af6c5c1d94/problems/hales-jewett-rabung)
- [Version 1.0.0 on Zenodo](https://doi.org/10.5281/zenodo.24981035)

The [previous index snapshot](https://github.com/queelius/research-records/tree/af9df084edc4727bf6c2e393f3dd49447ec36171/records/hales-jewett-rabung-lower-bounds) preserves the original verification, publication receipt and citation for version 1.0.0.

Mouhib provides the mathematical construction and proof, building on J. R. Rabung. IRSI supplies the earlier arithmetic-progression colouring, which tomo3141592653 transcribed for Leaps in Bounds. The initial nine certificates remain available in version 1.0.0.

Google Antigravity substantially assisted the search design and C++ implementation. OpenAI Codex assisted with the prior-art review, separate Python checks, technical note and archive. Text and certificate data are CC BY 4.0. The replay script is Apache-2.0.

[Record](record.json) · [Verification](verification.json) · [Publication receipt](publication.json) · [Citation](CITATION.cff)
