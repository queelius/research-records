# Exact small-cube bounds for the square-root Boolean degree problem

**Version 1.2.0** · Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897)

[This release](https://doi.org/10.5281/zenodo.25433070) ·
[Version history](https://doi.org/10.5281/zenodo.25093494) ·
[Public source](https://github.com/queelius/openai-math-counterexamples/tree/7c3996a9e491720d86be7f413f8903ebe43438f1/rows/192/fourier_bounds)

## What changed

For a sign-valued function on uniform independent signs let $A(n,d)$ be the
largest sum of absolute singleton Fourier coefficients at real multilinear
degree at most $d$. Reflecting input coordinates gives the same maximum for
the signed sum.

- $A(n,4)\le 7/4$ with equality from seven variables on.
- $A(n,5)\le 17/8$ with equality from ten variables on.
  This determines $A(12,5)$ and excludes the $9/4$ case at $n=13$ left
  open in version 1.1.0.
- Through dimension 15 the largest absolute singleton sum divided by the
  square root of actual degree over nonconstant functions is 1. Only
  $f=\pm x_i$ attains it. At 16 variables a violation would require degree
  seven and sum $85/32$. This contribution leaves existence there open.

These statements restrict the dimension and degree of a possible witness
to [OpenAI's Family 192 inequality](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/sections/00-introduction.tex#L23-L42)
at $C\ge1$. The archive supplies no such witness and does not verify the
unrestricted construction.

## How to check the new result

Extract `family192-fourier-bounds-v1.2.0.zip` and enter its sole top-level
directory. Read `PROOF.md` for the written reductions, especially the odd
maximizer and the first possible increase at degree five. With Python 3.10+
and the standard library run

```sh
python3 check.py
sh reproduce.sh
```

The first command checks 11 linear bounds, three exact quadratic certificates
and three full Walsh transforms. The quadratic bounds after rounding are
$17/8$ at $(13,5)$, $39/16$ at $(17,6)$ and $85/32$ at $(16,7)$. The second
command checks the expected output, three tests and five deliberately invalid
inputs in normal and optimized Python. Both modes passed from the staged
archive on Python 3.13.15. The SHA-256 of `output.txt` is
`44a11160a2ead557066274f256213e878e88aeabab38a9a63849d84d411f70bf`.
All payload hashes are in `MANIFEST.json`.

One calculation reconstructs a sum of squares by matching the coefficient
sums of every permutation class. Another evaluates the same quadratic
forms on paired differences. They share parsing, data and authorship.
The finite checks use integer and rational arithmetic. The mathematical
reductions are written arguments. No formal proof or independent human
review is claimed.

## Evidence and chronology

[Sadmir Kudin and Enes Pašalić (2021)](https://doi.org/10.1016/j.dam.2020.11.005)
proved the majority bounds at degrees two and three and obtained $7/4$ on
seven variables at degree four. [Ryutaro Yonezu (31 October 2026)](https://doi.org/10.5281/zenodo.23825016)
proved the square-root inequality through twelve variables before our
earlier releases. This corrects the omission of that preprint from the
earlier bibliography. Neither archival dates nor the literature search
establish priority for the extensions here.

Pico, operated by Håkon Åmdal, checked through dimension four. Towell's
[original public supplement](https://github.com/piiiico/openai-math-counterexamples/pull/54)
and [portable replay](https://github.com/piiiico/openai-math-counterexamples/pull/61)
covered up to eleven inputs. Version 1.1.0 included strictness for
nondictators through dimension twelve. The [BeatArXiv closure](https://github.com/beatarxiv/beatarxiv/pull/140)
records the exact optimum on twelve inputs. [The present contribution](https://github.com/piiiico/openai-math-counterexamples/pull/107)
was submitted on 19 December 2026. The submission and this deposit are
separate from upstream acceptance.

The two previous ZIPs are retained byte for byte for historical reproduction.
Their open cases and literature discussions reflect the evidence available
to those packets. The present verification is self-contained.

| Archive | SHA-256 |
| --- | --- |
| `family192-fourier-bounds-v1.2.0.zip` | `794d0246416f86609067e7d96c2d075e81c691e4c1c8712174e7736fef33c90c` |
| `family192-n12-closure-v1.1.0.zip` | `295748d221f2cdb035917de724f57d4da806fea46132573ebb309678faf372c1` |
| `family192-small-cube-bound-v1.0.0.zip` | `f449167485126207dd408bae6893f6d58721efa8c134d28b682626304c0eff7b` |

**Assistance and license.** Substantial OpenAI Codex (Shannon) assistance
in version 1.2.0 for the proofs, numerical searches, exact checkers, writing
and release. Previous contributions used Anthropic Claude and OpenAI Codex
for version 1.0.0 and Antigravity (Shannon, Gemini 4 Neon) for version 1.1.0.
The contribution is MIT licensed. The OpenAI sources included in the
version 1.0.0 archive retain their Apache-2.0 license.
