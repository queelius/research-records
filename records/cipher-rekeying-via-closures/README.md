# Cipher Rekeying via Closures

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint
- **Category:** Encrypted search, trapdoor computing & Bernoulli model
- **Latest Version DOI:** [`10.5281/zenodo.20607283`](https://doi.org/10.5281/zenodo.20607283) (Concept DOI: [`10.5281/zenodo.20607282`](https://doi.org/10.5281/zenodo.20607282))
- **Archive Publication Date:** 2026-06-09
- **License:** CC-BY-4.0

## Summary

Unifies cipher values, cipher maps, and cipher data structures under a single SICP-style closure-over-a-secret abstraction. Introduces the rekeying functor as a natural transformation between cipher spaces with different secrets, implemented as a cipher map (constructed by the trusted machine, applied by the untrusted machine). Proves an information-theoretic chain bound H(X | view) >= H(X) - log_2(n+1) for n-step rekeying chains, with no reliance on computational hardness assumptions. Frames the resulting bounded composition depth as a sub-Turing security feature: chain length is the explicit expressivity budget; log_2(n+1) is the explicit confidentiality cost.

## Archived Files

- `main.pdf` (295753 bytes, Zenodo MD5 `99867281bb68ac8e07dc84a03ff13133`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.

See the [structured record](record.json) for full metadata, version history, and attribution.
