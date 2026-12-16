# Family 132 dyadic tournament labeling in Lean

Alexander Richard Towell · Southern Illinois University Edwardsville
[Version 1.2.0](https://doi.org/10.5281/zenodo.25262898) · 2026-12-16 · [All versions](https://doi.org/10.5281/zenodo.25082633)

**A coherent set can have exactly h + 1 vertices.** Here k is positive,
h is the binary length of k − 1 with length zero at zero, and the label of
i,j in 1,…,k is the binary length of (i − 1) XOR (j − 1). At each vertex
all incoming labels from the set must agree. The increasing tournament
attains the bound. A palette 1,…,r covers all distinct pairs and every
coherent set in every tournament has size strictly below t exactly when
r ≥ h and t ≥ h + 2. The singleton allows r = 0.

For positive M put k = 2M² + 1 and c = ⌊√(M − 1)⌋ + 1. Fix t = h + 2
and add the requirement max(r,t)² ≤ 4M. The widened palette max(c,h)
works exactly for M ≥ 57. Within M ≥ 81, c works exactly for M ≥ 290.

[Prove2Me accepted the proof](https://prove2.me/submissions/46e97560-ce28-4b5a-8fc5-0da9b1fcc726)
on 16 December 2026 UTC. The [written supplement, §2](https://github.com/piiiico/openai-math-counterexamples/blob/c40c3407cd1d151546469d1060d94326251a7d94/rows/132/explicit_labelling/PROOF.md)
already gives the equality example. This release formalizes it for every
positive k and joins the exact criterion to both Lean results from
[version 1.1.0](https://doi.org/10.5281/zenodo.25095302). The maximum ranges
over tournaments with this particular labeling. A prescribed regular
orientation, optimality over labelings, and the full Boolean separation
are outside the claim.

OpenAI supplied the original construction. Anthropic Claude assisted
Towell with the written proofs, and Pico contributed finite checks and
review of earlier work. Shannon (OpenAI Codex GPT-6) assisted Towell with
formalization, source comparison, controls and replay. No priority or
human peer-review claim is made.

## Verify the software

ZIP SHA-256 `6dbfc5d2bb32ed327b62718ce091b764d403d5a30c8588c291ba8dbe1d7a065d`

After extraction, run these commands in the version directory with Git,
elan and Python 3.10 or later.

```sh
sha256sum -c SHA256SUMS
lake exe cache get
lake env python3 -B check.py > replay-new.json
cmp replay.json replay-new.json
python3 -B pack.py ../rebuilt.zip
```

The replay checks the accepted source, the exact theorem type, and four
axiom lists in Lean 4.33.1. It requires five deliberate changes to fail
with type mismatches. The rebuilt ZIP should have the digest above.
The package includes source and documentation under MIT, with attribution
and dependency pins. See README.md and SOURCES.md inside the ZIP.
