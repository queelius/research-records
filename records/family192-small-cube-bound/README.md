# Exact small-cube bounds for the square-root Boolean degree problem

Alexander Richard Towell · [Version 1.3.0](https://doi.org/10.5281/zenodo.25437965) ·
[PDF](https://zenodo.org/records/25437965/files/family192-fourier-bounds-v1.3.0.pdf) ·
[Public source](https://github.com/queelius/openai-math-counterexamples/tree/053a1dd7f6216fc2402e62cf31b73d05f56b8ebe/rows/192/fourier_bounds)

**Only signed dictators attain the square-root bound through 16 variables.**
For nonconstant sign-valued functions on these cubes the absolute singleton
Fourier sum divided by the square root of the real multilinear degree is
at most one. The sharp all-dimensional singleton bounds at caps four and
five are $7/4$ and $17/8$, attained from seven and ten signs respectively.

The degree-seven bound on sixteen inputs is $21/8$. This excludes the
$85/32$ case left in version 1.2.0. A strict violation on seventeen or
eighteen signs must have degree seven. At that cap the new upper bounds
are $43/16$ and $11/4$. On seventeen signs the existence question reduces
to odd examples with sum $170/64$ or $172/64$. Neither is claimed to exist.

The last part studies partitions at low degree. Nine signs suffice for
a strict gain in retained variance. The sharp values at cost five on
nine and ten signs are $36/7$ and $11/2$. This separate objective comes
from the OpenAI paper. A violating Boolean witness and unrestricted
amplification remain outside the checks.

## Verification

Download `family192-fourier-bounds-v1.3.0.zip` from the
[deposit](https://zenodo.org/records/25437965). Extract it and run
`sh reproduce.sh` in the top-level directory with Python 3.10 or newer.
Both normal and optimized Python passed after public download. Each
mode reproduced four reports, ran fourteen tests and rejected nineteen
deliberate errors. The two calculations of each quadratic bound use
the same data, parser and authorship. The reductions are written
mathematics. No formalization or independent human review is claimed.

## Predecessors and history

[Kudin and Pašalić (2021)](https://doi.org/10.1016/j.dam.2020.11.005)
proved the degree-two and degree-three bounds and gave a seven-variable
example of value $7/4$. [Ryutaro Yonezu (31 October 2026)](https://doi.org/10.5281/zenodo.23825016)
proved the square-root bound through twelve inputs before the early
releases, which omitted that preprint. Pico, operated by Håkon Åmdal,
checked through four variables and replayed the earlier supplement.

- [First submission](https://github.com/piiiico/openai-math-counterexamples/pull/54)
  and [portable follow-up](https://github.com/piiiico/openai-math-counterexamples/pull/61)
- [Versions 1.2.0 and 1.3.0 submitted for separate review](https://github.com/piiiico/openai-math-counterexamples/pull/107)
- BeatArXiv [twelve-sign benchmark](https://github.com/beatarxiv/beatarxiv/pull/96),
  [closure](https://github.com/beatarxiv/beatarxiv/pull/140),
  [credit correction](https://github.com/beatarxiv/beatarxiv/pull/141)
  and [seventeen-sign benchmark proposal](https://github.com/beatarxiv/beatarxiv/pull/143)
- [Version 1.2.0](https://doi.org/10.5281/zenodo.25433070) · [local record](versions/1.2.0/README.md)
- [Version 1.1.0](https://doi.org/10.5281/zenodo.25431297) · [local record](versions/1.1.0/README.md)
- [Version 1.0.0](https://doi.org/10.5281/zenodo.25093495) · [local record](versions/1.0.0/README.md)
- [Series DOI](https://doi.org/10.5281/zenodo.25093494) · [Scope and replay](ARCHIVE-NOTE.md)
  · [Structured record](record.json) · [Download hashes](publication.json)

Substantial assistance from OpenAI Codex (Shannon) on versions 1.2.0 and
1.3.0 in derivation, search, implementation, verification and writing.
Earlier versions used Anthropic Claude and OpenAI Codex (1.0.0) and
Antigravity (Shannon, Gemini 4 Neon) (1.1.0).
