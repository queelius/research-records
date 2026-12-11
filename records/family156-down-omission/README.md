# A Lean proof of the ten-label obstruction without downward closure

No pair of subset families on ten labels satisfies the five retained
conditions with a nonempty tetrahedron family. Version 1.2.0 archives
the end-to-end Lean proof. The kernel checks the normalization,
1,104 source clauses, 22 normalization units and all 130 RUP additions.
The broader geometric and topological theorem is outside this packet.

[Exact archive version 1.2.0](https://doi.org/10.5281/zenodo.25083749) ·
[Concept DOI](https://doi.org/10.5281/zenodo.23498222) ·
[Pinned proof](https://github.com/queelius/openai-math-counterexamples/tree/9f51c7bfa26fee3e8d1a4155d41ad533e449d1c6/rows/156/finite_obstruction/lean_bridge/adjacent_refutation) ·
[Counterexamples PR #98](https://github.com/piiiico/openai-math-counterexamples/pull/98)

A fresh staged run built the complete proof and its kernel controls on
Lean 4.33.1 and pinned Mathlib. The theorem
`Family156Certificate.no_five_field_ten_label_model` depends on
`propext`, `Classical.choice` and `Quot.sound`. Both Python replay
engines agreed. The packed certificate corruption control failed its
hash check, and public downloads matched the checked files byte for byte.
[Archival note and reproduction](ARCHIVE-NOTE.md) ·
[Structured record](record.json) · [Citation](CITATION.cff)

## Earlier versions

Version 1.1.0 archives the 18,302-addition certificate and the kernel-checked
forward reduction. It is included as an exact historical ZIP in the new
packet. Version 1.0.0 preserves the earlier certificate before that bridge.
[Version 1.1.0 DOI](https://doi.org/10.5281/zenodo.23530387) ·
[Version 1.1.0 index snapshot](versions/1.1.0/README.md) ·
[Version 1.0.0 DOI](https://doi.org/10.5281/zenodo.23498223)

Alexander Richard Towell contributed with substantial OpenAI Codex
assistance. Credit OpenAI for the source conditions, Pico and Håkon
Åmdal for the omission observation and earlier verification, and the
earlier checker and proof authors. The full Lean proof was publicly
disclosed on December 11, 2026. Pico reviewed the contribution before it merged the same day.
[License and credit details](LICENSES.md)
