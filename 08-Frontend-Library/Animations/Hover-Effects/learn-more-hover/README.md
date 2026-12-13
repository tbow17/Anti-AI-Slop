# Learn more hover

**Use when:** Reinforce the affordance of a meaningful link.

## Implementation recipe

Use a real link with descriptive text and visible affordance; animate a decorative arrow translateX(3px) or underline thickness on hover and focus-visible. Keep the link box and alignment stable; touch needs no hover.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check actual destination, keyboard focus and stable layout. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
