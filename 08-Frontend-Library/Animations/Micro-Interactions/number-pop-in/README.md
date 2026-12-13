# Number pop-in

**Use when:** Acknowledge a genuine changed count or metric.

## Implementation recipe

Set the final value immediately, then animate its visual wrapper from scale(.94) and opacity(.75) to scale(1) and opacity(1) over 160ms. Use tabular-nums and reserved width; cancel old animations before starting again.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Verify final value after rapid updates, no layout shift, correct accessible value. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
