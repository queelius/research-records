# A 17-coloring of 4,277 integers with no monochromatic three-term arithmetic progression

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897) · Southern Illinois University Edwardsville

A coloring of the integers from 1 through 4,277 with 17 colors avoids every monochromatic three-term arithmetic progression with positive step. With the number of colors first, this proves W(17,3) ≥ 4,278.

Zenodo published [version 1.0.0](https://doi.org/10.5281/zenodo.25442889) on 20 December 2026. Use the [concept DOI](https://doi.org/10.5281/zenodo.25442888) for the series.

[Technical note](https://zenodo.org/records/25442889/files/van-der-waerden-17-3-v1.pdf) · [Witness data](https://zenodo.org/records/25442889/files/van-der-waerden-17-3-v1.json) · [Reproduction archive](https://zenodo.org/records/25442889/files/van-der-waerden-17-3-v1.zip)

## Construction and scope

Starting from Arihant Lodha’s coloring of 4,271 positions, a SAT search prepended six positions one at a time. The final suffix differs from the original at 62 positions. The archive gives the starting file, the prefix and substitutions, and the complete resulting coloring.

The result is a lower bound with no assertion of optimality or priority. Verification concerns the supplied finite coloring. There has been no human peer review of the archive.

## Verification

The replay checks the hash of Lodha’s source, reconstructs the final array, verifies both colorings and tests all 4,571,044 progressions of the longer interval using direct indexing and a separate bitset calculation.

Four rejection controls test an out-of-range color, a shortened list, a noninteger entry and a monochromatic progression ending at the final position.

Extract the archive and run `python3 -I -O replay.py` in its directory with Python 3.10 or later. The three public files matched their SHA-256 digests. The downloaded archive reproduced the expected results offline.

## Sources and credit

Arihant Lodha supplied the original 4,271 positions under the MIT license. His length appears in Table 12 of arXiv:2611.41715v2. BeatArXiv PR 147 reports his prior work. The new contribution is the six-position extension in PR 148.

The [source snapshot](https://github.com/beatarxiv/beatarxiv/tree/d6d68a0a952ecc874499614de403303ea6f1199d/papers/van-der-waerden-r17-k3) includes the BeatArXiv verifier. The dates below distinguish public disclosure from acceptance into the repository.

- [PR #147](https://github.com/beatarxiv/beatarxiv/pull/147) opened on 2026-12-20 and [merged](https://github.com/beatarxiv/beatarxiv/commit/a1b384b25fb41d576b0616d5b70f384400c4ce58) on 2026-12-20. Report of Arihant Lodha’s earlier coloring of length 4,271, credited to Lodha.
- [PR #148](https://github.com/beatarxiv/beatarxiv/pull/148) opened on 2026-12-20 and [merged](https://github.com/beatarxiv/beatarxiv/commit/d6d68a0a952ecc874499614de403303ea6f1199d) on 2026-12-20. Six-position extension and full 4,277-position coloring.

- [Arihant Lodha’s source dataset](https://doi.org/10.5281/zenodo.25031144)
- [Lodha, immutable 4,271-position certificate](https://github.com/arihantlodha-cmd/vdw-3ap-bounds/blob/5a5aeb82e390b95ceb063c7563084c2455c7250b/certificates/W_17_3_4271.txt)
- [Lodha, MIT license](https://github.com/arihantlodha-cmd/vdw-3ap-bounds/blob/5a5aeb82e390b95ceb063c7563084c2455c7250b/LICENSE)
- [Bounds for Sidon-Ramsey and van der Waerden numbers, Table 12](https://arxiv.org/abs/2611.41715v2)
- [Ding, 4,222 positions](https://doi.org/10.5281/zenodo.25033719)
- [Schubr, 3,919 positions](https://research.luminaryoddities.org/LO-2026-0432/v/11)

Alexander Richard Towell worked with Shannon (OpenAI Codex) on the extension, verification, literature review and writing. The search used Python, NumPy and MiniSat22 through PySAT. Towell is the author of BeatArXiv.

The text and original certificate data are licensed under CC BY 4.0. The verification code is licensed under Apache-2.0. The coloring files retain Arihant Lodha’s MIT license and notice.

[Record](record.json) · [Verification](verification.json) · [Publication receipt](publication.json) · [Citation](CITATION.cff)
