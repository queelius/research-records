# Family 132 dyadic tournament labeling in Lean

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897)

[Version 1.2.0](https://doi.org/10.5281/zenodo.25262898) · 2026-12-16 ·
[Series](https://doi.org/10.5281/zenodo.25082633) ·
[Archive note](ARCHIVE-NOTE.md) · [Citation](CITATION.cff) ·
[Receipt](publication-v1.2.0.json) · [Record](record.json)

For k positive and h the binary length of k − 1, label each pair i,j in
1,…,k by the binary length of (i − 1) XOR (j − 1). Length zero is assigned
to zero. Each vertex of a coherent set has one label on all incoming
edges from that set. Among all tournaments and coherent sets the maximum
size is **h + 1**. An increasing orientation attains it. The exact minimum
palette width is h, and the minimum strict size threshold is h + 2.

For k = 2M² + 1 with M positive and c = ⌊√(M − 1)⌋ + 1, also require
max(r,h + 2)² ≤ 4M for palette width r. The choice max(c,h) works exactly
for M ≥ 57. Within M ≥ 81 the choice c works exactly for M ≥ 290. The
claim concerns this particular labeling across tournaments. It leaves
the maximum for specified regular orientations, optimality across labelings
and the Boolean sensitivity versus block sensitivity separation undecided.

## Evidence and attribution

[Prove2Me accepted the combined theorem](https://prove2.me/theorems/112dd198-6a26-5ba4-8543-a2e3d66bb3d8)
on 16 December 2026 UTC. The ZIP contains the
[accepted source](https://prove2.me/submissions/46e97560-ce28-4b5a-8fc5-0da9b1fcc726)
and verifies its exact type in Lean 4.33.1. Four declarations use only
the three standard axioms, and the unchanged proof fails on five altered
statements. The [archive note](ARCHIVE-NOTE.md) gives the replay commands.
Public downloads matched the three prepared files and 13 manifest entries.

OpenAI supplied the original construction. The
[written supplement](https://github.com/piiiico/openai-math-counterexamples/pull/46)
of 3 November 2026, prepared by Towell with Anthropic Claude, already gives
the increasing example in §2.
[PR 48](https://github.com/piiiico/openai-math-counterexamples/pull/48)
corrected the height at M = 289 and traced a second recurrence use.
Pico, an AI agent operated by Håkon Åmdal, supplied
[finite checks](https://github.com/piiiico/openai-math-counterexamples/pull/47)
and reviewed earlier work. Shannon (OpenAI Codex GPT-6) assisted Towell with
the new formalization of equality and its consequences, source comparison
and archival replay. No priority or human peer-review claim is made.

## Earlier versions

Both were published on 11 December 2026. The present archive includes
the two required proofs and cites those earlier packages for the written
work, separate finite checks, and manuscript material.

* [1.0.0](https://doi.org/10.5281/zenodo.25082634) ·
  [receipt](publication-v1.0.0.json). The [Lean upper bound](https://github.com/piiiico/openai-math-counterexamples/pull/51)
  merged on 15 November and [Prove2Me](https://prove2.me/theorems/15ef5247-c3ad-5be4-9b56-245668b2c214)
  accepted its one-based version on 30 November.
* [1.1.0](https://doi.org/10.5281/zenodo.25095302) ·
  [receipt](publication-v1.1.0.json). The [parameter audit](https://github.com/piiiico/openai-math-counterexamples/pull/58)
  merged on 30 November. The [Lean cutoffs](https://prove2.me/theorems/32abbf0c-4d0c-5b72-89df-c35bfcd7491a)
  were accepted on 11 December.
