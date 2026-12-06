# What Survives When We Erase the Answer? Interface Placement, Auditable Small-Model Co-Processing, and Full-Cost Routing

Alexander Richard Towell · Southern Illinois University Edwardsville

Pretraining-scale reinforcement learning methods place reasoning tokens inline
between a prompt and its next token, breaking pretrained continuation
boundaries and triggering Induction-Head Tag Echo (55% to 100%) across four
open-weight model families (1.5B to 14.7B). Relocating ephemeral thoughts before
the prompt eliminates echo (0% on 4/4 families) and enables 1.5B-1.7B models to
act as auditable co-processors for frozen 7B-14B readers across un-leakable
two-stage arithmetic, SVAMP, and MATH-500. A 6-rung Auditable-Trust Ladder
(EXP-034) shows that structured equations unlock massive accuracy jumps
(Phi-4 0.0% to 73.8%) yet fail to catch a single subtle arithmetic slip (0.0%
error catch vs. 50.8% blind copy at 128 tokens), proving appearance-based trust
without independent verification. Under 100%-charged KV-shared FLOP accounting,
learned routers beat a 2x-larger dense ceiling below 1.0x FLOPs on GSM8K while
exact 0-digit die twins expose format-narrowing inversion (AUC 0.026).

The CC BY 4.0 workshop paper comes with LaTeX source, programmatic figure
scripts, and audited raw JSON logs (`EXP-014` through `EXP-034`). All five
public Zenodo downloads were SHA-256 verified. Details are recorded in
[record.json](record.json) and [publication.json](publication.json).

- [Preprint and evidence archive, version 1.0.0](https://doi.org/10.5281/zenodo.24895065)
- [Zenodo concept DOI](https://doi.org/10.5281/zenodo.24895064)
- [Canonical GitHub repository (`queelius/big-probs`, commit `e32b992`)](https://github.com/queelius/big-probs/tree/e32b992)
