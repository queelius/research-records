# Exact Frattini involution and Golod-Shafarevich margin for Family 046

Alexander Richard Towell, with substantial Anthropic Claude assistance on
the original audit and OpenAI Codex assistance on review and the Lean
proof. [Exact archive version](https://doi.org/10.5281/zenodo.25092164)

## Scope

The original packet verifies the finite Frattini algebra and the numerical
inputs to the weighted Golod-Shafarevich criterion in OpenAI's September
23 surface manuscript. Two exact implementations cover all twelve
admissible shifts, both coordinate choices, the rank and relator data,
and the rational margin. Both implementations reproduce the pinned digest.

Lean checks the involution, its translation and weight-one formulas, and
the two coordinate systems in each allowed shift class. The kernel checks
both products for 48 basis-inverse certificates, covering the bases made
with the images under sigma and with the images under sigma minus the
identity. A typed split-coordinate proof establishes the direct sum and
equality of the kernel and image of the weight-one differential.

At t = 49/200, the stated margin is exactly −526513251003/64000000000000,
which is below −1/125. The least cutoff for the geometric-series majorant
to be below 1/100 is 579. Lean proves the polynomial identity for the
weights and the exact locations and side conditions for five thresholds.
The Magnus valuations, abstract infinitude criterion and geometry remain
in the source. The paper may choose a larger cutoff for its geometry.

## Reproduction

From the unpacked directory run `bash reproduce.sh` with Python 3.13.
This runs the 22 primary tests and 21 independent tests in both Python
modes. Each implementation rejects six deliberate mutations in both
modes. The original source pins and exact replay logs are in the packet.

In `lean/` use Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`,
`lake exe cache get` and `bash reproduce.sh`. The replay regenerates the
candidate inverse tables, verifies the theorem and rejects cutoff 578
and the all-zero inverse. `lake env lean -DautoImplicit=false standalone-audit.lean`
replays the standalone solution, exact type and axiom audit. Prove2Me
returned a target-check parser error. The archive records the verdict
and includes the independently checked standalone solution.

## Disclosure, credit and license

The original contribution opened and merged November 29, 2026. Pico,
operated by Håkon Åmdal, replayed the original checks and independently
calculated the numerical margin and several thresholds. OpenAI supplied
the manuscript and the underlying construction. The contribution and
Lean supplement are MIT licensed. Included manuscript files retain
their Apache-2.0 license.

[Original contribution](https://github.com/piiiico/openai-math-counterexamples/pull/60) · [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/8e77c3dc7974e6d47658badabc5a91967d3aed50/rows/046/involution_margin/lean)
· [Prove2Me target](https://prove2.me/theorems/000d7a0b-d4ad-576b-9048-5dd754f01eb2)
