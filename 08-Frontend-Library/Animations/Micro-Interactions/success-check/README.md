# Success check

**Use when:** Confirm a completed action using a short checkmark draw.

## Implementation recipe

Use decorative SVG path with pathLength=1 and stroke-dasharray:1; animate stroke-dashoffset from 1 to 0 in 220ms. Keep visible success text or an appropriate status announcement; render final check immediately under reduced motion.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check success only after actual completion; failure never displays the check. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
