# Icon swap

**Use when:** Show a real control state change, e.g. play/pause.

## Implementation recipe

Put decorative SVG icons in the same grid cell; transition opacity and a small scale on state change. Keep the button's accessible label and pressed state accurate; never rely only on the icon.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check repeated toggles, no size jump, label agrees with actual state. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
