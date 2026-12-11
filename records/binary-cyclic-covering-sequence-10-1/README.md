# A 133-bit cyclic binary covering sequence for span 10 and radius one

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897)

An explicit cyclic binary word of length 133 has a ten-bit window within Hamming distance one of each of the 1,024 binary words of length ten. This gives an upper bound of 133, five bits shorter than the 138-bit construction in Christopher D. Rosin’s Table 1 and 42 bits shorter than the 175-bit bound of Chee, Etzion, Ta and Vu.

[Version 1.0.0](https://doi.org/10.5281/zenodo.25106894) appeared on Zenodo on 11 December 2026. Use the [concept DOI](https://doi.org/10.5281/zenodo.25106893) for the series.

[Technical note](https://zenodo.org/records/25106894/files/cyclic-covering-sequence-10-1-v1.pdf) · [Witness data](https://zenodo.org/records/25106894/files/cyclic-covering-sequence-10-1-v1.json) · [Reproduction archive](https://zenodo.org/records/25106894/files/cyclic-covering-sequence-10-1-v1.zip)

## Evidence and scope

A simulated annealing search from a random start produced a valid 137-bit sequence. Four deletions preserved coverage and reduced the length to 133. The archive supplies the final word and deterministic verification.

A direct comparison with all 133 cyclic windows shows that 604 targets are covered once, 401 twice and 19 three times. A second calculation constructs each radius-one ball. No deletion of one bit preserves coverage. Four invalid controls are rejected. The deletion test only concerns this word. Other cyclic words of length 132 or less may exist. The comparison with Rosin is for span ten. The span-nine length of 71 was already reported by Rosin.

Extract the archive and run `python3 -I -O replay.py` in its directory with Python 3.10 or later. All public downloads matched the recorded SHA-256 digests. The downloaded archive passed offline replay. These are finite computational checks. No claim of optimality, exhaustive literature coverage, global priority, Lean formalization or human peer review is made.

## Sources and attribution

The [source snapshot](https://github.com/beatarxiv/beatarxiv/tree/f4528c35a6f610bab9a7540fbcee1e6255e7f8ab/papers/binary-cyclic-covering-sequence-n10-r1) includes the BeatArXiv verifier. The following public submissions preceded archival publication.

- [PR #78](https://github.com/beatarxiv/beatarxiv/pull/78) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/66a1d01f598337592be406ad64a0c2a7e27ccbb2) on 2026-12-11. The 133-bit cyclic word.

- [Christopher D. Rosin, Using Reasoning Models to Generate Search Heuristics that Solve Open Instances of Combinatorial Design Problems, Table 1](https://arxiv.org/abs/2505.23881v1)
- [Yeow Meng Chee, Tuvi Etzion, Hoang Ta and Van Khu Vu, Constructions of Covering Sequences and 2D-sequences, Table I and Appendix B](https://arxiv.org/abs/2502.08424v2)

Chee, Etzion, Ta and Vu give the span-ten definition and the 175-bit comparison. Christopher D. Rosin gives the earlier 138-bit construction.

Google Antigravity substantially assisted the search design and C++ implementation. OpenAI Codex assisted with the prior-art review, separate Python checks, technical note and archive. Text and certificate data are CC BY 4.0. The replay script is Apache-2.0.

[Record](record.json) · [Verification](verification.json) · [Publication receipt](publication.json) · [Citation](CITATION.cff)
