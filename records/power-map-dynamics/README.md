# Functional Graphs of Power Maps over Finite Fields: Cycle Structure, Rho-Length Anomalies, and the d-Adic Valuation

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint (seeking venue)
- **Category:** Combinatorics, number theory & discrete mathematics
- **Latest Version DOI (3):** [`10.5281/zenodo.23981306`](https://doi.org/10.5281/zenodo.23981306) (Concept DOI: [`10.5281/zenodo.19476689`](https://doi.org/10.5281/zenodo.19476689))
- **Archive Publication Date:** 2026-11-05
- **Venue Tracker (`pubs`):** [`papers/power-map-dynamics.yaml`](https://github.com/queelius/pubs/blob/master/papers/power-map-dynamics.yaml) (status as of 2026-12-06: `seeking venue`)
- **License:** CC-BY-4.0

## Summary

For prime d and primes p with d | p-1, the trees of the functional graph of x -> x^d mod p rooted at nonzero cyclic points have height h = v_d(p-1), d-1 children at the root and d children at every other internal vertex, and the mean rho-length over tail points is (h d^(h+1) - (h+1) d^h + 1) / ((d-1)(d^h - 1)), asymptotically h - 1/(d-1). The formula is checked against a survey of d in {2, 3, 5, 7} and all primes p up to 10^5.

This record holds two files: power_map_dynamics.pdf, the corrected paper, and composite_addendum.pdf, a standalone companion extending the mean formula to composite d via the d-adic signature (v_q(p-1)) for q | d.

Version 3 (5 November 2026) corrects version 2:
- exact remainder h/(d^h - 1) and fixed-prime asymptotic h - 1/(d-1) + O(h d^(-h));
- retracts the remark that a single valuation determines the mean for composite d (d = 6: p = 5 and p = 11 share v_6 but have means 5/3 and 1);
- states that the empty-tail value 0 is a software convention, and distinguishes tail length from total rho-length;
- replaces translation-based tree language by the root-depth counting argument;
- adds the corrected composite-exponent addendum (balanced remainder H/(d^H - 1), kernel-saturation counts in place of a false uniform-branching description, survey domain and supplemental-case wording qualified);
- the historical source link is not publicly accessible, and code and data are not republished with this version.The paper's other claims and tables retain their historical evidence and were not newly audited. Substantial AI assistance (OpenAI Codex; Anthropic Claude, via Claude Code) is disclosed. The corrections were checked by separate AI review and exact computation; this is not human peer review. No submission of either paper is under review.

## Consolidated Zenodo Deposits

- Concept [`10.5281/zenodo.19476510`](https://doi.org/10.5281/zenodo.19476510) / latest [`10.5281/zenodo.19476511`](https://doi.org/10.5281/zenodo.19476511) (2026-04-08): Functional Graphs of Power Maps over Finite Fields: Cycle Structure, Rho-Length Anomalies, and the d-Adic Valuation

## Archived Files

- `composite_addendum.pdf` (255007 bytes, Zenodo MD5 `5844f1fe550000ee226076eaed15d46b`)
- `power_map_dynamics.pdf` (298889 bytes, Zenodo MD5 `20b4f27f4ef69d6e0d96c52311f117d8`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.
- Multiple historical Zenodo concept families exist for this work and are consolidated here; inspect individual version DOIs when citing exact archived snapshots.
- Consolidated across Zenodo concepts 10.5281/zenodo.19476510 (v1, 2026-04-08) and 10.5281/zenodo.19476689 (v2=19476690, v3=23981306 on 2026-11-05 with composite_addendum.pdf).

See the [structured record](record.json) for full metadata, version history, and attribution.
