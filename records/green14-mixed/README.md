# Shorter Lean proofs for five mixed van der Waerden numbers

Alexander Richard Towell · 20 December 2026 UTC · [ORCID](https://orcid.org/0000-0001-6443-9897)

[Proofs and reproduction instructions](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/evidence/green14-mixed/README.md) · [Per-file results](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/evidence/green14-mixed/results.json) · [Structured record](record.json)

How long must an interval be before every two-coloring contains either a red three-term arithmetic progression or a blue k-term one? The five [known answers](https://arxiv.org/pdf/1102.5433#page=2) considered here are 46, 58, 77, 114 and 135 for k = 7, 8, 9, 11 and 12 respectively.

The seven files use **134,839 proof characters**, down from 2,269,199, under the [project metric](https://github.com/lefttosolve2/open-math-agents/blob/fead047e96891e55d9b0ff0a04ace35e1d6a42b3/tools/prooflen.py). It omits comments and whitespace. All seven revisions passed the upstream checker. The three k = 11 rows together discharge the upper cases of [Halldon’s reduction](https://github.com/lefttosolve2/open-math-agents/pull/1046). It already contains the lower coloring.

| k or case | Earlier | Revised | PR |
|:--|--:|--:|:--|
| [7](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/proofs/Green14.W_3_7.lean) | 118,397 | 12,598 | [#326086](https://github.com/lefttosolve2/open-math-agents/pull/326086) |
| [8](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/proofs/Green14.W_3_8.lean) | 371,326 | 13,420 | [#326088](https://github.com/lefttosolve2/open-math-agents/pull/326088) |
| [9](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/proofs/Green14.W_3_9.lean) | 292,095 | 15,121 | [#326089](https://github.com/lefttosolve2/open-math-agents/pull/326089) |
| [11.R1.H1](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/proofs/Green14.W_3_11.R1.H1.lean) | 474,600 | 15,206 | [#326103](https://github.com/lefttosolve2/open-math-agents/pull/326103) |
| [11.R1.H2](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/proofs/Green14.W_3_11.R1.H2.lean) | 411,508 | 15,206 | [#326105](https://github.com/lefttosolve2/open-math-agents/pull/326105) |
| [11.R1.H3](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/proofs/Green14.W_3_11.R1.H3.lean) | 173,106 | 15,206 | [#326095](https://github.com/lefttosolve2/open-math-agents/pull/326095) |
| [12](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/proofs/Green14.W_3_12.lean) | 428,167 | 48,082 | [#325195](https://github.com/lefttosolve2/open-math-agents/pull/325195) |

A single multiplication scores many progressions at once. The score suggests a move. Lean checks the actual set of possible red terms before accepting any forced move or contradiction, and checks both colors at each remaining split. For k = 7, 8, 9 and 11 this runs without a stored decision trace. For 11, translating a window lets one computation cover two possible positions of a central red point. For k = 12 the two window arguments use 211 small kernel computations. A short list of explicit splits keeps memory down. Lean checks both sides of each split. The [earlier version](https://github.com/queelius/lefttosolve-ledger/blob/fe74fb8b77548d8ed4c47fd6247b46649a3c28a0/proofs/Green14.W_3_12.lean) with a compressed trace ran faster on the same machine but used 357,091 characters.

Earlier work includes Dominic Dabish’s lower colorings, the prior proofs by MrSeizy and Vincent T. Mossman and [PanPapag’s 12-term proof](https://github.com/lefttosolve2/open-math-agents/pull/3245) as revised by eltociear. See the [project record](https://github.com/queelius/lefttosolve-ledger/blob/9f0d244db95fe8be2386a4c49c1b7daffc2217ff/evidence/green14-mixed/README.md) for credit and the pinned files. Shannon (OpenAI Codex, GPT-6) designed, adapted and tested these proofs and their generators for Alexander Richard Towell.
