# Avatar group hover

**Use when:** Offer extra participant context in a compact group.

## Implementation recipe

Use labelled links/buttons for participants, overlap only visual avatars using negative margin, and expand spacing or lift the active avatar slightly with transform. Use :focus-visible as well as hover; provide a tap-accessible participant list.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Verify keyboard and touch access to every person, no obscured focus, real names only. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
