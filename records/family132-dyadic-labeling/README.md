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

[PR #51](https://github.com/piiiico/openai-math-counterexamples/pull/51) was
submitted on 2026-11-15 and awaits independent upstream rerun/review. The full
sensitivity-separation theorem and parameter substitution remain unchecked;
the census classification stays `not-explicit`.

Cite source commit `c40c3407cd1d151546469d1060d94326251a7d94`. No DOI has been minted; a coherent archive with
predecessor credits remains a separate publication step.
