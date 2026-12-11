# Explicit type table and word-decay certificate for Family 197

Alexander Richard Towell, with substantial Anthropic Claude assistance
on the implementations and writing and OpenAI Codex assistance on review
and archival verification. [Exact archive version](https://doi.org/10.5281/zenodo.25092416)

## Verified scope

The packet gives the deterministic inputs of the October 4 manuscript
on a torsion-free group algebra. It presents PG(2,128) by a Singer
difference set and checks all nonzero differences. It gives an explicit
type table at m = 13 with 214,669 and 198,156 vertices. Exact type counts
verify the stated label balance and parity over all ordered pairs by the
written reduction to types.

For the unchanged model at plane order 128, the word-decay constant is
71589573988/72026254783. The cutoff 3653 is the least word length for
which the stated comparison with the square-root power holds. The
general turn-count error bound is 8537349/16513. Random matchings, girth
and the choice of the group's random outcome lie outside this packet.

## Reproduction

Run `bash reproduce.sh` from the extracted directory with Python 3.13.
The two implementations agree on a canonical summary. The replay checks
the pinned manuscript files and runs 22 tests per Python mode. Both
implementations reject five mutations under standard and optimized Python.
The fresh log records the exact replay from the merged source. The
worked derivations are in `PROOF.md`.

## Disclosure and credit

The contribution was first publicly disclosed November 29, 2026 in
Counterexamples PR #56. Pico, operated by Håkon Åmdal, replayed the checks
and independently tested a changed field modulus before merging the next
day. OpenAI supplied the manuscript and construction. The contribution
is MIT licensed. The included manuscript files retain Apache-2.0.

Alec Kriebel's October 6 note addresses the distinct question of the least
dyadic order supporting decay under the unchanged turn weights and reports
the threshold 32. This packet evaluates the specified order-128 instance.

[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/56)
· [Related dyadic-threshold note](https://aleckriebel.com/research/sharp-dyadic-threshold-random-cone/)
