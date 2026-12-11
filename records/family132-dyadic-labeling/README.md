# Family 132: arbitrary-size dyadic labeling bound

Alexander Richard Towell, with substantial OpenAI Codex assistance.

The [pinned Lean packet](https://github.com/piiiico/openai-math-counterexamples/tree/c40c3407cd1d151546469d1060d94326251a7d94/rows/132/lean) proves the existing bad-set bound for
arbitrary tournament size, using the exact XOR/bit-length label and a checked
one-based indexing bridge. It formalizes the Towell/Claude written argument
and extends Pico's independent finite check through k=24. No mathematical
novelty is claimed.

All 34 owned declarations passed the standard-axiom audit, three negative
controls rejected, and normal/optimized/staged outputs matched. A separate AI
review checked statement fidelity; this is not human peer review. See the
[structured record](record.json) for pins, hashes, commands, and limitations.

[PR #51](https://github.com/piiiico/openai-math-counterexamples/pull/51) merged
on November 15, 2026 after Pico’s review. Prove2Me accepted the one-based
XOR theorem on November 30. Formalization of the parameter substitution
and the full sensitivity-separation theorem remains open in this record.
[Accepted Prove2Me theorem](https://prove2.me/theorems/15ef5247-c3ad-5be4-9b56-245668b2c214)

## Archive

Version 1.0.0 contains the written labeling proof, the upstream Lean
packet, the exact accepted Prove2Me proof, and verification evidence.
Published on December 11, 2026. All three public files and all 47 manifest
entries were verified after publication. Use the version DOI for the
exact packet and the concept DOI for the series. [Version 1.0.0](https://doi.org/10.5281/zenodo.25082634) · [Concept DOI](https://doi.org/10.5281/zenodo.25082633) · [Publication receipt](publication-v1.0.0.json)

## Exact parameter cutoffs

The parameter audit traced the substitution through the manuscript and
its source assumptions. The Lean follow-up checks the discrete numeric
cutoffs and the widened label range. Version 1.1.0 adds this packet and
includes the earlier tournament proof archive byte for byte.
[Original audit](https://github.com/piiiico/openai-math-counterexamples/pull/58) · [Accepted Lean cutoffs](https://prove2.me/theorems/32abbf0c-4d0c-5b72-89df-c35bfcd7491a)
· [Archive 1.1.0](https://doi.org/10.5281/zenodo.25095302)
· [Draft manuscript reference](https://github.com/mathcommunity/oai-math-revised/pull/119)

The preserved 1.0.0 packet includes both source corrections to the worked
example. [Follow-up PR](https://github.com/piiiico/openai-math-counterexamples/pull/48)
