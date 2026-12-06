# Lossless Heap Pruning, Result-Heap Elimination, and Stagnation-Modulated Stopping for HNSW Vector Search

- **Record ID:** `hnsw-lossless-heap-pruning-autoslo`
- **Author:** Alexander Richard Towell (ORCID: `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Concept DOI:** `10.5281/zenodo.24890615`
- **Version DOI (`v1.0.0`):** `10.5281/zenodo.24890616` (https://zenodo.org/record/24890616)
- **Owning Commit:** `1dc98b0ed20d6b07fca01d2178657bb7b6904547` (`pareto/candidates/trackA/evolved-search-controllers`)
- **License:** Apache-2.0

## Summary

This record archives the 8-page paper, written proofs (Theorems 1–3), native C++17 and unmodified upstream `nmslib/hnswlib` v0.8.0 implementations (`kb`, `LazyR`, `NoR`, `LazyC`, `AutoSLO`), automated `pytest` differential test suite, and frozen cluster benchmark artifacts across SIFT-1M, GloVe-1.18M, Natural Questions 768D, MS-MARCO 300K (768D & 1024D BGE-large), and MS-MARCO 1M (768D BGE-base), including zero-shot and 1M in-domain retrained GBDT baselines and 1–64 thread concurrent serving.

## Verification & Disclosure

- Written proofs + `pytest -v tests/hnsw/` (`10 passed, 1 skipped`) + `0/12,000` Theorem 3 uncapped replay disagreements + independent read-only Codex audits.
- Substantial AI engineering and editorial assistance (Antigravity for C++17/Python implementation and cluster orchestration; independent read-only OpenAI Codex audits of proofs, C++ edge cases, numerical tables, statistical estimands, and prose). No human peer review is claimed.
