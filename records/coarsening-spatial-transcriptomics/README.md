# Coarsening at random for spatial transcriptomics: identifiability conditions for cell-type deconvolution

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint
- **Category:** Masked series systems & coarsening at random
- **Latest Version DOI (0.1.0):** [`10.5281/zenodo.20422884`](https://doi.org/10.5281/zenodo.20422884) (Concept DOI: [`10.5281/zenodo.20422883`](https://doi.org/10.5281/zenodo.20422883))
- **Archive Publication Date:** 2026-05-28
- **License:** CC-BY-4.0

## Summary

Spatial transcriptomics (ST) measures gene expression at spatial positions in tissue, but each measured 'spot' typically aggregates multiple cells of unknown type composition. Recovering per-cell-type expression from spot-level measurements is the deconvolution problem, attacked by methods such as Cell2location, RCTD, Tangram, and CARD. We show that ST deconvolution is an instance of the masked-data identifiability problem from reliability statistics, with each spot acting as a candidate set over cell types and single-cell-resolution platforms (MERFISH, seqFISH+) acting as singleton candidate sets that restore identifiability.

We establish: (i) a rank-condition for identifiability of cell-type-specific expression from spot-level data, in terms of the spot-by-cell-type composition matrix; (ii) a closed-form bias bound characterizing the cost of marker-gene-set undercoverage; and (iii) a cell-total consistency theorem analogous to the scRNA-seq result, explaining why naive deconvolution methods produce plausible aggregate predictions even when per-cell-type estimates are biased.

A simulation study confirms the rank condition, and application to a public Visium dataset finds the per-entry cell-total residual consistent with the theorem to the Poisson noise floor at the sequencing depth of the dataset. The framework subsumes RCTD, Cell2location, and Tangram as special cases, with an RCTD worked derivation provided in the text, and gives a precise vocabulary for when each method is appropriate. Tangram's empirical observation that 'a few hundred marker genes suffice' is recovered as a corollary of the rank condition.

## Archived Files

- `spatial-coarsening.pdf` (397447 bytes, Zenodo MD5 `cb90ae5c9baacd1a4e3027fc659fa813`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.

See the [structured record](record.json) for full metadata, version history, and attribution.
