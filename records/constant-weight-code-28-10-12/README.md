# A 406-word binary constant-weight code for A(28,10,12)

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897) · Southern Illinois University Edwardsville

An explicit code of 406 binary words of length 28 and weight 12 has minimum Hamming distance 10. It proves A(28,10,12) ≥ 406. The previous version of this dataset gives 392 words.

Zenodo published [version 2.0.0](https://doi.org/10.5281/zenodo.25442891) on 20 December 2026. Use the [concept DOI](https://doi.org/10.5281/zenodo.25106891) for the series.

[Technical note](https://zenodo.org/records/25442891/files/constant-weight-code-28-10-12-v2.pdf) · [Witness data](https://zenodo.org/records/25442891/files/constant-weight-code-28-10-12-v2.json) · [Reproduction archive](https://zenodo.org/records/25442891/files/constant-weight-code-28-10-12-v2.zip)

## Construction and scope

A clique search on compatible orbits selected six representatives for a group of order 84, the transitive action 28T16 in GAP. The orbit sizes are 84, 84, 84, 84, 42 and 28. The archive includes the complete list of words, two coordinate permutations and the six seeds.

This is a constructive lower bound. Neither optimality nor maximality within the group action is asserted. The literature comparison does not establish priority, and the checks do not constitute peer review.

## Verification

A stand-alone reconstruction expands the group and compares its orbit union with the supplied code. Direct intersection counts for all 82,215 unordered pairs give maximum intersection seven, attained 13,608 times.

Four controls test a wrong length, a repeated word, a wrong weight and two distinct words at distance two.

Extract the archive and run `python3 -I -O replay.py` in its directory with Python 3.10 or later. The three public files matched their SHA-256 digests. The downloaded archive reproduced the expected results offline.

## Sources and credit

A. E. Brouwer’s table credits Jack Yuam for 392. BeatArXiv PR 15 records Towell’s earlier 392-word code. The closed PR 109 by sharpbound reports 400. The method of prescribing automorphisms is established in coding theory. The contribution here is the 406-word construction.

The [source snapshot](https://github.com/beatarxiv/beatarxiv/tree/0310dc1d45e0303bc39d68bf5e210b61102e1814/papers/constant-weight-code-n28-d10-w12) includes the BeatArXiv verifier. The dates below distinguish public disclosure from acceptance into the repository.

- [PR #15](https://github.com/beatarxiv/beatarxiv/pull/15) opened on 2026-12-10 and [merged](https://github.com/beatarxiv/beatarxiv/commit/82134813c0ab380be99d67a33197f61dff3fae7b) on 2026-12-10. The 392-word code.
- [PR #145](https://github.com/beatarxiv/beatarxiv/pull/145) opened on 2026-12-20 and [merged](https://github.com/beatarxiv/beatarxiv/commit/0310dc1d45e0303bc39d68bf5e210b61102e1814) on 2026-12-20. The 406-word code and its six orbit representatives.

- [Earlier 392-word version of this dataset](https://doi.org/10.5281/zenodo.25106892)
- [Brouwer, Bounds for constant weight codes, distance 10](https://aeb.win.tue.nl/codes/Andw.html)
- [sharpbound, closed submission reporting 400 words](https://github.com/beatarxiv/beatarxiv/pull/109)
- [Dzoba, prescribed automorphisms for constant-weight codes at distance six](https://arxiv.org/abs/2610.24025)
- [GAP TransGrp library](https://docs.gap-system.org/pkg/transgrp/htm/CHAP001.htm)
- [Brouwer table, the 390-word orbit construction for n = 28 and w = 12](https://aeb.win.tue.nl/codes/cwc/d10/i28.12)

Alexander Richard Towell worked with Shannon (OpenAI Codex) on the C++ search, Python verification, literature review and text. GAP with TransGrp supplied the action. Google Antigravity assisted with the earlier 392-word construction. Towell is the author of BeatArXiv.

The text and original certificate data are licensed under CC BY 4.0. The verification code is licensed under Apache-2.0.

[Record](record.json) · [Verification](verification.json) · [Publication receipt](publication.json) · [Citation](CITATION.cff)
