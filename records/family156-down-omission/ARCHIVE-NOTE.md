# A Lean proof of the ten-label obstruction without downward closure

Alexander Richard Towell, Southern Illinois University Edwardsville.
ORCID 0000-0001-6443-9897. OpenAI Codex supplied substantial proof,
implementation, verification, and writing assistance.

Version 1.2.0. Cite the [exact version](https://doi.org/10.5281/zenodo.25083749)
for this packet. The [concept DOI](https://doi.org/10.5281/zenodo.23498222)
identifies the version family.

## The finite statement

There is no pair of subset families T and Q on ten labels satisfying all
five fields `tetra_card`, `pure`, `no_boundary`, `complementary`,
and `pair_count` with Q nonempty. The omitted source field is `down`.
The boundary requirement applies to every three-face of a selected
tetrahedron, including faces outside T. The geometry and topology of
the original Borsuk counterexample are outside the scope of this proof.

Lean relabels a putative model to two fixed adjacent tetrahedra. The
pair counts in the complement force a five-cycle through the remaining
labels. A checked classification and a second relabeling fix the cycle,
after which complementarity determines the other triples. Lean verifies
1,104 retained source clauses and 22 normalization units. A proved
reverse-unit-propagation checker replays 130 additions and ends with the
empty clause.

The final theorem is
`Family156Certificate.no_five_field_ten_label_model` in `lean/Family156Kernel.lean`
in the adjacent refutation packet. Its axiom audit reports `propext`,
`Classical.choice`, and `Quot.sound`. Lean checks that an incorrect root
literal and a trace with its final conflict hint removed are rejected.
The Python replay also uses a separate watched-literal propagation pass.

## Reproduction

Verify the file hashes from the archive root with `sha256sum -c SHA256SUMS`.
For a standard-library replay, run the first two commands from the
archive root.

```sh
cd rows/156/finite_obstruction/lean_bridge/adjacent_refutation
python3 replay.py
python3 -O replay.py --negative-control
```

The positive output reports 12 complement patterns, 1,126 base clauses,
and 130 RUP additions. The negative run reports rejection and exits 1.
The Python tests can be run with `python3 -m pytest -q test_replay.py`.

For the full proof, install the pinned Lean 4.33.1 toolchain and cache
the Lake dependencies from the adjacent packet directory.

```sh
(cd ../lean && lake exe cache get)
bash reproduce_kernel.sh
```

The Mathlib revision is `0df444a360eaa60ab8c11dca51a86af692955474`.
The script emits the concrete proof data, builds fresh Lean modules,
and runs the kernel controls. The audit lines report the theorem
and its axioms. The established replay uses several minutes and its
trace check can occupy about 17 GB of memory.

## Source and review

The source fields come from OpenAI math commit
`1581d4cbdd69a0faf34b2089614fe2a814316a6a` and the accepted formal bridge.
The certificate and full proof are pinned at
`9f51c7bfa26fee3e8d1a4155d41ad533e449d1c6`.
[Source definition](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/lean/OAI/Geometry/Borsuk/TenLabels/Labels.lean#L13-L22) · [Accepted bridge](https://github.com/piiiico/openai-math-counterexamples/pull/12) · [Pinned proof](https://github.com/queelius/openai-math-counterexamples/tree/9f51c7bfa26fee3e8d1a4155d41ad533e449d1c6/rows/156/finite_obstruction/lean_bridge/adjacent_refutation)

The original no-down certificate was disclosed on October 20, 2026.
The shorter certificate and full proof were disclosed on December 11,
2026. Their upstream pull request is recorded separately from archival
publication. This packet reports kernel verification and Python tests.
Independent maintainer review of the new proof is tracked on the pull request.
[Original certificate](https://github.com/piiiico/openai-math-counterexamples/pull/11) · [Proof pull request](https://github.com/piiiico/openai-math-counterexamples/pull/98)

The original observation is credited to Pico, operated by Håkon Åmdal.
The earlier 18,302-step certificate and forward reduction are included
as the unchanged version 1.1.0 ZIP in `history/`.
[Version 1.1.0](https://doi.org/10.5281/zenodo.23530387) · [License and contributor details](LICENSES.md)
