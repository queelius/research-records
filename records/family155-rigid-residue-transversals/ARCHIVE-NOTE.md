# Explicit rigid residue transversals and the modulus-three scope correction for Family 155

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Version 1.0.0](https://doi.org/10.5281/zenodo.25095476) · [Concept DOI](https://doi.org/10.5281/zenodo.25095475)

The packet constructs explicit rigid residue transversals at all integer moduli 4 through 27 and at 64. The modulus-four witness uses 63 nonzero-residue lifts to realize all 702 required differences. Counting rules out modulus two. Modulus three is the open case in this packet.

Two independent exact implementations replay the witnesses and counting and union-bound arithmetic. The archive preserves the later correction on reducing a candidate at modulus three to the fixed five-value Lean alphabet. The published Lean predicate uses offsets in a fixed alphabet. A coordinatewise span of at most four on the nonzero residues suffices after a common shift. Translations of useful-pair components can supply that span. The BeatArXiv proposal checks the unrestricted difference-covering predicate with its own finite normalization bound. The full tiling theorem has a separate geometric argument.

## Replay

From the extracted packet root, run the source manifest and both checkers.

```sh
sha256sum -c SHA256SUMS
JOBS=2 bash reproduce.sh
```

The fresh replay used Python 3.13.17. It passed both exact
implementations, 21 unit tests in each Python mode, and
5 expected rejections per implementation per mode.
The canonical summary SHA-256 is `b77381ffefde01889abc5cad99b44caa60dcfe558b5354fc6611a003c425521a`.

## Credits and sources

Alexander Richard Towell contributed with Anthropic Claude assistance on the exact checks and written proof. OpenAI supplied the geometric gadget. Pico, operated by Håkon Åmdal, replayed the contribution and reviewed the correction. OpenAI Codex assisted with archival replay and the BeatArXiv adaptation.

Supporting code and prose use MIT. Included manuscript material keeps
Apache-2.0. The original PR opened on 2026-11-29 and merged on
2026-11-29. This archive was published on 2026-12-11.

- [Original disclosure](https://github.com/piiiico/openai-math-counterexamples/pull/63)
- [Pinned merged packet](https://github.com/piiiico/openai-math-counterexamples/tree/b61a6677bd3b947c81d8d6faea12dc757942dd71/rows/155/transversal)
- [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/63#pullrequestreview-6105164149)
- [Statement-scope correction](https://github.com/piiiico/openai-math-counterexamples/pull/85)
- [BeatArXiv benchmark proposal](https://github.com/beatarxiv/beatarxiv/pull/93)
