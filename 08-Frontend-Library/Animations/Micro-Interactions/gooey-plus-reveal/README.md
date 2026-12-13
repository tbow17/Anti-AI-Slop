# Gooey plus reveal

**Use when:** Reveal optional related creation actions without hiding their meaning.

## Implementation recipe

Use a real disclosure button with aria-expanded and aria-controls; keep action targets separate and labelled. Animate only a decorative rounded backing or SVG shape, plus small transform/opacity on actions; set hidden/inert appropriately. Avoid expensive blur on large surfaces.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Verify keyboard activation, Escape and focus return; touch targets remain distinct; static disclosure works. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
