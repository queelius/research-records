# Exact small-cube bounds for the square-root Boolean degree problem

Alexander Richard Towell, with substantial Anthropic Claude assistance on
derivation, the two implementations, and exposition, and OpenAI Codex
assistance on review and archive verification. [Version citation](https://doi.org/10.5281/zenodo.25093495)

## Claim

For nonconstant Boolean f on n signs, let d be its real multilinear
degree and L its sum of singleton Fourier coefficients. For every n
from 1 through 11, the exact maximum of L/√d is 1. A dictator attains it.
Input sign flips give the same maximum for the absolute singleton sum.

At n = 12, the only possible strict violation has d = 5 and L = 9/4.
The associated squared ratio would be 81/80. The source proves this
reduction by combining 55 rational dual certificates, exact Boolean
Fourier granularity, restriction averaging, and an enumeration at
degree three. The existence of a twelve-variable witness remains open
in this packet. The degree-two and degree-three corollaries are the
known cases attributed to Kudin and Pašalić in the source.

## Evidence

The packet contains the portable public version of the two exact
implementations and the written proof of their mathematical reductions.
It reproduces the 55 exact certificate values, the relevant degree-three
maxima and the upper-bound table. The Python and independent C/Python
systems agree on the canonical hash:

`7f6c7fef227e10728bd4a6577f194d4fe3beef84d577ae0458cfcffaca9bb374`

Run `INDEPENDENT=1 OMP_NUM_THREADS=8 bash reproduce.sh` with Python 3,
GCC and OpenMP. The fresh x86-64 replay used Python 3.12.12 and GCC 13.3.0.
It regenerated the certificate, passed 33 tests per Python mode, and
reproduced the independent C output. The end-to-end replay checked
the deliberate mutations in both implementations. In particular the
proposed extension to n = 12 is rejected at degree five.

## Source and credit

The original audit first appeared in PR #54 on November 29, 2026. PR #61
added the portable C fallback. Pico, operated by Håkon Åmdal, supplied the
predecessor enumeration through four variables and later reviewed the
two submissions, including a separate ARM replay of the scalar fallback.
OpenAI supplied the underlying question and general unboundedness
construction. The contribution is MIT licensed. Included manuscript files
retain Apache-2.0.

[Original audit](https://github.com/piiiico/openai-math-counterexamples/pull/54) · [Portability supplement](https://github.com/piiiico/openai-math-counterexamples/pull/61)
· [BeatArXiv benchmark proposal](https://github.com/beatarxiv/beatarxiv/pull/96)
· [Kudin and Pašalić](https://doi.org/10.1016/j.dam.2020.11.005)
