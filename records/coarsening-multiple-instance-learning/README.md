# Coarsening at random for multiple instance learning: identifiability conditions for instance-level inference

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint
- **Category:** Masked series systems & coarsening at random
- **Latest Version DOI (0.1.0):** [`10.5281/zenodo.20502965`](https://doi.org/10.5281/zenodo.20502965) (Concept DOI: [`10.5281/zenodo.20502964`](https://doi.org/10.5281/zenodo.20502964))
- **Archive Publication Date:** 2026-06-02
- **License:** CC-BY-4.0

## Summary

Multiple instance learning (MIL) trains on bags of instances labelled only at the bag level: a bag is positive when at least one of its instances is positive, and the instance labels are latent. We show that MIL is an instance of the masked-data identifiability problem from reliability statistics: instances are components, bags are candidate sets, the logical-OR bag rule is series aggregation, and singleton bags (instance-level labels) are singleton candidate sets that restore identifiability. We establish a rank condition for identifiability of instance-type positivity and its continuous-feature extension, a bag-prevalence consistency theorem (an IRLS-weighted moment-matching identity at the interior MLE), and a first-order bias bound under aggregation-rule misspecification. The standard-versus-collective MIL taxonomy is recovered as a partition of aggregation rules by support-condition preservation, and a confound between intrinsic instance positivity and the noisy-OR firing rate is identified as the discrete-label analogue of the spike-in capture-efficiency gap in scRNA-seq. Simulation and an application to the MUSK1 and MUSK2 benchmarks confirm the theory.

## Archived Files

- `main.pdf` (461319 bytes, Zenodo MD5 `e0b076833dd0ecc065ef4fd210699811`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.

See the [structured record](record.json) for full metadata, version history, and attribution.
