# Error state shake

**Use when:** Draw attention to a failed validation without blaming the user.

## Implementation recipe

Set aria-invalid and associated visible error text first. Optionally animate a wrapper translateX(0,-3px,3px,0) for 150ms once, never moving focus or clearing input; no shake in reduced motion.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check error text persists, input preserved, focus meaningful, repeated submission not distracting. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
