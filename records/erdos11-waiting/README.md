# Waiting for a squarefree remainder in Erdős problem 11

**Alexander Richard Towell** · 20 December 2026 · [Version 1.0.0 on Zenodo](https://doi.org/10.5281/zenodo.25440462)

[Read the preprint](https://zenodo.org/records/25440462/files/squarefree-waits.pdf) · [Download the verification archive](https://zenodo.org/records/25440462/files/squarefree-waits-v1.0.0.zip) · [Publication receipt](publication-receipt.json) · [Structured record](record.json)

Subtract 2, 4, 8 and successive powers of two from an odd integer greater than one. How long does it take to get a positive remainder with no prime square factor? **Every such integer below 2⁶⁴ succeeds by exponent 16, and some need all 16 trials.** The largest first successful exponent stays 16 even if the first trial subtracts one. [Erdős problem 11](https://www.erdosproblems.com/11) remains open.

## Longer waits and their frequency

With positive exponents, the input 5570800711667488571843 first succeeds at 18. Allowing exponent zero gives an immediate success for that input. The two starting conventions matter when comparing searches. For [OEIS A377587](https://oeis.org/A377587) the new bounds are

* 2⁶⁴ < a(16) ≤ a(17) ≤ 5570800711667488571843
* a(18) ≤ a(19) ≤ 515708506729544668942859993

The exact minima for these four terms are unknown. The [density tables](https://github.com/queelius/lefttosolve-ledger/tree/ebb68a7e96c59458c9d3e96688241c3fcb6c0ef1/evidence/erdos11-a377587/density) enclose failure and first-success probabilities through exponent 110.

[Temporary failures](https://github.com/queelius/lefttosolve-ledger/tree/ebb68a7e96c59458c9d3e96688241c3fcb6c0ef1/evidence/erdos11-tail) are the inputs that still fail after r trials but eventually succeed. Their density decreases faster than every inverse power of r. The limiting fraction of successful exponents has a [smooth density on its positive part](https://github.com/queelius/lefttosolve-ledger/blob/ebb68a7e96c59458c9d3e96688241c3fcb6c0ef1/evidence/erdos11-tail/smooth.md), with a possible atom at zero. The [local limit](https://github.com/queelius/lefttosolve-ledger/blob/ebb68a7e96c59458c9d3e96688241c3fcb6c0ef1/evidence/erdos11-tail/local.md) gives individual probabilities. The uniform distribution function error through X has order 1/log X for either normalization. The argument uses determinant estimates in [Bachmann's recent preprint](https://arxiv.org/abs/2612.09531v1). Further results on rates require additional hypotheses stated in the paper.

The [full count table](https://github.com/queelius/lefttosolve-ledger/blob/ebb68a7e96c59458c9d3e96688241c3fcb6c0ef1/evidence/erdos11-a377587/density/counts.md) encloses all 6,215 probabilities through 110 trials. The law with 110 fixed trials has four peaks. For each r ≥ 10⁸ the success count among odd inputs between 2ʳ and 2ʳ⁺¹ has [at least ten separated peaks](https://github.com/queelius/lefttosolve-ledger/tree/ebb68a7e96c59458c9d3e96688241c3fcb6c0ef1/evidence/erdos11-tail/modes). This conclusion is unconditional and computer-assisted.

## Verification and prior work

The [64-bit exclusion](https://github.com/queelius/lefttosolve-ledger/tree/ebb68a7e96c59458c9d3e96688241c3fcb6c0ef1/evidence/erdos11-a377587/lower) depends on the mathematical case split and exhaustive computations. A fresh replay reproduced all 120 progression shards and four event tables. Separate programs checked progression counts and selected samples. Lean checked 17 declarations covering a finite waiting bound, individual witnesses and the ten candidates left by the search. The full enumeration and analytic proofs are outside those formal checks. The 54-page paper rebuilt byte for byte. Both public downloads matched the sealed files.

[Hercher](https://cs.uwaterloo.ca/journals/JIS/VOL28/Hercher2/hercher24.html), [Kerr](https://doi.org/10.5281/zenodo.24889451) and [Leibrand](https://doi.org/10.5281/zenodo.25386889) reported the first fifteen sequence entries. Earlier distribution results include [Sun and Zhao](https://arxiv.org/html/2609.13894v1#S6), [Cassidy's project](https://github.com/eliottcassidy2000/math/blob/29a613123f05cec686171c8a4e6fa9c4de1695be/05-knowledge/results/erdos11_exact_density_square_phase_refinement_20261129/README.md) and [Leibrand's one-power law](https://github.com/scottleibrand/squarefree-remainders/blob/ec1e617d172e4c0eebe7abca439032e3cdd390b9/papers/one-power-law/one-power.tex). The formalization follows [LordMike's argument](https://github.com/lefttosolve2/open-math-agents/pull/36143) for the single-class property. The paper and archive give fuller references. Priority remains uncertain.

Shannon (OpenAI Codex, GPT-6) developed the arguments, software, Lean proofs, figures and exposition for Alexander Richard Towell. The cross-checks share this authorship. Computation used SIUE through Rackmutt. No independent human review is claimed. The archive is licensed under Apache-2.0.

Towell, Alexander Richard (2026). *Waiting for a squarefree remainder in Erdős problem 11*. Version 1.0.0. Zenodo. [10.5281/zenodo.25440462](https://doi.org/10.5281/zenodo.25440462).
