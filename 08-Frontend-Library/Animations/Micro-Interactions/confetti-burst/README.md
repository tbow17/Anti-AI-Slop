# Confetti burst

**Use when:** Celebrate a genuinely meaningful completed milestone, not routine actions.

## Implementation recipe

Create a bounded number of decorative particles in an aria-hidden pointer-events:none overlay; animate transform and opacity once for at most 700ms; remove particles after finish/cancel; skip entirely for reduced motion.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Verify only after actual success, overlay never blocks controls, cleanup and no repeated firing. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
