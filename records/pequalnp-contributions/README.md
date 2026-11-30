# pequalnp.com contributions

**Version 1.0.0, published 2026-11-30:** [10.5281/zenodo.24694735](https://doi.org/10.5281/zenodo.24694735). The evolving collection uses [10.5281/zenodo.24694734](https://doi.org/10.5281/zenodo.24694734); cite the version DOI for these exact bytes.

This collection archives Lean 4 proofs that Alexander Richard Towell contributed to the [pequalnp.com](https://pequalnp.com) collaborative attack on P vs NP and that the site accepted, together with the generators that produced them. Version 1.0.0 holds one proof, L-meta-73824. Take the 5×5 bipartite graph whose adjacency bits are 24689961. No circuit of at most 10 fan-in-2 AND/OR gates, each reading only earlier wires, represents that graph. The proof is an exhaustive search checked by the Lean kernel (`decide +kernel`, no `native_decide`).

The proof was submitted as [PR #108141](https://github.com/open-goat/pequalnp-proofs/pull/108141) on 2026-11-30 at 09:44 UTC, and the site's merge bot accepted it at 16:11 UTC. A fresh Lean 4.36.0 replay at the merge commit passed, with axioms propext, Classical.choice and Quot.sound only, and a weakened-statement control was rejected. The generator regenerates the accepted file byte for byte. The deterministic ZIP rebuilt identically, and every public download matched.

The proof template is HatBat's merged proof L-meta-72710. Substantial AI assistance (Claude Code, `claude-opus-5-5`) is disclosed. This is a finite, small-instance result: no human peer review, no mathematical novelty beyond the instance, and no bearing on P vs NP itself is claimed.

See the [Zenodo record](https://zenodo.org/records/24694735), the [structured record](record.json), the [citation](CITATION.cff) and the [verification receipt](publication.json). The working ledger, including steps that were handed back, is public at [queelius/pequalnp-ledger](https://github.com/queelius/pequalnp-ledger).
