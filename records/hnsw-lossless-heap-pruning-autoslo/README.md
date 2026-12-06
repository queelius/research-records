# Lossless Heap Pruning, Certified Fetch Skipping, and Result-Heap Elimination for HNSW Vector Search

- **Record ID:** `hnsw-lossless-heap-pruning-autoslo`
- **Author:** Alexander Richard Towell (ORCID: `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Concept DOI:** `10.5281/zenodo.24890615`
- **Latest Version DOI (`v2.0.0`):** `10.5281/zenodo.24896102` (https://zenodo.org/record/24896102)
- **Previous Version (`v1.0.0`):** `10.5281/zenodo.24890616`
- **GitHub Release Mirror (`hnsw-lossless-heap-pruning-autoslo/v2.0.0`):** https://github.com/queelius/research-records/releases/tag/hnsw-lossless-heap-pruning-autoslo/v2.0.0
- **Owning Commit:** `d02c12b955a96f0045b5a7c64a44c47acc3eca33` (`pareto/candidates/trackA/evolved-search-controllers`)
- **License:** Apache-2.0

# Archive Note: Lossless Heap Pruning, Certified Fetch Skipping, and Result-Heap Elimination for HNSW Vector Search (v2.0.0)

- **Version:** `2.0.0` (extends v1.0.0 under Concept DOI `10.5281/zenodo.24890615`)
- **Author:** Alexander Richard Towell (`lex@metafunctor.com`, ORCID `0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Owning Local Commit:** `d02c12b955a96f0045b5a7c64a44c47acc3eca33` (`pareto/candidates/trackA/evolved-search-controllers`)
- **Archive entries:** 143 regular files (10-page two-column paper, LaTeX source, 9 vector figures, C++17 & unmodified upstream `nmslib/hnswlib` v0.8.0 commit `3f342966`, Python scripts, `pytest` differential suite, and frozen cluster JSON/Markdown artifacts)
- **License:** Apache-2.0

## What Is New in v2.0.0

Adds **Theorem 4 (`CertSkip`: Certified Quantized-Fetch and Disk-Page Skipping)**:
- Pairs Theorem 1's monotonic bound with deterministic per-vector `SQ8` Cauchy-Schwarz (cosine) and scale-aware `double` reverse-triangle (squared L2) lower bounds (`SQ8-FP32q`, zero-overflow AVX2 `uint7xint8` `SQ8-INT8q`, and 4-bit `SQ4` control).
- Verified across 7,500 real 1M/768D/1024D queries x 5 certified RAM variants (`37,500` query-arm checks): **0 audited false skips** and **0 ordered top-k ID or hop-count disagreements** against matched FP32 arms, plus adversarial exact-match large-norm L2 unit test (`q = x = (43,...,43)`).
- Selected `CertSkip` configurations cut FP32 fetches by **75.4%-85.2%** vs fixed-beam FP32, reach **2.50x-2.79x QPS** on buffered disk `pread()` neural RAG (**2.27x-2.35x QPS and 1.32x-1.64x p99** with `NoR+LazyC`), lift 1024D 1T RAM `NoR+LazyC` to **1.89x QPS / 1.19x p99**, and reach **1.92x-2.26x concurrent 16-32T RAM QPS** on neural RAG at identical within-policy recall.
- Preserves all v1.0.0 results (Theorems 1-3, single-index Xeon Gold 6338 SIMD ablation, zero-leakage `AutoSLO` + 1-64T serving, 1M 768D MS-MARCO & 300K 1024D BGE-large, and 1M in-domain retrained DARTH/LAET GBDTs) within a concise **10-page two-column** manuscript independently audited by read-only OpenAI Codex.

## Limitations & Controls

- Buffered `pread()` timings reflect syscall/copy overhead with OS page cache enabled rather than cold unbuffered `O_DIRECT` SSD reads; exact syscall reductions (`75.4%-76.7%`) give the cache-independent read-count savings.
- `SQ8` codes require `ceil(D/32)*32 + 20` bytes/vector in RAM (`788 MB` for 1M x 768D vs `3.07 GB` FP32).
- No human peer review or Lean/Coq kernel formalization is claimed.

## Reproduction

Unzip `hnsw-lossless-heap-pruning-autoslo-v2.0.0.zip` and run `pytest -v tests/hnsw/` (expected: `11 passed, 1 skipped` without `sklearn`).

## AI Assistance Disclosure

Substantial AI engineering and editorial assistance (Antigravity for C++17/Python implementation and cluster orchestration; independent read-only OpenAI Codex audits of proofs, C++ edge cases, numerical tables, statistical estimands, and prose). No human peer review is claimed.
