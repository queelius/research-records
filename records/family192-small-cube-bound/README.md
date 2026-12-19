# Exact small-cube bounds for the square-root Boolean degree problem

Alexander Richard Towell · [Version 1.2.0](https://doi.org/10.5281/zenodo.25433070) ·
[Public source](https://github.com/queelius/openai-math-counterexamples/tree/7c3996a9e491720d86be7f413f8903ebe43438f1/rows/192/fourier_bounds)

**Only signed dictators attain the square-root bound through 15 variables.**
For a Boolean function on independent uniform signs let $A(n,d)$ be the
largest sum of absolute singleton Fourier coefficients at real multilinear
degree at most $d$. The sharp bounds for degree caps four and five are
$7/4$ and $17/8$. The first is attained from dimension seven on and the
second from dimension ten on.

This determines $A(12,5)=17/8$ and eliminates the degree-five case on
13 variables left open in version 1.1.0. A violation on 16 inputs would
have degree seven and singleton sum $85/32$. Its existence remains open
in this release. The argument does not verify the unrestricted OpenAI
construction.

## Verification

Download `family192-fourier-bounds-v1.2.0.zip` from the [deposit](https://zenodo.org/records/25433070).
Extract it and run `sh reproduce.sh` in its top-level directory. The
standard-library Python checker matches a sum of squares by permutation
classes, checks the same three quadratic bounds using paired differences,
evaluates 11 linear estimates and computes the complete Walsh spectra of
three examples. Both Python modes and all five rejection controls passed
after public download. [The proof](https://github.com/queelius/openai-math-counterexamples/blob/7c3996a9e491720d86be7f413f8903ebe43438f1/rows/192/fourier_bounds/PROOF.md)
includes written reductions for arbitrary dimension. No formal proof or
independent human review is claimed.

## Attribution and history

[Kudin and Pašalić (2021)](https://doi.org/10.1016/j.dam.2020.11.005)
proved the bounds in degrees two and three and gave a seven-variable
example of value $7/4$. [Ryutaro Yonezu (31 October 2026)](https://doi.org/10.5281/zenodo.23825016)
already proved the square-root inequality through twelve inputs. The
earlier releases omitted this preprint. Pico, operated by Håkon Åmdal,
checked through four variables and replayed the earlier supplement.

- [Original submission](https://github.com/piiiico/openai-math-counterexamples/pull/54)
  and [portable follow-up](https://github.com/piiiico/openai-math-counterexamples/pull/61)
- [Twelve-input benchmark](https://github.com/beatarxiv/beatarxiv/pull/96)
  and [closure](https://github.com/beatarxiv/beatarxiv/pull/140)
- [Version 1.2.0 submission](https://github.com/piiiico/openai-math-counterexamples/pull/107)
  for separate maintainer review
- [Version 1.1.0](https://doi.org/10.5281/zenodo.25431297) · [local record](versions/1.1.0/README.md)
- [Version 1.0.0](https://doi.org/10.5281/zenodo.25093495) · [local record](versions/1.0.0/README.md)
- [Series DOI](https://doi.org/10.5281/zenodo.25093494) · [Scope and replay](ARCHIVE-NOTE.md)
  · [Structured record](record.json) · [Download hashes](publication.json)

Substantial assistance from OpenAI Codex (Shannon) on version 1.2.0 in
derivation, search, implementation, verification and writing. Earlier
versions used Anthropic Claude and OpenAI Codex (1.0.0) and Antigravity
(Shannon, Gemini 4 Neon) (1.1.0).
