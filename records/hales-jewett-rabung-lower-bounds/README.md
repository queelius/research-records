# Nine Verified Lower-Bound Improvements for Hales–Jewett Numbers via Generalized Rabung Colourings

Alexander Richard Towell, with substantial Google Antigravity assistance.

This record archives nine explicit, compact generalized Rabung certificates
`(t, r, p, g, S)` that strictly improve nine rows of Table 1 in Younes Mouhib,
*More lower bounds for Hales–Jewett and van der Waerden numbers*
([arXiv:2611.22205v1](https://arxiv.org/abs/2611.22205), 17 November 2026):

| `(t, r)` | `arXiv:2611.22205` (`HJ >=`) | **New Verified (`HJ >=`)** | **Gain** | Prime `p` | Root `g` |
|---|---:|---:|---:|---:|---:|
| `(6, 3)` | 6,200 | **6,692** | +492 | `6691` | `2` |
| `(6, 4)` | 31,470 | **31,478** | +8 | `31477` | `6` |
| `(7, 2)` | 1,362 | **1,368** | +6 | `1367` | `5` |
| `(7, 3)` | 19,844 | **22,370** | +2,526 | `22369` | `11` |
| `(8, 2)` | 3,360 | **3,362** | +2 | `3361` | `22` |
| `(8, 3)` | 62,402 | **73,328** | +10,926 | `73327` | `3` |
| `(9, 2)` | 7,284 | **9,222** | +1,938 | `9221` | `2` |
| `(10, 2)` | 15,662 | **19,584** | +3,922 | `19583` | `5` |
| `(11, 2)` | 32,174 | **40,232** | +8,058 | `40231` | `3` |

Each certificate also raises the one-weight bracket ceiling to
`kappa_ow(t, r) >= p - 1`.

The [v1.0.0 archival record](https://doi.org/10.5281/zenodo.24981035) (concept
DOI [10.5281/zenodo.24981034](https://doi.org/10.5281/zenodo.24981034)) was
published on December 8, 2026, matching the public disclosure on
[`queelius/computational-frontier`](https://github.com/queelius/computational-frontier/tree/007e5c5a8ff8afa0f93bd51eb50e86af6c5c1d94/problems/hales-jewett-rabung).
All three public Zenodo files were downloaded and verified byte-for-byte
against local SHA-256 digests; see `publication.json`.

Every certificate is checked exhaustively in pure Python 3.10+ (`verify.py`,
zero third-party dependencies, verified under `python3 -O`) across all
436,488 translates of the 19 pinned baseline rows and 9 new rows, alongside
4 negative rejection controls. Theorem 2 and Proposition 3 of
`arXiv:2611.22205v1` are written mathematical proofs (not Lean-formalized in
this packet); no human peer review is claimed.

See [structured metadata](record.json), [verification](verification.json),
[publication receipt](publication.json), and [citation](CITATION.cff).
Code is licensed under Apache-2.0; prose and certificate data under CC-BY-4.0.
