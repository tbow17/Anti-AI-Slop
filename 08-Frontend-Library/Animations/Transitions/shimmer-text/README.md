# Shimmer text

**Use when:** Give a rare, short highlight to nonessential text.

## Implementation recipe

Keep a solid high-contrast text fallback; optionally animate a decorative background highlight across the text wrapper once. Avoid transparent foreground unless contrast is verified throughout. Do not shimmer body copy, prices or essential labels.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check contrast across animation, static fallback, no endless loop. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
