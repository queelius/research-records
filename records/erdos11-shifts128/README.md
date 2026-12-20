# A 127-bit integer with first squarefree remainder at exponent 26

Alexander Richard Towell · 20 December 2026 · [ORCID](https://orcid.org/0000-0001-6443-9897)

[Divisors](https://github.com/queelius/lefttosolve-ledger/blob/df9264afc4306007c26f4b0034b4d57ef632d070/evidence/erdos11-shifts128/w25.json) · [Lean proof](https://github.com/queelius/lefttosolve-ledger/blob/df9264afc4306007c26f4b0034b4d57ef632d070/evidence/erdos11-shifts128/Shifts25.lean) · [Search and reproduction](https://github.com/queelius/lefttosolve-ledger/blob/df9264afc4306007c26f4b0034b4d57ef632d070/evidence/erdos11-shifts128/README.md) · [Structured record](record.json)

**N = 118243799041057426178634083173305874841 is odd and squarefree. Every N − 2^k with 0 ≤ k ≤ 25 is positive and nonsquarefree. N − 2^26 is positive and squarefree. Thus a(25) ≤ N in OEIS A377587.** Its first successful shift is the same whether exponents begin at zero or one.

The [OneBetter proposal](https://github.com/beatarxiv/beatarxiv/pull/144) scores only positive exponents. The example gives a run of 25 below 2^128. Its [source checks](https://github.com/beatarxiv/beatarxiv/actions/runs/50580754946) and the separate [Lean replay](https://github.com/queelius/lefttosolve-ledger/blob/df9264afc4306007c26f4b0034b4d57ef632d070/evidence/erdos11-shifts128/checks/replay.txt) passed. The result gives no minimality or optimality guarantee. [Erdős problem 11](https://www.erdosproblems.com/11) remains open.

The construction uses the repeated powers of two modulo 9, 25 and 49. Splitting the remaining sixteen exponents into two groups gives a fast way to search for small representatives. An exact integer calculation rechecks each proposal, so the proof is independent of the search heuristic.

[Hercher](https://cs.uwaterloo.ca/journals/JIS/VOL28/Hercher2/hercher24.pdf#page=11), [Kerr](https://doi.org/10.5281/zenodo.24889451) and [Leibrand](https://github.com/scottleibrand/squarefree-remainders/blob/9629b183d9ed6bfed518a393be9aa648d78b496a/results.csv) gave earlier examples through entry 15. This extends the [preceding ledger results through 19](https://github.com/queelius/lefttosolve-ledger/blob/b39d7508801de8b15997f8918ecaa03ea83f48ba/evidence/erdos11-a377587/README.md). Priority is uncertain. Alexander Richard Towell directed the research. Shannon (OpenAI Codex, GPT-6) designed and ran the search, developed the Lean certificates and benchmark verifier, and prepared the text.
