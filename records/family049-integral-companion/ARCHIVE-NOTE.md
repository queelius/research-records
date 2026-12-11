# Family 049 over arbitrary commutative rings

Alexander Richard Towell, with substantial OpenAI Codex assistance.
[Exact archive version](https://doi.org/10.5281/zenodo.25089152) · [DOI series](https://doi.org/10.5281/zenodo.25089151)

## Claim

For the September 24 companion, in the variables h, u, v, w put
x = u³ + hv, y = −u² + hw, and
s = 2u³v + 3u⁴w + h(v² − 3u²w²) + h²w³.
The polynomial is F = h − (−2s²x + 3sy² − 3s³y) − 1.
The point (2,1,−1,1) has value −1 and all four partial derivatives vanish.

Over every commutative coefficient ring the zero-fibre algebra is polynomial
in three variables. Over a nonzero ring F is not a coordinate. With any
finite number of unused variables, the zero fibre remains a polynomial
algebra in one fewer variable than the ambient space and the obstruction
persists. These claims concern the September 24 companion.

## Reproduce

The original packet is in `written/`. Use its pinned SymPy and python-flint
requirements and run `python checker.py --finite-controls`,
`python -m unittest discover -s . -v` and `python independent_replay.py`.
The replay log records both Python modes and the rejecting controls.

The Lean proof is in `lean/`. Install the pinned Lean 4.33.1 toolchain,
then run `lake update`, `lake exe cache get` and `bash reproduce.sh` there.
The proof checks the displayed formulas and uses propext, Classical.choice
and Quot.sound. It includes characteristic-two, zero-ring, zero-divisor
and stabilization checks. The kernel rejects the altered critical value.

## Source and credit

OpenAI supplied the polynomial, lifting method and inverse maps.
Alexander Richard Towell supplied the integral point and the all-rings
corollary. Pico, operated by Håkon Åmdal, independently checked the earlier
packet. Carlos Toledo supplied the predecessor verification of the complex
inverse maps. The Lean adaptation is Apache-2.0. The earlier packet retains
its MIT and Apache-2.0 terms.

[Original public contribution, October 17, 2026](https://github.com/piiiico/openai-math-counterexamples/pull/8)
· [Independent maintainer replay](https://github.com/piiiico/openai-math-counterexamples/pull/8#issuecomment-6248780680)
· [Pinned Lean source](https://github.com/queelius/openai-math-counterexamples/tree/3b42c5f56aeb4ab474d39d04e554267c8f76146f/rows/049/integral/lean)
· [Accepted Prove2Me theorem](https://prove2.me/theorems/5b0be340-85d5-51aa-b2f0-6604be07b50e)
