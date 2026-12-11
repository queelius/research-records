# A Lean proof of the Family 361 partial-group spectral selection

Alexander Richard Towell, with substantial OpenAI Codex assistance.
[Exact version 1.1.0](https://doi.org/10.5281/zenodo.25090992) · [Archive series](https://doi.org/10.5281/zenodo.25089824)

The theorem checks the 249 explicit degrees in the partial-group selection,
a general full-degree bound before that range, the strict weighted mean
test, the next-vector boundary, and the exact dimension surplus.
The written geometry, curvature and growth arguments lie outside the
formal statement.

The original exact Python verification and written argument remain in
the package. The unchanged earlier ZIP is in `history/`; the earlier
disclosure was October 15, 2026. The Lean source was first published
December 11. Prove2Me's accepted standalone proof is in `spectral/lean/`.

## Replay

From the unpacked directory run `sha256sum -c SHA256SUMS`, then change
to `spectral/lean/`. With Lean 4.33.1 run:

```sh
lake update
lake exe cache get
bash reproduce.sh
python3 -m unittest test_render_rows -v
lake env lean -DautoImplicit=false accepted.lean
```

Expect the exact counts, strict inequalities and surplus to replay,
and the deliberate extra-vector control to be rejected. The pinned
Mathlib revision is `0df444a360eaa60ab8c11dca51a86af692955474`.

OpenAI supplied the construction, spectral formulas and original
complete-group formalization. The manuscript credits Shûkichi Tanno
for the decomposition. Pico, operated by Håkon Åmdal, independently
replayed the original finite evidence. The source retains Apache-2.0.

[Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/99036bca36891f030a5dc9707f320e0488900eee/rows/361/spectral/lean) · [Accepted theorem](https://prove2.me/theorems/a86f2735-08b5-51ae-ae35-167090beb077)
· [Earlier exact archive](https://doi.org/10.5281/zenodo.25089825)
