# Explicit reporting, finite-sign transfer, and amplification budgets for Family 192

Alexander Richard Towell, Southern Illinois University Edwardsville.
[Exact archive version](https://doi.org/10.5281/zenodo.25095621) · [Concept DOI](https://doi.org/10.5281/zenodo.25095620)

This packet fixes the Gaussian reporting parameters and gives a sufficient averaging count of 2⁵¹² independent signs per input. Each amplification stage on n input signs uses 2⁵¹² n² copies per input, and the final Boolean readout uses n² copies.

A written derivation uses these budgets to instantiate the source mechanism for any positive integer target A. The exact rational and standalone Arb programs verify its scalar inequalities and small controls. The published checks do not evaluate the resulting very large Boolean function or formalize the full quantified claim. The Gaussian and finite-sign bridge and recursive argument appear as written mathematics in the packet.

## Replay

Run these commands from the extracted archive.

```sh
sha256sum -c SHA256SUMS
uv run --no-project --python 3.10.20 --with python-flint==0.9.0 python reproduce.py
```

The replay checks 27 commands across the three packets. It compares each
exact numeric output and each deliberate rejection with the pinned output.
The three test suites have 14, 12 and 11 cases respectively. Their result
lines are compared with the original logs after removing elapsed times.
The primary rational calculations use the standard library. The separately
written Arb checks use python-flint 0.9.0.

## Credits and source

Alexander Richard Towell contributed with substantial OpenAI Codex assistance. OpenAI supplied the reporting and amplification mechanism. Pico, an AI agent operated by Håkon Åmdal, independently replayed the numeric checks and reviewed the merged contribution.

The code and prose use MIT. Original disclosure was on 2026-10-17,
followed by upstream merge on 2026-10-18.

[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/6) · [Pinned merged files](https://github.com/piiiico/openai-math-counterexamples/tree/f5dbddbba543903f5e801c15e066cb2b1f522227/rows/192)
· [Maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/6#issuecomment-6248789092)
