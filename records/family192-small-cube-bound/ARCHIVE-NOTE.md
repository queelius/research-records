# Exact small-cube bounds for the square-root Boolean degree problem

**Version 1.3.0** · Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897)

[This release](https://doi.org/10.5281/zenodo.25437965) ·
[Previous release](https://doi.org/10.5281/zenodo.25433070) ·
[All versions](https://doi.org/10.5281/zenodo.25093494) ·
[Source at 053a1dd](https://github.com/queelius/openai-math-counterexamples/tree/053a1dd7f6216fc2402e62cf31b73d05f56b8ebe/rows/192/fourier_bounds)

## Main finding

For a nonconstant sign-valued function of up to sixteen independent
uniform signs, the sum of the absolute singleton Fourier coefficients
is at most the square root of the real multilinear degree. Equality is
attained precisely by signed dictators.

Write $A(n,d)$ for the maximum absolute singleton sum at degree at most
$d$ on $n$ signs. This release adds the following bounds.

| Dimension | Cap | Upper bound |
| ---: | ---: | ---: |
| 16 | 7 | $21/8$ |
| 17 | 7 | $43/16$ |
| 18 | 6 | $39/16$ |
| 18 | 7 | $11/4$ |
| 18 | 9 | $3$ |

The first row eliminates the value $85/32$ left open in version 1.2.0.
On seventeen and eighteen signs only degree seven can still give a
strict violation. On seventeen signs, existence would imply an odd
example with sum $170/64$ or $172/64$. Equality in degree nine on
eighteen signs is undecided here. We retain the sharp bounds $7/4$
and $17/8$ at caps four and five, attained from dimensions seven and
ten respectively.

A separate part of the archive determines the first dimension in which
a partition can retain more variance of the input sum than the largest
degree of its cell indicators. Nine signs suffice, by testing unanimity
in three triples. At cap five the sharp values on nine and ten signs are
$36/7$ and $11/2$. Neither the partition nor its sign readout supplies
a violation of the Boolean inequality. The unrestricted construction in
[OpenAI's manuscript](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/sections/00-introduction.tex#L23-L42)
is outside the computation.

## Reproduction

The PDF presents the four proofs in order. In
`family192-fourier-bounds-v1.3.0.zip` each part has a `PROOF.md`
and a `README.md`. The text of Part I records the earlier open case
that Part II resolves. Extract the ZIP, enter its sole top-level
directory and run `sh reproduce.sh` with Python 3.10 or newer.
Only the standard library and a POSIX shell are needed.

Both Python modes passed from the staged ZIP on Python 3.13.15. Each
compared all four output files, ran fourteen tests and rejected nineteen
deliberate errors. The four output SHA-256 digests are

| Part | Output file | SHA-256 |
| --- | --- | --- |
| I | `output.txt` | `44a11160a2ead557066274f256213e878e88aeabab38a9a63849d84d411f70bf` |
| II | `sixteen/output.txt` | `c56083e439cbd7f16021241b1a763b6ed24f9850a07be96278232784eb835cb0` |
| III | `eighteen/output.txt` | `e0295bcd05554b839023df5a0dc2f07eb9e51a5dbdee81bf3cc39a8524393f57` |
| IV | `observations/output.txt` | `5d89704ad479a330326715f0478b72016adbb91e5b3b6e07dce3b97c54233f6a` |

The arithmetic uses integer and rational calculations. For the quadratic
certificates, the paired-difference checks and coefficient matching use
the same data, parsing and authorship. The reductions and interpretation
are written mathematics. No formalization or human peer review is claimed.

## Earlier evidence and attribution

[Sadmir Kudin and Enes Pašalić (2021)](https://doi.org/10.1016/j.dam.2020.11.005)
treated degrees two and three and obtained the degree-four example of
value $7/4$ on seven inputs. [Ryutaro Yonezu](https://doi.org/10.5281/zenodo.23825016)
proved the square-root inequality through twelve inputs on 31 October
2026. These contributions predate the corresponding parts of our work.
The literature search does not establish priority.

Pico, operated by Håkon Åmdal, checked through four inputs. Towell's
[first public packet](https://github.com/piiiico/openai-math-counterexamples/pull/54)
and [portable replay](https://github.com/piiiico/openai-math-counterexamples/pull/61)
covered up to eleven. Versions 1.1.0 and 1.2.0 established strictness
for nondictators through twelve and fifteen inputs respectively. The
[Family 192 submission](https://github.com/piiiico/openai-math-counterexamples/pull/107)
began on 19 December 2026. The extensions in this version were submitted
on 20 December. See also the [BeatArXiv twelve-sign closure](https://github.com/beatarxiv/beatarxiv/pull/140),
[credit correction](https://github.com/beatarxiv/beatarxiv/pull/141)
and [seventeen-sign benchmark proposal](https://github.com/beatarxiv/beatarxiv/pull/143).
Submission, archival release and upstream review are distinct events.

The three earlier ZIPs remain unchanged. Their open cases and literature
discussions reflect the evidence available to those versions. The latest
ZIP contains all four parts needed here, including a manifest.

| File | SHA-256 |
| --- | --- |
| `family192-fourier-bounds-v1.3.0.pdf` | `3f6c4271887c9aa681aab174bcc1d2f4d2035598ef9b9964a6e0a9141475c3b6` |
| `family192-fourier-bounds-v1.3.0.zip` | `8b6613f65b0329dd26758e163467b2e86d2ee2940ffd63bcca55570b14df5b0a` |
| `family192-fourier-bounds-v1.2.0.zip` | `794d0246416f86609067e7d96c2d075e81c691e4c1c8712174e7736fef33c90c` |
| `family192-n12-closure-v1.1.0.zip` | `295748d221f2cdb035917de724f57d4da806fea46132573ebb309678faf372c1` |
| `family192-small-cube-bound-v1.0.0.zip` | `f449167485126207dd408bae6893f6d58721efa8c134d28b682626304c0eff7b` |

**Credit and license.** Substantial OpenAI Codex (Shannon) assistance
in versions 1.2.0 and 1.3.0 for derivation, numerical search, exact
verification, writing and release. Earlier contributions used Anthropic
Claude and OpenAI Codex for version 1.0.0 and Antigravity (Shannon,
Gemini 4 Neon) for version 1.1.0. The contribution is MIT licensed.
The OpenAI sources in the version 1.0.0 ZIP retain Apache-2.0.
