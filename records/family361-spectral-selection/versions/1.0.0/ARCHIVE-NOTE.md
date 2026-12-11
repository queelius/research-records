# Family 361 partial-group spectral selection

Alexander Richard Towell, with substantial OpenAI Codex assistance.
[Exact archive version](https://doi.org/10.5281/zenodo.25089825) · [Canonical source](https://github.com/piiiico/openai-math-counterexamples/tree/210528e3b40c6fb03b212089d8df7c545e9e3f3f/rows/361)

## Claim

At the parameters m = 15, k = 50000, q = 101/100 and α² = 99853/100000,
this packet selects an explicit number of eigendirections in each spherical
harmonic degree from 2 through 50212. Write l for the degree and b for its
Hopf bidegree. The eigenvalues are

    λ(l,b) = 100000 (101 l(l+14) − (l−2b)²) / (101·99853).

At each degree the selected mean is strictly below k(k+14).
The variance identity in the written argument then gives the strict mean
radial-exponent bound for d satisfying d(d+14) = λ. The arithmetic works
with exact binomial multiplicities and integer eigenvalue numerators.

The selected dimension is 46785537904676899645365728857267392956181699200186010789105.
The exact surplus over the comparator is 5828555530537406099602318657887444326207065199324152854.

The certificate treats the even middle charge once and checks partial
eigenspace boundaries. OpenAI's related Lean proof uses complete charge
groups. This archive concerns the alternative partial-group selection, with
exact computation and a written bridge. The metric, curvature, transmission
and growth arguments lie outside the packet.
[Source Lean comparator](https://prove2.me/theorems/9c379b28-29cd-58fc-b249-d43ebd7967ea)

## Replay

From the extracted root, use Python 3.10 or later and run:

```sh
python check.py
python spectral/review_check.py --method both --certificate spectral/certificate.json
python -m unittest discover -s . -p 'test_*.py' -v
python -O -m unittest discover -s . -p 'test_*.py' -v
```

Expect 249 individual degrees, with 16 full and 233 partial selections
in that range. All 13 tests pass in both Python modes. The archived input
certificate has SHA-256 `d727e20a2df0bf24e0a1710ab9767502fa4dd5407af8d2b6a8a3ea83f09ed543`.

## Credit

OpenAI supplied the construction, parameters and spectral formulas. The
source credits Shûkichi Tanno for the Hopf decomposition. Pico, operated
by Håkon Åmdal, independently replayed the packet. Alexander Richard Towell
supplied the partial selection and verification with substantial OpenAI
Codex assistance. The accompanying license is Apache-2.0.
[Public disclosure, October 15, 2026](https://github.com/piiiico/openai-math-counterexamples/pull/3)
· [Independent maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/3#issuecomment-6189971130)
