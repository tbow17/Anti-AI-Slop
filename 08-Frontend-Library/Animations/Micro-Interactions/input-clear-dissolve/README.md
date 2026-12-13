# Input clear with dissolve

**Use when:** Acknowledge clearing an editable value.

## Implementation recipe

Use a labelled clear button; clear the actual input and update filtering immediately, return focus to input, optionally fade an aria-hidden visual overlay or clear icon for 120ms. Do not delay reset or fade the user's actual input text before state changes.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check keyboard clear, empty state, rapid typing after clear, no stale results. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
