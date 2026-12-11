# Exact polynomial identities for the Family 047 affine-space stabilization

Alexander Richard Towell, Southern Illinois University Edwardsville.
ORCID 0000-0001-6443-9897. Version 1.0.0.
[Exact version DOI](https://doi.org/10.5281/zenodo.25085453) · [Concept DOI](https://doi.org/10.5281/zenodo.25085452)

Let R be a commutative ring and put x = s² + u³ + p²F and H = x²F − (1 + 2sx)J − p²J² − pu. For A_R = R[p,s,u,F,J]/(H), the packet verifies the polynomial identities used by the explicit cylinder isomorphism A_R[w] ≅ R[p,s,u,M,E]. The supporting written argument works by mapping coefficient identities from the integers into R.

Two exact implementations expand the exponential automorphism and its inverse, verify that it takes H to H + p³w, and check both round trips for the cylinder coordinates. They agree on a 6,641-term quotient certifying W(e₀) − w = q(H(L) + p³w). Its SHA-256 is a74adf01ee2e0f13c37830a184051da1d706c85b6714704a15157443b4bc97f6.

The evidence concerns the stabilization component of the source's affine-space cancellation example. It consists of exact computation and a written proof. The source's non-polynomiality result, independent maintainer acceptance, and the separate formalization over the complex numbers have their own scopes.
[Written derivation](rows/047/exact/PROOF.md) · [Merged source](https://github.com/piiiico/openai-math-counterexamples/tree/02a746a1381d89ccfbc67dfeeb065c66ddf9ae46/rows/047/exact) · [Complex Prove2Me mission](https://prove2.me/missions/An_explicit_failure_of_complex_affine-space_cancellation)

## Reproduction

From the extracted archive root, run the hash check and then the
standard-library replay. The independent implementation needs `uv`
to obtain its pinned SymPy 1.14.0 dependency.

```sh
sha256sum -c SHA256SUMS
cd rows/047/exact
bash reproduce.sh
INDEPENDENT=1 bash reproduce.sh
```

Expect 18 exact identity checks, 20 unit and integration tests in each
Python mode, and rejection of the deliberate mutations. Both checkers
report the same quotient hash. The fresh replay used Python 3.13.15.
The original submission opened on October 22, 2026 at 01:16 UTC. It
merged on October 23 at 02:29 UTC. This archive was issued on 2026-12-11.
[Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/18) · [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/18#issuecomment-6355980034)

## Credit and license

Alexander Richard Towell contributed with substantial Anthropic Claude assistance, including the independent SymPy implementation. OpenAI supplied the defining polynomial and cylinder construction. Pico, operated by Håkon Åmdal, replayed the standard-library checker and independently cross-checked the quotient. OpenAI Codex assisted with a fresh replay and archival packaging in December 2026.

The original code and prose use MIT. The source manuscript excerpts
retain Apache-2.0 and their notice. The pinned source bundle includes
the original contribution files. The maintainer's separate check is
available at the merged source.
