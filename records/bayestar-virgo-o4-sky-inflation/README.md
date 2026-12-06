# BAYESTAR and Bilby Sky Areas with and without Virgo in Observing Run O4

- **Author:** Alexander Richard Towell (`0000-0001-6443-9897`, Southern Illinois University Edwardsville)
- **Latest Version DOI (v1.2.0):** [`10.5281/zenodo.24882997`](https://doi.org/10.5281/zenodo.24882997) (Prior v1.0.0: `10.5281/zenodo.24710966`; v1.1.0: `10.5281/zenodo.24768770`; Concept DOI: [`10.5281/zenodo.24710965`](https://doi.org/10.5281/zenodo.24710965))
- **Initial Public Disclosure:** 2026-12-01 (v1.0.0); **v1.2.0 Archived:** 2026-12-06
- **Status:** Published on Zenodo (v1.2.0); revised and resubmitted to *Research Notes of the AAS* (*RNAAS*, `AAS84464R1`) on 2026-12-06 (tracked in [`pubs`](https://github.com/queelius/pubs/blob/master/papers/bayestar-virgo-o4-sky-inflation.yaml)). Not externally peer-reviewed.

## Summary

Across 236 public, non-retracted compact binary merger candidates with paired `BAYESTAR` and `Bilby` sky maps in LIGO–Virgo–KAGRA (LVK) Observing Run O4 (`O4a`, `O4b`, and locally prespecified holdout `O4c`), `BAYESTAR` covered more sky than `Bilby` in `40/41` (`97.6%`) `O4c` candidates listing `H1,L1,V1` in both map headers (median event-by-event 90% area ratio `1.53` vs `1.11` for `15` concurrent `H1,L1` header pairs; one-sided Mann–Whitney `p = 8.6 × 10⁻⁵` on log ratios; tail spillage `0.651` vs `0.580`, `p = 0.0009`). Restricting `O4c` to online `Bilby` maps alone gives the same pass (`37` vs `14`, median ratios `1.64` vs `1.16`, `p = 9.0 × 10⁻⁵`).

Version 1.1.0 incorporates independent adversarial audit refinements (`OpenAI Codex GPT-6.2-Astra xhigh`), including explicit map-header group definitions, the `S240925n` Hanford calibration sensitivity check (GCN 37607/37687), the complementary 17-event (`>= 500 deg²`) sharpening breakdown, and `CLAB_CPUS=16` exact replay documentation for all 160,000 Monte Carlo trials. Underlying O4 data, CSVs, and the frozen O4c confirmatory verdict are unchanged.

## Attribution, Licensing, and AI Disclosure

- Source alerts and sky maps: LVK/IGWN GraceDB (`https://gracedb.ligo.org/`), CC BY 4.0.
- Derived manuscript, supplement, and tables: CC BY 4.0. Code: MIT License.
- AI assistance: Antigravity/Gemini and OpenAI Codex assisted with analysis scripts, independent read-only code and manuscript audits, and prose editing. The author designed the study, approved the holdout protocol, verified automated tests and reproduced outputs, and takes full responsibility for all claims.
