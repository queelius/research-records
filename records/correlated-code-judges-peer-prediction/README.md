# When Better Code Judges Make Worse Decisions: Correlated Errors, Docstring Bias, and Cross-Modal Peer Prediction for Live RL

Alexander Richard Towell · Southern Illinois University Edwardsville

On naturally occurring Tier-0B stealth bugs harvested from official Google
Research MBPP, native chat prompting drives Qwen2.5-7B-Instruct vs. Phi-4-14B
error correlation to +0.774, collapsing a three-family open-weight panel to
1.25 Kish effective votes. Toggling only an authoritative docstring on an
identical executable Python body lifts Qwen2.5-7B chat by +4.88 log-odds on
structured stealth bugs (+1.56 on natural MBPP stealth bugs) while lowering its
score on clean correct code (-1.72). Pairing a deterministic partial-test gate
with zero-cost mixed-format judge panels, calibration-adaptive K=4 Multi-Null
Peer Prediction (removing 85% to 95% of docstring bias and achieving #1 minimax
Best-of-8 accuracy across reversed, balanced, and confounded regimes), and a 2%
regret-CUSUM spot-audit monitor stabilizes live low-KL GRPO across three seeds
on official MBPP (46.0 +/- 2.3% unseen sampled, 49.2 +/- 2.2% unseen greedy,
22.8 +/- 2.7% audit alarms vs. 38.8 +/- 4.1% raw Qwen2.5-7B) and extends to
docstring-primed policies (50.0% vs. 42.5% unseen greedy).

The CC BY 4.0 workshop paper comes with LaTeX source, programmatic figure
scripts, and audited raw JSON logs (`EXP-013` through `EXP-035`). All five
public Zenodo downloads were SHA-256 verified. Details are recorded in
[record.json](record.json) and [publication.json](publication.json).

- [Preprint and evidence archive, version 1.0.0](https://doi.org/10.5281/zenodo.24898968)
- [Zenodo concept DOI](https://doi.org/10.5281/zenodo.24898967)
- [Canonical GitHub repository (`queelius/big-probs`, commit `dfac17a`)](https://github.com/queelius/big-probs/tree/dfac17a)
