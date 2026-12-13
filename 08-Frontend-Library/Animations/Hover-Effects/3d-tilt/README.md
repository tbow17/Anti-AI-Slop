# 3D tilt

**Use when:** Give an optional product preview tactile depth, not navigation or essential information.

## Implementation recipe

Use perspective(800px) with rotateX/rotateY capped at 4deg; calculate normalised pointer coordinates from getBoundingClientRect; reset on pointerleave and blur. Enable only with fine pointer and hover support.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Verify reset on exit, no clipped focus or shifted hit target, no effect on touch. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
