# Compression Enables Generalization: Wake-Sleep Cycles for Logic Programming with LLM Integration

- **Authors:** Alexander Richard Towell (`0000-0001-6443-9897`)
- **Type:** archival preprint and software release (DreamLog)
- **Category:** AI, logic programming & machine learning
- **Latest Version DOI (v0.13.0):** [`10.5281/zenodo.20617575`](https://doi.org/10.5281/zenodo.20617575) (Concept DOI: [`10.5281/zenodo.20089338`](https://doi.org/10.5281/zenodo.20089338))
- **Archive Publication Date:** 2026-04-09
- **License:** CC-BY-4.0

## Summary

Knowledge bases in logic programming grow through fact accumulation but do not learn. We present DreamLog, a system that compresses its knowledge base through wake-sleep cycles, discovering rules that generalize to unseen entities. On a synthetic crafting domain with invented terms unknown to the LLM, compression enables 64% recall on unseen entities (up from 0%), with symbolic compression alone achieving 53%. A raw LLM baseline achieves 0%, confirming that the compression pipeline is genuinely necessary. On a canonical family tree, the full pipeline achieves 80% recall with 100% precision. A holdout sweep shows 100% recovery of held-out facts at up to 20% holdout in open-world verification mode, with the data density threshold appearing around 30%. These results are consistent with the Solomonoff induction thesis: shorter programs generalize better.

## Consolidated Zenodo Deposits

- Concept [`10.5281/zenodo.19490027`](https://doi.org/10.5281/zenodo.19490027) / latest [`10.5281/zenodo.19490028`](https://doi.org/10.5281/zenodo.19490028) (2026-04-08): Compression Enables Generalization: Wake-Sleep Cycles for Logic Programming with LLM Integration

## Archived Files

- `queelius/dreamlog-v0.13.0.zip` (1003184 bytes, Zenodo MD5 `2597276db73ad05ca994b2aca7255c4f`)

## Scope and Notes

- Not established as externally peer-reviewed; a Zenodo DOI or venue submission does not establish correctness, novelty, or peer review.
- Backfilled central index entry from existing Zenodo metadata and/or ../pubs records; this indexing pass did not re-run code, re-verify proofs, or download and SHA-256-verify archived binaries.
- Multiple historical Zenodo concept families exist for this work and are consolidated here; inspect individual version DOIs when citing exact archived snapshots.
- Consolidated across concept 10.5281/zenodo.20089338 (4 versions, latest v0.13.0 = 10.5281/zenodo.20617575) and earlier standalone conference-paper deposit 10.5281/zenodo.19490027 (10.5281/zenodo.19490028).

See the [structured record](record.json) for full metadata, version history, and attribution.
