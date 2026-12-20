# Long runs of nonsquarefree remainders below 2¹²⁸

Alexander Richard Towell · 20 December 2026 · [ORCID](https://orcid.org/0000-0001-6443-9897)

**The prime 89796655434089388190762012458034636229 has first squarefree remainder at exponent 26, giving an upper bound for a(25) in OEIS A377587. The prime 186029201389631469777907725060177639451 is congruent to 7 modulo 36 and has first success at exponent 24. Both inputs fail at exponent zero.** For each input n, subtract powers of two separately from the same n.

| Input | Counting convention | Certified failures | Evidence |
|:--|:--|--:|:--|
| 89796655434089388190762012458034636229 | positive exponents | 25 | [divisors](https://github.com/queelius/lefttosolve-ledger/blob/516717218e681d97627b3e46a49a00bd7a13fbc4/evidence/erdos11-shifts128/p25.json) · [Lean](https://github.com/queelius/lefttosolve-ledger/blob/516717218e681d97627b3e46a49a00bd7a13fbc4/evidence/erdos11-shifts128/Prime25.lean) |
| 186029201389631469777907725060177639451 | prime ≡ 7 (mod 36), including exponent zero | 24 | [divisors](https://github.com/queelius/lefttosolve-ledger/blob/516717218e681d97627b3e46a49a00bd7a13fbc4/evidence/erdos11-shifts128/mod7_23.json) · [Lean](https://github.com/queelius/lefttosolve-ledger/blob/516717218e681d97627b3e46a49a00bd7a13fbc4/evidence/erdos11-shifts128/Mod7Prime23.lean) |

[Construction and all four examples](https://github.com/queelius/lefttosolve-ledger/blob/516717218e681d97627b3e46a49a00bd7a13fbc4/evidence/erdos11-shifts128/README.md) · [Replay](https://github.com/queelius/lefttosolve-ledger/blob/516717218e681d97627b3e46a49a00bd7a13fbc4/evidence/erdos11-shifts128/checks/replay.txt) · [Record](record.json). The Lean proofs establish the first successful exponent and primality where stated. The accompanying computation rechecks all 1,088 rows with integer arithmetic. No minimum or optimum is claimed. All four examples have squarefree representations. The special primes exceed the range in Harman and Paquin’s Theorem 7. Erdős problem 11 remains open.

**Positive shifts.** [Hercher](https://cs.uwaterloo.ca/journals/JIS/VOL28/Hercher2/hercher24.pdf#page=11), [Kerr](https://doi.org/10.5281/zenodo.24889451) and [Leibrand](https://github.com/scottleibrand/squarefree-remainders/blob/9629b183d9ed6bfed518a393be9aa648d78b496a/results.csv) give entries through 15. The [earlier ledger](https://github.com/queelius/lefttosolve-ledger/blob/b39d7508801de8b15997f8918ecaa03ea83f48ba/evidence/erdos11-a377587/README.md) supplied bounds through 19. The first [OneBetter proposal](https://github.com/beatarxiv/beatarxiv/pull/144) uses the [initial 25-shift example](https://github.com/queelius/lefttosolve-ledger/blob/516717218e681d97627b3e46a49a00bd7a13fbc4/evidence/erdos11-shifts128/Shifts25.lean). The smaller prime improves the bound for [A377587](https://oeis.org/A377587) at the same score.

**Restricted primes.** [Harman and Paquin](https://arxiv.org/pdf/2610.07214#page=14) checked primes below 100 million in this class and found a maximum first success of 5. [Leibrand](https://doi.org/10.5281/zenodo.25367277) gives an example at 12. The [second OneBetter proposal](https://github.com/beatarxiv/beatarxiv/pull/146) includes exponent zero and checks a Lucas primality certificate. Both benchmark proposals passed their checks. Maintainer review is pending. Priority is uncertain.

Alexander Richard Towell directed the research. Shannon (OpenAI Codex, GPT-6) designed and ran the searches, generated Lean proofs, developed the two benchmark verifiers and prepared the text. No human peer review is claimed.
