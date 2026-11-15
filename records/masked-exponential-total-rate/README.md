# What masked failures can still tell you

The standard exponential masked-failure likelihood estimates the total system
rate as **observed failures / total exposure**, even when candidate sets change
component estimates or leave them unidentified. This record preserves a worked
explanation and verified implementation of an existing result.

- [Read the companion](https://github.com/queelius/mdrelax/tree/d6b1ad09c70f03c9f18e1e8992e6c4ec656cecdb/paper/reproduction/exponential-total-rate).
- [Download the exact archival edition v0.2.1](https://doi.org/10.5281/zenodo.24250929).
- [Inspect structured evidence and metadata](record.json).

The archive retains the earlier paper PDF unchanged and adds a source-pinned
packet. Unzip the supplement, enter `mdrelax/`, and run:

```sh
sh paper/reproduction/exponential-total-rate/reproduce.sh /tmp/mdrelax-results
```

R alone suffices for this reproduction; the recorded environment was R 4.3.3
on Ubuntu 24.04.5. The packet includes licenses and hashes for all 147 source
files. Its extracted reproduction passed and matched the stored CSVs exactly.
All three public archive downloads were verified against the local bytes.

## What the checks establish

The companion checks the likelihood factorization, numerical fit, censored
exposure, fully masked nonidentification, relabelled component rankings,
zero-failure and constrained-rate boundaries, and a selective-retention
counterexample. An intentionally wrong likelihood that omits censored exposure
is rejected. The package suite has 1,304 passing assertions, zero failures or
errors, 18 disclosed legacy simulation skips and one setup warning. Coverage
is 69.08%; robustness-interval functions have zero suite coverage. An independent
AI reviewer reran the checks and verified the historical PDF.

The identity is not a claim of finite-sample unbiasedness or consistency after
arbitrary selection. Broader Weibull claims, the full manuscript simulations,
and cross-platform reproduction remain outside this verification. This is
neither a new theorem nor formal verification, human peer review, or evidence
of field performance.

## Citation and history

Alexander Richard Towell, ORCID [0000-0001-6443-9897](https://orcid.org/0000-0001-6443-9897).
Cite [v0.2.1](https://doi.org/10.5281/zenodo.24250929) for the combined paper and
companion; the earlier result remains at [v0.2.0](https://doi.org/10.5281/zenodo.20468529).
The code pin is `d6b1ad09c70f03c9f18e1e8992e6c4ec656cecdb`. The existing concept family is
[10.5281/zenodo.20414727](https://doi.org/10.5281/zenodo.20414727).

The prior exact paper record was created June 4, 2026 and carries a May 30
metadata publication date. The new source companion and archival supplement
were disclosed November 15, 2026. The new edition reconciles the title metadata
with the retained PDF; it does not revise that PDF. Those events and scopes
are distinct.

Software and companion: GPL-3.0-or-later. Historical paper and archive note:
CC-BY-4.0. Substantial OpenAI Codex assistance is disclosed. Predecessor credit
for established likelihood methods and masked-failure research remains in the
paper. [Maintenance is limited to the verified worked path](https://github.com/queelius/mdrelax/blob/d6b1ad09c70f03c9f18e1e8992e6c4ec656cecdb/MAINTENANCE.md).
