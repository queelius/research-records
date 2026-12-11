# Family 272 geometry-to-channel certificate

Alexander Richard Towell, with substantial OpenAI Codex assistance.
[Exact archive version](https://doi.org/10.5281/zenodo.25090708) · [Pinned merged source](https://github.com/piiiico/openai-math-counterexamples/tree/32b8c0fb1c374925b80b4fa039ad05fba2b2ecc5/rows/272)

## Verified scope

The geometry packet certifies twenty distinct real projective points and
checks all 184,756 ten-point subsets by rigorous determinant enclosures.
The tensor packet gives a rank-80 Choi matrix of a composition of two
dimension-ten PPT maps, with one hundred exact polynomial kernel identities.
The positive-partial-transpose (PPT) channel completion is trace-preserving
in dimension 21. It certifies the Choi matrices of the channel and its square,
including positive Gram factors, output partial-transpose invariance, and
the exact corner that equals the rank-80 matrix.

The square's non-entanglement-breaking consequence uses that corner and the
written argument linking the tensor kernel to the geometry. The operational
secret-key theorem lies outside this package. The integer coordinates
describe this particular instantiation of the source construction.

## Replay

Use Python 3.10 or newer. From the extracted directory, install the pinned
dependencies and run:

```sh
python -m pip install -r rigorous/requirements-dev.txt
python -m rigorous verify
python -m rigorous.independent_minor_check
python -m tensor rigorous/pencil.json
python tensor/review_check.py
python -m channel tensor/certificate.json
python channel/review_check.py tensor/certificate.json --channel-certificate channel/certificate.json
python -m pytest -q rigorous tensor channel
```

The archived logs include the standard and optimized primary replays,
the independent checkers and the 73-test replay. See `source-proof.json`
for the exact merged file hashes. The replay checks rank 51 for the channel
Choi matrix, rank 137 for its square, and rank 80 for the square's corner.

## Provenance and credit

OpenAI supplied the manuscript and the geometric, tensor and channel
constructions. Pico, operated by Håkon Åmdal, supplied the predecessor
numerical audit, maintainer replay and separate checks. The contributed
code, validation artifacts and written bridges are from Alexander Richard
Towell, with substantial OpenAI Codex assistance. Each packet retains its
Apache-2.0 license and detailed credit. The original disclosures are dated
separately from this archive.

[Geometry PR #1](https://github.com/piiiico/openai-math-counterexamples/pull/1)
· [Tensor PR #2](https://github.com/piiiico/openai-math-counterexamples/pull/2)
· [Channel PR #4](https://github.com/piiiico/openai-math-counterexamples/pull/4)
