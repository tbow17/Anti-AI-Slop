# Text state swaps

**Use when:** Communicate a real transition such as Save to Saved.

## Implementation recipe

Update the accessible name/status from actual state, crossfade the visual label over 120–180ms using a stable-size grid or fixed minimum inline size; hide decorative outgoing text from accessibility tree and remove it after transition.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check loading/failure/success, rapid reversal, no duplicate announcements or clipped labels. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
