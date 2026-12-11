# Family 199: exact checks, explicit homotopy and parameter restrictions

Alexander Richard Towell, with substantial OpenAI Codex assistance.
[Version 1.3.0 DOI](https://doi.org/10.5281/zenodo.25088281) ·
[Lean source](https://github.com/queelius/openai-math-counterexamples/tree/a18dea67d15ee8726dd7d0f97a421066a9c09d49/rows/199/parameters/lean) ·
[Archive note](ARCHIVE-NOTE-v1.3.0.md) · [Structured record](record.json)

The Lean follow-up proves the exactness criterion for the displayed seed
coordinate complex over a characteristic-two field. The complex is exact in
all degrees when no positive power of the parameter equals one. This includes
the zero parameter. A parameter of finite order greater than one first fails
one degree below its order. The parameter one fails at the augmentation.
At zero, the dual cohomology has dimension two in every degree from two.

Prove2Me accepted the theorem, and its downloadable proof matches the checked
file. The proof uses Lean 4.33.1, pinned Mathlib, and the standard axioms
`propext`, `Classical.choice`, and `Quot.sound`.
[Accepted theorem](https://prove2.me/theorems/27f30dbf-af64-54b5-b1d7-2b951ca975e5) · [Proposed paper reference](https://github.com/mathcommunity/oai-math-revised/pull/103)

The written audit connects the coordinate maps to the source modules and
interprets the dual cohomology as Ext when the seed complex is exact.
At roots of unity the dual groups are Hom-complex cohomology. The cocycle
certificate and the all-degree bar homotopy retain their original evidence,
including exact finite checks and a written proof for the homotopy.
[Prior scope and disclosures](versions/1.2.0/README.md)

The archive includes the accepted proof, the modular Lean checks, and the
original version 1.2.0 archive. All three public downloads and the new archive
manifest were verified. After extracting, run `bash reproduce.sh` in
`lean/` with the pinned Mathlib environment. The check rejects the false
claim of exactness at the augmentation for parameter one.
[Historical version 1.2.0](https://doi.org/10.5281/zenodo.23605758)
