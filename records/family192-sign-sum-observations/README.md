# Checking bounds for low-degree observations of a sum of signs

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897) · [Software 1.0.0](https://doi.org/10.5281/zenodo.25444491) · [All versions](https://doi.org/10.5281/zenodo.25444490)

For independent fair signs, a rule whose answer tests have degree at most five can reduce the mean squared error in predicting their sum by at most 11/2, no matter how many signs there are. Ten signs suffice. At degree four the gain is at most four. This software verifies the finite calculations behind the bounds.

The gain is measured from the error of always guessing zero. The best
prediction for any answer is the average sum for that answer.
At degree five the largest gain is 5 on five through eight signs, 36/7
on nine signs and 11/2 from ten signs on. In the last case the prediction
is +3 or −3 with probability 9/32 each and +1 or −1 with probability 7/32 each.
Different rules may give these same probabilities.

## Check the result

Extract [the archive](https://zenodo.org/records/25444491/files/sign-sum-checks-v1.0.0.zip) and run `sh check.sh` inside `sign-sum-checks-v1.0.0`.
You need Python 3.10 or later, a C++17 compiler and an executable
temporary directory. The [archive note](ARCHIVE-NOTE.md) gives the
source pin and expected file hashes. The ZIP contains a guide, an
additional proof of the single-answer inequality and the full output.

The calculation checks both examples, audits the table of possible
answers, rejects a deliberately incomplete table and bounds the gains
with exact arithmetic. A written induction explains why the check
applies to every number of signs. We verified the public downloads
and reran the checks. There is no claim of formal verification, independent
human review or a sign-valued counterexample to the square-root bound.

## Earlier work

[OpenAI](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/main.tex) introduced the setup. The
[ProveIt manuscript](https://github.com/VladimirReshetnikov/ProveIt/blob/94c980c0da840398294a78096fc78021a4150b37/Combinatorics/BooleanFunctions/Research/square-root-degree-bound/fourier_codimension.tex) treated the case
where the number of signs exceeds the degree by at most three.
The [earlier note](https://doi.org/10.5281/zenodo.25437965) gives the examples and finite
optima on nine and ten signs. This release checks bounds without a
limit on the number of signs.

OpenAI Codex (GPT-6, Shannon) assisted with discovery, mathematical derivation, programming, verification, literature search and writing. The MIT license covers the software and documentation.

[Record](record.json) · [Citation](CITATION.cff) · [Download hashes](publication.json)
