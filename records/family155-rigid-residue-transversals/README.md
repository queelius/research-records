# Explicit rigid residue transversals for the Family 155 tiling gadget

Alexander Richard Towell, with Anthropic Claude Code assistance.

The public supplement gives a rigid residue transversal for each modulus
from four through 27 and for modulus 64. At modulus four, 63 integer lifts
cover all 702 required differences. The counting obstruction at modulus
two gives a lower bound of three. Whether a modulus-three transversal
exists is open in this record. The result concerns one finite gadget in
OpenAI's dimension-three tiling construction. [Pinned public supplement](https://github.com/piiiico/openai-math-counterexamples/tree/9ed7824d15ab52ea4da17001130acd720861240e/rows/155/transversal)

Pico approved the supplement, which merged on November 29, 2026. The
original packet supplies the exact computations and written arguments.
The modulus-four witness was independently replayed for a BeatArXiv
benchmark proposed on December 11, 2026 and merged on December 19, 2026
(`papers/rigid-residue-transversal`); modulus three remains the open target. [Original PR](https://github.com/piiiico/openai-math-counterexamples/pull/63) · [BeatArXiv benchmark PR #93](https://github.com/beatarxiv/beatarxiv/pull/93)

The finite checker and the published witness are available from the pinned
source. The full tiling theorem is outside the scope of these computations.
[Structured record](record.json)

The modulus-three Lean statement uses five consecutive offset values per coordinate. An offset span of at most four on nonzero residues is enough after a common shift. Component translations can also yield the required span. The BeatArXiv verifier uses its own normalization bound for the paper’s predicate. [Upstream statement correction](https://github.com/piiiico/openai-math-counterexamples/pull/85)

[Archive 1.0.0](https://doi.org/10.5281/zenodo.25095476) · [Concept DOI](https://doi.org/10.5281/zenodo.25095475)
· [Draft manuscript reference](https://github.com/mathcommunity/oai-math-revised/pull/123) · [Scope and replay](ARCHIVE-NOTE.md)
