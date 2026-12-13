# Checkbox check

**Use when:** Make a selected option feel responsive while preserving native control behavior.

## Implementation recipe

Use a native labelled checkbox; style an adjacent decorative SVG check with pathLength=1 and stroke-dashoffset transition on :checked. Preserve focus, disabled and indeterminate states; do not replace the input with a div.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check Space toggles, label click, form submission, uncheck, disabled/indeterminate and reduced motion. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
