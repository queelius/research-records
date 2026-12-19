# Exact small-cube bounds for the square-root Boolean degree problem

Alexander Richard Towell, with substantial Anthropic Claude assistance
on the original proof and checkers.

For every n from 1 through 11, the maximum signed singleton Fourier sum divided by square-root real degree among nonconstant Boolean functions on n signs is exactly 1. A dictator attains it. Coordinate flips give the same maximum for absolute singleton sums. At n = 12 the only possible strict violation has degree 5 and singleton sum 9/4, yielding squared ratio 81/80.

The archive includes both exact implementations, the written reductions,
and the portable independent checker. The original PR provides the dated
public disclosure. BeatArXiv merged the benchmark (`papers/boolean-fourier-degree-n12`)
on December 19, 2026, setting the n = 12 witness challenge against the dictator baseline.

- [Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/54)
- [Portable C follow-up](https://github.com/piiiico/openai-math-counterexamples/pull/61)
- [Pinned source](https://github.com/piiiico/openai-math-counterexamples/tree/3e88b2fd41b5ade5affcc196875728c8641a8d0d/rows/192/small_n)
- [Archive version 1.0.0](https://doi.org/10.5281/zenodo.25093495)
- [Archive series](https://doi.org/10.5281/zenodo.25093494)
- [BeatArXiv benchmark (merged PR #96)](https://github.com/beatarxiv/beatarxiv/pull/96)
- [Scope and exact replay](ARCHIVE-NOTE.md)
