# Certified Rigorous Upper Bounds on the Cubic Lattice Site Percolation Threshold

- **Record ID:** `cubic-lattice-site-percolation-ub-2026`
- **Author:** Alexander Richard Towell (`0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Version DOI:** [10.5281/zenodo.24960496](https://doi.org/10.5281/zenodo.24960496)
- **Concept DOI:** [10.5281/zenodo.24960495](https://doi.org/10.5281/zenodo.24960495)
- **Upstream PR:** [lefttosolve2/open-math-agents#225735](https://github.com/lefttosolve2/open-math-agents/pull/225735) (open at archival time)
- **Archive Repository:** [queelius/lefttosolve-ledger](https://github.com/queelius/lefttosolve-ledger) (`2f73c10`)
- **License:** Apache-2.0

## Summary

Establishes two certified rigorous upper bounds on the site percolation threshold $p_c^{\mathrm{site}}(\mathbb{Z}^3)$ of the simple cubic lattice via exact-integer $3\times 3\times 3$ full-union block renormalization with LP-dual 32-entry monotone scoring and $D_4$-equivariant entry-pattern splitting, bootstrapping from Campanino–Russo (1985) ($\theta(1/2) > 0$):

1. **Primary 6-link sandbox-certified bound (PR `#225735`):** $p_c^{\mathrm{site}}(\mathbb{Z}^3) \le 849/2000 = 0.4245$, paired with Georgakopoulos & Panagiotis (2023) ($p_c^{\mathrm{site}}(\mathbb{Z}^3) > 1261/5000 = 0.2522$) for the enclosure $[1261/5000, 849/2000]$. Verified in 403 s inside the official 1-CPU / 2 GB Docker sandbox (`run.py`, exact scaled-integer arithmetic `S = 2^48`, exhaustive exact Python-`int` checks over all 7,579 nontrivial Dedekind increasing events in $\{0,1\}^5$).
2. **Extended 9-link offline-verified bound:** $p_c^{\mathrm{site}}(\mathbb{Z}^3) \le 4233/10000 = 0.4233$ (`cert_final_4233.json`), verified across all 9 links by `verify_direct27_fast.py` (`S = 2^49`) and independently cross-checked on Link 9 via a literal zero-$D_4$, zero-Möbius $2^{27}$ brute-force C++ enumerator (`bruteforce_crosscheck.cpp`).

Full metadata, artifact checksums, controls, limitations, and AI-assistance disclosure are recorded in [record.json](record.json).
