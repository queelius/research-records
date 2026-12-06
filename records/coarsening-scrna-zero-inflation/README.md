# Coarsening-at-random conditions for scRNA-seq zero inflation: a reliability-theoretic perspective

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint with companion simulation code
- **Category:** Masked series systems & coarsening at random
- **Latest Version DOI (v0.2.0):** [`10.5281/zenodo.20468532`](https://doi.org/10.5281/zenodo.20468532) (Concept DOI: [`10.5281/zenodo.20414734`](https://doi.org/10.5281/zenodo.20414734))
- **Archive Publication Date:** 2026-05-30
- **License:** CC-BY-4.0

## Summary

The single-cell RNA-sequencing (scRNA-seq) community has long debated whether observed zeros reflect biological absence of expression or technical dropout. Jiang et al. (2022) formalize this as a glass ceiling: existing methods cannot distinguish the two sources from observed counts alone. We show that this glass ceiling is an instance of a known identifiability problem from masked-data reliability statistics: the scRNA-seq zero-inflation problem maps directly onto the masked-cause series-system framework, with ERCC spike-ins playing the role of singleton candidate sets that restore identifiability. Importing the C1, C2, C3 coarsening conditions, we derive four theorems: cell-total consistency for the ZINB MLE; form-robustness of spike-in correction across dropout-function families; heterogeneity-robustness under cell-type mixtures; and an explicit first-order bias bound as a function of the spike-in to endogenous capture-efficiency gap. A closed-form expression for the bias coefficient under NB-plus-logistic dropout is derived; its first-order prediction matches simulation at moderate gap magnitudes to within 1 percentage point. A simulation portfolio confirms each theorem. Cell-total consistency holds to numerical precision; matched spike-in correction recovers per-gene means within 2 percent relative bias, mismatched-form within 3 to 6 percent.

## Companion Archives

- [`10.5281/zenodo.20548555`](https://doi.org/10.5281/zenodo.20548555) (Concept [`10.5281/zenodo.20548554`](https://doi.org/10.5281/zenodo.20548554), 2026-06-04): scrna-coarsening-sims: simulation and analysis code for scRNA-seq zero inflation as coarsening at random

## Archived Files

- `scrna-coarsening.pdf` (519543 bytes, Zenodo MD5 `d4166a1b18229c67b3fba2e6fcf04593`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.
- Consolidated with companion simulation and analysis archive scrna-coarsening-sims (10.5281/zenodo.20548555, concept 10.5281/zenodo.20548554).

See the [structured record](record.json) for full metadata, version history, and attribution.
