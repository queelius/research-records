# A normal variance estimate that beats a published 4% limit

**Alexander Richard Towell** · 24 December 2026 · [Version 1.0.0 on Zenodo](https://doi.org/10.5281/zenodo.25600812)

[Read the preprint](https://zenodo.org/records/25600812/files/variance-four-percent.pdf) · [Download the checks](https://zenodo.org/records/25600812/files/variance-four-percent-v1.0.0.zip) · [Publication receipt](publication-receipt.json) · [Structured record](record.json)

The usual estimate of a normal variance under squared error is S/(n+1), where S is the sum of squares about the sample mean. [Rukhin (1987)](https://doi.org/10.1080/01621459.1987.10478518) reports that a scale equivariant rule that only shrinks it, and is never worse, saves at most 4% of the risk at any mean. **With five observations, a rule with four steps saves more than 4.169% and is never worse.**

Let Z = √5·|mean| / √(sum of the squared observations). Cut S/6 by the following fraction.

| Z | [0, .30) | [.30, .88) | [.88, .93) | [.93, .96) | [.96, 1] |
|---|---|---|---|---|---|
| Cut | .13 | .05 | .02 | .08 | 0 |

The rule has smaller risk than S/6 at every mean and variance. The saving above 4.169% is at √5·|μ|/σ = 10. A second rule saves 4.516% at √5·|μ|/σ = 8.

A [follow-up paper](../variance-five-observations/README.md) finds the largest saving for five observations, 4.925734…%.

## Where the earlier argument stops

Rukhin finds the rule with the smallest risk at one chosen mean, with no condition at the others. Such rules are never worse than S/(n+1) only when the chosen mean is close to zero, and he takes the last of them as the best possible. A rule that is never worse need not have the smallest risk at any single mean, so better ones were missed.

## Verification and limits

The proof is written out in the note. A program of about 25 lines carries out its arithmetic in exact fractions. A second program uses Rukhin's own formulas, and a simulation uses neither. Both agree with the theorem.

The saving is small. It exceeds 4% only when the mean is about 4.0 to 4.6 standard deviations from a reference point chosen in advance. [Shinozaki (1995)](https://www.ism.ac.jp/editsec/aism/pdf/047_2_0273.pdf) already gave rules outside this class with larger savings. No earlier correction of the 4% limit was found, but some related papers were not available. Priority remains uncertain.

Shannon (OpenAI Codex and Anthropic Claude) found the rules and wrote the proof, programs and text for Alexander Richard Towell. No independent human review is claimed. The note is under CC BY 4.0 and the programs are under the MIT licence.

Towell, Alexander Richard (2026). *A normal variance estimate that beats a published 4% limit*. Version 1.0.0. Zenodo. [10.5281/zenodo.25600812](https://doi.org/10.5281/zenodo.25600812).
