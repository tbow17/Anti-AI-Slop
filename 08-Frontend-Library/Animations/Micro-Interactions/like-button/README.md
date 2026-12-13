# Like button

**Use when:** Acknowledge a real reversible preference.

## Implementation recipe

Use a button with stable accessible name and aria-pressed; change icon fill/state and optionally scale an aria-hidden heart briefly. If server-backed, reconcile failure and roll back optimistic state; no confetti for routine likes.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check rapid toggles, actual persisted state, failure rollback and keyboard activation. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
