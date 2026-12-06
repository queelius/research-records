# Identifiability under imperfect coarsening: sensitivity bounds and the singleton sample complexity that restores them

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint (seeking venue)
- **Category:** Masked series systems & coarsening at random
- **Latest Version DOI (v0.1.0):** [`10.5281/zenodo.20604315`](https://doi.org/10.5281/zenodo.20604315) (Concept DOI: [`10.5281/zenodo.20604314`](https://doi.org/10.5281/zenodo.20604314))
- **Archive Publication Date:** 2026-06-09
- **Venue Tracker (`pubs`):** [`papers/coarsening-sensitivity.yaml`](https://github.com/queelius/pubs/blob/master/papers/coarsening-sensitivity.yaml) (status as of 2026-12-06: `seeking venue`)
- **License:** CC-BY-4.0

## Summary

Coarsening at random (the conditions C1, C2, C3) makes a latent parameter identifiable and the face-value maximum-likelihood fit consistent, but the symmetry condition C2 is the exception rather than the rule: real coarsening is informative. This paper develops the theory for imperfect coarsening.

We parametrize the violation of C2 by a tilt of magnitude delta and prove a sensitivity bound: the asymptotic bias of the face-value MLE is, at leading order, linear in delta with an explicit constant set by the covariance of the face-value score with the tilt, so the latent parameter is partially identified over a delta-ball that contracts to a point as C2 is approached. We then prove a restoration theorem: a singleton report (one that pins the latent value, hence classical internal validation) restores point identification, and the number of singletons needed to recover the r confounded directions is of order r over gamma-squared, where gamma is the domain identification margin. The two results unify the reliability sensitivity bands, the single-cell spike-in bias, the weak-supervision gold-set sample complexity, and the differential-privacy mechanism partition as one structured-coarsening sensitivity-and-restoration theory, and place the coarsening program in the lineage of missing-not-at-random sensitivity analysis, measurement-error double sampling, and verification-bias correction. It is the C2-violation companion to the coarsening-at-random synthesis.

## Archived Files

- `main.pdf` (425377 bytes, Zenodo MD5 `e48caf23e804b2f8d6e9852935438d6d`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.

See the [structured record](record.json) for full metadata, version history, and attribution.
