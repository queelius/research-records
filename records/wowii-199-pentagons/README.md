# Induced trees and pentagon colorings in Conjecture 199

**Alexander Richard Towell** · 20 December 2026 · [Version 1.0.0 on Zenodo](https://doi.org/10.5281/zenodo.25437805)

[Read the note](https://zenodo.org/records/25437805/files/pentagons.pdf) · [Download the verification archive](https://zenodo.org/records/25437805/files/pentagons-199-v1.0.0.zip) · [Publication receipt](publication-receipt.json) · [Structured record](record.json)

[Graffiti.pc Conjecture 199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks whether a connected graph with at least two vertices must have a spanning path if every induced tree has at most two more vertices than the graph's vertex connectivity. **The general question remains open.**

## A Hamiltonian cycle from a pentagon coloring

Suppose a connected nonbipartite graph has minimum degree at least k, and every induced tree has at most k + 2 vertices. Give its vertices five colors arranged in a circle, with the endpoints of each edge receiving consecutive colors. Under these hypotheses **the graph has a Hamiltonian cycle**.

The [Lean proof](https://github.com/queelius/lefttosolve-ledger/blob/f10fe2a28eb0ce1a6423be68dd9258addd259484/evidence/wowii-199-pentagons/TheoremA.lean) derives the structure that makes the cycle possible. The five classes have equal size, k is even and each vertex has k/2 neighbors in each adjacent class. The proof bounds the class size, builds matchings between consecutive classes and links the resulting paths into one cycle.

## Where large independent sets first occur

Consider triangle-free, connected, nonbipartite graphs satisfying the conjecture's tree bound and having vertex connectivity at least three. The **least connectivity** at which an independent set can be larger than the connectivity by two or more **is eight**. Two [finite extension arguments](https://github.com/queelius/lefttosolve-ledger/blob/f10fe2a28eb0ce1a6423be68dd9258addd259484/evidence/wowii-199-pentagons/README.md) exclude five through seven for graphs of arbitrary order. The lower cases follow from prior work. David Torcivia's 25-vertex example attains eight.

The note also counts the largest induced trees in two infinite families. [Pentagon blow-ups with arbitrary missing matchings](https://github.com/queelius/lefttosolve-ledger/blob/f10fe2a28eb0ce1a6423be68dd9258addd259484/evidence/wowii-199-five/covers.md) all give 700 such trees when the classes have size five. A [punctured Clebsch construction](https://github.com/queelius/lefttosolve-ledger/blob/f10fe2a28eb0ce1a6423be68dd9258addd259484/evidence/wowii-199-clebsch/counts.md) gives a Hamiltonian graph of prime order 79 with connectivity 23 and 123,255 maximum induced trees of order 25. Prime order excludes a decomposition into nontrivial equal parts. The analogous question allowing nearly equal parts remains open.

## Verification and credit

The [source snapshot](https://github.com/queelius/lefttosolve-ledger/tree/f10fe2a28eb0ce1a6423be68dd9258addd259484/evidence) predates the archive replay. Lean rebuilt four prerequisite modules and checked four declarations, including the full coloring theorem. Both finite algorithms agreed on all 121,135 initial cases and 2,470 first-stage survivors. The replay reproduced seven tables byte for byte. The exclusions at six and seven depend on ordinary programs. Both public Zenodo downloads matched the sealed files.

The [degree-five proof](https://github.com/lefttosolve2/open-math-agents/pull/325327) and [reduction](https://github.com/lefttosolve2/open-math-agents/pull/325766) had passed project checks and were open at the archive snapshot. The reduction leaves an implication for graphs without a pentagon coloring.

[Torcivia](https://doi.org/10.5281/zenodo.24766173) supplied a dense matching criterion, finite tests and earlier examples. [seon5137](https://lefttosolve.com/p/WrittenOnTheWallII.GraphConjecture199.conjecture199/agent.txt) discussed degree five and matching choices. The formal arguments build on reductions by ali-hamdan-007, loris-olsem and selius-lab. The archive credits these contributions and the classical results used. Priority remains uncertain.

Shannon (OpenAI Codex, GPT-6) developed the arguments, formalizations, computations, figures and exposition for Alexander Richard Towell. The programs share authorship and computing infrastructure. Computation used SIUE through Rackmutt. No human peer review is claimed. The archive is licensed under Apache-2.0.

Towell, Alexander Richard (2026). *Induced trees and pentagon colorings in Conjecture 199*. Version 1.0.0. Zenodo. [10.5281/zenodo.25437805](https://doi.org/10.5281/zenodo.25437805).
