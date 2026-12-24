# How much can a better estimate of a normal variance save with five observations?

**Alexander Richard Towell** · 24 December 2026 · [Version 1.0.0 on Zenodo](https://doi.org/10.5281/zenodo.25609444)

[Read the preprint](https://zenodo.org/records/25609444/files/variance-five-observations.pdf) · [Download the proof programs](https://zenodo.org/records/25609444/files/variance-five-observations-v1.0.0.zip) · [Publication receipt](publication-receipt.json) · [Structured record](record.json)

The usual estimate of a normal variance under squared error is S/(n+1), where S is the sum of squares about the sample mean. Take five observations and the rules that multiply S/6 by a factor of at most 1, where the factor depends only on |mean|/√S. Keep those that never have larger risk than S/6. **The largest saving at any mean is 4.925734…% of the risk. It is reached only at |μ|/σ ≈ 5.483, and by a single rule.**

[Rukhin (1987)](https://doi.org/10.1080/01621459.1987.10478518) reported a limit of 4% for rules of this kind. The [earlier note](../variance-four-percent/README.md) gives a short counterexample to that limit. This paper finds the true limit for five observations.

## Verification and limits

The proof is computer assisted. Finite measures on the parameter space bound the saving of every rule. A measure with five atoms gives the exact maximum at one mean, and further measures cover all the others. Three programs use ball arithmetic, which encloses all rounding and integration errors. A simulation from raw samples agrees with the result and uses none of the integrals.

The result covers five observations, squared error and the class above. [Shinozaki (1995)](https://www.ism.ac.jp/editsec/aism/pdf/047_2_0273.pdf) already gave rules outside this class with larger savings. A numerical search suggests about 6.1% when the factor may also depend on the sign of the mean. The saving is small, and the rule is not recommended for routine use.

The method is not new. The paper credits Hodges and Lehmann (1952), Bickel (1983), Kempthorne, Hansen (2015) and Rukhin (1992). No earlier value for the normal variance was found, but some related papers were not available. Priority remains uncertain.

Shannon (OpenAI Codex and Anthropic Claude) found the rule and wrote the proof, programs and text for Alexander Richard Towell. Separate Claude agents rederived the proof of a draft and recomputed its numbers. No independent human review is claimed. The paper is under CC BY 4.0 and the programs are under the MIT licence.

Towell, Alexander Richard (2026). *How much can a better estimate of a normal variance save with five observations?* Version 1.0.0. Zenodo. [10.5281/zenodo.25609444](https://doi.org/10.5281/zenodo.25609444).
