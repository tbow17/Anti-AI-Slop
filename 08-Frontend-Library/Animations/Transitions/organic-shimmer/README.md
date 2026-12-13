# Organic shimmer

**Use when:** Add restrained depth to a nonessential surface or placeholder.

## Implementation recipe

Animate opacity/transform on a clipped, aria-hidden soft gradient pseudo-element, not the entire surface; bound the duration and avoid expensive full-screen filters. Keep content and controls unaffected.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check no flicker, no contrast loss, performance on low-powered devices. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
