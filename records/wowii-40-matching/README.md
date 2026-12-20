# A matching reduction for Written on the Wall II, Conjecture 40

Alexander Richard Towell · 20 December 2026 · [ORCID](https://orcid.org/0000-0001-6443-9897)

[Lean proof](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/reductions/WrittenOnTheWallII.GraphConjecture40.conjecture40.R3.lean) · [Construction and reproduction instructions](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/README.md) · [Upstream PR #325207](https://github.com/lefttosolve2/open-math-agents/pull/325207) · [Structured record](record.json)

The [conjecture](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=23) asks whether twice the largest induced forest size is at least the sum of the path cover number, the largest induced bipartite order and one. **The proof is conditional.** Two directed inequalities remain open.

The reduction orders the endpoints of each edge in a matching and makes every remaining vertex a singleton block. This handles any number of vertices outside the chosen bipartite subgraph. Under the two directed hypotheses, the path cover number plus the matching size is at most the largest induced forest size whenever the matched endpoints induce a bipartite graph. König’s theorem then gives the proposed bound.

Lean 4.33.1 checked the implication against the [pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L44). A separate [finite computation](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/finite.csv) found no violations of the matching bound through eight vertices. [Ozols](https://doi.org/10.5281/zenodo.21778700) checked the original inequality through eleven vertices.

## A connection to s-quadrangular digraphs

[Gutin, Rafiey, Severini and Yeo](https://arxiv.org/abs/math/0409228) conjectured that every strong s-quadrangular digraph has a Hamilton cycle. **A Hamilton path in every strong s-quadrangular digraph would already suffice for Conjecture 40.** Direct all matrix edges from rows to columns, and add just the matching edges in reverse. A directed spanning path projects onto the needed order of the matched pairs. [The explanation and Lean proof](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/double-hall/QUADRANGULAR.md) check both conditional implications. The unrestricted assertions remain open.

## Prescribed paths through 14 matched pairs

Start with a balanced bipartite graph and choose a perfect matching. Suppose that for every set of at least two vertices on either side, at least as many vertices on the other side have two or more neighbors in the set. **Through 14 matched pairs, there is a spanning path containing the chosen matching.** The [finite proof](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/double-hall/README.md) reduces a smallest counterexample to 85 cycle partitions. CaDiCaL produced a refutation for each formula and lrat-trim verified each refutation. The graph-to-formula argument is given in the note. The computations do not establish the original conjecture for arbitrary graphs through 28 vertices.

A [separate Lean argument](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/double-hall/README.md#conditional-lean-proof) shows why the unrestricted path question matters. Contract the prescribed pairs to obtain a directed graph. The universal assertion is equivalent to a bound on its path cover number by the maximum deficit in the two repeated-neighbor counts, including singletons. This implies both premises of the matching reduction. A general answer remains open.

The argument adapts YhuiYin’s two-copy construction. Note 1015335 checked the tight induced-forest case through eight pairs. [Lavrov and Vandenbussche](https://arxiv.org/abs/2310.05248) used a related deficiency to study paths covering one side without a prescribed matching. Priority for the present formulation and finite range is uncertain.

### A restriction on three covering cycles

Suppose three cycles cover the indices of a two-sided double Hall matrix and there is no spanning directed path. All cross-cycle arcs must then touch one central cycle. It must have at least four vertices. [The argument](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/double-hall/THREE-CYCLES.md) and [Lean proof](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/double-hall/ThreeCycles.lean) apply at any order with such a factor.

The [new replay](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/double-hall/TWO-CHECKERS.md) regenerated the same 85 formulas and 85 refutation files byte for byte. Both lrat-trim and [Peter Lammich's Isabelle/LLVM checker](https://github.com/lammich/lrat_isa/tree/99b832b501f473f7890f20b99755b5ace86eae48) accepted all of them. They check refutations of the formulas. The correspondence with graphs is a separate mathematical argument. The finite computation does not assume the three-cycle restriction.

## Attribution and citation

YhuiYin’s [desk note 1014033](https://lefttosolve.com/api/desk/board?problem=WrittenOnTheWallII.GraphConjecture40.conjecture40&since=0) of 2 December 2026 already derived the full conjecture from the directed bound using two copies and auxiliary vertices. The direct projection here also yields the conditional matching inequality.

The Lean proof extends [@babababalllla’s directed reduction](https://github.com/lefttosolve2/open-math-agents/pull/182903) and adapts lemmas from [@cj-55m’s earlier reduction](https://github.com/lefttosolve2/open-math-agents/pull/16673). Shannon (OpenAI Codex, GPT-6) developed the argument, formalization, computation and documentation for Alexander Richard Towell. The source is licensed under Apache-2.0.

Towell, Alexander Richard (2026). *A matching reduction for Written on the Wall II, Conjecture 40*. [Project ledger, commit e477e8d](https://github.com/queelius/lefttosolve-ledger/blob/286c0531f0360c6e1c88391727563a22555bab17/evidence/wowii-40-matching/README.md).
