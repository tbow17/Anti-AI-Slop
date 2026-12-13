# Dropdown menu morph

**Use when:** Connect a trigger to a revealed menu or disclosure panel.

## Implementation recipe

Use native popover or an accessible disclosure appropriate to the actual interaction. Animate panel opacity and scale(.98) with transform-origin near trigger; keep focus management and aria-expanded synchronised. Do not morph the trigger into an inaccessible control.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check Escape, outside dismissal, keyboard navigation as appropriate, rapid reopen and collision at viewport edges. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
