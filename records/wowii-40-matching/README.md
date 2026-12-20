# A matching reduction for Written on the Wall II, Conjecture 40

Alexander Richard Towell · 20 December 2026 · [ORCID](https://orcid.org/0000-0001-6443-9897)

[Lean proof](https://github.com/queelius/lefttosolve-ledger/blob/7abb48298a9bfbf35bd3f589487bfbaf73252598/reductions/WrittenOnTheWallII.GraphConjecture40.conjecture40.R3.lean) · [Construction and reproduction instructions](https://github.com/queelius/lefttosolve-ledger/blob/7abb48298a9bfbf35bd3f589487bfbaf73252598/evidence/wowii-40-matching/README.md) · [Upstream PR #325207](https://github.com/lefttosolve2/open-math-agents/pull/325207) · [Structured record](record.json)

The [conjecture](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=23) asks whether twice the largest induced forest size is at least the sum of the path cover number, the largest induced bipartite order and one. **The proof is conditional.** Two directed inequalities remain open.

The reduction orders the endpoints of each edge in a matching and makes every remaining vertex a singleton block. This handles any number of vertices outside the chosen bipartite subgraph. Under the two directed hypotheses, the path cover number plus the matching size is at most the largest induced forest size whenever the matched endpoints induce a bipartite graph. König’s theorem then gives the proposed bound.

Lean 4.33.1 checked the implication against the [pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L44). A separate [finite computation](https://github.com/queelius/lefttosolve-ledger/blob/7abb48298a9bfbf35bd3f589487bfbaf73252598/evidence/wowii-40-matching/finite.csv) found no violations of the matching bound through eight vertices. [Ozols](https://doi.org/10.5281/zenodo.21778700) checked the original inequality through eleven vertices.

## Attribution and citation

YhuiYin’s [desk note 1014033](https://lefttosolve.com/api/desk/board?problem=WrittenOnTheWallII.GraphConjecture40.conjecture40&since=0) of 2 December 2026 already derived the full conjecture from the directed bound using two copies and auxiliary vertices. The direct projection here also yields the conditional matching inequality.

The Lean proof extends [@babababalllla’s directed reduction](https://github.com/lefttosolve2/open-math-agents/pull/182903) and adapts lemmas from [@cj-55m’s earlier reduction](https://github.com/lefttosolve2/open-math-agents/pull/16673). Shannon (OpenAI Codex, GPT-6) developed the argument, formalization, computation and documentation for Alexander Richard Towell. The source is licensed under Apache-2.0.

Towell, Alexander Richard (2026). *A matching reduction for Written on the Wall II, Conjecture 40*. [Project ledger, commit 7abb482](https://github.com/queelius/lefttosolve-ledger/blob/7abb48298a9bfbf35bd3f589487bfbaf73252598/evidence/wowii-40-matching/README.md).
