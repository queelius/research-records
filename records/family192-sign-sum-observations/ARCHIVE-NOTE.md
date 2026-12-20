# Checking bounds for low-degree observations of a sum of signs

Alexander Richard Towell · [ORCID](https://orcid.org/0000-0001-6443-9897) · 2026-12-20

[Version 1.0.0](https://doi.org/10.5281/zenodo.25444491) · [Series](https://doi.org/10.5281/zenodo.25444490)

How well can a rule predict the sum of independent fair signs? Each answer must have an indicator that is a real polynomial of degree at most d. The number of answers is unrestricted. Gain means the reduction in mean squared error compared with guessing zero.

These programs check a sharp upper bound of four at degree four, for any number of signs from four on. At degree five the bounds are 5 on five through eight signs, 36/7 on nine signs and 11/2 on ten or more signs. In the last case every optimal prediction gives +3 and −3 with probability 9/32 each, and +1 and −1 with probability 7/32 each.

## Reproduce the calculation

The archive contains C++17 and Python 3.10+ programs, the input hashes and expected results, a verification guide and a separate proof of the single-answer bound. Extract the ZIP and run sh check.sh. The checks use exact arithmetic and include a deliberately incomplete table that the auditor must reject. A written induction explains why the finite computation covers every number of signs.

The programs have no third-party dependencies. Run `head -6 receipt.txt | sha256sum -c`
in the extracted directory to check the code. Compare the output of
`sh check.sh` with `receipt.txt` from line 9 on. Both optimized Python
and ordinary Python with C++ undefined behavior checks produced this output.

* Archive `sign-sum-checks-v1.0.0.zip`
* ZIP SHA-256 `19b97694efa85d0f2902630aba98bf5c049e295f8ec057780c11f43869a34cbc`
* Expected report SHA-256 `63434d20a6641b2c864ae0a1fcb58af300fcd3448713b6bd1157dd3f1c398ec4`
* Source snapshot `8de9f205cbc0f98511fb969a18e0edbf66288ef8`, directory `verify`
* MIT license for the software and documentation

## Earlier work and scope

[OpenAI](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/main.tex) studied these observations. The
[ProveIt manuscript](https://github.com/VladimirReshetnikov/ProveIt/blob/94c980c0da840398294a78096fc78021a4150b37/Combinatorics/BooleanFunctions/Research/square-root-degree-bound/fourier_codimension.tex) bounds the gain when the number of signs
exceeds the degree by at most three. The [earlier note](https://doi.org/10.5281/zenodo.25437965)
gives the examples and the answers on nine and ten signs. This release
checks the bounds without a limit on the number of signs. It concerns the
distribution of predictions. It does not classify all optimal rules or
give a Boolean violation of the square-root degree bound.

This record archives verification software and its documentation. The computations were reproduced within the project. No formal verification or independent human review is claimed. OpenAI Codex (GPT-6, Shannon) assisted with discovery, mathematical derivation, software, verification, literature search and writing. Computations used resources at Southern Illinois University Edwardsville.
