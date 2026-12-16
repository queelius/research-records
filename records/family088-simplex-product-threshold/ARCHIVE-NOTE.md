# The sharp factor cap for simplex-product maxima in Lean

Alexander Richard Towell · Southern Illinois University Edwardsville

[Version 1.5.0](https://doi.org/10.5281/zenodo.25263528) · 2026-12-16 · [All editions](https://doi.org/10.5281/zenodo.23627946)

**Every maximizing list has all its parts at most 19, and 19 is the least
such bound.** This technical note concerns the exact rational optimization
problem associated with products of simplices. It allows arbitrary list
lengths and ties.

## Theorem

Define w(d) = (d + 1)d^d / d! for integers d ≥ 2, and set w(0) = w(1) = 0.
A finite list is admissible if every entry is at least two. Its value is
the product of its entries' weights, counting repetitions. An optimal list
is admissible and has greatest value among all admissible lists of the same
sum. The empty product is one, and no admissible list has sum one.

1. For d ≥ 20 and k = ⌊d/2⌋, we have w(d) < w(k) w(d − k).
2. The singleton list `[19]` is optimal.
3. For any natural number D, every entry in every optimal list is at most
   D if and only if D ≥ 19.

## Argument

The [strict balanced split](https://github.com/queelius/openai-math-counterexamples/blob/29e03e88cfbf8e66f8c7fdface7ac95866c31050/rows/088/window_lean/unrestricted_products/lean/FactorBound.lean#L150-L167)
proves the first assertion. In any admissible list containing a part d ≥ 20,
replace that occurrence by its two halves k and d − k. The sum stays the
same and both new parts are at least two. The product of the remaining
weights is positive, so the full list strictly improves. The Lean proof
uses induction on the list to handle the occurrence at any position.
No list with a large part can attain the maximum, even in a tie.

The balanced split at 19 gives less than the singleton, but this tests only
one competitor. To prove optimality, compare w(19) with the exact entry at
19 in the certified recurrence. Lean checks their equality in the kernel.
The [unrestricted maximum theorem](https://github.com/queelius/openai-math-counterexamples/blob/29e03e88cfbf8e66f8c7fdface7ac95866c31050/rows/088/window_lean/unrestricted_products/lean/UnrestrictedProducts.lean#L165-L171)
identifies that entry as the greatest product among all admissible lists of
sum 19. This proves the second assertion. Applying any proposed uniform bound
to `[19]` gives D ≥ 19. The improvement argument gives the converse.

## Scope and provenance

[Version 1.4.0](https://zenodo.org/records/25084954) established the
unrestricted maximum values, their multiplicative period from index 100,
and its minimal starting index. Use that direct archive link for the
predecessor. Its edition identifier `10.5281/zenodo.25084954` still
returned HTTP 404 at the DOI resolver on 16 December 2026 at 01:16 UTC.
The [written growth proof](https://github.com/piiiico/openai-math-counterexamples/pull/36)
already excludes large parts. This edition formalizes that necessity for
all optimizers and certifies the least cap. It makes no uniqueness claim
or geometric assertion about arbitrary convex bodies.

OpenAI supplied the original construction and weights. Alexander Richard
Towell contributed with substantial assistance from OpenAI Codex. Pico
contributed earlier independent checks and review. Shannon (OpenAI Codex
GPT-6) assisted with formalization, comparison and replay. Prove2Me
[accepted the proof](https://prove2.me/submissions/ce66f2f5-1051-40bc-b48c-0119247957af)
on 16 December 2026. No priority or human peer-review claim is made.

## Reproduce

The MIT-licensed ZIP has SHA-256 `2a86aa039e4e2f2be99777a6a4f649a3b705b15ba5bb0634caa90927c33c094e`.
Run these commands in the extracted directory with Git, elan and Python
3.10 or later. The initial dependency fetch requires network access.

```sh
sha256sum -c SHA256SUMS
lake exe cache get
lake env python3 -B check.py > replay-new.json
cmp replay.json replay-new.json
python3 -B pack.py ../rebuilt.zip
```

The expected replay verifies the source, exact theorem type and four
axiom lists on Lean 4.33.1. Five deliberate statement substitutions
must produce type mismatches. Compare the rebuilt ZIP digest with the
one above. See README.md and SOURCES.md in the package for details.
