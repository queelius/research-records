# When Is Model Simplification Safe? Consequence and Detectability for Common-Shape Weibull Series Systems under Masked Data

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint (journal rework tracked in pubs)
- **Category:** Masked series systems & coarsening at random
- **Latest Version DOI (2.0.0):** [`10.5281/zenodo.20701990`](https://doi.org/10.5281/zenodo.20701990) (Concept DOI: [`10.5281/zenodo.20701989`](https://doi.org/10.5281/zenodo.20701989))
- **Archive Publication Date:** 2026-06-15
- **Venue Tracker (`pubs`):** [`papers/weibull-series-consequence.yaml`](https://github.com/queelius/pubs/blob/master/papers/weibull-series-consequence.yaml) (status as of 2026-12-06: `in preparation`)
- **License:** CC-BY-4.0

## Summary

A reliability engineer modeling a Weibull series system must choose between a full model with a separate shape parameter for each component and a parsimonious reduced model that assumes a common shape. We show that the two questions a practitioner cares about, how much accuracy the simplification costs and whether the data can detect that it is wrong, are structurally decoupled. The reduced model's prediction bias is a sample-size-independent population quantity that grows quadratically in the shape coefficient of variation, while the likelihood ratio test's detection power scales with the sample size times that quantity, so the smallest detectable heterogeneity falls as one over the square root of the sample size. We prove a conjugacy identity: at any common-shape point the common-shape constraint yields exactly zero first-order efficiency gain for any functional of the system lifetime distribution. The same identity forces the misspecification bias to be second-order in heterogeneity and explains why, at moderate sample sizes, the full model can have lower mean time-to-failure mean squared error than the reduced model even when the common shape is exactly correct. The practical consequence is a two-regime safety rule, established under right-censored and masked failure data.

## Archived Files

- `paper.pdf` (592427 bytes, Zenodo MD5 `0b24a8e5841e3c6d2bd35dbc5a73714c`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.

See the [structured record](record.json) for full metadata, version history, and attribution.
