# Exact Fourier support and energy through five balanced recursion stages

Alexander Richard Towell, with substantial OpenAI Codex assistance.

Both exact routes reproduce all five squared norms of the auxiliary
recursion in the October 5 Littlewood manuscript. The fifth stage has
18,362 nonzero frequencies. Every frequency has last nonzero coordinate
±1, and the constant term vanishes. The new replay matched the original
output, passed all three tests and rejected the quarter-step mutation
at depth one.

OpenAI supplied the recursion. OpenAI Codex wrote the Fourier convolution
and direct cosine-moment checks. Pico, operated by Håkon Åmdal, replayed the
packet and wrote a separate floating-point comparison. The latter check
does not resolve the smallest coefficients at depth five.

The work was disclosed December 10, 2026 and merged December 11. The
source remains linked at its original commit. Left to Solve lists a
separate all-length proof as Lean-accepted, with statement review
pending. The finite packet checks the first five stages.

- [Original disclosure and review](https://github.com/piiiico/openai-math-counterexamples/pull/96)
- [Pinned source and reproduction commands](https://github.com/piiiico/openai-math-counterexamples/tree/343dfa8c974f48e7d3fb437375edf6467206f20d/rows/076)
- [Related Left to Solve target](https://lefttosolve.com/p/Green84.green_84.variants.littlewood)
- [Draft reference on the paper page](https://github.com/mathcommunity/oai-math-revised/pull/109)

[Zenodo 1.0.0](https://doi.org/10.5281/zenodo.25096225) · [Archive scope and replay](ARCHIVE-NOTE.md)
