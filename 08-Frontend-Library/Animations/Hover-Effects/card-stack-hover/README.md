# Card stack hover

**Use when:** Preview a small collection while keeping the underlying content accessible.

## Implementation recipe

Use decorative stacked layers behind one actionable card; animate modest translate/rotate on hover or focus-within. If layers represent actual separate items, provide ordinary list/navigation access rather than hidden hit targets.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Verify no clipped content, stable target, useful static mobile arrangement. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
