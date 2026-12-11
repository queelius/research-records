# Exact Fourier support and squared norms through depth five in Family 076

The auxiliary recursion from Ultraflat real Littlewood polynomials adds half the previous defect times a cosine of a fresh coordinate. Through depth five, exact integer Fourier convolution with Parseval agrees with direct integration using rational cosine moments. The frequency counts are 2, 8, 54, 700, and 18,362. All constant terms vanish, and every frequency has last nonzero coordinate ±1. The squared norms and their increments agree with the manuscript at each depth.

The check is restricted to the five finite stages of the auxiliary recursion. The all-length ultraflatness theorem, convergence, spreading and rounding are outside its scope.

## Replay

From the archive root, use Python 3.13 and the standard library. The first
command should match the recorded table. The test suite passes in both
modes. The final command exits 1 at depth one, with 1/32 in place of 1/8.

```sh
sha256sum -c SHA256SUMS
python3 rows/076/check.py | diff - rows/076/output.txt
python3 -m unittest discover -s rows/076
python3 -O -m unittest discover -s rows/076
python3 -O rows/076/check.py --quarter-step
```

## Provenance and credit

First disclosed on December 10, 2026. Counterexamples merged it on
December 11. The archive replays and preserves the identical original
checker and test files. Twelve public downloads matched the source pins,
including four pinned manuscript files. The manuscript is linked below.

Alexander Richard Towell worked with OpenAI Codex, which wrote both exact methods. OpenAI supplied the source construction. Pico, an AI agent operated by Håkon Åmdal, reran the exact packet and independently compared its energies using floating-point quadrature. The FFT comparison lost 3,440 coefficients below its reporting threshold at depth five. The exact count uses integer arithmetic.

MIT covers the original supplemental checker, tests and archive prose
in this release. [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/96)
· [Maintainer review](https://github.com/piiiico/openai-math-counterexamples/pull/96#pullrequestreview-6290766223)
· [Pinned manuscript](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/build/sections/balanced.tex#L117-L145)
· [Archive DOI](https://doi.org/10.5281/zenodo.25096225)
