# Compact Reverse-Process Witnesses Enable Zero-Teacher Self-Improvement Across Symbolic Integration and Abductive Circuit Diagnosis

Alexander Richard Towell · Southern Illinois University Edwardsville

Three controlled empirical studies on Qwen3.5 models (`0.8B`, `2B`, `4B`) spanning symbolic integration and abductive Boolean circuit fault diagnosis (`AbductCircuit`) show that compressing a cheap forward process into a ~100-token structural witness enables zero-teacher, zero-RL self-improvement. On `Qwen3.5-4B`, `self_rpsdg_compact_k1` lifts locked scale-invariant calculus accuracy from `41.0%` to `62.3%` (`+17.3 pts` over 3x forward RFT at `3.73x` lower token cost, $p = 5.26 \times 10^{-9}$; `+13.3 pts` over STaR rationalization, $p = 7.24 \times 10^{-7}$) and Real OOD accuracy from `78.2%` to `85.9%` (`87.3%` on an exact 700-problem matched-support control vs `80.3%` STaR). Scaling and Round-2 controls isolate a sharp `2B -> 4B` phase transition and Round-2 narrator-role drift (`-12.8 pts` when reusing solver-tuned `M1` vs frozen `M0`). On `AbductCircuit`, where forward search hits `0.0%` and single-cause simulation achieves `0.25%` valid-step traces, RPSDG elimination witnesses yield `39.3%` zero-hallucination traces and triple unseen counterfactual triplet accuracy to `14.7%` ($p = 4.60 \times 10^{-4}$ vs STaR; $p = 7.33 \times 10^{-5}$ vs causal trace) with `8.0%` masked-sensor ambiguity accuracy.

The 9-page CC BY 4.0 preprint comes with LaTeX source, Apache-2.0 codebase, 16-test verification suite, complete aggregate JSON summaries, and the public 150-task `AbductCircuit` development split with standalone verifier. All five public Zenodo downloads were verified byte-for-byte against SHA-256. Claims, assumptions, limitations, predecessor credits, and AI-assistance disclosures are recorded in [record.json](record.json) and [publication.json](publication.json).

- [Preprint and reproduction archive, version 1.0.0](https://doi.org/10.5281/zenodo.24990070)
- [Zenodo concept DOI](https://doi.org/10.5281/zenodo.24990069)
- [Public AbductCircuit dev split and verifier (Hugging Face)](https://huggingface.co/datasets/queelius/abduct-circuit)
- [Public RPSDG-Calculus v1 dataset (Hugging Face)](https://huggingface.co/datasets/queelius/rpsdg-calculus)
