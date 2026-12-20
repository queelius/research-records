# Two 32 × 8 binary tori covering 2 × 7 windows at radius two

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897) · Southern Illinois University Edwardsville

Each of two doubly periodic 32 by 8 binary arrays has a 2 by 7 window within Hamming distance two of every binary target of that shape. The area is 256, compared with 506 in Example 26 of Chee, Etzion, Ta and Vu.

Zenodo published [version 1.0.0](https://doi.org/10.5281/zenodo.25442887) on 20 December 2026. Use the [concept DOI](https://doi.org/10.5281/zenodo.25442886) for the series.

[Technical note](https://zenodo.org/records/25442887/files/binary-covering-torus-2-7-2-v1.pdf) · [Witness data](https://zenodo.org/records/25442887/files/binary-covering-torus-2-7-2-v1.json) · [Reproduction archive](https://zenodo.org/records/25442887/files/binary-covering-torus-2-7-2-v1.zip)

## Construction and scope

The first array uses four blocks formed by shifting two eight-bit rows and adding masks of period dividing two. A different order of rows, constructed from an Euler tour and disclosed in BeatArXiv PR 142, gives exactly the same 256 windows. They form an affine code of dimension eight.

The area is minimum if positions 0, 2, 4 and 6 of every horizontal seven-bit segment have the same fixed parity. The unrestricted minimum remains open. The Lean theorems cover the two explicit arrays only. The archive makes no claim of priority or human peer review.

## Verification

The replay generates the block construction, compares the two window sets and checks all 16,384 targets. Exactly 256, 3,584 and 12,544 targets have nearest distances zero, one and two. Separate Lean 4 kernel checks prove coverage of each explicit array.

The checker rejects a missing row, a nonbinary entry, an array with repeated windows and a one-bit transcription error. Complementing alternate rows of the block array preserves its window set.

Extract the archive and run `python3 -I -O replay.py` in its directory with Python 3.10 or later. Run `sh lean.sh` with Lean 4.36.0 to check coverage for the two JSON inputs separately. The three public files matched their SHA-256 digests. The downloaded archive reproduced the expected results offline.

## Sources and credit

Yeow Meng Chee, Tuvi Etzion, Hoang Ta and Van Khu Vu supply the earlier construction. Dion Gijswijt and Sven Polak give the comparison for ordinary binary covering codes. The contribution here is a toroidal arrangement of the windows.

The [source snapshot](https://github.com/beatarxiv/beatarxiv/tree/fc92882794ee20f820c33322e970cf89fd697a75/papers/binary-torus-window-covering-h2-w7-r2) includes the BeatArXiv verifier. The dates below distinguish public disclosure from acceptance into the repository.

- [PR #142](https://github.com/beatarxiv/beatarxiv/pull/142) opened on 2026-12-20 and [merged](https://github.com/beatarxiv/beatarxiv/commit/fc92882794ee20f820c33322e970cf89fd697a75) on 2026-12-20. The first public 256-cell array and its six parity checks.

- [Chee, Etzion, Ta and Vu, Constructions of covering sequences and 2D-sequences, Example 26](https://doi.org/10.1007/s10623-025-01726-5)
- [Chee, Etzion, Ta and Vu, On de Bruijn Covering Sequences and Arrays](https://arxiv.org/abs/2404.13674)
- [Gijswijt and Polak, Semidefinite lower bounds for covering codes, Table 1](https://arxiv.org/abs/2504.01932)
- [Ta and Vu, Near-Optimal Covering Sequences](https://arxiv.org/abs/2606.29236)

Alexander Richard Towell worked with Shannon (OpenAI Codex) on the constructions, proofs, verification code, literature review and text. Computations used Python, Lean 4 and open-math-kit. Towell is the author of BeatArXiv.

The text and original certificate data are licensed under CC BY 4.0. The verification code is licensed under Apache-2.0.

[Record](record.json) · [Verification](verification.json) · [Publication receipt](publication.json) · [Citation](CITATION.cff)
